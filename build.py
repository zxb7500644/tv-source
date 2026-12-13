#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build.py — 央视全频道 + 卫视全频道直播源自动构建

流程: 拉多上游 -> 归一化频道 -> 逐条探测真实分辨率/码率 -> 每台按画质排序取前 N -> 生成 m3u

用法:
  python build.py                 # 全量构建
  python build.py --per 5         # 每频道保留 5 条备源
  python build.py --workers 40    # 并发数
  python build.py --timeout 5     # 单流超时
"""
from __future__ import annotations
import argparse
import concurrent.futures as cf
from collections import Counter, defaultdict
from http.client import HTTPException
from pathlib import Path
import re
import sys
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit

import hls

ATTR = re.compile(r"([\w-]+)=\"([^\"]*)\"")
TAIL = re.compile(r"\s*[\[(（【][^\])）】]*[\]）】]|\s*-\s*(sdr|hdr|hevc|h264|h265|2160p?)\b.*$", re.I)
MIRRORS = ("{u}", "https://gh-proxy.com/{u}", "https://gh.bravetimes.cn/{u}", "https://ghfast.top/{u}")


# ---------------- 频道归一化 ----------------
SAT = ["北京", "天津", "河北", "山西", "内蒙古", "辽宁", "吉林", "黑龙江", "东方", "江苏",
       "浙江", "安徽", "东南", "江西", "山东", "河南", "湖北", "湖南", "广东", "广西",
       "海南", "重庆", "四川", "贵州", "云南", "西藏", "陕西", "甘肃", "青海", "宁夏",
       "新疆", "深圳", "三沙", "厦门", "延边", "兵团", "大湾区"]
SAT_ALIAS = {"上海": "东方", "福建": "东南"}
SAT4K = ["北京", "东方", "江苏", "浙江", "湖南", "广东", "深圳", "四川", "山东", "河南", "河北"]


def strip_name(n):
    return (TAIL.sub("", n).strip() or n).strip()


def canon(name):
    """返回 (标准频道名, 分组) 或 (None, None)"""
    n = strip_name(name)
    s = re.sub(r"[\s\-_·]", "", n).lower()
    s = re.sub(r"[（(].*?[)）]", "", s)
    if not s:
        return None, None

    # 央视 4K / 8K
    if "cctv" in s:
        if "8k" in s:
            return "CCTV-8K", "央视4K"
        if "4k" in s:
            if re.search(r"cctv16", s):
                return "CCTV-16 4K", "央视4K"
            return "CCTV-4K", "央视4K"
        if re.search(r"cctv5\+|cctv5p|cctv5赛事|cctv5体育赛事", s):
            return "CCTV-5+", "央视"
        m = re.search(r"cctv(\d{1,2})", s)
        if m and 1 <= int(m.group(1)) <= 17:
            return "CCTV-" + str(int(m.group(1))), "央视"
        return None, None

    if "cgtn" in s:
        if "纪录" in s or "记录" in s or "doc" in s:
            return "CGTN 纪录", "央视"
        if re.search(r"(?:西|俄|法|阿)语|spanish|french|arabic|russian", s):
            return None, None
        return "CGTN", "央视"

    for alias, std in SAT_ALIAS.items():
        s = s.replace(alias + "卫视", std + "卫视")
    # 卫视 4K
    if "4k" in s:
        for p in SAT4K:
            if p in s:
                return p + "卫视4K", "卫视4K"
        if "苏州" in s:
            return "苏州4K", "卫视4K"
        if "南国" in s:
            return "南国都市4K", "卫视4K"
        if "欢笑" in s:
            return "欢笑剧场4K", "付费"
        return None, None

    # 普通卫视
    for p in SAT:
        if p in s and "卫视" in s:
            return p + "卫视", "卫视"
    if re.search(r"(?:中国教育|中教|cetv)(?:电视台)?1(?!\d)", s):
        return "中国教育1", "卫视"
    return None, None


# ---------------- 抓取 ----------------
def mirror_list(url):
    out = [m.format(u=url) for m in MIRRORS]
    m = re.match(r"https?://raw\.githubusercontent\.com/([^/]+)/([^/]+)/(?:refs/heads/)?([^/]+)/(.+)", url)
    if m:
        out.append("https://cdn.jsdelivr.net/gh/%s/%s@%s/%s" % m.groups())
    return list(dict.fromkeys(out))


def load_source(url, timeout=20):
    last = ""
    for cand in mirror_list(url):
        try:
            _, raw = hls.fetch(cand, timeout, 8 << 20)
            txt = raw.decode("utf-8-sig", "replace")
            if "#EXTINF" in txt or "#genre#" in txt or re.search(r",\s*(https?|rtmp|rtp)://", txt):
                return txt
        except (OSError, ValueError, EOFError, HTTPException) as e:
            last = type(e).__name__
    print("  [skip] %s (%s)" % (url, last), file=sys.stderr)
    return None


def parse(text, origin):
    out, group = [], ""
    lines = [l.strip() for l in text.replace("\r", "").split("\n")]
    for i, ln in enumerate(lines):
        if not ln or ln.startswith("#EXTM3U"):
            continue
        if ln.startswith("#EXTINF"):
            attrs = {k.lower(): v for k, v in ATTR.findall(ln)}
            body = ATTR.sub("", ln)
            name = body.split(",", 1)[-1].strip() if "," in body else ""
            if attrs.get("group-title"):
                group = attrs["group-title"]
            for j in range(i + 1, min(i + 5, len(lines))):
                nx = lines[j]
                if nx.startswith("#EXTINF"):
                    break
                if nx and not nx.startswith("#"):
                    out.append({"name": name, "url": nx, "logo": attrs.get("tvg-logo", ""),
                                "group": attrs.get("group-title", group), "src": origin})
                    break
            continue
        if ln.endswith(",#genre#"):
            group = ln[:-8].strip()
            continue
        if ln.startswith("#"):
            continue
        name, _, address = ln.partition(",")
        if re.match(r"^(https?|rtmp|rtp|rtsp|udp)://", address.strip()):
            out.append({"name": name.strip(), "url": address.strip(), "logo": "",
                        "group": group, "src": origin})
    return out


# ---------------- 探测和复核 ----------------
# 观看端重复测试时这些 CCTV-3 入口重置连接。仅排除对应频道，不影响其他台。
EXCLUDED_HOSTS = {
    "CCTV-3": {
        "69.30.245.50", "173.208.212.130", "204.12.221.218", "198.204.228.26", "192.151.150.154",
    },
}

# 观看端验证过的主机。仍从当日上游获取播放地址，全部失效时再尝试其他主机。
PREFERRED_HOSTS = {
    "CCTV-3": (
        "shangyan-livod-cdn.cmsrict.com",
        "153.0.171.163",
        "221.7.175.154",
        "222.223.41.27",
        "113.195.172.192",
    ),
}


def collect(documents):
    # 先识别频道再去重，防止同一地址被上游的无关条目抢占。
    pool = {}
    for text, origin in documents:
        if not text:
            continue
        entries = parse(text, origin)
        print(f"  {len(entries):6d} 条 <- {origin}", flush=True)
        for e in entries:
            ch, group = canon(e["name"])
            url = e["url"].split("$", 1)[0].strip()
            if not ch or not url.startswith(("https://", "http://")):
                continue
            try:
                parts = urlsplit(url)
                host = parts.hostname
                if not host or parts.username is not None or re.search(r"[\x00-\x20\\|]", url):
                    continue
                if re.search(r"(?:[?&](?:password|username|user_id|msisdn)=|/v2/live/[^/]+/[^/]+/)", url, re.I):
                    continue
            except ValueError:
                continue
            if host in EXCLUDED_HOSTS.get(ch, ()):
                continue
            if url in pool:
                old = pool[url]
                if ch.endswith("4K") and old["ch"] == ch[:-2]:
                    old.update(ch=ch, grp=group)
                continue
            e.update(url=url, ch=ch, grp=group, host=host)
            pool[url] = e
    return list(pool.values())


def probe(entry, timeout):
    started = time.monotonic()
    try:
        pl = hls.playlist(entry["url"], timeout)
        observed = time.monotonic()
        info = hls.inspect_segment(pl, timeout)
        ms = round((time.monotonic() - started) * 1000)
        return dict(entry, **info, ms=ms, playlist=pl, observed=observed, tier="decoded")
    except HTTPError as exc:
        return {"tier": "http", "code": exc.code}
    except (URLError, TimeoutError, ConnectionError):
        return {"tier": "unreachable"}
    except (OSError, ValueError, EOFError, HTTPException, OverflowError):
        return {"tier": "invalid"}


def probe_all(pool, workers, timeout):
    # 同一入口最多四路并发。若整个入口都无法建立连接，不对数百个频道重复等待。
    hosts = defaultdict(list)
    for e in pool:
        hosts[e["host"]].append(e)

    def probe_batch(batch):
        results = []
        failures = 0
        for entry in batch:
            preferred = entry["host"] in PREFERRED_HOSTS.get(entry["ch"], ())
            if failures >= 4 and not preferred:
                results.append({"tier": "skipped"})
                continue
            result = probe(entry, timeout)
            if preferred and result["tier"] == "unreachable":
                result = probe(entry, timeout)
            results.append(result)
            if result["tier"] == "unreachable":
                failures += 1
            else:
                failures = 0
        return results

    batches = []
    for entries in sorted(hosts.values(), key=len, reverse=True):
        entries.sort(key=lambda e: "4K" not in e["ch"] and "8K" not in e["ch"])
        batches.extend(entries[i::4] for i in range(min(4, len(entries))))
    decoded, counts = [], Counter()
    with cf.ThreadPoolExecutor(max_workers=workers) as executor:
        tasks = [executor.submit(probe_batch, batch) for batch in batches]
        for future in cf.as_completed(tasks):
            before = counts.total()
            for r in future.result():
                counts[r["tier"]] += 1
                if r["tier"] == "decoded":
                    decoded.append(r)
            if counts.total() // 200 != before // 200 or counts.total() == len(pool):
                print(f"  {counts.total()}/{len(pool)}，解出音视频 {len(decoded)}", flush=True)
    print("  探测结果", dict(counts), flush=True)
    return decoded, counts


def confirm_live(entry, timeout):
    previous = entry["playlist"]
    wait_until = entry["observed"] + previous.interval + 1
    time.sleep(max(0, wait_until - time.monotonic()))
    try:
        # 从发布给播放器的原始入口重走跳转。旧的子清单可用时，入口仍可能已失效。
        current = hls.playlist(entry["url"], timeout)
        if not hls.advanced(previous, current) or current.segment == previous.segment:
            return None
        info = hls.inspect_segment(current, timeout, verify_uhd=is_uhd(entry))
        if any(info[k] != entry[k] for k in ("w", "h", "scan")):
            return None
        return dict(entry, **info, tier="ok")
    except (OSError, ValueError, HTTPException, EOFError, OverflowError):
        pass
    return None


def is_uhd(e):
    return e["w"] >= 3840 and e["h"] >= 2160


def classify(entry):
    e = entry.copy()
    if e["ch"].endswith(("卫视", "卫视4K")):
        base = e["ch"].removesuffix("4K")
        e["ch"] = base + "4K" if is_uhd(e) else base
    if e["grp"] != "付费":
        family = e["grp"].removesuffix("4K")
        e["grp"] = family + "4K" if is_uhd(e) else family
    return e


def route_hosts(entry):
    return entry["host"], entry.get("media_host") or entry["host"]


def rank(e, used_hosts=()):
    """优先画质，同档备线尽量分散到不同入口和分片主机。"""
    preferred = PREFERRED_HOSTS.get(e["ch"], ())
    priority = preferred.index(e["host"]) if e["host"] in preferred else len(preferred)
    host, media = route_hosts(e)
    shared = host in used_hosts or media in used_hosts
    return (-e["h"], -e["w"], shared, priority, e["scan"] != "p", e.get("slow", False),
            bool(used_hosts) and media != host, -e["fps"],
            not e["hdr"], -e["depth"], -e["mbps"], e["ms"], e["url"])


def label(e):
    bits = [f'{e["w"]}x{e["h"]}{e["scan"]}', e["codec"].upper()]
    if e["fps"]:
        bits.append(f'{e["fps"]:g}fps')
    if e["depth"] > 8:
        bits.append(f'{e["depth"]}bit')
    if e["hdr"]:
        bits.append(e["hdr"])
    if e["mbps"]:
        bits.append(f'{e["mbps"]:g}Mbps')
    bits.append(f'{e["ms"]}ms')
    if e.get("slow"):
        bits.append("缓冲风险")
    return " [" + "|".join(bits) + "]"


def select_live(decoded, per, workers, timeout):
    candidates = defaultdict(list)
    fallback = defaultdict(list)
    for entry in decoded:
        e = classify(entry)
        ch = e["ch"]
        entries = candidates[ch]
        preferred = PREFERRED_HOSTS.get(ch)
        if preferred and e["host"] not in preferred and not is_uhd(e):
            fallback[ch].append(e)
        else:
            entries.append(e)

    # 先复核每台的高画质候选。未通过时继续从同频道候选里补位。
    picked = defaultdict(list)
    checked = 0
    with cf.ThreadPoolExecutor(max_workers=min(workers, 24)) as executor:
        while True:
            batch = []
            for ch, entries in candidates.items():
                # 每台最多保留 per 条。已有观看端可用线路时，不用仅云端验证的线路凑数。
                if not entries and not picked[ch] and ch in fallback:
                    entries.extend(fallback.pop(ch))
                slots = per - len(picked[ch])
                hosts = {host for item in picked[ch] for host in route_hosts(item)}
                for _ in range(min(slots, len(entries))):
                    candidate = min(entries, key=lambda item: rank(item, hosts))
                    entries.remove(candidate)
                    hosts.update(route_hosts(candidate))
                    batch.append(candidate)
            if not batch:
                break
            checked += len(batch)
            for e in executor.map(lambda item: confirm_live(item, timeout), batch):
                if e:
                    picked[e["ch"]].append(e)
    return {ch: sorted(entries, key=rank) for ch, entries in picked.items() if entries}, checked


CCTV_ORDER = [f"CCTV-{i}" for i in range(1, 18)]
CCTV_ORDER.insert(5, "CCTV-5+")
CCTV_ORDER.extend(["CCTV-4K", "CCTV-8K", "CCTV-16 4K", "CGTN", "CGTN 纪录"])
ORDER = {ch: index for index, ch in enumerate(CCTV_ORDER)}


def fongmi_line(number, e):
    details = [f"线路{number}", f'{e["h"]}{e["scan"]}', e["codec"].upper()]
    if e["hdr"]:
        details.append(e["hdr"])
    if e["mbps"]:
        details.append(f'{e["mbps"]:g}Mbps')
    if e.get("slow"):
        details.append("缓冲风险")
    return e["url"] + "$" + " ".join(details)


def fongmi_rows(ordered):
    # 影视按分组和逗号后的显示名合并频道，线路说明放在地址的 $ 后面。
    groups = defaultdict(list)
    for entries in ordered.values():
        groups[entries[0]["grp"]].append(entries)
    for group, channels in groups.items():
        for entries in channels:
            name = entries[0]["ch"]
            logo = next((e["logo"] for e in entries if e["logo"]), "")
            for number, e in enumerate(entries, 1):
                yield name, group, logo, name, fongmi_line(number, e)


def write_playlist(path, rows, epg):
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write(f'#EXTM3U x-tvg-url="{epg}"\n')
        count = 0
        for name, group, logo, title, url in rows:
            tags = f'tvg-name="{name}"'
            if logo.startswith(("http://", "https://")) and '"' not in logo:
                tags += f' tvg-logo="{logo}"'
            tags += f' group-title="{group}"'
            f.write(f'#EXTINF:-1 {tags},{title}\n{url}\n')
            count += 1
    print(f"  -> {path} ({count} 条)")


def emit(path, items, epg):
    rows = ((e["ch"], e["grp"], e["logo"], e["ch"] + label(e), e["url"]) for e in items)
    write_playlist(path, rows, epg)


def report(path, picked, counts, checked, feeds):
    total = sum(map(len, picked.values()))
    missing = [ch for ch in CCTV_ORDER + [p + "卫视" for p in SAT] if ch not in picked]
    with path.open("w", encoding="utf-8", newline="\n") as f:
        f.write("# 构建报告\n\n")
        f.write(time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()))
        f.write(f" ｜ 上游 {sum(bool(doc) for doc, _ in feeds)}/{len(feeds)}")
        f.write(f" ｜ 去重候选 {counts.total()} ｜ 解出音视频 {counts['decoded']}")
        f.write(f" ｜ 复核 {checked} ｜ 保留 {total} 条 ｜ 频道 {len(picked)} 个\n\n")
        f.write("## 超高清实测\n\n")
        uhd = [e for entries in picked.values() for e in entries if is_uhd(e)]
        if any(e.get("slow") for e in uhd):
            f.write("标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。\n\n")
        if not uhd:
            f.write("本轮未找到通过解码及直播复核的 2160p 或以上线路。\n\n")
        for e in uhd:
            f.write(f'- {e["ch"]}{label(e)}\n')
        f.write("\n## 各频道首选线路\n\n")
        f.write("以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。"
                "检测结果只代表本次构建网络，不保证各地区都能播放。\n\n")
        f.write("| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |\n")
        f.write("|---|---|---:|---|---|---:|---:|---:|\n")
        for ch, entries in picked.items():
            e = entries[0]
            bitrate = f'{e["mbps"]:g} Mbps' if e["mbps"] else "—"
            fps = f'{e["fps"]:g}' if e["fps"] else "—"
            f.write(f'| {ch} | {e["grp"]} | {len(entries)} | {e["w"]}x{e["h"]}{e["scan"]} | '
                    f'{e["codec"].upper()} {e["hdr"]} | {fps} | {bitrate} | {e["ms"]}ms |\n')
        f.write("\n本轮缺少的常规频道：" + ("、".join(missing) or "无") + "\n")
        f.write(f"\n连接异常 {counts['unreachable']} 条，HTTP 错误 {counts['http']} 条，"
                f"清单或音视频无效 {counts['invalid']} 条，连续失败跳过 {counts['skipped']} 条。"
                f"复核未通过 {checked - total} 条。\n")
        f.write("\n## 订阅读取情况\n\n")
        for doc, url in feeds:
            f.write(f"- {'成功' if doc else '失败'} · {url}\n")


def publish(args, picked, counts, checked, feeds):
    ordered = {ch: picked[ch] for ch in sorted(picked, key=lambda ch: (ORDER.get(ch, 99), ch))}
    all_items = [e for entries in ordered.values() for e in entries]
    lists = {
        "cctv": [e for e in all_items if e["grp"].startswith("央视")],
        "satellite": [e for e in all_items if e["grp"].startswith("卫视")],
        "4k": [e for e in all_items if is_uhd(e)],
        "1080p": [e for e in all_items if (e["w"], e["h"], e["scan"]) == (1920, 1080, "p")],
        "best": [entries[0] for entries in ordered.values()],
        "all": all_items,
    }
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for name, items in lists.items():
        emit(out / (name + ".m3u"), items, args.epg)
    write_playlist(out / "fongmi.m3u", fongmi_rows(ordered), args.epg)
    report(out / "report.md", ordered, counts, checked, feeds)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sources", default="sources.txt")
    ap.add_argument("--out", default="output")
    ap.add_argument("--per", type=int, default=5)
    ap.add_argument("--workers", type=int, default=40)
    ap.add_argument("--timeout", type=float, default=5)
    ap.add_argument("--min-channels", type=int, default=1)
    ap.add_argument("--epg", default="https://epg.112114.xyz/eps.xml")
    args = ap.parse_args()
    if min(args.per, args.workers, args.timeout, args.min_channels) <= 0:
        ap.error("数量、并发数和超时必须为正数")
    lines = Path(args.sources).read_text(encoding="utf-8-sig").splitlines()
    urls = list(dict.fromkeys(u.strip() for u in lines if u.strip() and not u.lstrip().startswith("#")))
    start = time.monotonic()
    print(f"[1/4] 读取 {len(urls)} 个上游", flush=True)
    with cf.ThreadPoolExecutor(max_workers=8) as executor:
        feeds = list(zip(executor.map(load_source, urls), urls))
    pool = collect(feeds)
    print(f"[2/4] 分片解码 {len(pool)} 条候选", flush=True)
    decoded, counts = probe_all(pool, args.workers, args.timeout)
    print("[3/4] 复核直播分片，按画质补位", flush=True)
    picked, checked = select_live(decoded, args.per, args.workers, args.timeout)
    if len(picked) < args.min_channels:
        print(f"仅 {len(picked)} 个频道通过检测，保留原有输出。", file=sys.stderr)
        return 1
    print("[4/4] 生成订阅和报告", flush=True)
    publish(args, picked, counts, checked, feeds)
    print(f"完成 {time.monotonic() - start:.0f}s ｜ 频道 {len(picked)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

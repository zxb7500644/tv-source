#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build.py — 央视全频道 + 卫视全频道直播源自动构建

流程: 拉多上游 -> 归一化频道 -> 逐条探测真实分辨率/码率 -> 每台按画质排序取前 N -> 生成 m3u

用法:
  python build.py                 # 全量构建
  python build.py --per 5         # 每频道保留 5 条备源
  python build.py --workers 120   # 并发数
  python build.py --timeout 5     # 单流超时
"""
from __future__ import annotations
import argparse, concurrent.futures as cf, json, os, re, ssl, sys, time
import urllib.error, urllib.request
from collections import defaultdict
from urllib.parse import urljoin

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")
CTX = ssl._create_unverified_context()
RES = re.compile(r"RESOLUTION=(\d+)x(\d+)", re.I)
ATTR = re.compile(r"([\w-]+)=\"([^\"]*)\"")
TAIL = re.compile(r"\s*[\[(（【][^\])）】]*[\]）】]|\s*-\s*(sdr|hdr|hevc|h264|h265|2160p?|4k|8k)\b.*$", re.I)
EXTINF_DUR = re.compile(r"#EXTINF:([\d.]+)")
MIRRORS = ("{u}", "https://gh-proxy.com/{u}", "https://gh.bravetimes.cn/{u}", "https://ghfast.top/{u}")


# ---------------- 频道归一化 ----------------
SAT = ["北京", "天津", "河北", "山西", "内蒙古", "辽宁", "吉林", "黑龙江", "东方", "江苏",
       "浙江", "安徽", "东南", "江西", "山东", "河南", "湖北", "湖南", "广东", "广西",
       "海南", "重庆", "四川", "贵州", "云南", "西藏", "陕西", "甘肃", "青海", "宁夏",
       "新疆", "深圳", "三沙", "厦门", "延边", "兵团"]
SAT_ALIAS = {"上海": "东方", "上海东方": "东方", "福建": "东南", "福建东南": "东南",
             "中国教育": "中教", "CETV": "中教"}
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
            if re.search(r"cctv1?6", s):
                return "CCTV-16 4K", "央视4K"
            return "CCTV-4K", "央视4K"
        if re.search(r"cctv5\+|cctv5p|cctv5赛事", s):
            return "CCTV-5+", "央视"
        m = re.search(r"cctv(\d{1,2})", s)
        if m and 1 <= int(m.group(1)) <= 17:
            return "CCTV-" + str(int(m.group(1))), "央视"
        return None, None

    if "cgtn" in s:
        if "纪录" in s or "doc" in s:
            return "CGTN 纪录", "央视"
        return "CGTN", "央视"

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
    for alias, std in SAT_ALIAS.items():
        if alias.lower() in s and std in s:
            return std + "卫视", "卫视"
    for p in SAT:
        if p in s and "卫视" in s:
            return p + "卫视", "卫视"
    if "中教" in s or "cetv" in s:
        return "中国教育1", "卫视"
    return None, None


# ---------------- 抓取 ----------------
def mirror_list(url):
    out = [m.format(u=url) for m in MIRRORS]
    m = re.match(r"https?://raw\.githubusercontent\.com/([^/]+)/([^/]+)/([^/]+)/(.+)", url)
    if m:
        out.append("https://cdn.jsdelivr.net/gh/%s/%s@%s/%s" % m.groups())
    return list(dict.fromkeys(out))


def http_get(url, timeout=20, limit=6 << 20, referer=""):
    req = urllib.request.Request(url, headers={
        "User-Agent": UA, "Accept": "*/*", "Referer": referer or url,
        "Accept-Encoding": "gzip"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=timeout, context=CTX) as r:
        raw = r.read(limit)
        if (r.headers.get("Content-Encoding") or "").lower() == "gzip":
            import gzip
            try:
                raw = gzip.decompress(raw)
            except Exception:
                pass
        return r.status, r.geturl(), raw, int((time.time() - t0) * 1000)


def load_source(url, timeout=20):
    last = ""
    for cand in mirror_list(url):
        try:
            _, _, raw, _ = http_get(cand, timeout)
            txt = raw.decode("utf-8", "ignore")
            if "#EXTINF" in txt or "#genre#" in txt or re.search(r",\s*(https?|rtmp|rtp)://", txt):
                return txt, cand
        except Exception as e:
            last = type(e).__name__
    print("  [skip] %s (%s)" % (url, last), file=sys.stderr)
    return None, None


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
        p = ln.split(",")
        if len(p) >= 2 and re.match(r"^(https?|rtmp|rtp|rtsp|udp)://", p[-1].strip()):
            out.append({"name": p[0].strip(), "url": p[-1].strip(), "logo": "",
                        "group": group, "src": origin})
    return out


# ---------------- 分辨率探测 ----------------
class BR:
    def __init__(self, d):
        self.d, self.p = d, 0

    def u(self, n):
        v = 0
        for _ in range(n):
            if self.p >> 3 >= len(self.d):
                raise IndexError
            v = (v << 1) | ((self.d[self.p >> 3] >> (7 - (self.p & 7))) & 1)
            self.p += 1
        return v

    def ue(self):
        z = 0
        while self.u(1) == 0:
            z += 1
            if z > 32:
                raise ValueError
        return (1 << z) - 1 + (self.u(z) if z else 0)

    def se(self):
        k = self.ue()
        return (k + 1) // 2 if k % 2 else -(k // 2)


def sps_dims(nal):
    b = BR(nal[1:])
    profile = b.u(8)
    b.u(8); b.u(8); b.ue()
    chroma = 1
    if profile in (100, 110, 122, 244, 44, 83, 86, 118, 128, 138, 139, 134, 135):
        chroma = b.ue()
        if chroma == 3:
            b.u(1)
        b.ue(); b.ue(); b.u(1)
        if b.u(1):
            for i in range(8 if chroma != 3 else 12):
                if b.u(1):
                    last = nxt = 8
                    for _ in range(16 if i < 6 else 64):
                        if nxt:
                            nxt = (last + b.se() + 256) % 256
                        last = nxt if nxt else last
    b.ue()
    poc = b.ue()
    if poc == 0:
        b.ue()
    elif poc == 1:
        b.u(1); b.se(); b.se()
        for _ in range(b.ue()):
            b.se()
    b.ue(); b.u(1)
    w = (b.ue() + 1) * 16
    h = (b.ue() + 1) * 16
    fmo = b.u(1)
    if not fmo:
        b.u(1)
    b.u(1)
    if b.u(1):
        l, r, t, bo = b.ue(), b.ue(), b.ue(), b.ue()
        unitx = 1 if chroma == 0 else (2 if chroma in (1, 2) else 1)
        unity = (1 if chroma == 0 else 2) * (2 - fmo)
        w -= (l + r) * unitx
        h = h * (2 - fmo) - (t + bo) * unity
    else:
        h = h * (2 - fmo)
    return w, h


def find_sps(buf):
    i = 0
    while True:
        i = buf.find(b"\x00\x00\x01", i)
        if i < 0 or i + 8 >= len(buf):
            return None
        if (buf[i + 3] & 0x1F) == 7:
            return buf[i + 3:i + 83]
        i += 3


def probe(entry, timeout):
    """返回 tier: ok / soft / dead"""
    r = {"tier": "dead", "w": 0, "h": 0, "mbps": 0.0, "ms": 0, "kind": "", "final": ""}
    url = entry["url"]
    if url.startswith(("rtp://", "udp://", "rtsp://")):
        r["tier"], r["kind"] = "soft", "组播"
        return r
    try:
        _, final, body, ms = http_get(url, timeout, limit=400_000)
        r["ms"], r["final"] = ms, final
        txt = body.decode("utf-8", "ignore")
        if "#EXTM3U" not in txt and "#EXT-X" not in txt:
            r["tier"] = "dead"
            return r
        if "#EXT-X-STREAM-INF" in txt:
            cand = [(int(a) * int(b), int(a), int(b)) for a, b in RES.findall(txt)]
            if cand:
                _, w, h = max(cand)
                r.update(tier="ok", w=w, h=h, kind="HLS")
                return r
            vs = [l.strip() for l in txt.splitlines() if l.strip() and not l.startswith("#")]
            if vs:
                v = vs[0]
                if v.startswith("//"):
                    v = "https:" + v
                elif not v.lower().startswith("http"):
                    v = urljoin(final, v)
                _, final2, body2, _ = http_get(v, timeout, limit=400_000)
                txt2 = body2.decode("utf-8", "ignore")
                r["final"] = final2
                r["kind"] = "HLS"
                r["tier"] = "ok"
                if "#EXTINF" in txt2:
                    txt = txt2
        else:
            r["tier"], r["kind"] = "ok", "HLS"
        seg = next((l.strip() for l in txt.splitlines() if l.strip() and not l.startswith("#")), "")
        dur = EXTINF_DUR.search(txt)
        if not seg or not dur:
            return r
        if seg.startswith("//"):
            seg = "https:" + seg
        elif not seg.lower().startswith("http"):
            seg = urljoin(r["final"] or final, seg)
        _, _, data, ms2 = http_get(seg, timeout, limit=2_500_000, referer=r["final"] or final)
        r["ms"] = ms2
        r["mbps"] = round(len(data) * 8 / (float(dur.group(1)) or 4.0) / 1e6, 1)
        sps = find_sps(data)
        if sps:
            try:
                w, h = sps_dims(sps)
                if 320 <= w <= 7680 and 240 <= h <= 4320 and w > h:
                    r.update(w=w, h=h, kind="HLS/H264")
            except Exception:
                pass
        return r
    except urllib.error.HTTPError as e:
        r["tier"] = "dead"
        return r
    except Exception:
        r["tier"] = "soft"
        return r


def rank(e):
    """清晰度优先，同清晰度先比响应延迟，再比码率"""
    return (0 if e["tier"] == "ok" else 1, -(e.get("h") or 0),
            e.get("ms") or 99999, -(e.get("mbps") or 0))


def label(e):
    bits = []
    if e.get("h"):
        bits.append("%dx%d" % (e["w"], e["h"]))
    if e.get("mbps"):
        bits.append("%.1fMbps" % e["mbps"])
    if e.get("ms"):
        bits.append("%dms" % e["ms"])
    return " [" + "|".join(bits) + "]" if bits else ""


def emit(path, items, epg):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write('#EXTM3U x-tvg-url="%s"\n' % epg)
        for e in items:
            tags = 'tvg-name="%s"' % e["ch"].replace('"', "")
            if e.get("logo"):
                tags += ' tvg-logo="%s"' % e["logo"]
            tags += ' group-title="%s"' % e["grp"]
            f.write("#EXTINF:-1 %s,%s%s\n%s\n" % (tags, e["ch"], label(e), e["url"]))
    print("  -> %s (%d 条)" % (path, len(items)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sources", default="sources.txt")
    ap.add_argument("--out", default="output")
    ap.add_argument("--per", type=int, default=5)
    ap.add_argument("--workers", type=int, default=120)
    ap.add_argument("--timeout", type=int, default=5)
    ap.add_argument("--epg", default="https://epg.112114.xyz/eps.xml")
    a = ap.parse_args()

    urls = [l.strip() for l in open(a.sources, encoding="utf-8")
            if l.strip() and not l.startswith("#")]
    t0 = time.time()
    print("[1/4] 拉取 %d 个上游 …" % len(urls))
    raw = []
    with cf.ThreadPoolExecutor(max_workers=8) as p:
        for txt, origin in p.map(lambda u: load_source(u, 25), urls):
            if txt:
                got = parse(txt, origin)
                raw.extend(got)
                print("  %6d 条 <- %s" % (len(got), origin[:80]))

    seen, pool = set(), []
    for e in raw:
        if e["url"] in seen:
            continue
        seen.add(e["url"])
        ch, grp = canon(e["name"])
        if ch:
            e["ch"], e["grp"] = ch, grp
            pool.append(e)
    print("  白名单命中 %d 条（去重 %d）" % (len(pool), len(seen)))

    print("[2/4] 探测 %d 条（并发 %d，超时 %ds）…" % (len(pool), a.workers, a.timeout))
    done, ok = 0, 0
    with cf.ThreadPoolExecutor(max_workers=a.workers) as p:
        for e, r in zip(pool, p.map(lambda x: probe(x, a.timeout), pool)):
            e.update(r)
            done += 1
            if r["tier"] == "ok":
                ok += 1
            if done % 200 == 0:
                print("  %d/%d  ok=%d" % (done, len(pool), ok), flush=True)

    print("[3/4] 归并排序 …")
    bych = defaultdict(list)
    for e in pool:
        if e["tier"] != "dead":
            bych[e["ch"]].append(e)
    picked = {}
    for ch in bych:
        picked[ch] = sorted(bych[ch], key=rank)[:a.per]
    order = {k: i for i, k in enumerate(
        ["CCTV-" + str(i) for i in range(1, 18)] + ["CCTV-5+", "CCTV-4K", "CCTV-8K", "CCTV-16 4K", "CGTN", "CGTN 纪录"])}
    allp = sorted([e for v in picked.values() for e in v],
                  key=lambda e: (0 if e["grp"].startswith("央视") else 1, order.get(e["ch"], 99), e["ch"], rank(e)))
    cctv = [e for e in allp if e["grp"].startswith("央视")]
    sat = [e for e in allp if e["grp"] in ("卫视", "卫视4K")]
    fourk = [e for e in allp if e["grp"] in ("央视4K", "卫视4K") or (e.get("h") or 0) >= 2160]

    print("[4/4] 生成 …")
    emit(os.path.join(a.out, "cctv.m3u"), cctv, a.epg)
    emit(os.path.join(a.out, "satellite.m3u"), sat, a.epg)
    emit(os.path.join(a.out, "4k.m3u"), fourk, a.epg)
    emit(os.path.join(a.out, "all.m3u"), allp, a.epg)

    with open(os.path.join(a.out, "report.md"), "w", encoding="utf-8") as f:
        f.write("# 构建报告\n\n时间：%s ｜ 探测 %d 条 ｜ 活 %d 条 ｜ 频道 %d 个\n\n"
                % (time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()), len(pool), ok, len(picked)))
        f.write("| 频道 | 分组 | 保留源 | 最高分辨率 | 最高码率 | 最快 |\n|---|---|---|---|---|---|\n")
        for ch in sorted(picked, key=lambda c: (0 if picked[c][0]["grp"].startswith("央视") else 1,
                                                order.get(c, 99), c)):
            v = picked[ch]
            top = sorted(v, key=rank)[0]
            dim = "%dx%d" % (top["w"], top["h"]) if top.get("h") else "—"
            f.write("| %s | %s | %d | %s | %.1f Mbps | %dms |\n"
                    % (ch, top["grp"], len(v), dim, max(x["mbps"] for x in v), min(x["ms"] or 99999 for x in v)))

    missing = [c for c in list(order) + [p + "卫视" for p in SAT] if c not in picked]
    print("\n完成 %.0fs ｜ 活源 %d ｜ 频道 %d" % (time.time() - t0, ok, len(picked)))
    print("缺源频道: " + ("、".join(missing[:30]) if missing else "无"))
    return 0


if __name__ == "__main__":
    sys.exit(main())

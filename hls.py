"""读取公开 HLS 清单，只把内存中的媒体分片交给 FFmpeg 解码。"""
from __future__ import annotations

import gzip
import io
import ipaddress
import math
import re
import socket
import ssl
import time
import urllib.request
from dataclasses import dataclass
from urllib.parse import urljoin, urlsplit

import av


USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0 Safari/537.36"
TLS = ssl.create_default_context()
MAX_PLAYLIST = 512 * 1024


class InvalidStream(ValueError):
    """清单或媒体不满足直播条件。"""


def public_host(url):
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https") or not parts.hostname or parts.username is not None:
        raise InvalidStream("非公开 HTTP 地址")
    addresses = socket.getaddrinfo(parts.hostname, parts.port, type=socket.SOCK_STREAM)
    for *_, address in addresses:
        ip = ipaddress.ip_address(address[0])
        if not ip.is_global or ip.is_multicast:
            raise InvalidStream("非公网地址")


class PublicRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        public_host(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OPENER = urllib.request.build_opener(
    urllib.request.ProxyHandler({}), PublicRedirect(), urllib.request.HTTPSHandler(context=TLS)
)


def open_url(url, timeout, referer=None):
    public_host(url)
    headers = {"User-Agent": USER_AGENT, "Accept-Encoding": "identity", "Accept": "*/*"}
    if referer:
        headers["Referer"] = referer
    return OPENER.open(urllib.request.Request(url, headers=headers), timeout=timeout)


def read_limited(response, limit, deadline):
    data = bytearray()
    while len(data) < limit:
        if time.monotonic() > deadline:
            raise TimeoutError("读取超时")
        chunk = response.read1(min(65536, limit - len(data)))
        if not chunk:
            break
        data.extend(chunk)
    return bytes(data)


def fetch(url, timeout, limit, referer=None):
    deadline = time.monotonic() + timeout
    with open_url(url, timeout, referer) as response:
        data = read_limited(response, limit + 1, deadline)
        if response.headers.get("Content-Encoding", "").lower() == "gzip":
            with gzip.GzipFile(fileobj=io.BytesIO(data)) as source:
                data = source.read(limit + 1)
        if len(data) > limit:
            raise InvalidStream("响应过大")
        return response.geturl(), data


@dataclass(frozen=True)
class Playlist:
    url: str
    segment: str
    duration: float
    last_path: str
    sequence: int | None
    interval: float
    init: str = ""


def playlist(url, timeout):
    """跟随主清单中分辨率最高、带宽最大的变体，不能用声明值代替解码。"""
    parent = None
    for _ in range(4):
        base, data = fetch(url, timeout, MAX_PLAYLIST, parent)
        text = data.decode("utf-8-sig", "replace").strip()
        if not text.startswith("#EXTM3U") or "#EXT-X-ENDLIST" in text or "#EXT-X-PLAYLIST-TYPE:VOD" in text:
            raise InvalidStream("非直播清单")
        if re.search(r"#EXT-X-KEY:.*METHOD=(?!NONE)", text) or "#EXT-X-BYTERANGE" in text:
            raise InvalidStream("不支持加密或字节范围分片")
        variants, segments = [], []
        stream, duration, init = None, None, ""
        for line in map(str.strip, text.splitlines()):
            if line.startswith("#EXT-X-STREAM-INF:"):
                size = re.search(r"RESOLUTION=(\d+)x(\d+)", line, re.I)
                rate = re.search(r"\bBANDWIDTH=(\d+)", line)
                pixels = int(size[1]) * int(size[2]) if size else 0
                stream = (pixels, int(rate[1]) if rate else 0)
            elif line.startswith("#EXT-X-MAP:"):
                uri = re.search(r'URI="([^"]+)"', line)
                if uri:
                    init = urljoin(base, uri[1])
            elif line.startswith("#EXTINF:"):
                duration = float(line.split(":", 1)[1].split(",", 1)[0])
            elif line and not line.startswith("#"):
                if stream is not None:
                    variants.append((*stream, urljoin(base, line)))
                    stream = None
                elif duration is not None and 0 < duration <= 120:
                    segments.append((urljoin(base, line), duration))
                    duration = None
        if variants:
            parent, url = base, max(variants)[2]
            continue
        if not segments:
            raise InvalidStream("缺少分片")
        # 倒数第二段一般已完成分发，且不易过期。
        segment, duration = segments[-2 if len(segments) > 1 else -1]
        seq = re.search(r"#EXT-X-MEDIA-SEQUENCE:\s*(\d+)", text)
        end = int(seq[1]) + len(segments) - 1 if seq else None
        return Playlist(base, segment, duration, urlsplit(segments[-1][0]).path,
                        end, max(d for _, d in segments), init)
    raise InvalidStream("主清单嵌套过深")


def advanced(previous, current):
    if previous.sequence is not None and current.sequence is not None:
        if current.sequence != previous.sequence:
            return current.sequence > previous.sequence
    # 一些上游固定使用序号 0。签名参数单独变化不代表直播在推进。
    return current.last_path != previous.last_path


def decode(data, fmt):
    """只接收内存字节，禁用容器引用外部文件和网络的能力。"""
    options = {"protocol_whitelist": "pipe", "analyzeduration": "1500000"}
    with av.open(io.BytesIO(data), mode="r", format=fmt, options=options) as media:
        if not media.streams.video or not media.streams.audio:
            return None
        video = media.streams.video[0]
        audio = media.streams.audio[0]
        video.cctx.thread_count = 1
        audio.cctx.thread_count = 1
        pictures = 0
        has_audio = False
        frame = None
        for packet in media.demux(video, audio):
            if (packet.stream == video and pictures >= 3) or (packet.stream == audio and has_audio):
                continue
            try:
                frames = packet.decode()
            except av.error.InvalidDataError:
                continue
            if packet.stream == audio:
                has_audio = bool(frames)
            else:
                for picture in frames:
                    if not picture.is_corrupt:
                        pictures += 1
                        frame = picture
            if pictures >= 3 and has_audio:
                rate = video.guessed_rate or video.average_rate
                fps = round(float(rate), 2) if rate and 1 <= rate <= 240 else 0
                return {
                    "w": frame.width, "h": frame.height, "fps": fps,
                    "codec": video.cctx.name,
                    "scan": "i" if frame.interlaced_frame else "p",
                    "depth": frame.format.components[0].bits,
                    "hdr": {18: "HLG", 16: "PQ"}.get(frame.color_trc, ""),
                }
    return None


def segment_bitrate(total, duration):
    if not total or not math.isfinite(duration) or duration <= 0:
        return 0.0
    return round(total * 8 / duration / 1_000_000, 2)


def inspect_segment(pl, timeout, *, verify_uhd=False):
    init = fetch(pl.init, timeout, 1024 * 1024, pl.url)[1] if pl.init else b""
    start = time.monotonic()
    deadline = start + max(8, timeout * 2)
    with open_url(pl.segment, timeout, pl.url) as response:
        length = response.headers.get("Content-Length", "")
        total = int(length) if length.isdecimal() and response.status == 200 else 0
        if total > 8 * 1024**2:
            deadline = start + max(20, timeout * 3)
        sample = bytearray()
        # 复核超高清线路时扩大采样，减少短连接建立耗时对速率估算的影响。
        limits = (384 * 1024, 1536 * 1024, 5 * 1024**2, 14 * 1024**2)
        download_time = 0.0
        for limit in (limits[2:] if verify_uhd else limits):
            reading = time.monotonic()
            part = read_limited(response, limit - len(sample), deadline)
            download_time += time.monotonic() - reading
            sample.extend(part)
            complete = len(sample) == total or len(sample) < limit
            if complete and not total and response.status == 200:
                total = len(sample)
            if len(sample) < 188:
                break
            try:
                info = decode(init + sample, "mov" if init else "mpegts")
            except (av.error.FFmpegError, ValueError, OverflowError):
                info = None
            if info:
                info["mbps"] = segment_bitrate(total, pl.duration)
                # 按分片跟随跳转后的主机挑选备线，避免多个入口共用同一出口。
                info["media_host"] = urlsplit(getattr(response, "url", pl.segment)).hostname
                if verify_uhd and total:
                    # 只比较响应体的传输耗时与这部分数据对应的播放时长。
                    info["slow"] = download_time > pl.duration * len(sample) / total
                return info
            if complete:
                break
    raise InvalidStream("分片未解出有效音视频")

import io
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import av

import build
import hls


def media_sample(codec):
    """内存生成短 TS，测试不依赖任何外部直播地址。"""
    buf = io.BytesIO()
    with av.open(buf, "w", format="mpegts") as out:
        video = out.add_stream(codec, rate=25)
        video.cctx.width, video.cctx.height = 320, 180
        video.cctx.pix_fmt = "yuv420p"
        video.cctx.thread_count = 1
        video.cctx.options = {"preset": "ultrafast"}
        if codec == "libx265":
            video.cctx.options = {"preset": "ultrafast", "x265-params": "log-level=error:pools=none"}
        audio = out.add_stream("mp2", rate=48000)
        audio.cctx.layout = "stereo"
        for i in range(14):
            frame = av.VideoFrame(320, 180, "yuv420p")
            for plane in frame.planes:
                plane.update(bytes([64 + i]) * plane.buffer_size)
            for packet in video.encode(frame):
                out.mux(packet)
            sound = av.AudioFrame(format="s16", layout="stereo", samples=1152)
            sound.sample_rate = 48000
            for plane in sound.planes:
                plane.update(bytes(plane.buffer_size))
            for packet in audio.encode(sound):
                out.mux(packet)
        for stream in (video, audio):
            for packet in stream.encode():
                out.mux(packet)
    return buf.getvalue()


class HlsTest(unittest.TestCase):
    def test_avc_and_hevc(self):
        for encoder, codec in [("libx264", "h264"), ("libx265", "hevc")]:
            with self.subTest(codec=codec):
                info = hls.decode(media_sample(encoder), "mpegts")
                self.assertEqual((info["w"], info["h"], info["codec"]), (320, 180, codec))

    def test_nested_manifest_and_vod(self):
        master = b"#EXTM3U\n#EXT-X-STREAM-INF:BANDWIDTH=100\nlow\n#EXT-X-STREAM-INF:BANDWIDTH=900\nhi\n"
        variant = b"#EXTM3U\n#EXTINF:5,\nclip.ts\n"
        with patch("hls.fetch", side_effect=[("https://tv.test/main", master),
                                             ("https://cdn.test/live/hi", variant)]) as get:
            pl = hls.playlist("https://tv.test/main", 5)
            self.assertEqual(get.call_args.args[0], "https://tv.test/hi")
            self.assertEqual(pl.segment, "https://cdn.test/live/clip.ts")
        with patch("hls.fetch", return_value=("https://tv.test", variant + b"#EXT-X-ENDLIST\n")):
            with self.assertRaises(hls.InvalidStream):
                hls.playlist("https://tv.test", 5)

    def test_expiring_query_is_not_progress(self):
        def at(seq, query):
            text = f"#EXTM3U\n#EXT-X-MEDIA-SEQUENCE:{seq}\n#EXTINF:5,\nclip.ts?t={query}"
            with patch("hls.fetch", return_value=("https://tv.test", text.encode())):
                return hls.playlist("https://tv.test", 1)
        self.assertFalse(hls.advanced(at(10, 1), at(10, 2)))
        self.assertTrue(hls.advanced(at(10, 1), at(11, 2)))

    def test_bitrate_uses_whole_segment(self):
        sample = io.BytesIO(bytes(500000))
        sample.status = 200
        sample.url = "https://cdn.test/live.ts"
        sample.headers = {"Content-Length": "24000000"}
        pl = hls.Playlist("playlist", "segment", 5, "", 1, 5)
        with patch("hls.open_url", return_value=sample), patch("hls.decode", return_value={"h": 2160}):
            info = hls.inspect_segment(pl, 2)
        self.assertEqual(info["mbps"], 38.4)
        self.assertEqual(info["media_host"], "cdn.test")
        self.assertEqual(hls.segment_bitrate(0, 5), 0)

    def test_uhd_transfer_risk(self):
        pl = hls.Playlist("playlist", "segment", 2, "", 1, 2)
        for seconds, slow in [(1, False), (3, True)]:
            sample = io.BytesIO(bytes(500000))
            sample.status = 200
            sample.headers = {"Content-Length": "500000"}
            with patch("hls.open_url", return_value=sample), \
                 patch("hls.decode", return_value={"h": 2160}), \
                 patch("hls.time.monotonic", return_value=0) as clock:
                def read(*args):
                    clock.return_value = seconds
                    return sample.read()
                with patch("hls.read_limited", side_effect=read):
                    info = hls.inspect_segment(pl, 2, verify_uhd=True)
            self.assertEqual(info["slow"], slow)

    def test_reject_internal_destinations(self):
        for url in ["file:///etc/hosts", "http://127.0.0.1/", "http://[::1]/", "http://192.168.1.1"]:
            with self.assertRaises(hls.InvalidStream):
                hls.public_host(url)


class BuildTest(unittest.TestCase):
    def test_viewer_exclusion_is_scoped_to_one_channel(self):
        feed = "CCTV3,http://tv.test/3\nCCTV1,http://tv.test/1\nCCTV3,http://other.test/3"
        with patch.dict(build.EXCLUDED_HOSTS, {"CCTV-3": {"tv.test"}}):
            entries = build.collect([(feed, "test")])
        self.assertEqual([(e["ch"], e["host"]) for e in entries],
                         [("CCTV-1", "tv.test"), ("CCTV-3", "other.test")])

    def test_viewer_routes_are_checked_before_using_cloud_only_fallbacks(self):
        base = dict(ch="CCTV-3", grp="央视", w=1920, h=1080, codec="h264", scan="p",
                    depth=8, hdr="", ms=1, mbps=8, fps=25, host="relay", media_host="edge", url="a")
        alias = dict(base, host="another", url="b")
        direct = dict(base, host="local", media_host="local", url="c", mbps=3)
        bad = dict(base, host="offline", media_host="offline", url="d")
        other = dict(base, host="backup", media_host="second", url="e", mbps=2)

        def recheck(entry, timeout):
            return None if entry == bad else entry

        with patch.dict(build.PREFERRED_HOSTS, {"CCTV-3": ("offline", "local")}), \
             patch("build.confirm_live", side_effect=recheck):
            picked, checked = build.select_live([base, alias, direct, bad, other], 3, 2, 5)
            self.assertEqual(checked, 2)
            self.assertEqual(picked["CCTV-3"], [direct])
            picked, checked = build.select_live([base, bad, alias, other], 2, 2, 5)
            self.assertEqual(checked, 3)
            self.assertEqual(picked["CCTV-3"], [base, other])
            picked, checked = build.select_live([base], 5, 2, 5)
            self.assertEqual(picked["CCTV-3"], [base])
            self.assertLess(build.rank(base), build.rank(dict(direct, h=720, w=1280)))

    def test_viewer_route_retries_a_transient_connection_failure(self):
        item = dict(ch="CCTV-3", host="local")
        with patch.dict(build.PREFERRED_HOSTS, {"CCTV-3": ("local",)}), \
             patch("build.probe", side_effect=[{"tier": "unreachable"}, {"tier": "decoded"}]):
            decoded, counts = build.probe_all([item], 1, 5)
        self.assertEqual(len(decoded), 1)
        self.assertEqual(counts.total(), 1)

    def test_fongmi_groups_hd_and_uhd_backups_without_changing_all(self):
        uhd = dict(ch="CCTV-4K", grp="央视4K", w=3840, h=2160, scan="p", codec="hevc",
                   depth=10, hdr="HLG", fps=50, mbps=38.2, slow=True, ms=800,
                   url="https://tv.test/uhd?a=1&b=2", logo="")
        hd = dict(uhd, grp="央视", w=1920, h=1080, codec="h264", depth=8, hdr="",
                  mbps=4.2, slow=False, url="https://tv.test/hd", logo="https://tv.test/logo.png")
        other = dict(hd, ch="湖南卫视", grp="卫视", url="https://tv.test/hunan", mbps=0)
        picked = {"CCTV-4K": [uhd, hd], "湖南卫视": [other]}
        with tempfile.TemporaryDirectory() as folder:
            args = SimpleNamespace(out=folder, epg="https://tv.test/epg.xml")
            build.publish(args, picked, build.Counter(decoded=3), 3, [])
            live = (Path(folder) / "fongmi.m3u").read_text(encoding="utf-8").splitlines()
            original = (Path(folder) / "all.m3u").read_text(encoding="utf-8").splitlines()
        self.assertEqual(live[0], original[0])
        self.assertEqual(live[1], live[3])
        self.assertIn('tvg-logo="https://tv.test/logo.png"', live[1])
        self.assertTrue(live[1].endswith('group-title="央视4K",CCTV-4K'))
        self.assertTrue(live[5].endswith('group-title="卫视",湖南卫视'))
        self.assertEqual([url.split("$")[0] for url in live[2::2]], original[2::2])
        self.assertEqual([url.split("$")[1] for url in live[2::2]], [
            "线路1 2160p HEVC HLG 38.2Mbps 缓冲风险", "线路2 1080p H264 4.2Mbps", "线路1 1080p H264"
        ])
        self.assertIn('group-title="央视",CCTV-4K [1920x1080p|', original[3])
        self.assertEqual(original[2::2], [uhd["url"], hd["url"], other["url"]])

    def test_recheck_reopens_original_and_decodes_new_segment(self):
        first = hls.Playlist("redirect", "old.ts", 2, "old.ts", 10, 2)
        second = hls.Playlist("redirect", "new.ts", 2, "new.ts", 11, 2)
        info = dict(w=3840, h=2160, scan="p")
        entry = dict(url="published", playlist=first, observed=-5, **info)
        with patch("hls.playlist", return_value=second) as reopen, \
             patch("hls.inspect_segment", side_effect=[TimeoutError(), dict(info, h=1080), info]) as decode:
            self.assertIsNone(build.confirm_live(entry, 5))
            reopen.assert_called_once_with("published", 5)
            decode.assert_called_once_with(second, 5, verify_uhd=True)
            self.assertIsNone(build.confirm_live(entry, 5))
            self.assertEqual(build.confirm_live(entry, 5)["tier"], "ok")

    def test_empty_run_preserves_published_files(self):
        with tempfile.TemporaryDirectory() as folder:
            sources = Path(folder) / "sources.txt"
            sources.write_text("# no live channels\n", encoding="utf-8")
            previous = Path(folder) / "all.m3u"
            previous.write_bytes(b"previous playlist")
            with patch("sys.argv", ["build.py", "--sources", str(sources), "--out", folder]):
                self.assertEqual(build.main(), 1)
            self.assertEqual(previous.read_bytes(), b"previous playlist")

    def test_names_and_deduplication(self):
        self.assertEqual(build.canon("CCTV-4K (1080p)")[0], "CCTV-4K")
        self.assertEqual(build.canon("CCTV16-4K")[0], "CCTV-16 4K")
        self.assertEqual(build.canon("CCTV-5+ 体育赛事")[0], "CCTV-5+")
        self.assertEqual(build.canon("上海卫视")[0], "东方卫视")
        self.assertNotEqual(build.canon("CETV2")[0], "中国教育1")
        text = "无关,http://tv.test/1\n湖南卫视,http://tv.test/1\n湖南卫视4K,http://tv.test/1"
        entries = build.collect([(text, "test")])
        self.assertEqual([e["ch"] for e in entries], ["湖南卫视4K"])

    def test_real_resolution_and_fallback(self):
        base = dict(ch="浙江卫视4K", grp="卫视4K", scan="p", codec="h264", depth=8,
                    hdr="", ms=1, mbps=3, w=1920, h=1080, fps=25, logo="", url="low", host="a")
        higher = dict(base, ms=300, mbps=6, url="higher")
        uhd = dict(base, ch="湖南卫视", grp="卫视", w=3840, h=2160, url="uhd")
        self.assertLess(build.rank(higher), build.rank(base))
        self.assertLess(build.rank(dict(base, host="b"), {"a"}), build.rank(higher, {"a"}))
        with patch("build.confirm_live", side_effect=lambda e, _: None if e["url"] == "higher" else e):
            picked, checked = build.select_live([base, higher, uhd], 1, 2, 1)
        self.assertEqual(checked, 3)
        self.assertEqual(picked["浙江卫视"][0]["url"], "low")
        self.assertIn("湖南卫视4K", picked)
        with tempfile.TemporaryDirectory() as folder:
            args = SimpleNamespace(out=folder, epg="")
            build.publish(args, picked, build.Counter(decoded=3), checked, [])
            fourk = (Path(folder) / "4k.m3u").read_text(encoding="utf-8")
            self.assertNotIn("\nlow\n", fourk)
            self.assertNotIn("1920x1080", fourk)
            self.assertIn("3840x2160", fourk)


if __name__ == "__main__":
    unittest.main()

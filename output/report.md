# 构建报告

2026-12-13 12:31 UTC ｜ 上游 14/14 ｜ 去重候选 3108 ｜ 解出音视频 1496 ｜ 复核 353 ｜ 保留 323 条 ｜ 频道 70 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- CCTV-4K [3840x2160p|HEVC|50fps|10bit|HLG|38.05Mbps|6762ms|缓冲风险]
- 广东卫视4K [3840x2160p|HEVC|50fps|10bit|HLG|37.16Mbps|2871ms|缓冲风险]
- 江苏卫视4K [3840x2160p|H264|25fps|6.41Mbps|4118ms]
- 河北卫视4K [3840x2160p|H264|25fps|7.04Mbps|6034ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.35Mbps|2599ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.35Mbps|2953ms]
- 深圳卫视4K [3840x2160p|H264|25fps|6.25Mbps|4741ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.47Mbps|1963ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.47Mbps|2331ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.47Mbps|2407ms]
- 苏州4K [3840x2160p|H264|25fps|9.18Mbps|2560ms]
- 苏州4K [3840x2160p|H264|25fps|9.18Mbps|3646ms]
- 苏州4K [3840x2160p|H264|25fps|8.23Mbps|7357ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | H264  | 25.08 | 1.3 Mbps | 3725ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.89 Mbps | 4918ms |
| CCTV-3 | 央视 | 5 | 1920x1080p | H264  | 25 | 3.34 Mbps | 8134ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.8 Mbps | 6422ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.31 Mbps | 2951ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 12.96 Mbps | 1394ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.26 Mbps | 2878ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.16 Mbps | 2850ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.29 Mbps | 2893ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.34 Mbps | 2995ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.02 Mbps | 2943ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.52 Mbps | 2892ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.44 Mbps | 2658ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.34 Mbps | 2605ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.72 Mbps | 2806ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.48 Mbps | 2623ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.1 Mbps | 2912ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.22 Mbps | 2933ms |
| CCTV-4K | 央视4K | 5 | 3840x2160p | HEVC HLG | 50 | 38.05 Mbps | 6762ms |
| CCTV-8K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.3 Mbps | 612ms |
| CCTV-16 4K | 央视 | 1 | 1920x1080p | H264  | 25 | — | 3405ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 30 | 5.33 Mbps | 997ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.06 Mbps | 1499ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.22 Mbps | 465ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.34 Mbps | 2606ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 11.91 Mbps | 8509ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2327ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.37 Mbps | 2131ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.88 Mbps | 3046ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.46 Mbps | 2045ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.04 Mbps | 5471ms |
| 南国都市4K | 卫视 | 4 | 1920x1080p | H264  | 50 | 2.98 Mbps | 2160ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080i | H264  | 25 | 8.84 Mbps | 14507ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.88 Mbps | 3839ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.55 Mbps | 2730ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.18 Mbps | 1689ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.08 Mbps | 3371ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.56 Mbps | 439ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.79 Mbps | 993ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.69 Mbps | 458ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.39 Mbps | 761ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.69 Mbps | 2161ms |
| 广东卫视4K | 卫视4K | 1 | 3840x2160p | HEVC HLG | 50 | 37.16 Mbps | 2871ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 9.22 Mbps | 4290ms |
| 延边卫视 | 卫视 | 4 | 720x576p | H264  | 25 | 2.44 Mbps | 1929ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.43 Mbps | 414ms |
| 欢笑剧场4K | 付费 | 5 | 1920x1080p | H264  | 25 | 4.2 Mbps | 495ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.03 Mbps | 3999ms |
| 江苏卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 6.41 Mbps | 4118ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.47 Mbps | 3498ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13 Mbps | 3953ms |
| 河北卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 7.04 Mbps | 6034ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.43 Mbps | 4489ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8.03 Mbps | 2090ms |
| 浙江卫视4K | 卫视4K | 2 | 3840x2160p | HEVC  | 50 | 7.35 Mbps | 2599ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.56 Mbps | 917ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8 Mbps | 10243ms |
| 深圳卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 6.25 Mbps | 4741ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.25 Mbps | 7493ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8 Mbps | 3893ms |
| 湖南卫视4K | 卫视4K | 3 | 3840x2160p | HEVC  | 25 | 1.47 Mbps | 1963ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.44 Mbps | 441ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 9.18 Mbps | 2560ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.98 Mbps | 3540ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.33 Mbps | 2182ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.44 Mbps | 3610ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.71 Mbps | 2907ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.48 Mbps | 2301ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.92 Mbps | 2822ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 29.97 | 4 Mbps | 795ms |

本轮缺少的常规频道：无

连接异常 410 条，HTTP 错误 153 条，清单或音视频无效 870 条，连续失败跳过 179 条。复核未通过 30 条。

## 订阅读取情况

- 成功 · https://raw.githubusercontent.com/best-fan/iptv-sources/main/cn_cctv.m3u8
- 成功 · https://raw.githubusercontent.com/best-fan/iptv-sources/main/cn_province.m3u8
- 成功 · https://raw.githubusercontent.com/best-fan/iptv-sources/main/cn_pay.m3u8
- 成功 · https://raw.githubusercontent.com/best-fan/iptv-sources/main/cn_all.m3u8
- 成功 · https://raw.githubusercontent.com/vbskycn/iptv/master/tv/iptv4.m3u
- 成功 · https://raw.githubusercontent.com/CCSH/IPTV/refs/heads/main/others.txt
- 成功 · https://raw.githubusercontent.com/CCSH/IPTV/main/live_lite.m3u
- 成功 · https://raw.githubusercontent.com/Supprise0901/TVBox_live/main/live.txt
- 成功 · https://raw.githubusercontent.com/zilong7728/Collect-IPTV/main/best_sorted.m3u
- 成功 · https://raw.githubusercontent.com/akiralereal/iptv/main/IPTV.m3u
- 成功 · https://gitee.com/gly358617629/iptv/raw/master/IPTV.txt
- 成功 · https://raw.githubusercontent.com/jiandantv/IPTV2026/main/live_lite.m3u
- 成功 · https://raw.githubusercontent.com/iptv-org/iptv/master/streams/cn.m3u
- 成功 · https://myernestlu.github.io/zby.txt

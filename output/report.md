# 构建报告

2026-12-23 01:32 UTC ｜ 上游 14/14 ｜ 去重候选 3054 ｜ 解出音视频 1193 ｜ 复核 362 ｜ 保留 320 条 ｜ 频道 68 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- 广东卫视4K [3840x2160p|HEVC|50fps|10bit|HLG|36.76Mbps|3045ms|缓冲风险]
- 江苏卫视4K [3840x2160p|H264|25fps|6.98Mbps|4004ms]
- 河北卫视4K [3840x2160p|H264|25fps|7.17Mbps|4533ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.37Mbps|486ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.37Mbps|535ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.37Mbps|868ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.69Mbps|4463ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.69Mbps|6420ms]
- 苏州4K [3840x2160p|H264|25fps|8.46Mbps|2472ms]
- 苏州4K [3840x2160p|H264|25fps|8.46Mbps|2645ms]
- 苏州4K [3840x2160p|H264|25fps|8.4Mbps|5804ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.52 Mbps | 3039ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.36 Mbps | 4872ms |
| CCTV-3 | 央视 | 3 | 1920x1080p | H264  | 25 | 3.33 Mbps | 3517ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.65 Mbps | 4751ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.52 Mbps | 4631ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 12.62 Mbps | 1308ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.36 Mbps | 9604ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.46 Mbps | 2934ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 9 Mbps | 2391ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 4.47 Mbps | 3842ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.46 Mbps | 2906ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.97 Mbps | 5486ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.58 Mbps | 4930ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 11 Mbps | 3286ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.97 Mbps | 3160ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 4.74 Mbps | 3954ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.29 Mbps | 2747ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 4533ms |
| CCTV-4K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.3 Mbps | 1545ms |
| CCTV-8K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.24 Mbps | 650ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 30 | 5.29 Mbps | 747ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.26 Mbps | 717ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.25 Mbps | 550ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 5.49 Mbps | 2495ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.9 Mbps | 1840ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.35 Mbps | 6004ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.31 Mbps | 4214ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.83 Mbps | 3496ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.49 Mbps | 4042ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.02 Mbps | 4569ms |
| 南国都市4K | 卫视 | 5 | 1920x1080p | H264  | 50 | 4.57 Mbps | 1628ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080i | H264  | 25 | 9.18 Mbps | 2053ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13 Mbps | 2625ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.66 Mbps | 5024ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.39 Mbps | 549ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.34 Mbps | 3908ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.5 Mbps | 762ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.35 Mbps | 4747ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8.03 Mbps | 1872ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.34 Mbps | 3977ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.77 Mbps | 1176ms |
| 广东卫视4K | 卫视4K | 1 | 3840x2160p | HEVC HLG | 50 | 36.76 Mbps | 3045ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.43 Mbps | 5299ms |
| 延边卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 1.88 Mbps | 4899ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.66 Mbps | 610ms |
| 欢笑剧场4K | 付费 | 4 | 1920x1080p | H264  | 25 | 4.17 Mbps | 633ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.85 Mbps | 2607ms |
| 江苏卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 6.98 Mbps | 4004ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.78 Mbps | 2103ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.84 Mbps | 3950ms |
| 河北卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 7.17 Mbps | 4533ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.81 Mbps | 2475ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8.02 Mbps | 1974ms |
| 浙江卫视4K | 卫视4K | 3 | 3840x2160p | HEVC  | 50 | 7.37 Mbps | 486ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 5558ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.85 Mbps | 859ms |
| 深圳卫视4K | 卫视4K | 2 | 3840x2160p | H264  | 25 | 5.69 Mbps | 4463ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.29 Mbps | 2071ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.8 Mbps | 3460ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.72 Mbps | 610ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 8.46 Mbps | 2472ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.93 Mbps | 2639ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.31 Mbps | 3986ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.6 Mbps | 3936ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.01 Mbps | 2682ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 3431ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.35 Mbps | 596ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 29.97 | 10.04 Mbps | 1030ms |

本轮缺少的常规频道：CCTV-16 4K

连接异常 522 条，HTTP 错误 168 条，清单或音视频无效 942 条，连续失败跳过 229 条。复核未通过 42 条。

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

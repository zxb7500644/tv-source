# 构建报告

2026-12-19 00:45 UTC ｜ 上游 14/14 ｜ 去重候选 3107 ｜ 解出音视频 1392 ｜ 复核 361 ｜ 保留 322 条 ｜ 频道 68 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- CCTV-4K [3840x2160p|HEVC|50fps|10bit|HLG|38.19Mbps|5718ms|缓冲风险]
- 广东卫视4K [3840x2160p|HEVC|50fps|10bit|HLG|36.07Mbps|4703ms|缓冲风险]
- 河北卫视4K [3840x2160p|H264|25fps|7.16Mbps|3161ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.3Mbps|850ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.3Mbps|1108ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.3Mbps|4047ms]
- 深圳卫视4K [3840x2160p|H264|25fps|6.09Mbps|4111ms]
- 深圳卫视4K [3840x2160p|H264|25fps|6.09Mbps|4146ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|0.65Mbps|3761ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|0.65Mbps|3873ms]
- 苏州4K [3840x2160p|H264|25fps|7.1Mbps|6238ms]
- 苏州4K [3840x2160p|H264|25fps|6.78Mbps|2722ms]
- 苏州4K [3840x2160p|H264|25fps|6.78Mbps|4226ms]
- 苏州4K [3840x2160p|H264|25fps|6.17Mbps|4057ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.73 Mbps | 3075ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.12 Mbps | 3202ms |
| CCTV-3 | 央视 | 4 | 1920x1080p | H264  | 25 | 3.32 Mbps | 4543ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.81 Mbps | 3187ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.17 Mbps | 3190ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 13.1 Mbps | 1717ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.47 Mbps | 3178ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.18 Mbps | 2968ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 9 Mbps | 11147ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.88 Mbps | 3687ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.17 Mbps | 3208ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.62 Mbps | 6500ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.54 Mbps | 3237ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.62 Mbps | 4191ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.58 Mbps | 5386ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.04 Mbps | 3188ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.48 Mbps | 3317ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.07 Mbps | 3230ms |
| CCTV-4K | 央视4K | 5 | 3840x2160p | HEVC HLG | 50 | 38.19 Mbps | 5718ms |
| CCTV-8K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.3 Mbps | 652ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 30 | 4.9 Mbps | 789ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.16 Mbps | 296ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.23 Mbps | 433ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.35 Mbps | 4926ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 7.99 Mbps | 2533ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.17 Mbps | 490ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 3168ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.69 Mbps | 3025ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.66 Mbps | 3472ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.41 Mbps | 608ms |
| 南国都市4K | 卫视 | 5 | 1920x1080p | H264  | 50 | 5.51 Mbps | 880ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 2.36 Mbps | 4326ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.2 Mbps | 2939ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.67 Mbps | 5575ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.59 Mbps | 414ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.6 Mbps | 417ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.65 Mbps | 992ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 4547ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25.33 | 3.97 Mbps | 511ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.51 Mbps | 485ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.83 Mbps | 3068ms |
| 广东卫视4K | 卫视4K | 1 | 3840x2160p | HEVC HLG | 50 | 36.07 Mbps | 4703ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 4995ms |
| 延边卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 1.87 Mbps | 3615ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.69 Mbps | 408ms |
| 欢笑剧场4K | 付费 | 4 | 1920x1080p | H264  | 25 | 4.61 Mbps | 497ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 11.99 Mbps | 4706ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.08 Mbps | 3111ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.14 Mbps | 3059ms |
| 河北卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 7.16 Mbps | 3161ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.71 Mbps | 4679ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 7.96 Mbps | 2580ms |
| 浙江卫视4K | 卫视4K | 3 | 3840x2160p | HEVC  | 50 | 7.3 Mbps | 850ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 5900ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.61 Mbps | 553ms |
| 深圳卫视4K | 卫视4K | 2 | 3840x2160p | H264  | 25 | 6.09 Mbps | 4111ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.07 Mbps | 7608ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.74 Mbps | 491ms |
| 湖南卫视4K | 卫视4K | 2 | 3840x2160p | HEVC  | 25 | 0.65 Mbps | 3761ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.28 Mbps | 418ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 7.1 Mbps | 6238ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.97 Mbps | 2298ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.32 Mbps | 5238ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.48 Mbps | 419ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.43 Mbps | 424ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.4 Mbps | 3127ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.42 Mbps | 474ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.36 Mbps | 492ms |

本轮缺少的常规频道：CCTV-16 4K

连接异常 464 条，HTTP 错误 94 条，清单或音视频无效 925 条，连续失败跳过 232 条。复核未通过 39 条。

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

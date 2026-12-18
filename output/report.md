# 构建报告

2026-12-18 00:51 UTC ｜ 上游 14/14 ｜ 去重候选 3086 ｜ 解出音视频 1400 ｜ 复核 366 ｜ 保留 321 条 ｜ 频道 69 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- 广东卫视4K [3840x2160p|HEVC|50fps|10bit|HLG|36.24Mbps|4191ms|缓冲风险]
- 江苏卫视4K [3840x2160p|H264|25fps|6.86Mbps|4101ms]
- 河北卫视4K [3840x2160p|H264|25fps|7.44Mbps|2847ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.4Mbps|1286ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.4Mbps|1370ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.4Mbps|1520ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.65Mbps|2901ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.49Mbps|4268ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.49Mbps|4292ms]
- 苏州4K [3840x2160p|H264|25fps|8.47Mbps|4227ms]
- 苏州4K [3840x2160p|H264|25fps|8.4Mbps|2419ms]
- 苏州4K [3840x2160p|H264|25fps|8.4Mbps|2760ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.77 Mbps | 2657ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.3 Mbps | 2939ms |
| CCTV-3 | 央视 | 4 | 1920x1080p | H264  | 25 | 3.32 Mbps | 6567ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.41 Mbps | 4409ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.15 Mbps | 2956ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 3.32 Mbps | 3543ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.06 Mbps | 2903ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.39 Mbps | 2911ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.29 Mbps | 2911ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.52 Mbps | 2913ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.26 Mbps | 2929ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.75 Mbps | 4083ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.37 Mbps | 2895ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.59 Mbps | 3220ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.61 Mbps | 3396ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 4.35 Mbps | 5746ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.09 Mbps | 2919ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.86 Mbps | 3502ms |
| CCTV-4K | 央视 | 5 | 1920x1080p | H264  | 50 | 3.77 Mbps | 2649ms |
| CCTV-8K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.25 Mbps | 998ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 30 | 5.37 Mbps | 661ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.1 Mbps | 772ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.21 Mbps | 220ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.37 Mbps | 2681ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8.02 Mbps | 2128ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2591ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.34 Mbps | 2547ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.96 Mbps | 2701ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.59 Mbps | 995ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.94 Mbps | 2384ms |
| 南国都市4K | 卫视 | 5 | 1920x1080p | H264  | 50 | 3.65 Mbps | 942ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 2.19 Mbps | 3086ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.21 Mbps | 2535ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.05 Mbps | 3353ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.02 Mbps | 225ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.11 Mbps | 2633ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.4 Mbps | 211ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2835ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.77 Mbps | 958ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.02 Mbps | 272ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.77 Mbps | 1013ms |
| 广东卫视4K | 卫视4K | 1 | 3840x2160p | HEVC HLG | 50 | 36.24 Mbps | 4191ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.35 Mbps | 4087ms |
| 延边卫视 | 卫视 | 5 | 720x576p | H264  | 25 | 2.24 Mbps | 2079ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.42 Mbps | 226ms |
| 欢笑剧场4K | 付费 | 3 | 1920x1080p | H264  | 25 | 3.68 Mbps | 227ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.82 Mbps | 1034ms |
| 江苏卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 6.86 Mbps | 4101ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 2298ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.07 Mbps | 2847ms |
| 河北卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 7.44 Mbps | 2847ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10 Mbps | 2229ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8 Mbps | 2028ms |
| 浙江卫视4K | 卫视4K | 3 | 3840x2160p | HEVC  | 50 | 7.4 Mbps | 1286ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.31 Mbps | 2450ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.87 Mbps | 3953ms |
| 深圳卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 5.65 Mbps | 2901ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.66 Mbps | 1984ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.06 Mbps | 3023ms |
| 湖南卫视4K | 卫视4K | 2 | 3840x2160p | HEVC  | 25 | 1.49 Mbps | 4268ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.09 Mbps | 231ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 8.47 Mbps | 4227ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.89 Mbps | 1989ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 2352ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.6 Mbps | 207ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.52 Mbps | 227ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.39 Mbps | 3025ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.73 Mbps | 233ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 29.97 | 7.75 Mbps | 721ms |

本轮缺少的常规频道：CCTV-16 4K

连接异常 414 条，HTTP 错误 93 条，清单或音视频无效 925 条，连续失败跳过 254 条。复核未通过 45 条。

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

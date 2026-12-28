# 构建报告

2026-12-28 01:25 UTC ｜ 上游 14/14 ｜ 去重候选 2797 ｜ 解出音视频 1246 ｜ 复核 381 ｜ 保留 324 条 ｜ 频道 68 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- 广东卫视4K [3840x2160p|HEVC|50fps|10bit|HLG|36.62Mbps|2556ms|缓冲风险]
- 江苏卫视4K [3840x2160p|H264|25fps|6.7Mbps|2625ms]
- 江苏卫视4K [3840x2160p|H264|25fps|6.7Mbps|3519ms]
- 河北卫视4K [3840x2160p|H264|25fps|7.37Mbps|2083ms]
- 河北卫视4K [3840x2160p|H264|25fps|7.37Mbps|2345ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.55Mbps|780ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.55Mbps|881ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.55Mbps|4254ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.55Mbps|4902ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.55Mbps|4953ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.69Mbps|3670ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.69Mbps|5394ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.68Mbps|2527ms]
- 苏州4K [3840x2160p|H264|25fps|9.1Mbps|2166ms]
- 苏州4K [3840x2160p|H264|25fps|9.1Mbps|2534ms]
- 苏州4K [3840x2160p|H264|25fps|9.1Mbps|3386ms]
- 苏州4K [3840x2160p|H264|25fps|8.75Mbps|3118ms]
- 苏州4K [3840x2160p|H264|25fps|8.56Mbps|5313ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.36 Mbps | 2493ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.08 Mbps | 2539ms |
| CCTV-3 | 央视 | 3 | 1920x1080p | H264  | 25 | 3.31 Mbps | 2130ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 50 | 6.4 Mbps | 1920ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.04 Mbps | 2021ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 13.1 Mbps | 1325ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 3.32 Mbps | 1911ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.18 Mbps | 2526ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 12.84 Mbps | 4965ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 4.39 Mbps | 4077ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 3.32 Mbps | 635ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2097ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 4.42 Mbps | 4145ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 5.59 Mbps | 1989ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 5.59 Mbps | 1994ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 4.74 Mbps | 1840ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.33 Mbps | 2495ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.35 Mbps | 2543ms |
| CCTV-4K | 央视 | 5 | 1920x1080p | H264  | 50 | 3.97 Mbps | 725ms |
| CCTV-8K | 央视 | 4 | 1920x1080p | H264  | 25 | 4.24 Mbps | 852ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 50 | 6.22 Mbps | 1973ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.25 Mbps | 984ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.18 Mbps | 696ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 5.44 Mbps | 1964ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8.06 Mbps | 1910ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 30 | 2.84 Mbps | 569ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.33 Mbps | 2084ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.66 Mbps | 736ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.69 Mbps | 2194ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.98 Mbps | 4065ms |
| 南国都市4K | 卫视 | 5 | 1920x1080p | H264  | 50 | 4 Mbps | 4673ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080i | H264  | 25 | 9.15 Mbps | 4318ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.72 Mbps | 4647ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2110ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.74 Mbps | 653ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.24 Mbps | 2424ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.53 Mbps | 727ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.34 Mbps | 2262ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 7.94 Mbps | 1756ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.41 Mbps | 2457ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.74 Mbps | 694ms |
| 广东卫视4K | 卫视4K | 1 | 3840x2160p | HEVC HLG | 50 | 36.62 Mbps | 2556ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2390ms |
| 延边卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 1.86 Mbps | 5265ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.28 Mbps | 635ms |
| 欢笑剧场4K | 付费 | 4 | 1920x1080p | H264  | 25 | 4.36 Mbps | 688ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.85 Mbps | 1144ms |
| 江苏卫视4K | 卫视4K | 2 | 3840x2160p | H264  | 25 | 6.7 Mbps | 2625ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2852ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.41 Mbps | 2033ms |
| 河北卫视4K | 卫视4K | 2 | 3840x2160p | H264  | 25 | 7.37 Mbps | 2083ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2425ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8.01 Mbps | 1925ms |
| 浙江卫视4K | 卫视4K | 5 | 3840x2160p | HEVC  | 50 | 7.55 Mbps | 780ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.4 Mbps | 2665ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.73 Mbps | 1123ms |
| 深圳卫视4K | 卫视4K | 3 | 3840x2160p | H264  | 25 | 5.69 Mbps | 3670ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.31 Mbps | 1895ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.15 Mbps | 2051ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.23 Mbps | 692ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 9.1 Mbps | 2166ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.67 Mbps | 716ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2384ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.45 Mbps | 640ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.65 Mbps | 704ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.27 Mbps | 2098ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.52 Mbps | 1992ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 29.92 | 7.66 Mbps | 1388ms |

本轮缺少的常规频道：CCTV-16 4K

连接异常 361 条，HTTP 错误 53 条，清单或音视频无效 944 条，连续失败跳过 193 条。复核未通过 57 条。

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

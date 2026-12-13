# 构建报告

2026-12-13 12:25 UTC ｜ 上游 14/14 ｜ 去重候选 3109 ｜ 解出音视频 1449 ｜ 复核 370 ｜ 保留 325 条 ｜ 频道 70 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- CCTV-4K [3840x2160p|HEVC|50fps|10bit|HLG|34.07Mbps|14285ms|缓冲风险]
- 广东卫视4K [3840x2160p|HEVC|50fps|10bit|HLG|36.72Mbps|5152ms|缓冲风险]
- 江苏卫视4K [3840x2160p|H264|25fps|6.96Mbps|4488ms]
- 河北卫视4K [3840x2160p|H264|25fps|7.43Mbps|3545ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.45Mbps|3137ms|缓冲风险]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.45Mbps|3208ms|缓冲风险]
- 深圳卫视4K [3840x2160p|H264|25fps|5.7Mbps|2669ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.47Mbps|2117ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.47Mbps|2679ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.47Mbps|2723ms]
- 苏州4K [3840x2160p|H264|25fps|8.59Mbps|3235ms]
- 苏州4K [3840x2160p|H264|25fps|8.59Mbps|3405ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.22 Mbps | 4373ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.53 Mbps | 3298ms |
| CCTV-3 | 央视 | 5 | 1920x1080p | H264  | 25 | 2.44 Mbps | 2359ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.37 Mbps | 3505ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.1 Mbps | 3251ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 12.66 Mbps | 1656ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.31 Mbps | 3307ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.71 Mbps | 3822ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.52 Mbps | 3268ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.97 Mbps | 4485ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.29 Mbps | 4256ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.39 Mbps | 5845ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.16 Mbps | 4303ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.98 Mbps | 7432ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.53 Mbps | 3902ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.64 Mbps | 3305ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 3.52 Mbps | 413ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.46 Mbps | 4564ms |
| CCTV-4K | 央视4K | 5 | 3840x2160p | HEVC HLG | 50 | 34.07 Mbps | 14285ms |
| CCTV-8K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.26 Mbps | 530ms |
| CCTV-16 4K | 央视 | 1 | 1920x1080p | H264  | 25 | 3.54 Mbps | 4921ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 30 | 5.15 Mbps | 526ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.82 Mbps | 556ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.11 Mbps | 422ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.78 Mbps | 938ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.01 Mbps | 3392ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2898ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.37 Mbps | 458ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.86 Mbps | 4206ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.51 Mbps | 3552ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.01 Mbps | 6995ms |
| 南国都市4K | 卫视 | 5 | 1920x1080p | H264  | 50 | 3.14 Mbps | 1810ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080i | H264  | 25 | 9.11 Mbps | 17686ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.93 Mbps | 4348ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.26 Mbps | 5466ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.35 Mbps | 474ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.45 Mbps | 3167ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.62 Mbps | 455ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.65 Mbps | 502ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.83 Mbps | 511ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.23 Mbps | 665ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.82 Mbps | 2444ms |
| 广东卫视4K | 卫视4K | 1 | 3840x2160p | HEVC HLG | 50 | 36.72 Mbps | 5152ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.85 Mbps | 4555ms |
| 延边卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 1.88 Mbps | 7593ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.45 Mbps | 408ms |
| 欢笑剧场4K | 付费 | 5 | 1920x1080p | H264  | 25 | 4.29 Mbps | 454ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.48 Mbps | 2970ms |
| 江苏卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 6.96 Mbps | 4488ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.83 Mbps | 3812ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.79 Mbps | 5076ms |
| 河北卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 7.43 Mbps | 3545ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.7 Mbps | 2775ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 7.99 Mbps | 2266ms |
| 浙江卫视4K | 卫视4K | 2 | 3840x2160p | HEVC  | 50 | 7.45 Mbps | 3137ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 4155ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.77 Mbps | 494ms |
| 深圳卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 5.7 Mbps | 2669ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.37 Mbps | 2281ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.94 Mbps | 2319ms |
| 湖南卫视4K | 卫视4K | 3 | 3840x2160p | HEVC  | 25 | 1.47 Mbps | 2117ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.33 Mbps | 409ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 8.59 Mbps | 3235ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.88 Mbps | 4503ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.58 Mbps | 469ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 9.04 Mbps | 2510ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.43 Mbps | 4350ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.58 Mbps | 326ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 9 Mbps | 5824ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 29.97 | 3.3 Mbps | 365ms |

本轮缺少的常规频道：无

连接异常 458 条，HTTP 错误 158 条，清单或音视频无效 866 条，连续失败跳过 178 条。复核未通过 45 条。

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

# 构建报告

2026-12-19 23:59 UTC ｜ 上游 14/14 ｜ 去重候选 3075 ｜ 解出音视频 1391 ｜ 复核 349 ｜ 保留 322 条 ｜ 频道 68 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- 广东卫视4K [3840x2160p|HEVC|50fps|10bit|HLG|35.53Mbps|3002ms|缓冲风险]
- 河北卫视4K [3840x2160p|H264|25fps|7.43Mbps|3695ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.18Mbps|2753ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.18Mbps|2880ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.18Mbps|3644ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.29Mbps|3044ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.29Mbps|4596ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|0.72Mbps|4175ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|0.72Mbps|4252ms]
- 苏州4K [3840x2160p|H264|25fps|8.96Mbps|2648ms]
- 苏州4K [3840x2160p|H264|25fps|8.96Mbps|3208ms]
- 苏州4K [3840x2160p|H264|25fps|8.48Mbps|4972ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.85 Mbps | 2906ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.14 Mbps | 3159ms |
| CCTV-3 | 央视 | 3 | 1920x1080p | H264  | 25 | 3.36 Mbps | 4912ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.21 Mbps | 6256ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 11.35 Mbps | 3060ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 12.78 Mbps | 1816ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.1 Mbps | 3162ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.2 Mbps | 3110ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.5 Mbps | 3164ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.69 Mbps | 2198ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.16 Mbps | 2921ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.77 Mbps | 5976ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.22 Mbps | 3151ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.47 Mbps | 3185ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.91 Mbps | 4214ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.5 Mbps | 3152ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.31 Mbps | 3167ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.98 Mbps | 2758ms |
| CCTV-4K | 央视 | 5 | 1920x1080p | H264  | 50 | 3.9 Mbps | 3413ms |
| CCTV-8K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.21 Mbps | 1162ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 30 | 5.22 Mbps | 1576ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.09 Mbps | 794ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.18 Mbps | 436ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.35 Mbps | 2645ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8.06 Mbps | 2279ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.17 Mbps | 481ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.38 Mbps | 3308ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.67 Mbps | 2409ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.72 Mbps | 3633ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.32 Mbps | 6814ms |
| 南国都市4K | 卫视 | 5 | 1920x1080p | H264  | 50 | 2.42 Mbps | 2681ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 2.24 Mbps | 3895ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.04 Mbps | 2868ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.66 Mbps | 3483ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.77 Mbps | 492ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.16 Mbps | 2706ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.65 Mbps | 1156ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.31 Mbps | 2421ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.78 Mbps | 609ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.32 Mbps | 494ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.68 Mbps | 2921ms |
| 广东卫视4K | 卫视4K | 1 | 3840x2160p | HEVC HLG | 50 | 35.53 Mbps | 3002ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.24 Mbps | 1110ms |
| 延边卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 1.85 Mbps | 3207ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.52 Mbps | 428ms |
| 欢笑剧场4K | 付费 | 5 | 1920x1080p | H264  | 25 | 3.71 Mbps | 459ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.17 Mbps | 2838ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.37 Mbps | 3428ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.07 Mbps | 2691ms |
| 河北卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 7.43 Mbps | 3695ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 11.15 Mbps | 2397ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8 Mbps | 2178ms |
| 浙江卫视4K | 卫视4K | 3 | 3840x2160p | HEVC  | 50 | 7.18 Mbps | 2753ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.37 Mbps | 3382ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.77 Mbps | 1484ms |
| 深圳卫视4K | 卫视4K | 2 | 3840x2160p | H264  | 25 | 5.29 Mbps | 3044ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.17 Mbps | 2240ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.82 Mbps | 643ms |
| 湖南卫视4K | 卫视4K | 2 | 3840x2160p | HEVC  | 25 | 0.72 Mbps | 4175ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.55 Mbps | 466ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 8.96 Mbps | 2648ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.98 Mbps | 2104ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.6 Mbps | 439ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.1 Mbps | 457ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.44 Mbps | 401ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2849ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 9.03 Mbps | 9278ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.53 Mbps | 407ms |

本轮缺少的常规频道：CCTV-16 4K

连接异常 436 条，HTTP 错误 85 条，清单或音视频无效 928 条，连续失败跳过 235 条。复核未通过 27 条。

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

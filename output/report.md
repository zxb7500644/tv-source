# 构建报告

2026-12-24 01:38 UTC ｜ 上游 14/14 ｜ 去重候选 3037 ｜ 解出音视频 1286 ｜ 复核 362 ｜ 保留 320 条 ｜ 频道 68 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- 广东卫视4K [3840x2160p|HEVC|50fps|10bit|HLG|35.35Mbps|3079ms|缓冲风险]
- 江苏卫视4K [3840x2160p|H264|25fps|3.71Mbps|4113ms]
- 河北卫视4K [3840x2160p|H264|25fps|7.43Mbps|3698ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.36Mbps|1208ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.36Mbps|1364ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.36Mbps|5455ms]
- 深圳卫视4K [3840x2160p|H264|25fps|6.45Mbps|3542ms]
- 深圳卫视4K [3840x2160p|H264|25fps|4.94Mbps|4796ms]
- 苏州4K [3840x2160p|H264|25fps|8.88Mbps|4516ms]
- 苏州4K [3840x2160p|H264|25fps|7.99Mbps|3189ms]
- 苏州4K [3840x2160p|H264|25fps|7.99Mbps|3589ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | HEVC  | 25 | 4.25 Mbps | 252ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.18 Mbps | 2903ms |
| CCTV-3 | 央视 | 3 | 1920x1080p | H264  | 25 | 3.3 Mbps | 6227ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 30 | 3.25 Mbps | 880ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.07 Mbps | 2925ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 13.36 Mbps | 1800ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.13 Mbps | 3144ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 3.72 Mbps | 437ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 2957ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 3262ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.77 Mbps | 3350ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.59 Mbps | 6162ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.29 Mbps | 3267ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.6 Mbps | 10943ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.46 Mbps | 8220ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 3166ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.91 Mbps | 2892ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 3243ms |
| CCTV-4K | 央视 | 5 | 1920x1080p | H264  | 50 | 4 Mbps | 5400ms |
| CCTV-8K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.26 Mbps | 4878ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 50 | 4.45 Mbps | 1598ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.37 Mbps | 407ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.26 Mbps | 2000ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.37 Mbps | 3801ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 7.95 Mbps | 2603ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.32 Mbps | 2222ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 4505ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.55 Mbps | 426ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.41 Mbps | 3926ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 3591ms |
| 南国都市4K | 卫视 | 4 | 1920x1080p | H264  | 50 | 2.87 Mbps | 916ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 2.21 Mbps | 3375ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2177ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 3174ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.26 Mbps | 435ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 2521ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.4 Mbps | 503ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 2596ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.31 Mbps | 3620ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 4440ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 3395ms |
| 广东卫视4K | 卫视4K | 1 | 3840x2160p | HEVC HLG | 50 | 35.35 Mbps | 3079ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 3466ms |
| 延边卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 1.88 Mbps | 3168ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.36 Mbps | 438ms |
| 欢笑剧场4K | 付费 | 5 | 1920x1080p | H264  | 25 | 4.45 Mbps | 452ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.68 Mbps | 643ms |
| 江苏卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 3.71 Mbps | 4113ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 3845ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.86 Mbps | 5134ms |
| 河北卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 7.43 Mbps | 3698ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 4651ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 7.99 Mbps | 2520ms |
| 浙江卫视4K | 卫视4K | 3 | 3840x2160p | HEVC  | 50 | 7.36 Mbps | 1208ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.56 Mbps | 2611ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 3336ms |
| 深圳卫视4K | 卫视4K | 2 | 3840x2160p | H264  | 25 | 6.45 Mbps | 3542ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 2906ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.78 Mbps | 565ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.82 Mbps | 550ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 8.88 Mbps | 4516ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.43 Mbps | 368ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 3857ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.46 Mbps | 462ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.67 Mbps | 480ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.37 Mbps | 3025ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 3283ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 29.92 | 8.81 Mbps | 446ms |

本轮缺少的常规频道：CCTV-16 4K

连接异常 530 条，HTTP 错误 95 条，清单或音视频无效 893 条，连续失败跳过 233 条。复核未通过 42 条。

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

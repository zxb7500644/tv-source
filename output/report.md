# 构建报告

2026-12-26 01:23 UTC ｜ 上游 14/14 ｜ 去重候选 2902 ｜ 解出音视频 1321 ｜ 复核 376 ｜ 保留 323 条 ｜ 频道 68 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- 广东卫视4K [3840x2160p|HEVC|50fps|10bit|HLG|35.76Mbps|3296ms|缓冲风险]
- 江苏卫视4K [3840x2160p|H264|25fps|4.98Mbps|4589ms]
- 河北卫视4K [3840x2160p|H264|25fps|8Mbps|4654ms]
- 河北卫视4K [3840x2160p|H264|25fps|8Mbps|4716ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.25Mbps|610ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.25Mbps|2694ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.25Mbps|3165ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.25Mbps|3834ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.25Mbps|4773ms]
- 深圳卫视4K [3840x2160p|H264|25fps|6Mbps|2585ms]
- 深圳卫视4K [3840x2160p|H264|25fps|6Mbps|4206ms]
- 深圳卫视4K [3840x2160p|H264|25fps|6Mbps|4870ms]
- 苏州4K [3840x2160p|H264|25fps|8.45Mbps|1985ms]
- 苏州4K [3840x2160p|H264|25fps|8.45Mbps|2119ms]
- 苏州4K [3840x2160p|H264|25fps|8.45Mbps|3355ms]
- 苏州4K [3840x2160p|H264|25fps|8.18Mbps|3941ms]
- 苏州4K [3840x2160p|H264|25fps|8.18Mbps|5262ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.22 Mbps | 4007ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.37 Mbps | 7176ms |
| CCTV-3 | 央视 | 3 | 1920x1080p | H264  | 25 | 3.34 Mbps | 2704ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 50 | 6.34 Mbps | 1307ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.54 Mbps | 5336ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 3.32 Mbps | 5184ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 3.32 Mbps | 3232ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.25 Mbps | 3217ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 12.89 Mbps | 8460ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.27 Mbps | 5658ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 3.51 Mbps | 438ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 2483ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.2 Mbps | 3847ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 5.59 Mbps | 4661ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.6 Mbps | 3367ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.37 Mbps | 3415ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.62 Mbps | 3771ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 4.35 Mbps | 2662ms |
| CCTV-4K | 央视 | 5 | 1920x1080p | H264  | 50 | 3.78 Mbps | 786ms |
| CCTV-8K | 央视 | 4 | 1920x1080p | H264  | 25 | 4.18 Mbps | 601ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 50 | 6.35 Mbps | 1293ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.5 Mbps | 551ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.23 Mbps | 863ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.52 Mbps | 2739ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8 Mbps | 2522ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 30 | 2.76 Mbps | 808ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.35 Mbps | 2389ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.59 Mbps | 356ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.49 Mbps | 2979ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.02 Mbps | 2776ms |
| 南国都市4K | 卫视 | 5 | 1920x1080p | H264  | 50 | 3.05 Mbps | 676ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 2.21 Mbps | 3306ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.94 Mbps | 5856ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.45 Mbps | 3585ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.74 Mbps | 490ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.38 Mbps | 465ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.17 Mbps | 459ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.37 Mbps | 3356ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8.01 Mbps | 2307ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.27 Mbps | 3802ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.62 Mbps | 461ms |
| 广东卫视4K | 卫视4K | 1 | 3840x2160p | HEVC HLG | 50 | 35.76 Mbps | 3296ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.67 Mbps | 3614ms |
| 延边卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 1.88 Mbps | 1706ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.78 Mbps | 437ms |
| 欢笑剧场4K | 付费 | 4 | 1920x1080p | H264  | 25 | 4.19 Mbps | 689ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.76 Mbps | 468ms |
| 江苏卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 4.98 Mbps | 4589ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.32 Mbps | 2474ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.34 Mbps | 3951ms |
| 河北卫视4K | 卫视4K | 2 | 3840x2160p | H264  | 25 | 8 Mbps | 4654ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.38 Mbps | 3893ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.79 Mbps | 1218ms |
| 浙江卫视4K | 卫视4K | 5 | 3840x2160p | HEVC  | 50 | 7.25 Mbps | 610ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.53 Mbps | 3794ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.79 Mbps | 1123ms |
| 深圳卫视4K | 卫视4K | 3 | 3840x2160p | H264  | 25 | 6 Mbps | 2585ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.57 Mbps | 2189ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.04 Mbps | 2308ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.66 Mbps | 443ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 8.45 Mbps | 1985ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.72 Mbps | 378ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.35 Mbps | 2659ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.51 Mbps | 488ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.67 Mbps | 431ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.44 Mbps | 2910ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.19 Mbps | 521ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 29.97 | 8.16 Mbps | 353ms |

本轮缺少的常规频道：CCTV-16 4K

连接异常 358 条，HTTP 错误 66 条，清单或音视频无效 965 条，连续失败跳过 192 条。复核未通过 53 条。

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

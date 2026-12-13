# 构建报告

2026-12-13 12:07 UTC ｜ 上游 14/14 ｜ 去重候选 3115 ｜ 解出音视频 1547 ｜ 复核 365 ｜ 保留 322 条 ｜ 频道 69 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- CCTV-8K [3840x2160p|HEVC|50fps|10bit|HLG|27.08Mbps|4244ms|缓冲风险]
- 江苏卫视4K [3840x2160p|H264|25fps|5.79Mbps|4219ms]
- 河北卫视4K [3840x2160p|H264|25fps|7.17Mbps|4754ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.38Mbps|2336ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.38Mbps|2747ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.69Mbps|3307ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.46Mbps|1066ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.46Mbps|1641ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.46Mbps|2498ms]
- 苏州4K [3840x2160p|H264|25fps|8.83Mbps|2660ms]
- 苏州4K [3840x2160p|H264|25fps|7.21Mbps|2761ms]
- 苏州4K [3840x2160p|H264|25fps|6.6Mbps|4856ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.23 Mbps | 3103ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.88 Mbps | 2965ms |
| CCTV-3 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.98 Mbps | 2981ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.97 Mbps | 3227ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.06 Mbps | 3043ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 12.82 Mbps | 2011ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.33 Mbps | 5207ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.3 Mbps | 3178ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.5 Mbps | 3116ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.55 Mbps | 3044ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.37 Mbps | 3116ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.26 Mbps | 4828ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.18 Mbps | 3096ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.52 Mbps | 3064ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.48 Mbps | 3049ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.17 Mbps | 2959ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.35 Mbps | 3091ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.25 Mbps | 10604ms |
| CCTV-4K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.28 Mbps | 346ms |
| CCTV-8K | 央视4K | 5 | 3840x2160p | HEVC HLG | 50 | 27.08 Mbps | 4244ms |
| CCTV-16 4K | 央视 | 1 | 1920x1080p | H264  | 25 | 2.07 Mbps | 3980ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 30 | 5.17 Mbps | 777ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.4 Mbps | 1270ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.16 Mbps | 229ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.75 Mbps | 665ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.93 Mbps | 6850ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 5997ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.33 Mbps | 271ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.77 Mbps | 2906ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.58 Mbps | 3530ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.01 Mbps | 3410ms |
| 南国都市4K | 卫视 | 3 | 1920x1080p | H264  | 50 | 2.21 Mbps | 2732ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080i | H264  | 25 | 6.9 Mbps | 3460ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.24 Mbps | 3972ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.47 Mbps | 3468ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.95 Mbps | 765ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.82 Mbps | 3012ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.19 Mbps | 275ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.45 Mbps | 727ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.77 Mbps | 256ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.44 Mbps | 902ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.7 Mbps | 2325ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.86 Mbps | 2932ms |
| 延边卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 1.87 Mbps | 11209ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.55 Mbps | 238ms |
| 欢笑剧场4K | 付费 | 5 | 1920x1080p | H264  | 25 | 4.41 Mbps | 359ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.86 Mbps | 4657ms |
| 江苏卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 5.79 Mbps | 4219ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.93 Mbps | 2749ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.92 Mbps | 2617ms |
| 河北卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 7.17 Mbps | 4754ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.13 Mbps | 2213ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 7.98 Mbps | 3158ms |
| 浙江卫视4K | 卫视4K | 2 | 3840x2160p | HEVC  | 50 | 7.38 Mbps | 2336ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.37 Mbps | 764ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.95 Mbps | 5387ms |
| 深圳卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 5.69 Mbps | 3307ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.18 Mbps | 2723ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8 Mbps | 3774ms |
| 湖南卫视4K | 卫视4K | 3 | 3840x2160p | HEVC  | 25 | 1.46 Mbps | 1066ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.99 Mbps | 212ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 8.83 Mbps | 2660ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.98 Mbps | 2989ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.44 Mbps | 5847ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.75 Mbps | 3031ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.98 Mbps | 4369ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.73 Mbps | 594ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 9 Mbps | 3434ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 29.83 | 9.01 Mbps | 619ms |

本轮缺少的常规频道：无

连接异常 416 条，HTTP 错误 113 条，清单或音视频无效 859 条，连续失败跳过 180 条。复核未通过 43 条。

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

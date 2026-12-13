# 构建报告

2026-12-13 11:42 UTC ｜ 上游 14/14 ｜ 去重候选 3115 ｜ 解出音视频 1529 ｜ 复核 357 ｜ 保留 323 条 ｜ 频道 68 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- CCTV-4K [3840x2160p|HEVC|50fps|10bit|HLG|38.08Mbps|9665ms|缓冲风险]
- CCTV-4K [3840x2160p|HEVC|50fps|10bit|HLG|33.84Mbps|3652ms|缓冲风险]
- 河北卫视4K [3840x2160p|H264|25fps|8Mbps|7420ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.44Mbps|4439ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.44Mbps|6084ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.81Mbps|3902ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.47Mbps|1657ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.47Mbps|2283ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.47Mbps|2669ms]
- 苏州4K [3840x2160p|H264|25fps|8.67Mbps|2235ms]
- 苏州4K [3840x2160p|H264|25fps|8.67Mbps|3058ms]
- 苏州4K [3840x2160p|H264|25fps|8.38Mbps|4921ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.09 Mbps | 4501ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.86 Mbps | 4618ms |
| CCTV-3 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.61 Mbps | 3653ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.46 Mbps | 3170ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.38 Mbps | 2188ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 13.1 Mbps | 3583ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.38 Mbps | 3165ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.46 Mbps | 3185ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.27 Mbps | 3306ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.32 Mbps | 3199ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.57 Mbps | 3233ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.55 Mbps | 3267ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.62 Mbps | 3528ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.88 Mbps | 4396ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.41 Mbps | 3192ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.83 Mbps | 3200ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.37 Mbps | 3125ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.36 Mbps | 3205ms |
| CCTV-4K | 央视4K | 5 | 3840x2160p | HEVC HLG | 50 | 38.08 Mbps | 9665ms |
| CCTV-8K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.3 Mbps | 972ms |
| CCTV-16 4K | 央视 | 1 | 1920x1080p | H264  | 25 | 3.84 Mbps | 2648ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 30 | 5.43 Mbps | 706ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.4 Mbps | 563ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.14 Mbps | 469ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6 Mbps | 2713ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.77 Mbps | 708ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.38 Mbps | 6209ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.5 Mbps | 374ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.94 Mbps | 2423ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.67 Mbps | 5558ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.94 Mbps | 3004ms |
| 南国都市4K | 卫视 | 5 | 1920x1080p | H264  | 50 | 3.44 Mbps | 715ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080i | H264  | 25 | 9.07 Mbps | 15972ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.4 Mbps | 3147ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 11.2 Mbps | 4378ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.91 Mbps | 554ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.83 Mbps | 3849ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.66 Mbps | 372ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.9 Mbps | 408ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.82 Mbps | 1279ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.28 Mbps | 3250ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.37 Mbps | 3895ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.77 Mbps | 4372ms |
| 延边卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 1.88 Mbps | 8945ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.37 Mbps | 442ms |
| 欢笑剧场4K | 付费 | 5 | 1920x1080p | H264  | 25 | 4.28 Mbps | 470ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.14 Mbps | 4249ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 11.21 Mbps | 4860ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.24 Mbps | 4293ms |
| 河北卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 8 Mbps | 7420ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.53 Mbps | 4778ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 7.99 Mbps | 3328ms |
| 浙江卫视4K | 卫视4K | 2 | 3840x2160p | HEVC  | 50 | 7.44 Mbps | 4439ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.38 Mbps | 6399ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.88 Mbps | 5319ms |
| 深圳卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 5.81 Mbps | 3902ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 9.74 Mbps | 8804ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.03 Mbps | 2449ms |
| 湖南卫视4K | 卫视4K | 3 | 3840x2160p | HEVC  | 25 | 1.47 Mbps | 1657ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.17 Mbps | 828ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 8.67 Mbps | 2235ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.98 Mbps | 2292ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.3 Mbps | 5431ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.07 Mbps | 4226ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.83 Mbps | 4860ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.14 Mbps | 463ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 9.15 Mbps | 2977ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 29.97 | 5.41 Mbps | 391ms |

本轮缺少的常规频道：无

连接异常 428 条，HTTP 错误 115 条，清单或音视频无效 871 条，连续失败跳过 172 条。复核未通过 34 条。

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

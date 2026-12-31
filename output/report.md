# 构建报告

2026-12-31 01:51 UTC ｜ 上游 14/14 ｜ 去重候选 2841 ｜ 解出音视频 1235 ｜ 复核 374 ｜ 保留 326 条 ｜ 频道 68 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- CCTV-4K [3840x2160p|HEVC|50fps|10bit|HLG|37.8Mbps|5005ms|缓冲风险]
- 广东卫视4K [3840x2160p|HEVC|50fps|10bit|HLG|36.17Mbps|3471ms|缓冲风险]
- 江苏卫视4K [3840x2160p|H264|25fps|6.75Mbps|4570ms]
- 江苏卫视4K [3840x2160p|H264|25fps|6.56Mbps|3643ms]
- 河北卫视4K [3840x2160p|H264|25fps|7.43Mbps|2977ms]
- 河北卫视4K [3840x2160p|H264|25fps|7.43Mbps|3022ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.55Mbps|3254ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.55Mbps|3486ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.55Mbps|3646ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.55Mbps|3776ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.55Mbps|5234ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.69Mbps|3581ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.69Mbps|6117ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.69Mbps|6652ms]
- 苏州4K [3840x2160p|H264|25fps|9.18Mbps|2493ms]
- 苏州4K [3840x2160p|H264|25fps|9.18Mbps|2612ms]
- 苏州4K [3840x2160p|H264|25fps|9.18Mbps|4014ms]
- 苏州4K [3840x2160p|H264|25fps|8.54Mbps|5767ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | H264  | 25.08 | 1.29 Mbps | 4189ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.39 Mbps | 3357ms |
| CCTV-3 | 央视 | 3 | 1920x1080p | H264  | 25 | 3.32 Mbps | 5250ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 50 | 6.25 Mbps | 1594ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.37 Mbps | 3939ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 3.32 Mbps | 7262ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.54 Mbps | 10000ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.96 Mbps | 6673ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 7.98 Mbps | 2262ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 4.35 Mbps | 7172ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.67 Mbps | 3081ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 6651ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.14 Mbps | 2821ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.03 Mbps | 2065ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.22 Mbps | 3034ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 6356ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.55 Mbps | 3053ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.31 Mbps | 5493ms |
| CCTV-4K | 央视4K | 5 | 3840x2160p | HEVC HLG | 50 | 37.8 Mbps | 5005ms |
| CCTV-8K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.21 Mbps | 363ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 50 | 6.38 Mbps | 1539ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.35 Mbps | 732ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.26 Mbps | 383ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 5.06 Mbps | 3631ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 7.95 Mbps | 2191ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 30 | 2.76 Mbps | 721ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 7690ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.62 Mbps | 736ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.83 Mbps | 4123ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.2 Mbps | 506ms |
| 南国都市4K | 卫视 | 5 | 1920x1080p | H264  | 50 | 3.2 Mbps | 1238ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080i | H264  | 25 | 9.27 Mbps | 5019ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 6933ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 5678ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.19 Mbps | 275ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.42 Mbps | 279ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.55 Mbps | 284ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.35 Mbps | 5888ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8.01 Mbps | 2044ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 3936ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.78 Mbps | 285ms |
| 广东卫视4K | 卫视4K | 1 | 3840x2160p | HEVC HLG | 50 | 36.17 Mbps | 3471ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.46 Mbps | 844ms |
| 延边卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 1.87 Mbps | 4986ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.59 Mbps | 270ms |
| 欢笑剧场4K | 付费 | 5 | 1920x1080p | H264  | 25 | 2.61 Mbps | 300ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.32 Mbps | 5561ms |
| 江苏卫视4K | 卫视4K | 2 | 3840x2160p | H264  | 25 | 6.75 Mbps | 4570ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.28 Mbps | 5825ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.81 Mbps | 4229ms |
| 河北卫视4K | 卫视4K | 2 | 3840x2160p | H264  | 25 | 7.43 Mbps | 2977ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 4151ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.78 Mbps | 623ms |
| 浙江卫视4K | 卫视4K | 5 | 3840x2160p | HEVC  | 50 | 7.55 Mbps | 3254ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.33 Mbps | 4788ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 5224ms |
| 深圳卫视4K | 卫视4K | 3 | 3840x2160p | H264  | 25 | 5.69 Mbps | 3581ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8.02 Mbps | 2076ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.19 Mbps | 277ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.37 Mbps | 309ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 9.18 Mbps | 2493ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 2.46 Mbps | 3210ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.3 Mbps | 7578ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.36 Mbps | 327ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.22 Mbps | 281ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 5854ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.43 Mbps | 339ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.98 Mbps | 494ms |

本轮缺少的常规频道：CCTV-16 4K

连接异常 392 条，HTTP 错误 57 条，清单或音视频无效 964 条，连续失败跳过 193 条。复核未通过 48 条。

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

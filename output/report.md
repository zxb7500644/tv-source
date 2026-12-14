# 构建报告

2026-12-14 09:39 UTC ｜ 上游 14/14 ｜ 去重候选 3142 ｜ 解出音视频 1570 ｜ 复核 353 ｜ 保留 323 条 ｜ 频道 69 个

## 超高清实测

标有“缓冲风险”的线路在本次构建网络中分片采样下载速率低于分片码率，其他地区可能不同。

- 广东卫视4K [3840x2160p|HEVC|50fps|10bit|HLG|36.52Mbps|6491ms|缓冲风险]
- 江苏卫视4K [3840x2160p|H264|25fps|5.02Mbps|4296ms]
- 河北卫视4K [3840x2160p|H264|25fps|7.39Mbps|2523ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.3Mbps|3740ms]
- 浙江卫视4K [3840x2160p|HEVC|50fps|7.3Mbps|4150ms]
- 深圳卫视4K [3840x2160p|H264|25fps|5.98Mbps|3908ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.47Mbps|1344ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.47Mbps|2166ms]
- 湖南卫视4K [3840x2160p|HEVC|25fps|1.47Mbps|2509ms]
- 苏州4K [3840x2160p|H264|25fps|7.75Mbps|3243ms]
- 苏州4K [3840x2160p|H264|25fps|7.75Mbps|3406ms]
- 苏州4K [3840x2160p|H264|25fps|7.23Mbps|3565ms]

## 各频道首选线路

以下各列来自同一条首选线路。耗时包含清单读取、分片采样和解码，码率按整段长度估算。检测结果只代表本次构建网络，不保证各地区都能播放。

| 频道 | 分组 | 保留源 | 分辨率 | 编码 | 帧率 | 分片码率 | 耗时 |
|---|---|---:|---|---|---:|---:|---:|
| CCTV-1 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.87 Mbps | 3302ms |
| CCTV-2 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.63 Mbps | 2928ms |
| CCTV-3 | 央视 | 4 | 1920x1080p | H264  | 25 | 3.32 Mbps | 8609ms |
| CCTV-4 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.8 Mbps | 2927ms |
| CCTV-5 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.33 Mbps | 2889ms |
| CCTV-5+ | 央视 | 5 | 1920x1080p | H264  | 25 | 13.09 Mbps | 1638ms |
| CCTV-6 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.4 Mbps | 2925ms |
| CCTV-7 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.49 Mbps | 2645ms |
| CCTV-8 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.71 Mbps | 2921ms |
| CCTV-9 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.29 Mbps | 2978ms |
| CCTV-10 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.49 Mbps | 3021ms |
| CCTV-11 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.6 Mbps | 2929ms |
| CCTV-12 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.36 Mbps | 2891ms |
| CCTV-13 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.35 Mbps | 2929ms |
| CCTV-14 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.61 Mbps | 2962ms |
| CCTV-15 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.34 Mbps | 2958ms |
| CCTV-16 | 央视 | 5 | 1920x1080p | H264  | 25 | 10.69 Mbps | 2972ms |
| CCTV-17 | 央视 | 5 | 1920x1080p | H264  | 25 | 9.68 Mbps | 2955ms |
| CCTV-4K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.07 Mbps | 302ms |
| CCTV-8K | 央视 | 5 | 1920x1080p | H264  | 25 | 4.22 Mbps | 267ms |
| CGTN | 央视 | 5 | 1920x1080p | H264  | 30 | 4.91 Mbps | 720ms |
| CGTN 纪录 | 央视 | 5 | 1920x1080p | H264  | 30 | 5.27 Mbps | 889ms |
| 三沙卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.19 Mbps | 209ms |
| 东南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 5.29 Mbps | 3662ms |
| 东方卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 8.02 Mbps | 2066ms |
| 中国教育1 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.18 Mbps | 227ms |
| 云南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 3841ms |
| 兵团卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.78 Mbps | 3879ms |
| 内蒙古卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.45 Mbps | 2665ms |
| 北京卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.02 Mbps | 4477ms |
| 南国都市4K | 卫视 | 5 | 1920x1080p | H264  | 50 | 3.03 Mbps | 2688ms |
| 厦门卫视 | 卫视 | 5 | 1920x1080i | H264  | 25 | 9.13 Mbps | 7228ms |
| 吉林卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.11 Mbps | 3484ms |
| 四川卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.42 Mbps | 3699ms |
| 大湾区卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.58 Mbps | 240ms |
| 天津卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.89 Mbps | 3439ms |
| 宁夏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.32 Mbps | 191ms |
| 安徽卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.36 Mbps | 3438ms |
| 山东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.82 Mbps | 312ms |
| 山西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.57 Mbps | 1002ms |
| 广东卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.77 Mbps | 942ms |
| 广东卫视4K | 卫视4K | 1 | 3840x2160p | HEVC HLG | 50 | 36.52 Mbps | 6491ms |
| 广西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.7 Mbps | 7018ms |
| 延边卫视 | 卫视 | 5 | 720x576p | H264  | 25 | 2.25 Mbps | 2367ms |
| 新疆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.66 Mbps | 205ms |
| 欢笑剧场4K | 付费 | 5 | 1920x1080p | H264  | 25 | 4.21 Mbps | 247ms |
| 江苏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.9 Mbps | 6430ms |
| 江苏卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 5.02 Mbps | 4296ms |
| 江西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.33 Mbps | 4700ms |
| 河北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 13.1 Mbps | 5158ms |
| 河北卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 7.39 Mbps | 2523ms |
| 河南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 10.42 Mbps | 4882ms |
| 浙江卫视 | 卫视 | 5 | 1920x1080p | HEVC  | 25 | 7.97 Mbps | 2023ms |
| 浙江卫视4K | 卫视4K | 2 | 3840x2160p | HEVC  | 50 | 7.3 Mbps | 3740ms |
| 海南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.34 Mbps | 3368ms |
| 深圳卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 6.76 Mbps | 484ms |
| 深圳卫视4K | 卫视4K | 1 | 3840x2160p | H264  | 25 | 5.98 Mbps | 3908ms |
| 湖北卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.34 Mbps | 2949ms |
| 湖南卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.95 Mbps | 3300ms |
| 湖南卫视4K | 卫视4K | 3 | 3840x2160p | HEVC  | 25 | 1.47 Mbps | 1344ms |
| 甘肃卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.27 Mbps | 217ms |
| 苏州4K | 卫视4K | 5 | 3840x2160p | H264  | 25 | 7.75 Mbps | 3243ms |
| 西藏卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 7.97 Mbps | 2192ms |
| 贵州卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.37 Mbps | 4334ms |
| 辽宁卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.96 Mbps | 3941ms |
| 重庆卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 12.79 Mbps | 4077ms |
| 陕西卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 4.34 Mbps | 3617ms |
| 青海卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 8.99 Mbps | 10326ms |
| 黑龙江卫视 | 卫视 | 5 | 1920x1080p | H264  | 25 | 3.54 Mbps | 3651ms |

本轮缺少的常规频道：CCTV-16 4K

连接异常 429 条，HTTP 错误 101 条，清单或音视频无效 864 条，连续失败跳过 178 条。复核未通过 30 条。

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

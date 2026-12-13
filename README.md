# tv-source

每日检测央视和卫视的公开直播地址，生成带 EPG 的 M3U 播放列表。支持同一频道多条备线，也可以订阅每台只保留首选线路的版本。

## 订阅

复制下表中的链接地址，在播放器里添加远程播放列表，并开启自动刷新。GitHub Actions 每天北京时间 05:20 计划构建，完成时间以[运行记录](https://github.com/zxb7500644/tv-source/actions/workflows/update.yml)为准。可在[构建报告](output/report.md)查看本次可用频道、首选画质和各上游的读取情况。

| 订阅 | 收录规则 |
|---|---|
| [影视 / FongMi 多线路](https://raw.githubusercontent.com/zxb7500644/tv-source/main/output/fongmi.m3u) | 在支持同名合并的影视 TV 中，每个频道显示一次，保留全部备线 |
| [首选线路](https://raw.githubusercontent.com/zxb7500644/tv-source/main/output/best.m3u) | 每个频道一条，方便快速切台 |
| [4K 与 8K](https://raw.githubusercontent.com/zxb7500644/tv-source/main/output/4k.m3u) | 只收录实际解码宽度至少 3840、高度至少 2160 的线路 |
| [1080p](https://raw.githubusercontent.com/zxb7500644/tv-source/main/output/1080p.m3u) | 只收录 1920×1080 逐行视频 |
| [央视](https://raw.githubusercontent.com/zxb7500644/tv-source/main/output/cctv.m3u) | CCTV 和 CGTN，包含可用备线 |
| [卫视](https://raw.githubusercontent.com/zxb7500644/tv-source/main/output/satellite.m3u) | 卫视频道和可用备线 |
| [全部线路](https://raw.githubusercontent.com/zxb7500644/tv-source/main/output/all.m3u) | 每台最多五条，包含其他分类 |

使用影视 TV 时，将原来的 `all.m3u` 订阅地址替换成 `fongmi.m3u` 并刷新。多线路频道可在播放控制栏选择线路，支持方向键切线的版本也可在直播全屏时按左右键。只有一条可用线路的频道不会显示切换按钮。

影视版沿用全部线路的排序，统一同一频道的分组和显示名，画质与码率放在播放地址末尾的 `$线路1` 等标签中。其他播放器若不支持这种标签，请选用通用订阅。

无法访问 GitHub 原始文件时，可以尝试 [jsDelivr 镜像](https://cdn.jsdelivr.net/gh/zxb7500644/tv-source@main/output/all.m3u)。镜像可能延迟更新。播放器是否自动切换备线取决于播放器自身的支持。

## 如何筛选

1. 从 [sources.txt](sources.txt) 读取 M3U 和 TXT，归一化频道名，按播放地址去重。多个列表包含同一地址时只探测一次。
2. 跟随 HLS 主清单到视频子清单。优先尝试声明分辨率最高、同分辨率下带宽最大的变体。通过 PyAV 调用 FFmpeg，从实际分片解出多帧视频和音频。支持 H.264、HEVC 等编码。
3. 读取解码画面的尺寸、扫描方式、帧率、位深和 HDR 标记。分片总字节数乘 8 再除以时长，得到分片平均码率，包含音频和封装开销。仅下载部分内容且不知道分片总长度时，不标注码率。
4. 按分辨率、逐行或隔行、帧率、HDR、位深、码率和探测耗时挑选。相同分辨率下，备线尽量使用不同的入口和分片服务器。对云端可用、观看端连接不稳定的频道，可在 [build.py](build.py) 的 `PREFERRED_HOSTS` 中列出观看端实测可用的主机。先复核这些主机和超高清候选，全部未通过时才用其他主机补位。每个地址仍需来自当日上游并通过两次检测。
5. 从播放器使用的原始地址重新打开，检查直播清单是否推进，再解码一个新分片。入口失效、分片停滞、音视频解码失败或分辨率及扫描方式变化时，从候选中补位。
6. 复核超高清线路时，比较分片采样的下载速率与分片码率。如果下载跟不上播放，标注“缓冲风险”，同分辨率与扫描方式下优先选择其余线路。此标记反映构建网络的一次短测。

仅发布通过两次音视频解码和直播复核的线路。当前检测面向公网 HTTP(S) HLS，跳过点播、加密、运营商内网组播、RTSP 和需要登录的源。

频道名和实际画质可能不同。比如 CCTV-8K 频道的 2160p 转播会按 2160p 标注，1080p 转播不会出现在 4K 列表中。分辨率反映画面编码尺寸，无法据此判断节目是否由低分辨率升频。码率、耗时和可用性仅代表一次采样，观看效果会受地区、运营商和时段影响。

## 本地构建

推荐 Python 3.12 或更新版本。在仓库目录中执行以下命令，建议使用独立虚拟环境。

```bash
python -m pip install --only-binary=:all: -r requirements.txt
python -m unittest -v
python build.py --out local-output --per 5 --workers 40 --timeout 5
```

`--sources` 指定上游文件，`--epg` 指定节目表地址。省略 `--out` 时写入 `output/`。本地与 GitHub 托管运行器的网络不同，结果可能有差异。直接在观看设备所在网络构建可以更准确地反映本地可用性。

## 维护

- 观看网络不同，选线结果也会不同。[build.py](build.py) 中的 `EXCLUDED_HOSTS` 按频道排除观看端反复连接失败的入口，同一主机上的其他频道仍会检测。更换网络或确认该频道恢复后，可移除对应记录。
- 新增订阅时在 `sources.txt` 里每行填写一个 URL。支持带 `#EXTINF` 的 M3U 和 `频道名,地址` 格式的 TXT。频道名称映射位于 [build.py](build.py) 的 `canon()`。
- [更新工作流](.github/workflows/update.yml)支持手动运行，代码、测试、依赖或上游配置改动推送后也会运行。先跑回归测试，再检测直播。自动构建设置了 `--min-channels 30`，若可用频道不足 30 个，构建会失败并保留上次发布的列表。
- Fork 后请启用 Actions，允许工作流写入仓库，并将上表的用户名、仓库名改成自己的。节目单默认使用 [112114 EPG](https://epg.112114.xyz/eps.xml)。

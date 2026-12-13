# tv-source — 央视全频道 + 卫视全频道 直播源（GitHub Actions 每日自动构建）

每天 UTC 21:20（北京 05:20）自动跑一遍：拉上游 → 归一化频道 → 逐条探测真实分辨率/码率 → 每台按画质排序取前 5 条 → 提交回仓库。

## 一、部署（5 分钟）

1. 在 GitHub 新建仓库，例如 `tv-source`，**设为 Public**（Actions 免费、raw 地址也免 token）。
2. 把本目录所有文件传上去（网页拖拽也行），注意 `.github/workflows/update.yml` 要保留目录结构：
   ```
   tv-source/
   ├── .github/workflows/update.yml
   ├── build.py
   ├── sources.txt
   ├── README.md
   └── output/            # 构建产物，首次手动跑后会生成
   ```
3. 仓库 → Settings → Actions → General → Workflow permissions → 选 **Read and write permissions** → Save。
   （不设这步，Actions 无法 commit 回仓库）
4. 仓库 → Actions → 左侧 "Update IPTV" → **Run workflow** 手动触发一次。
5. 跑完去 `output/` 目录看结果。

## 二、订阅地址

把 `<你的用户名>/<仓库名>` 替换掉即可：

| 文件 | 内容 |
|---|---|
| `output/cctv.m3u` | 央视全频道（CCTV-1~17、5+、4K、8K、CGTN） |
| `output/satellite.m3u` | 卫视全频道（37 个省级卫视 + 卫视 4K） |
| `output/4k.m3u` | 只含 4K/8K 频道 |
| `output/all.m3u` | 全部频道 |
| `output/report.md` | 本次构建的逐频道实测报告 |

**直连（境外 / 有代理）**

```
https://raw.githubusercontent.com/<用户名>/<仓库名>/main/output/all.m3u
```

**国内加速（三选一，脚本已实测可用）**

```
https://gh-proxy.com/https://raw.githubusercontent.com/<用户名>/<仓库名>/main/output/all.m3u
https://ghfast.top/https://raw.githubusercontent.com/<用户名>/<仓库名>/main/output/all.m3u
https://cdn.jsdelivr.net/gh/<用户名>/<仓库名>@main/output/all.m3u
```

> jsDelivr 有缓存（约 12 小时），要当天最新的用 gh-proxy 或 raw。

EPG：`https://epg.112114.xyz/eps.xml`（已写进 m3u 头）

## 三、它挑源的逻辑

1. **白名单**：只认央视和卫视，名字归一化（`CCTV1`/`CCTV-1`/`CCTV1综合` → `CCTV-1`），其余频道全部丢弃，所以清单干净、加载快。
2. **真分辨率**：不是看名字里写没写 4K。拉 m3u8 → 取首个 TS 分片 → 解析 H.264 SPS 的 `pic_width_in_mbs` / `frame_mbs_only_flag` 得出真实宽高（隔行 1080i 会被正确还原成 1920×1080，不会错算成 540）。
3. **码率**：分片字节数 ÷ `#EXTINF` 时长，4K 一般在 15Mbps 以上，1080i 在 4~8Mbps。
4. **排序**：`实测活 > 分辨率高 > 码率高 > 响应快`，每台留前 5 条，主源挂了自动切备源。
5. **输出带标注**：`CCTV-13 [1920x1080|4.8Mbps|212ms]`，一眼看出这条源什么水平。

## 四、两个必须知道的坑

**1. GitHub Actions 的机器在海外。**
国内 IPTV 单播源（`60.x`、`110.x`、`112.x` 那些）从海外探测大概率超时。所以脚本把结果分三档：

- `ok`：拿到 HLS + 分辨率 → 正常排序
- `soft`：超时 / 连接重置 → **保留但降权**，不当死源删掉，否则会误杀国内能播的好源
- `dead`：HTTP 4xx/5xx 或返回的不是 HLS → 剔除

代价是清单里可能混进少量海外探测失败但国内可用的源，播放器切一下就好。

**2. 想在国内精准筛，用自建 runner。**
仓库 Settings → Actions → Runners 加一台自己的机器（群晖、软路由、旧笔记本都行），把 workflow 的 `runs-on: ubuntu-latest` 改成 `runs-on: self-hosted`，探活的准确率会高一个档次，而且不再消耗 GitHub 额度。

## 五、本地调试

```bash
python build.py                       # 全量
python build.py --per 3 --workers 100 # 每台留 3 条，100 并发
python build.py --timeout 8           # 国内网络慢就放宽超时
```

产物在 `output/`。改 `sources.txt` 加源、改 `build.py` 里 `canon()` 调整频道归一化规则。

## 六、加频道 / 改源

- **加频道**：编辑 `build.py` 的 `canon()`，加一条正则映射到标准名即可。
- **加源**：往 `sources.txt` 追加地址，格式必须能解析（m3u 的 `#EXTINF` 或 txt 的 `频道名,url`）。
- 改完 push，workflow 会自动重跑（`push` 里配了 `paths` 触发）。

## 七、现实预期

央视 4K 在公开源里基本不存在（实测 290 条标 CCTV-4K 的源，0 条真 4K）。这份清单能保证的是：
**央视全频道 1920×1080（1080i）+ 卫视全频道 + 十来个卫视 4K 标识频道**，且每天自动剔死源。
真 4K 只有运营商 IPTV 组播能给，那需要你自己抓包拿本省地址，放进 `sources.txt` 也能自动纳入构建。

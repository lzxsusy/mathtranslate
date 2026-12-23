# BLK-016 tools · 复现说明

本条目处理 Bilibili `BV1CpQPByE9d` 的 p=1（cid `37395957316`，页面 6454 s）。所有脚本在条目根目录（`BLK-016_yale2026_flatbundles/`）执行，路径由 `tools/paths.py` 相对 `__file__` 推导；**脚本不含宿主绝对路径**。媒体、帧、模型/原始 ASR/翻译批次都只写 `_local/`（本条目 `.gitignore` 已忽略）。

## 环境变量（`paths.py` / `asr.py`）

| 变量 | 默认 | 含义 |
|---|---|---|
| `BLK_REPO` | 条目上两级仓库根 | 找 `01_corpus_zh/数语规范/TERMS.tsv` |
| `BLK_WORK` | `<条目>/_local` | 所有媒体/工作数据根（不入库） |
| `BLK_MODEL` | 同级 `KIT-001_kavli2008_frenkel_intro/_local/models/large-v3` | faster-whisper large-v3 本地 CTranslate2 目录（也可用标准模型名） |
| `BLK_PART` | `p01` | 本条目仅一讲；保留 BLK 系列变量约定 |
| `BLK_DEVICE` / `BLK_COMPUTE` | `cuda` / `float16` | 推理设备、精度；CPU 可设 `BLK_DEVICE=cpu BLK_COMPUTE=int8` |
| `BLK_BATCH` | **2** | batched ASR 大小；6 GB RTX 3060 Laptop 上防 OOM 的设置 |
| `BLK_CHUNK` / `BLK_BEAM` | `1800` / `5` | 可断点分块秒数、beam |
| `BLK_AUDIO` | `_local/media/audio.m4s` | 可选：另指已解码音频 |

## 1. 公开取流（匿名、无 cookie；媒体仅 `_local/`）

```text
python tools/fetch.py --max-height 720      # _local/media/audio.m4s + video.m4s + playurl_summary.json
```

`fetch.py` 先走匿名 view/playurl 公开接口，DASH 选 ≤720p 的 AVC 视频与最高带宽 m4a 音频。运行时顶层 `requests` 可能未安装，脚本回退到运行环境自带的 `pip._vendor.requests`；每个流遍历 `baseUrl` + `backupUrl`，短读/超时可重试，HTTP Range 可续传。首次 2026-12-23 实测音频 110.6 MB/28.5 s、视频 377.8 MB/33.0 s；**如 CDN 返回 0 字节不要挂住，重新取 playurl/换镜像**。只下载公开可播流，不绕登录/付费墙。

## 2. 抽帧判形态（帧只在 `_local/`）

```text
python tools/grab.py --subdir probe --times 00:00:30 00:01:30 00:03:00 00:08:00 00:15:00 00:25:00 00:35:00 00:45:00 00:55:00 01:05:00 01:15:00 01:25:00 01:35:00 01:43:00
```

PyAV 在指定时刻取原始帧到 `_local/frames/probe/` + manifest。2026-12-23 实际抽出 14 张；值班员目检其中 8 张（00:00:30、00:01:30、00:08:00、00:15:00、00:45:00、00:55:00、01:05:00、01:15:00）确认为实体绿黑板、无投屏，按规程 24 §1.1 定 `BLK`。画中自带硬字幕属源画面，不另存/不挪用为底本。

## 3. large-v3 ASR（CUDA float16，`BLK_BATCH=2`，可断点续跑）

```powershell
$env:BLK_BATCH='2'; $env:BLK_CHUNK='1800'; $env:BLK_BEAM='5'
python tools/asr.py
```

- 4 个 1800 s 块；每块完成后原子重写 `_local/asr/p01_v3.json/.jsonl/.srt`，中断后按已有最大 `end` 跳过已完成块。
- 实测模型加载约 9 s，4 块分别约 64/64/71/43 s，合计 170 段、10184 原词；首段 0.00 s，末段 end 6446.13 s（片尾约 7.6 s 静默）。RTX 3060 Laptop 6GB 下 `BLK_BATCH=2` 未见 OOM。
- 原始输出不修订；`initial_prompt` 只是术语提示，不进入文本。

```text
python tools/segment.py
```

不改任何词、不按标点重切：每条 VAD 段就是一块（`b001`–`b170`）；仅把 1800/3600 s 分块末尾约 1 s 的解码重叠按下一块起点夹紧（终点 1800/3600…），原始 `_local/asr` 未动。结果 `_local/work/blocks_raw.json`。

## 4. 全量英中语料（人工/模型校译，不是机器翻译 API）

```text
python tools/make_groups.py
# 产出 _local/work/translations/group1_in.jsonl ... group8_in.jsonl（约 19–23 块/组、1115–1319 词/组）
# 8 名校译员各自产出 groupN_out.jsonl：{"id","en","zh","confidence","uncertainty"}
python tools/export_corpus.py
```

- `en` 最小必要轻校，保留口语/犹豫/自我修正/问答，拿不准保留原音 + `[?]`；`zh` 逐块简体中文全译。校译是语境判断，**不是确定性函数**，重跑工具不会自动重新生成译文；译文不作为 A 级依据。
- `export_corpus.py` 强制 170 个 id 恰与原始块一一对应、非空、无重复；发布 `source/BLK-016_en_zh.jsonl`、人读三列 `BLK-016_en_zh.md`、`BLK-016_zh.md`、`verification.json`。原始 ASR 的 `en_raw` 与 raw 逐字相同（`check_all.py` 本地在场时复核）。
- 2026-12-23 实际：170 块；原始 10184 词；轻校英文 9882 词；中文约 14018 汉字；confidence high 82 / medium 64 / low 24。低置信主要是问答重叠、口述破碎或记号不确定。B 级未回听，不把 `[?]` 藏起来。

## 5. 主题时间轴、术语与元数据

```text
python tools/build_timeline.py    # 15 主题 -> source/timeline.jsonl（0.00–6454.00 s 连续，gist 为自写中文提要）
python tools/build_terms.py       # 72 条 -> source/terms.tsv；核对 53 个复用 ID 在 TERMS.tsv 存在
python tools/make_metadata.py     # 实测计数/哈希 -> source/metadata.json
```

术语表 72 条 = 复用仓内现行 `01_corpus_zh/数语规范/TERMS.tsv` 的 53 个 T 号 + 本条目新增 19 条（只落在 `source/terms.tsv` 并标“本条目新增”，本次**未改**共享表）。`Dynkin diagram` 复用 T2347（源行外文为日文形，中文 Dynkin 图）；`Lagrangian` T1098 旧译“Lagrange 的”、`holonomic D-module` T0950 作“完整 D-模”等旧译名在短注说明本讲语境，未改全局行。

## 6. 讲记与自检

```text
cd notes
xelatex -interaction=nonstopmode -halt-on-error main.tex   # 两次，均 exit 0；本次 11 页
cd ..
python tools/make_metadata.py
python tools/check_all.py         # 六条；写 source/verification.txt；全过才 exit 0
```

已发布 PDF：`notes/BLK-016_谱作用与Whittaker系数_中译讲记_v1.pdf`，与 `notes/main.pdf` 同字节。源 `notes/main.tex` 固定八节（元数据摘要／导读／论证线／主题小节／讲者留下的问题／术语与记号／主题时间轴／方法与可信度），342 个 `\tv{hh:mm:ss}` 宏、197 个不同有效时刻，均由脚本核在 [0,6454] 内；B 级未做逐符号公式核对。PDF 版式曾用 `latex_look` 渲染实看首页、第 3/6/9/11 页（表格列、长段落与末页），`main.log` 无 error、无 Overfull、无 Missing character；只有窄栏/长 URL 的 Underfull 提示，已尽量改 raggedright。

`check_all.py` 六条：1) 170 块结构 + `en_raw` 与未改 ASR 逐字一致；2) 英中非空覆盖/汉字比/置信与疑点字段；3) 15 段时间轴连续且覆盖每块；4) 术语 72 条、复用 ID 存在、新增仅条目内；5) 八节结构、8 个主题小节问答/留物、所有 tv 时间有效、PDF 11 页可抽文且与命名副本同哈希；6) 发布目录无媒体/帧/字幕、`_local` 被 gitignore、脚本无宿主绝对路径、必需交付文件齐。

## 文件职责

| 文件 | 作用 |
|---|---|
| `paths.py` | 条目/仓库/本地路径、BVID/CID/时长/题名常量 |
| `fetch.py` | 匿名公开 DASH → 仅 `_local/media/`；requests 回退与 CDN 重试/续传 |
| `grab.py` | PyAV 按时间取原始帧 → 仅 `_local/frames/` |
| `asr.py` | large-v3 CUDA、batch 2、1800 s 可断点转写 |
| `segment.py` | ASR 原句→170 原始块（仅夹重叠，不改词） |
| `make_groups.py` | 八组均衡本地翻译输入 |
| `export_corpus.py` | 合并校译，校验 170 id，发布三层 JSONL/Markdown/统计 |
| `build_timeline.py` | 15 主题连续时间轴 |
| `build_terms.py` | 72 条术语与共享表 ID 复核 |
| `make_metadata.py` | 从成品动态计数、文本哈希生成 `source/metadata.json` |
| `check_all.py` | 六条交付自检，写 `source/verification.txt` |

## 红线

- `_local/`（约数百 MB 的 m4a/m4s、帧、ASR/翻译工作副本）不入库；`source/`、`notes/` 不放视频/音频/帧/字幕文件。
- 不给录像加原创授权；B 站公开可播可转写不等于开放许可。对外只有自产中文讲记、整理时间轴、术语、轻校英文/中译及脚本；原片硬字幕声明不采用。
- 不改 `datasets/`、`08_source_code/`、`01_corpus_zh/` 或他人脏改动；质量等级 B（可用待校），未回听、未做 A 级符号核对，不冒充 A 或官方讲义。

# BLK-017 tools · 复现说明

本条目处理 Bilibili `BV1CpQPByE9d` 的 p=2（cid `37394317621`，页面 7290 s＝02:01:30）。所有脚本在条目根目录（`BLK-017_yale2026_intro_gl/`）执行，路径由 `tools/paths.py` 相对 `__file__` 推导；**脚本不含宿主绝对路径**。媒体、帧、原始 ASR/翻译批次都只写 `_local/`（本条目 `.gitignore` 已忽略）。`p01_v3`、`_local/media/audio.m4s` 等是本条目沿用 BLK 系列的本地工作文件名，不代表第 1 讲。

## 环境变量（`paths.py` / `asr.py`）

| 变量 | 默认 | 含义 |
|---|---|---|
| `BLK_REPO` | 条目上两级仓库根 | 找 `01_corpus_zh/数语规范/TERMS.tsv` |
| `BLK_WORK` | `<条目>/_local` | 所有媒体/工作数据根（不入库） |
| `BLK_MODEL` | 同级 `KIT-001_kavli2008_frenkel_intro/_local/models/large-v3` | faster-whisper large-v3 本地 CTranslate2 目录（也可用标准模型名） |
| `BLK_PART` | `p01` | 本条目单讲内部工作名；B 站分 P 为 `PART=2`（`paths.py` 常量） |
| `BLK_DEVICE` / `BLK_COMPUTE` | `cuda` / `float16` | 推理设备、精度；CPU 可设 `BLK_DEVICE=cpu BLK_COMPUTE=int8` |
| `BLK_BATCH` | **2** | batched ASR 大小；6 GB RTX 3060 Laptop 上防 OOM 的设置 |
| `BLK_CHUNK` / `BLK_BEAM` | `1800` / `5` | 可断点分块秒数、beam |
| `BLK_AUDIO` | `_local/media/audio.m4s` | 可选：另指已解码音频 |

## 1. 公开取流（匿名、无 cookie；媒体仅 `_local/`）

```text
python tools/fetch.py --max-height 720      # _local/media/audio.m4s + video.m4s + playurl_summary.json
```

`fetch.py` 先走匿名 view/playurl 公开接口，DASH 选 ≤720p 的 AVC 视频与最高带宽 m4a 音频。运行时顶层 `requests` 可能未安装，脚本回退到运行环境自带的 `pip._vendor.requests`；每个流遍历 `baseUrl` + `backupUrl`，短读/超时可重试，HTTP Range 可续传。2026-12-24 本条目首次实测：view API `page=2 cid=37394317621 duration=7290`；playurl `timelength_ms=7289872`，视频 id 64 AVC 1280×720 429802 bps，音频 id 30280 138370 bps。音频 126.1 MB（13.6 s）、视频 391.7 MB（41.9 s），一次成功。只下载公开可播流，不绕登录/付费墙。

## 2. 抽帧判形态（帧只在 `_local/`）

```text
python tools/grab.py --subdir probe --times 00:00:30 00:01:30 00:03:00 00:08:00 00:15:00 00:25:00 00:35:00 00:45:00 00:55:00 01:05:00 01:15:00 01:25:00 01:35:00 01:45:00 01:55:00 02:00:00
```

PyAV 在指定时刻取原始帧到 `_local/frames/probe/` + manifest。2026-12-24 实际抽出 16 张；值班员目检其中 8 张（00:01:30、00:08:00、00:15:00、00:45:00、01:05:00、01:25:00、01:45:00、02:00:00）确认为实体黑板（多块深色/绿板轮换手写）、无投屏，按规程 24 §1.1 定 `BLK`。板面可辨少量字样包括 “General overview of GLC”“Bun_G = stack of G-bundles on X”、Langlands 哲学/自守形式对应、限制 locus 的分解与 “class of semisimple H-local systems”、“The corresponding Hecke functor is …”、“Convention”、以及 02:00:00 约 $\mathrm{Rep}(G^\vee)^{\mathrm{Ran}}$ 与 $\mathrm{Shv}(\mathrm{Bun}_G)$；只是形态与记号证据，不是逐符号转写。画中自带硬字幕属源画面，不另存/不挪用为底本。

## 3. large-v3 ASR（CUDA float16，`BLK_BATCH=2`，可断点续跑）

```powershell
$env:BLK_BATCH='2'; $env:BLK_CHUNK='1800'; $env:BLK_BEAM='5'
python tools/asr.py
```

- 5 个 1800 s 块（0–1800、1800–3600、3600–5400、5400–7200、7200–7290 s）；每块完成后原子重写 `_local/asr/p01_v3.json/.jsonl/.srt`，中断后按已有最大 `end` 跳过已完成块。
- 2026-12-24 实测：模型加载约 10.9 s；5 块分别约 76/79/84/71/4 s，合计约 5.3 min；原始输出 **212 段、12449 词**，首段 start 0.08 s，末段 end 7276.21 s（片尾约 14 s 为下课致谢后静默）。RTX 3060 Laptop 6 GB（当时已占约 1.4 GB）下 `BLK_BATCH=2` 未见 OOM。
- 原始输出不修订；`initial_prompt` 只是术语提示（几何 Langlands、Satake、Hecke 等），不进入文本。

```text
python tools/segment.py
```

不改任何词、不按标点重切：每条 VAD 段就是一块（`b001`–`b212`）；仅把 1800 s 倍数分块末尾约 1 s 的解码重叠按下一块起点夹紧，原始 `_local/asr` 未动。结果 `_local/work/blocks_raw.json`：212 块，平均约 33.4 s / 59 词。

## 4. 全量英中语料（逐块轻校与翻译，不是机器翻译 API）

```text
python tools/make_groups.py
# 产出 _local/work/translations/group1_in.jsonl ... group8_in.jsonl
# 本次实际：29/26/28/24/27/26/26/26 块，原始词 1564/1578/1587/1557/1564/1587/1561/1451
# 逐块产出 groupN_out.jsonl：{"id","en","zh","confidence","uncertainty"}
python tools/export_corpus.py
```

- `en` 最小必要轻校：保留犹豫、自我修正、问答；规范化数学上标与专名（G∨、IndCoh、QCoh、LocSys、étale、Levi、Harder–Narasimhan、Arinkin、Gaitsgory、Kazhdan、Rozenblyum、Ben-Zvi 等）；拿不准保留原音 + `[?]`。`zh` 逐块简体中文全译，口语破碎处按大意直译并标疑点。校译是语境判断，**不是确定性函数**，重跑工具不会自动重新生成译文；译文不作 A 级依据。
- `export_corpus.py` 强制 212 个 id 恰与原始块一一对应、非空、无重复；发布 `source/BLK-017_en_zh.jsonl`、人读三列 `BLK-017_en_zh.md`、纯中文 `BLK-017_zh.md`、`verification.json`。原始 ASR 的 `en_raw` 与 raw 逐字相同（`check_all.py` 本地在场时复核）。
- 本次实际（以 `source/verification.json` 为准）：212 块；原始 12449 词；轻校英文 12283 词；中文 14623 汉字；confidence high 106 / medium 96 / low 10；`en` 与 `en_raw` 有词面差异 149 块（多为记号与专名规范化，不等于人工审校）。低置信 10 块为 b018、b053、b058、b081、b093、b170、b171、b174、b182、b209，主要为问答重叠、破碎口语或听写不明；b058、b209 无法可靠复原，只保留原音与低置信中文草译，讲记未采用。

## 5. 主题时间轴、术语与元数据

```text
python tools/build_timeline.py    # 16 主题 -> source/timeline.jsonl（0.00–7290.00 s 连续，gist 为自写中文提要）
python tools/build_terms.py       # 105 条 -> source/terms.tsv；核对 74 个复用 ID 在 TERMS.tsv 存在
python tools/make_metadata.py     # 实测计数/哈希 -> source/metadata.json
```

术语表 105 条 = 复用仓内现行 `01_corpus_zh/数语规范/TERMS.tsv` 的 74 个 T 号 + 本条目新增 31 条（只落在 `source/terms.tsv` 并标“本条目新增”，本次**未改**共享表）。个别旧译名（holonomic 作“完整”、abelian 作“Abel”、proper 作“紧合”、lisse 旧译“光滑层”等）在短注说明本讲语境，未改全局行。新增 31 条中 `Ind-affine` 等来自讲者口语转写、标为待核。

## 6. 讲记与自检

```text
cd notes
xelatex -interaction=nonstopmode -halt-on-error main.tex   # 两遍，均 exit 0；本次 16 页
cd ..
python tools/make_metadata.py
python tools/check_all.py         # 六条；写 source/verification.txt；全过才 exit 0
```

已发布 PDF：`notes/BLK-017_几何Langlands概览_中译讲记_v1.pdf`，与 `notes/main.pdf` 同字节；源 `notes/main.tex`。标题“几何 Langlands 概览：三种设定、Hecke 对称与几何 Satake”为整理者据实际内容所拟，**非上传者标题、非讲者官方题名**。正文固定八节：元数据摘要／导读／论证线：本讲的十个枢纽／主题小节（8 个，各有“本节要回答的问题”与“这一节留下的东西”）／讲者留下的问题与明确的不确定处／关键术语与记号／主题时间轴／方法与可信度。全篇 535 个 `\tv{hh:mm:ss}` 宏、224 个不同有效时刻，均在 [0,7290] s 内且每个时刻落在真实 ASR 块区间（多数为块起点，少数为块内取整秒）；B 级未做逐符号公式核对。PDF 版式已用 `latex_look` 实看第 1–2 页元数据、第 5、8 页正文/公式、第 12 页术语表、第 14 页时间轴与第 16 页末页；`main.log` 无 error、无 Overfull、无 Missing character、无 undefined/rerun warning，只有 8 条窄列/长行 Underfull 提示，不影响版心与内容。

`check_all.py` 六条：1) 212 块结构 + `en_raw` 与未改 ASR 逐字一致；2) 英中非空覆盖/汉字比/hanzi≥5/置信与疑点字段；3) 16 段时间轴连续覆盖 0–7290.00 s，每块唯一落入；4) 术语 105 条、复用 74 ID 存在、新增 31 仅条目内；5) 八节结构、8 主题小节问答/收获、535 tv 时间有效、PDF 16 页可抽文且与命名副本同哈希；6) 发布目录无媒体/帧/字幕、`_local` 被 gitignore、工具脚本文本无宿主绝对路径、README 与必需交付文件齐。

## 文件职责

| 文件 | 作用 |
|---|---|
| `paths.py` | 条目/仓库/本地路径、BVID/CID/时长/题名常量（CID 37394317621, SECONDS 7290） |
| `fetch.py` | 匿名公开 DASH → 仅 `_local/media/`；requests 回退与 CDN 重试/续传 |
| `grab.py` | PyAV 按时间取原始帧 → 仅 `_local/frames/` |
| `asr.py` | large-v3 CUDA、batch 2、1800 s 可断点转写 |
| `segment.py` | ASR 原句→212 原始块（仅夹重叠，不改词） |
| `make_groups.py` | 八组均衡本地翻译输入 |
| `export_corpus.py` | 合并校译，校验 212 id，发布三层 JSONL/Markdown/统计 |
| `build_timeline.py` | 16 主题连续时间轴（真实块起始秒） |
| `build_terms.py` | 105 条术语与共享表 ID 复核 |
| `make_metadata.py` | 从成品动态计数、文本哈希生成 `source/metadata.json` |
| `check_all.py` | 六条交付自检，写 `source/verification.txt` |

## 红线

- `_local/`（约 500 MB 的 m4s、帧、ASR/翻译工作副本）不入库；`source/`、`notes/` 不放视频/音频/帧/字幕文件。
- 不给录像加原创授权；B 站公开可播可转写不等于开放许可。对外只有自产中文讲记、整理时间轴、术语、轻校英文/中译及脚本；原片硬字幕声明不采用。
- 不改 `datasets/`、`08_source_code/`、`01_corpus_zh/` 或他人脏改动；质量等级 B（可用待校），未回听、未做 A 级符号核对，不冒充 A 或官方讲义。

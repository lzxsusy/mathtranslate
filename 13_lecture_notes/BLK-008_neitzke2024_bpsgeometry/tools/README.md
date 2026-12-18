# BLK-008 · 复现与校验（Andrew Neitzke, BPS geometry, Les Houches 2024）

环境：Windows 11 / Python 3.12（`numpy`、`PyAV 19.1`、`faster-whisper 1.2.1`、`CTranslate2 4.9.3`、`requests`、`Pillow`）/ XeLaTeX + ctex / `pdfinfo`（poppler）。
所有命令在**本条目目录** `13_lecture_notes/BLK-008_neitzke2024_bpsgeometry/` 下执行；`tools/paths.py` 由脚本自身位置推导仓库根，不含任何本机绝对路径。

## 环境变量

| 变量 | 含义 | 默认 |
|---|---|---|
| `NEITZKE_REPO` | 仓库根 | `tools/../..` 推得 |
| `NEITZKE_WORK` | 本机工作区，全部被 `.gitignore` 排除 | `<条目>/_local` |
| `NEITZKE_MODEL` | faster-whisper large-v3 的 CTranslate2 模型目录 | `<工作区>/models/large-v3`（不存在则让库按 `large-v3` 查找） |
| `NEITZKE_DEVICE` / `NEITZKE_COMPUTE` | 推理设备／精度 | `cuda` / `float16` |
| `NEITZKE_BEAM` / `NEITZKE_CHUNK` | ASR beam / 分段秒数 | `5` / `1800` |

本条目生产时复用已有的 `13_lecture_notes/KIT-001_kavli2008_frenkel_intro/_local/models/large-v3`，把 `NEITZKE_MODEL` 指向该目录即可；**不要再下载一份权重**。模型、视频、音频、原始帧、官方 PDF、未校 ASR 草稿只在 `_local/`，不入库。

## 0. 来源复核（2026-12-18）

- 短链 `https://b23.tv/2gUm88y` → `https://www.bilibili.com/video/BV1L1FxzmEhX?...&p=2`；按整系列取 p1–p4。
- 公开 view API：`https://api.bilibili.com/x/web-interface/view?bvid=BV1L1FxzmEhX`。四 P：p1 cid 35894004711 / 5807 s；p2 35894067762 / 5674 s；p3 35894069801 / 5634 s；p4 35894133136 / 5889 s；合计 23004 s。
- 官方讲义 `https://houches24.github.io/notes/Neitzke.pdf`（18 页，2024-08-16，sha256 `36684d6e3d96016e39251e276f49230e6d409cfcbc6b720f61120a51837d8a41`）；课程页 `https://houches24.github.io/week3.html`（Week 3: 12–16 Aug 2024）。官方 PDF 只存 `_local/ref/`。

## 1. 取流（公开 720p，无登录、无 cookie）

```powershell
python tools/fetch.py --part 1 --audio-only      # 先取音频，供 ASR
python tools/fetch.py --part 1 --max-height 720  # 再取视频（或一次不带 --audio-only）
# 对 2,3,4 重复；或用 p02/p03/p04 作 --part
```

`fetch.py` 调公开 playurl（`fnval=4048`），在无 cookie 下实测可用 1280×720 AVC（id 64，四讲约 350–480 MB）与 AAC 音频（约 65 kbps），按可用画质取最高，不访问付费/登录墙。数据写入 `_local/media/pXX/video.m4s`、`audio.m4s` 及 `playurl_summary.json`；`_local/media/fetch_video.log` 是真实下载日志。

## 2. 抽帧定形态与关键帧实读

```powershell
python tools/probe_frames.py --part p01   # 8 张等分探针帧 + 联系表 -> _local/frames/probe/
```

四讲各 8 张探针帧（时刻见本地 `_local/frames/probe/pXX_manifest.json`，不入库）判为实体黑板：判 **BLK**（当前最大 BLK-007 → 新占 **BLK-008**；不是 VLN）。p02 约自 t≈1:26:40 起为画中画：左侧黑板、右侧软件谱网络动画窗口，不是完整讲义页投屏；仍按 BLK 记，动画段以口述与官方 notes 为准，不据动画猜公式。

```powershell
python tools/grab.py --part p02 --times 5200 5300 5350 5400 5450 5500 5600 5660 --subdir p02_end
python tools/grab.py --part p01 --blocks source/p01/BLK-008_p01_en_zh.jsonl --subdir blocks
```

`grab.py` 取真实解码帧（记录 requested→actual PTS），每个 block 的 `frame` 是代表时刻（块中点，秒）；对完成讲次把该时刻的真实帧抽到 `_local/frames/blocks/pXX/`（p01 115、p02 110、p03 104、p04 113 张）。抽帧与联系表不入库。

## 3. 语音转写（large-v3，四讲串行）

```powershell
$env:NEITZKE_MODEL = '<large-v3 模型目录>'
foreach ($k in 'p01','p02','p03','p04') { python tools/asr.py $k 1800 }
```

- 直接由 PyAV 读公开 DASH 音频 `_local/media/pXX/audio.m4s`；每 1800 s 一块，可断点续跑（读取已有 `_local/asr/pXX/v3.json` 的 `max(end)` 跳过已完成块）。
- faster-whisper **large-v3**，`language=en`、`beam_size=5`、`condition_on_previous_text=False`、VAD 关；`initial_prompt` 只是 BPS geometry 专名/术语表，不含内容提示。
- 实测（RTX 3060 Laptop 6 GB，CUDA float16；模型 3.09 GB 复用既有）：p01 1159 段（4 块 97/103/104/20 s）、p02 1210 段（97/106/107/16 s）、p03 1225 段（112/111/116/13 s）、p04 1187 段（104/110/113/29 s），总计 **4781 段**，约 23 分钟完成。原始 `v3.json`/`v3.srt` 留在 `_local/asr/pXX/`，不改；`_local/asr/run_all.log` 是干净 UTF-8 日志。
- 原始 ASR 的小写、口语重复、误听（Seiberg–Witten→cyborg and Whitman、monodromy→monitor me、Kontsevich–Soibelman→Kinsevich and Soibleman 等）都保留在发布层 `en_raw` 列，不冒充讲稿。

## 4. 切块、分批判定、翻译与对齐

```powershell
foreach ($k in 'p01','p02','p03','p04') { python tools/segment.py --part $k; python tools/make_batches.py --part $k }
```

- `segment.py`：**黑板按长度＋静音切块**，不按标点硬切；保留每个 ASR 段完整，只把相邻段聚合。参数：达到 45 s 且停顿 ≥0.3 s 时切（若停顿不够长则最迟 57 s 切），硬上限 85 s，遇到 ≥4 s 停顿且已 ≥10 s 也可切。尾块若被 Whisper 的结束时间戳推到视频长度之外（p02 末 "Thank you very much." 被标到 5688.54 s，视频 5674 s），只把 `t_end` 夹回真实长度并重算中点，不改文本。
- 实测块数：p01 115、p02 110、p03 104、p04 113；平均 47.8/48.8/52.3/49.4 s。`_local/work/pXX_raw_blocks.jsonl` 是工作底稿。
- `make_batches.py` 按词数四分位把一块讲切成 4 个连续小批 `_local/work/pXX_a..d.jsonl`。每批由负责的译者写 `pXX_x_out.tsv`（表头 `id<TAB>en<TAB>zh`，每块一行：未校 `en_raw` 不在输出里重复；`en` 轻校英文；`zh` 中文）与 `pXX_x_fixes.tsv`（`id<TAB>asr_raw<TAB>corrected<TAB>why`，只收实质误听/术语/公式修正）。TSV 一律 UTF-8 无 BOM、字段内不含 Tab/换行；本生产用 `write` 工具写，不用 shell 重定向。
- 归并：

```powershell
python tools/merge_translation.py --part p01   # source/p01/BLK-008_p01_en_zh.jsonl/.md + fixes.tsv
python tools/align.py --part p01               # 加 section/page/kind/confidence/anchor_note；写 notes_map.md
python tools/grab.py --part p01 --blocks source/p01/BLK-008_p01_en_zh.jsonl --subdir blocks
```

`align.py` 里的分段是编辑判断：按实际内容把块钉到官方 preliminary notes 的节（`page` 取该节**起始页**，不声称逐页对应）；开场、课后问答等 `section/page=null, kind=aside/qa`。第 3 讲末段线缺陷预告属官方第 4 讲 §4.2（p13），如实标 `kind=preview, confidence=medium`，不是 §3。`source/pXX/BLK-008_pXX_notes_map.md` 是每讲的 notes_map。原始与校订、英文与中译、讲记四层在 JSONL 字段 `en_raw`/`en`/`zh` 与正文分开。

## 5. 组装并编译讲记

```powershell
python tools/build_notes.py          # 读 source/metadata.json + 各讲 timeline + notes/lectures/pXX.tex 模板，写 notes/main.tex 与展开的 pXX.tex
python tools/compile_pdf.py --passes 3   # XeLaTeX 三遍；写 notes/main.pdf 与同名成品 PDF 及 _local/work/compile_summary.json
```

- `notes/lectures/pXX.tex` 是各讲正文（八节：元数据摘要、导读、论证线、主题小节、讲者留下的问题、术语与记号、时间轴、方法与可信度）；模板里的 `%%META_TABLE%%`、`%%TIMELINE_TABLE%%` 由 `build_notes.py` 用 `source/metadata.json` 与该讲 `timeline.jsonl` 填；原模板备份在 `_local/work/pXX_notes_template.tex`（gitignore）。修改正文请改模板再跑，或同时改两处。
- 成品：`notes/BLK-008_BPS几何_四讲视频讲记_v1.pdf`（＝`main.pdf` 的字节副本，A4，ctexart，XeLaTeX 三遍）。`compile_pdf.py` 解析 `notes/main.log`：0 error、0 Overfull、0 Missing character、0 undefined 才退出 0；Underfull 仅如实记数（排版松紧提示，不是错误）。
- 视觉复核：用 `latex_look` 渲染 `notes/main.tex` 的页 1、3、末页等，确认封面/元数据表/时间轴/公式与中文无溢出、无缺字。

## 6. 聚合与验收

```powershell
python tools/build_aggregate.py        # source/BLK-008_en_zh.jsonl、source/timeline.jsonl、source/BLK-008_zh_全译.md
python tools/verify_delivery.py --require-complete --write-report   # 真实闸门输出 -> source/verification.txt
```

`verify_delivery.py` 检查：四讲 metadata/cid/时长；每讲块数、唯一 id、原始/校订/中译非空分层、时间范围/有序/frame 在块内/静音缺口 ≤35 s；section/page/kind/confidence 合法且四大节覆盖；timeline 字段/字符串/cite/0→时长连续；notes_map/fixes；每讲八节顺序、主题小节 4–8 且每节有设问/收尾、≥30 个真实时间锚点且都落在转写块内、[p=N] 在官方 1–18 页；terms.tsv 4 列 ≥100 条且所引 TERM 号都在仓内 TERMS；main.tex 完整性、PDF 页数与编译日志 0 error/0 overfull/0 缺字/0 undefined；工具不含本机绝对路径；`_local` 未被 git 跟踪。退出 0 才算通过。

仓库级闸门（在现场根目录跑，不清理别人未提交改动）：

```powershell
python make_stats.py --check
python tools/check_numbers.py
python build_manifest.py
python tools/check_manifest.py
```

本任务 push 流程见仓库 `README`/历史：先 `git fetch atomgit main`，只解自己冲突；`git push atomgit master:main` 与 `git push origin master`，SSH key 由本机 ssh config/命令指定，不写入脚本。

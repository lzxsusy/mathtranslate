# VLN-015 · 复现与校验（Gregory Moore, Gauged WZW, IAS 2026-11-30）

环境：Windows 11 / Python 3.12 / PyAV 19.1 / faster-whisper 1.2.1 / CTranslate2 4.9.3 / NumPy / Pillow / requests / XeLaTeX + ctex（ctexart）/ pdfinfo（poppler）。所有命令在本条目目录 `13_lecture_notes/VLN-015_moore2026_gaugedwzw/` 下执行；`tools/paths.py` 从脚本自身位置推导仓库根与工作区，**不含本机绝对路径**。

## 环境变量

| 变量 | 含义 | 默认 |
|---|---|---|
| `VLN_REPO` | 仓库根 | `tools/../..` 推得 |
| `VLN_WORK` | 本机工作区（媒体、帧、ASR 草稿、论文 PDF） | `<条目>/_local`（gitignore） |
| `VLN_MODEL` | faster-whisper large-v3 的 CTranslate2 模型目录 | `<工作区>/models/large-v3`；不存在则让库按 `large-v3` 查缓存 |
| `VLN_DEVICE` / `VLN_COMPUTE` | 推理设备／精度 | `cuda` / `float16` |
| `VLN_BEAM` / `VLN_CHUNK` | beam / 分块秒数 | `5` / `1800` |

本条目生产时复用仓内既有 `13_lecture_notes/KIT-001_kavli2008_frenkel_intro/_local/models/large-v3`（约 3.1 GB），只把 `VLN_MODEL` 指过去，不重复下载权重。模型、录像、音频、原始帧、幻灯片截图、未校 ASR 都只在 `_local/`；**不入库**。

## 1. 来源核对与取流（2026-12-18）

```powershell
python tools/fetch.py --audio-only     # 先取音轨，供 ASR
python tools/fetch.py --max-height 1080 # 再取公开 1080p AVC 视频
```

- 短链 `https://b23.tv/SYhHf6F` 302 到 `https://www.bilibili.com/video/BV1z9kozDE2T?...p=1`。
- 公开 view：`https://api.bilibili.com/x/web-interface/view?bvid=BV1z9kozDE2T`；单 P，cid `44266816959`，aid `117748088701378`，时长 3563 s，UP 主「热爱数学的小渣渣」，上传 `pubdate=1796693541`（2026-12-08 09:32 Asia/Shanghai）；简介给 `youtube.com/@videosfromIAS/videos`。
- 公开 playurl（fnval=4048，无 cookie）返回 1920×1080 H.264（id 80）与 AAC 44.1 kHz；写入 `_local/media/video.m4s`、`audio.m4s`、`playurl_summary.json`（含实际 view 摘要）。无登录、无绕过付费墙。
- 标题页署 **Gregory Moore / Rutgers / IAS / November 30, 2026**；IAS 视频页 `https://www.ias.edu/video/topological-sector-gauged-wzw-model`。B 站上传日期与录制日期分开记录。

## 2. 形态判定与幻灯片扫描

```powershell
python tools/grab.py 53 427 1425 1959 --subdir probe --crop-slide   # 8 个等距探针可自行选
python tools/scan_slides.py                                         # 默认 1 s / 阈值 2.0
```

- 画面是白色 4:3 投影幻灯片（x=240..1679，y=0..1079）＋右上角讲者小窗（x≥1680）；**幻灯片类 VLN**，不是黑板、不是整屏电子手写。
- `scan_slides.py` 每 1 s 取投屏区 360×270 灰度缩略指纹，相邻平均绝对差 >2 记候选；单场 3563 个采样点得 **284 个候选变化**，含逐步显示（build）、来回翻页及约 00:50:18–00:51:29 误入 PowerPoint 编辑/幻灯片浏览界面的变化。候选帧只写 `_local/frames/slides/`。**284 不是幻灯片页数**；没有公开可下载的对应 deck，报告不声称逐页转写。
- `scan_slides.py` 的 JSON `_local/frames/slides/scan.json` 记录每个候选的时间、diff 与文件名；人工联系表读稳定主题态，摘要与边界见 `source/review_notes.md`。
- `grab.py` 可抽指定时刻原始帧（`--crop-slide` 同时裁 x=240..1679 的幻灯片区），输出只留 `_local/frames/<subdir>/`。

## 3. 语音转写（large-v3）

```powershell
$env:VLN_MODEL = '<large-v3 CTranslate2 模型目录>'
python tools/asr.py 1800
```

- 直接由 PyAV 读 `_local/media/audio.m4s`；每 1800 s 一块，共 2 块，可断点续跑：读已有 `_local/asr/v3.json` 的 max(end) 跳过。实际墙钟约 659 s＋619 s（共享 GPU 环境）。
- faster-whisper 1.2.1 / CTranslate2 4.9.3 / `large-v3` / 英文 / beam 5 / `condition_on_previous_text=False` / VAD 关；`initial_prompt` 仅本讲的 WZW、GKO、Virasoro、Ishibashi、Frobenius 等专名，不是内容提示。
- 实测 **822 段**（第一块 408、第二块 414），7956 词；原始 `_local/asr/v3.json`（start/end/text）与 `v3.srt` 不改；日志 `_local/asr_run.log`。
- 原始输出含大量误听（Wess–Zumino→Vesemino、End(B)→NB、Ostrik→Ostrich、quiche↔Kish、⊗~→tensor tilde 等），只存在于 `en_raw`；见 `source/review_notes.md` §3、§5。

## 4. 切块、轻校英文与中译

```powershell
python tools/segment.py 45 72      # 目标≥45 s且句末，或硬上限72 s
```

- 保持每个 ASR 段完整，不按标点强拆词；得到 `_local/work/blocks_raw.jsonl`（id `b001..b069`, t_start, t_end, frame=中点, en_raw, asr_segments）。实测 69 块，最大块间空档 5.52 s，总跨度从 0.0 到 3558.86 s（页面 3563 s）。
- 发布层的 `source/VLN-015_en_zh.jsonl` 每行额外有 `en`（轻校英文）与 `zh`（中文）；`frame` 为块中点。校译与术语编辑是编辑加工（整理者逐块阅读后写入），不是自动机器翻译；原始 ASR 保留在 `en_raw` 可供审计。`source/VLN-015_en_zh.md` 三列人读版、`source/VLN-015_zh_全译.md` 连续中译稿由同一批行生成。
- 逐条核对或修改时：以 `source/VLN-015_en_zh.jsonl` 的 `en_raw` 为准回原录像，不以轻校/中译冒充原文。

## 5. 编译讲记 PDF

```powershell
cd notes
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

- 成品 `notes/VLN-015_规范WZW模型的拓扑扇区_中译讲记_v1.pdf` 是 `notes/main.pdf` 的字节副本；17 页 A4，ctexart/XeLaTeX 三遍，0 error、0 Overfull、0 Missing character、0 hyperref warning、21 Underfull（仅排版松紧提示）。
- `main.tex` 的 36 行时间轴长表由 `source/timeline.jsonl` 生成后嵌入（生成时对 Unicode 数学符号做了 LaTeX 转义；改时间轴后请重新生成/替换表并重编译）。正文八个主题小节，每节有“本小节要回答的问题／这一节留下的东西”；205 个去重 `\tv{hh:mm:ss}` 真视频锚点，均在 `VLN-015_en_zh.jsonl` 的某块区间内；引文 `quote` 与 `整理者按` 区分。
- 视觉复核（2026-12-18）：`latex_look` 渲染第 1 页封面/元数据、第 3 页导读、第 10 页公式页、第 13 页术语/时间轴起、第 14 页时间轴，确认中文、公式、长表无溢出、无缺字、无乱码。日志、图不入库。

## 6. 配套论文只读核对

- PDF 下载仅到 `_local/ref/arXiv_2608.11308v2.pdf`（37 页；本地另存 pdftotext 文本）；`source/review_notes.md` §4 给出录像/屏幕与论文公式号逐条对照（式 2.31、4.34–4.36、4.39、5.1、5.18、§6）。论文是核对材料，不作为录像逐字稿。
- 论文 arXiv:2608.11308v2，Moore–Rabinovici–Singh，2026-08-11 首次提交、2026-10-06 v2，CERN-TH-2026-153，CC BY 4.0。

## 7. 交付自检

```powershell
python tools/verify_delivery.py --write-report
```

检查：metadata 关键字段；69 块唯一 id、时间有序无重叠、frame 在区间内；三列 `en_raw/en/zh` 非空；ASR 段合计 822；首块 0 s、尾块≥3540 s、块间无 >10 s 空档；时间轴 36 行连续覆盖 0–3563 且 cite/字符串一致；terms 86 条四列、所引 TERM 号都在仓内 `01_corpus_zh/数语规范/TERMS.tsv`；`main.tex` 七节正文＋封面元数据表、8 主题小节（每节有设问/收尾）、205 个去重 `\tv{}` 锚点都落在真实块内、`(*)` 存在、无占位；PDF 17 页、magic/EOF；XeLaTeX 日志 0 error/Overfull/缺字/hyperref warning；工具齐全且无本机绝对路径；`.gitignore` 排除 `_local/`，无 `_local`/缓存被跟踪；必需的 README、source 产物存在。退出 0 才通过。结果写入 `source/verification.txt`。

## 8. 许可与本地文件

- 原始录像/幻灯片仅公开可观看与转写，版权 IAS/讲者，未见开放许可：**不转载**原始媒体或截图。配套论文是 CC BY 4.0，只读，不入库原文 PDF。
- 入库：自写中文讲记与 README、术语、时间轴、校译（带原始 ASR 分层）、脚本；按仓内 A 类口径（代码 MIT、自产文本 CC BY 4.0），引用署名 Gregory Moore 等。
- `_local/`（gitignored）：`media/`、`asr/`、`frames/slides/`、`frames/endcheck/`、`frames/probe/`（如生成）、`ref/arXiv_2608.11308v2.pdf(.txt)`、`work/`。

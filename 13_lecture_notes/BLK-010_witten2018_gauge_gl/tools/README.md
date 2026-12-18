# BLK-010 · 复现与校验

环境：Windows 11／Python 3.12／requests、PyAV、NumPy、Pillow／faster-whisper 1.x、CTranslate2／XeLaTeX（ctex、amsmath、booktabs、enumitem、longtable、hyperref）／Poppler `pdfimages`、`pdfinfo`。所有命令在**本目录**（工程根 `BLK-010_witten2018_gauge_gl/`）执行；脚本不含个人绝对路径。

## 环境变量

| 变量 | 含义 | 默认 |
|---|---|---|
| `VLN_REPO` | 仓库根 | 由 `tools/` 推得 |
| `VLN_WORK` | 本地工作区（gitignored） | `<条目>/_local` |
| `VLN_MODEL` | faster-whisper large-v3 的 CTranslate2 模型目录 | `<工作块>/models/large-v3`，不存在则由库按 `large-v3` 查找 |
| `VLN_DEVICE`／`VLN_COMPUTE` | 转写设备与精度 | `cuda`／`float16` |
| `VLN_BEAM` | beam size | `5` |
| `VLN_THREADS` | CPU 线程（0=库默认） | `0` |

模型权重属 C 类资源，只在本机经 `VLN_MODEL` 指向已有缓存或另行下载，不入库。

## 1. 取官方底本（网络）

```powershell
python tools/fetch.py
```

- `paths.py` 记录官方 PIRSA:18030085 的 MP4 与 PDF 地址。`fetch.py` 先用 HEAD 取期望字节数，再 requests Range 流式下载到 `_local/media/official.mp4`（236,692,052 B）与 `_local/ref/pirsa_18030085.pdf`（7,388,691 B），长传中断会从 `.part` 续；已存在则跳过。`--force` 强制重下，`--pdf-only` 只取 PDF。下载失败会重试最多 12 次，仍失败退出非零。
- 官方录像为 640×360 H.264 广角＋AAC；B 站 `BV1iG41137Sq`（cid 834670842）仅作公开定位，本流水线最终采用官方 PIRSA 音轨与截图。
- 官方 PDF 第 1 页为 PIRSA 题录，第 2–83 页共 82 张嵌入 JPEG。Poppler 解出 1920×1080 原图：

```powershell
pdfimages -f 2 -l 83 -j _local/ref/pirsa_18030085.pdf _local/ref/raw/board
```

产物 `board-000.jpg … board-081.jpg` 仅在 `_local/`；它们不是幻灯片，是黑板自动截图。`pdfimages -list -f 2 -l 83 ...` 可核 1920×1080 与 JPEG 编码。

## 2. 读图（无网络，人工／多模态）

```powershell
# 任选时刻从官方广角录像抽图，仅供对时与低清核读，→ _local/frames/grab/tHHMMSS.jpg
python tools/grab.py 00:20:00 00:50:39 01:04:04

# 高分黑板快照由 pdftoppm 渲染整页（带白边与页脚）供概览：
pdftoppm -f 2 -l 83 -r 144 -jpeg -jpegopt quality=88 _local/ref/pirsa_18030085.pdf _local/ref/snapshots/p
```

`pdfimages` 解出的 `board-NNN.jpg` 是无白边原图，读公式/人名优先用它们；渲染页只用于联系表浏览。快照无时间戳，不能与口述转写逐秒自动对齐；讲记严格区分 `[t=…]` 与“PDF p.N”。本次实际逐张核读 20 张，结果记入 `source/review_notes.md` §3。截图和渲染页均不入库。

## 3. 语音转写（GPU，约 20–25 分钟共享卡；可中断续跑）

```powershell
$env:VLN_MODEL = '<本机 large-v3 CTranslate2 权重目录，包含 model.bin 等>'
$env:PYTHONIOENCODING = 'utf-8'
python tools/asr.py _local/media/official.mp4 _local/asr/v3 1200
```

- 默认读 `official.mp4` 的 AAC 音轨经 PyAV 重采样为 16 kHz 单声道 NumPy；四段各 1200 s（最后约 316 s），每段结束把累计结果写入 `_local/asr/v3.json`、`v3.srt`；已写到的时间点以后自动跳过。
- faster-whisper large-v3、英语、beam 5、VAD 关、`condition_on_previous_text=False`；`initial_prompt` 仅列 Witten、规范场／几何 Langlands 的专名作拼写提示，不喂句子内容。Windows 上自动加入 wheel 自带 cuBLAS/cuDNN DLL 目录。
- GPU 显存紧张时可 `VLN_COMPUTE=int8_float16`；无 CUDA 时 `VLN_DEVICE=cpu`、`VLN_COMPUTE=int8`（慢很多）。本次 four chunks 共 1083 段、原始约 7585 词，末段 3908.62 s；墙钟取决于共享 GPU（本次四段约 462/354/404/47 s）。
- 产物是未校草稿，只留 `_local/asr/`；公开发布的是下面的人工校订层。

## 4. 校订层与公开语料装配

`_local/translate/` 保存两套本地中间件（不入 git）：

- `raw_part{1..4}_final.json`：原始 ASR 合并后按语义归并的 110 组 `{n,t0,t1,raw}`（P1 n=0–30，31 组；P2 n=31–63，33 组；P3 n=64–97，34 组；P4 n=98–109，12 组）。
- `part{1..4}.jsonl`：逐组校订英文 `en` 与中文全译 `zh`，另有原 `t0,t1` 与 `id`。这部分经语言模型翻译并由主控抽查、统一术语（`异体→标准` 的完整记录在 `_local` 笔记）；不是可离线自动重新生成的确定性输出。

装配并校验公开文本：

```powershell
python tools/build_corpus.py
python tools/verify_delivery.py
```

`build_corpus.py` 先按 `raw_part*_final.json` 核每组时间段与 `part*.jsonl` 行数/顺序，再生成 `source/BLK-010_en_zh.jsonl`（110 行）、`source/BLK-010_en_zh.md`、`source/BLK-010_zh_全译.md`；时间段保留两位小数，`frame:null` 表示纯黑板无逐块稳定投影帧。它不调用网络或模型。没有本地校订层时只能校验已入库结果，不能重新机器翻译。

## 5. 编译与成品

在工程根的 `notes/` 下三遍（第一遍写 aux/toc，第二、三遍稳定）：

```powershell
cd notes
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
Copy-Item main.pdf 'BLK-010_规范理论与几何Langlands_中译讲记_v1.pdf'
cd ..
python tools/verify_delivery.py
```

最终：`pdfinfo` 12 页；日志 0 error、0 Overfull、0 Underfull、0 Missing character；自写 `verify_delivery.py` 全 PASS。必须保留带 `BLK-010_` 前缀的成品副本（`.gitignore` 排除 `notes/*.pdf`，只放行 `notes/BLK-010_*.pdf`）；`main.pdf` 与 aux/log/out/toc 属本机中间产物不入库。讲记中文用 `ctexart`＋XeLaTeX，公式行间用 `equation`，表格用 `booktabs/longtable` 并对窄列加 `\raggedright` 防 Underfull。

## 6. 交付自检内容

`verify_delivery.py`（Python 标准库＋调用 `pdfinfo`，几秒完成）：

1. `metadata.json` 关键字段、id=BLK-010、讲者、82 张快照记录；
2. 公开 JSONL ≥110 且实际 110 行，id 连续唯一，时间单调且在 0–3917 s，英文≥20 字符、中文≥10 字符非空，字段含 `t_start,t_end,frame,source_tier`，全片首块从 ≤2 s、末块到 ≥3850 s，相邻间隔无 >25 s（只允许 ASR 的自然静默；本次最大 17.36 s）；
3. `timeline.jsonl` 至少 16 条（本报告实际 17 段），每段正时长、首尾相接且连续覆盖 0–3916 s，title/gist/cite 非空；
4. `terms.tsv` 表头及 ≥40 条（实际 68）、每行四列；PDF 存在 `%PDF-`、`pdfinfo` 页数 ≥12（实际 12）、EOF；`main.tex` 完整、含 BLK-010、无 TODO/FIXME/待补/占位；6 个工具（含 `build_corpus.py`）存在且无 `C:\Users` 等本机绝对路径；`.gitignore` 含 `_local/`；README、工具说明、review_notes、双语 md、中文全译均存在且非空。

自检只验证**自洽与交付完整**，不能替代人工听辨或数学审校；B 级边界见根 README 与 `source/review_notes.md`。

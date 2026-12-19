# VLN-018 工具链

本目录只保留可重跑的探形态、抽帧、转写与交付自检脚本；模型、录像、帧图、ASR 草稿、参考讲义全部落在条目内 `_local/`，不入仓。脚本从自身位置推导路径，无本机绝对路径。

## 环境

- Python 3.12、`av`（PyAV）、`numpy`、`faster-whisper`（CTranslate2）。本次实测 large-v3 在 RTX 3060 Laptop 6 GiB 上以 CUDA float16 运行。
- `VLN_MODEL` 指向本机已有的 faster-whisper large-v3 模型目录；未设置时默认 `_local/models/large-v3`，不存在则交模型名 `large-v3` 给缓存。实测借用相邻条目 `VLN-002_gaitsgory2021_cglff/_local/models/large-v3` 只读加载，没有复制权重或写进正式语料目录。
- `VLN_REPO`、`VLN_WORK`、`VLN_VIDEO` 可覆盖仓库、工作区、视频文件名；`VLN_DEVICE=cpu` 可改 CPU（很慢）。Windows 上 `asr.py` 的 `add_nvidia_dll_dirs()` 把已安装 `nvidia-*/bin` 的 cuBLAS/cuDNN DLL 目录加入进程搜索路径，解决裸环境 `cublas64_12.dll` 找不到的问题。
- PACM 公开录像 `2023.10.17.mp4` 置于 `_local/media/`；只读课程讲义 PDF、pdftotext 文本与参考渲染页置于 `_local/ref/`，均不入仓。

以下命令在条目根目录（`tools/` 上一级）执行。

## 步骤

1. **探形态与容器时长**（只写 `_local/frames/probe/`）：

   ```powershell
   python tools/probe.py
   ```

   实测 H.264 640×360、25 fps、AAC 单声道 32 kHz，容器 4,722.24 s = 01:18:42.2；固定机位实拍实体黑板，无投屏幻灯片。

2. **定时刻抽原帧**（只写 `_local/frames/grab/`）：

   ```powershell
   python tools/grab.py 00:01:00 00:10:00 00:20:00 00:30:00 00:40:00 00:50:00 01:00:00 01:10:00
   ```

3. **ASR**（只写 `_local/asr/l1.json/.srt`）：默认 `l1`、1800 s 分块，逐块落盘，已有完整块自动跳过。

   ```powershell
   $env:VLN_MODEL = '<本机 faster-whisper large-v3 目录>'
   python -u tools/asr.py
   python tools/transcript.py
   ```

   本次 3 块：0–1800、1800–3600、3600–4722.24 s；838 原始段、约 7,492 词，ASR 末段止约 4,710.7 s，之后为收尾。原始 JSON/SRT 与纯文本 transcript 都只在 `_local/asr/`，不发布。正文 ASR 对人名、术语、公式大量误听，只能定位，不能当逐字稿或引文。

4. **人工/模型整理**：只读 `_local/ref/LinChenGLC2023_notes.pdf`（2025-08-08 修订，85 页；`notes_layout.txt` 文本提取、`page21.png`/`refpage-22.png`/`refpage-23.png` 为逐式复核的渲染参考），并核对 `_local/frames/grab/` 的关键帧。官方讲义 §3.1–3.6 对应课堂；§3.7–3.10 比课堂细，未冒充已讲。自撰 `notes/main.tex`、`source/timeline.jsonl`、`source/terms.tsv`；PACM 权利口径下不发布逐字稿/英中对照。

5. **编译两遍**（在 `notes/` 下；中间产物被 `.gitignore` 排除）：

   ```powershell
   xelatex -interaction=nonstopmode -halt-on-error -jobname="VLN-018_讲义导读_v1" main.tex
   xelatex -interaction=nonstopmode -halt-on-error -jobname="VLN-018_讲义导读_v1" main.tex
   ```

   实测两遍 0 error，输出 12 页，无 Overfull / Missing character / undefined reference。

6. **交付自检**（回条目根目录）：

   ```powershell
   python tools/verify_delivery.py
   ```

   应输出 `RESULT: PASS`；检查元数据卡、时间轴、术语对齐、386 个 `\tv{}` 时间锚点、隔离与 PDF/日志证据。

## 产物与边界

| 路径 | 是否入仓 | 说明 |
|---|---|---|
| `notes/main.tex`、`notes/VLN-018_讲义导读_v1.pdf` | 是 | 自撰 12 页中文导读；XeLaTeX 两遍 |
| `source/timeline.jsonl` | 是 | 17 段整数秒首尾连续 0–4722 |
| `source/terms.tsv` | 是 | 36 条；23 条库内既有、13 条仅本条登记待裁定；不改全局表 |
| `tools/*.py`、`tools/README.md` | 是 | 探形态、抽帧、ASR、文本整理、交付自检；无本机绝对路径 |
| `_local/media/`、`_local/frames/`、`_local/asr/`、`_local/ref/` | 否 | 录像、抽帧、ASR 草稿、只读参考；全部命中 `_local/` 忽略规则 |

本流程只读参考、只写本条 `_local/` 与发布目录，不写 `01_corpus_zh/`、`04_playbook/`、`08_source_code/`、`datasets/`，也不改相邻条目或任何正式工程。

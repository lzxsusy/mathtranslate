# VLN-013 工具链

本目录只保留可重跑的探形态、抽帧、转写与定位脚本；模型权重、录像、帧图、ASR 草稿、参考讲义全部落在条目内 `_local/`，不入仓。脚本从自身位置推导路径，无本机绝对路径。

## 环境

- Python 3.12，`av`（PyAV）、`numpy`、`faster-whisper`。large-v3 本次运行环境为 CTranslate2 4.9、CUDA float16。
- `VLN_MODEL` 指向 large-v3 模型目录；未设置时默认使用 `_local/models/large-v3`，若该目录不存在则传给 faster-whisper 的模型名为 `large-v3`（走其缓存）。可用 `VLN_REPO`、`VLN_WORK`、`VLN_VIDEO` 覆盖路径/文件名；`VLN_DEVICE=cpu` 可改 CPU（会显著变慢）。
- PACM 课程公开录像 `2023.9.26.mp4` 置于 `_local/media/`；只读参考讲义置于 `_local/ref/`，均不入仓。

以下命令在条目根目录（`tools/` 上一级）执行。

## 步骤

1. **探形态与容器时长**（只写 `_local/frames/probe/`）：

   ```powershell
   python tools/probe.py
   ```

   实测：H.264 640×360、25 fps、AAC 单声道 32 kHz，容器 5,830.32 s = 01:37:10；固定机位实拍实体黑板，无投屏幻灯片。

2. **定时刻抽原帧**（只写 `_local/frames/grab/`）：

   ```powershell
   python tools/grab.py 00:00:30 00:04:53 00:15:05 00:28:44 00:41:43 00:55:29 01:04:46 01:20:44 01:29:03
   ```

3. **ASR**（只写 `_local/asr/l1.json/.srt`）。默认 `l1`、1800 s 分块，逐块落盘，已有完成块自动跳过：

   ```powershell
   $env:VLN_MODEL = '<本机 large-v3 模型目录>'
   python tools/asr.py
   python tools/asr.py _local/media/2023.9.26.mp4 _local/asr/l1 1800
   python tools/transcript.py
   ```

   本次 4 块：0–1800、1800–3600、3600–5400、5400–5830.3 s；780 段、约 9,192 个原始词。`transcript.py` 仅把本机 JSON 变成定位用带时间戳纯文本，产物仍在 `_local/asr/`。

4. **人工/模型整理**：原始 ASR 对 `stack/sheaf/Grassmannian/Hecke/torsor/twisted product` 等大量误听，**不可当逐字稿或引文**。只用于定位主题；数学定义以关键帧、板书与官方 2025-08-08 修订讲义（只读）互证后，自撰 `notes/main.tex`、`source/timeline.jsonl`、`source/terms.tsv`。PACM 权利口径下不产出或发布逐字稿、英中对照。

5. **编译两遍**（在 `notes/` 下；中间文件被 `.gitignore` 排除）：

   ```powershell
   xelatex -interaction=nonstopmode -halt-on-error -jobname="VLN-013_讲义导读_v1" main.tex
   xelatex -interaction=nonstopmode -halt-on-error -jobname="VLN-013_讲义导读_v1" main.tex
   ```

6. **交付自检**（回条目根目录）：

   ```powershell
   python tools/verify_delivery.py
   ```

## 产物与边界

| 路径 | 是否入仓 | 说明 |
|---|---|---|
| `notes/main.tex`、`notes/VLN-013_讲义导读_v1.pdf` | 是 | 自撰 11 页中文导读；两遍 XeLaTeX |
| `source/timeline.jsonl` | 是 | 17 段，整数秒首尾连续覆盖 0–5830 |
| `source/terms.tsv` | 是 | 36 条；17 条库内既有、19 条仅本条登记待裁定；不改全局表 |
| `tools/*.py`、`tools/README.md` | 是 | 本目录脚本与复现说明 |
| `_local/media/`、`_local/frames/`、`_local/asr/`、`_local/ref/` | 否 | 录像、抽帧、ASR 草稿、只读参考；命中 `_local/` 忽略规则 |

`frames.py` 是模板保留的等距抽帧脚本（可不用）。上述流程只读参考、只写本条 `_local/` 与发布目录，不写入 `01_corpus_zh/`、`04_playbook/`、`08_source_code/`、`datasets/`，也不修改相邻的 VLN-012 或任何 `SY02-33` 工程。

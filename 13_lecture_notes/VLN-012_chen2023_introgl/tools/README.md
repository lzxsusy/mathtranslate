# VLN-012 工具链

本目录只保留可重跑的取声、抽帧、转写与文本整理脚本；模型权重、录像、帧图、ASR 草稿全部落在条目内的 `_local/`，不入仓。脚本从自身位置推导 PATH，不写本机绝对路径。

## 环境

- Python 3.12，`av`（PyAV）、`numpy`、`faster-whisper`（large-v3 运行环境为 CTranslate2 4.9，CUDA float16）。
- 本机如已有 large-v3 目录，将环境变量 `VLN_MODEL` 指向该目录；否则默认使用名称 `large-v3`（由 faster-whisper 的缓存解析）。可选：`VLN_REPO`、`VLN_WORK`、`VLN_VIDEO` 覆盖路径/文件名，`VLN_DEVICE=cpu` 可改 CPU（会显著变慢）。
- PACM 课程公开录像 `2023.9.21.mp4` 置于 `_local/media/`；参考讲义 PDF 只作只读核对，置于 `_local/ref/`。二者均不入仓。

下面的命令在条目根目录（`tools/` 的上一级）执行。

## 步骤

1. **探形态与时长**（只写 `_local/frames/probe/`）：

   ```powershell
   python tools/probe.py
   ```

2. **定时刻抽原帧**（只写 `_local/frames/grab/`；用于板书主题与引文时刻抽核）：

   ```powershell
   python tools/grab.py 00:01:43 00:12:17 00:25:20 00:44:27 00:54:32
   ```

3. **ASR**（只写 `_local/asr/l1.json/.srt`）。默认 `l1`、每块 1800 秒，逐块落盘，已完成的块跳过：

   ```powershell
   $env:VLN_MODEL = '<本机 large-v3 模型目录>'
   python tools/asr.py
   python tools/asr.py _local/media/2023.9.21.mp4 _local/asr/l1 1800
   python tools/transcript.py
   ```

   本讲实测 4600.4 s 分 3 块（0–1800、1800–3600、3600–4600），572 段、约 7048 个原始词。课堂远场录音噪声大；开场约三分钟与课间有幻觉/杂音。ASR 只可用于定位主题、回听核对，不可作为讲者引语，更不对外发布原稿。

4. **人工/模型整理**：依 `_local/ref/` 的两份讲义只读参照，逐段抽帧核对后自撰中文 `notes/main.tex`、`source/timeline.jsonl`、`source/terms.tsv`。PACM 权利口径下不生产或发布逐字稿、英中对照。

5. **编译两遍**（在 `notes/` 下；中间文件已被 `.gitignore` 排除）：

   ```powershell
   xelatex -interaction=nonstopmode -halt-on-error main.tex
   xelatex -interaction=nonstopmode -halt-on-error main.tex
   ```

6. **交付自检**（在条目根目录）：

   ```powershell
   python tools/verify_delivery.py
   ```

## 产物与边界

| 路径 | 是否入仓 | 说明 |
|---|---|---|
| `notes/main.tex`、`notes/VLN-012_讲义导读_v1.pdf` | 是 | 自撰 8 页中文导读，XeLaTeX 两遍 |
| `source/timeline.jsonl` | 是 | 15 段，整数秒首尾连续覆盖 0–4600 |
| `source/terms.tsv` | 是 | 24 条；库内已有只引用，未改动全局术语表 |
| `tools/*.py`、`tools/README.md` | 是 | 本目录脚本与复现说明 |
| `_local/media/`、`_local/frames/`、`_local/asr/`、`_local/ref/` | 否 | 录像、抽帧、ASR 草稿、参考讲义；已被 `_local/` 规则排除 |

`frames.py` 是模板保留的等距抽帧脚本（可不用）；`transcript.py` 只把本机 ASR JSON 变为定位用纯文本，产物在 `_local/asr/`。上述步骤不修改 `01_corpus_zh/`、`04_playbook/`、`08_source_code/`、`datasets/`。

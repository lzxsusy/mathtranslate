# VLN-021 工具链

本目录只保留可重跑的取流、判形态、抽帧、转写与交付自检脚本。模型、录像、帧图、ASR 草稿、参考讲义全部落在条目内 `_local/`（gitignore），不入仓。脚本从自身位置推导路径，不含本机绝对路径。

## 环境

- Python 3.12、`av`（PyAV）、`numpy`、`faster-whisper`（CTranslate2）；取流脚本只用标准库 `urllib.request`。
- 本轮 faster-whisper `large-v3` 在 RTX 3060 Laptop 6 GiB 上以 CUDA float16 运行（4 块，断点续跑）。`VLN_MODEL` 指向本机已有的 faster-whisper `large-v3` 目录；未设置时 `paths.py` 默认 `<条目>/_local/models/large-v3`，若不存在则交模型名 `large-v3` 给缓存。不要把模型权重或实际机器目录写进脚本。
- `VLN_REPO`、`VLN_WORK`、`VLN_VIDEO` 可覆盖仓库根、工作区、录像文件名；`VLN_DEVICE=cpu` 可改 CPU（很慢）。Windows 下 `asr.py` 的 `add_nvidia_dll_dirs()` 把已安装 `nvidia-*/bin` 的 cuBLAS/cuDNN DLL 目录加入进程搜索路径。
- 系统需有 `xelatex`（ctexart 所需中文字体）、`pdfinfo`（交付自检只读 PDF 页数）。
- `fetch.py` 只下载本条目对应的 PACM 公开课程录像 `2023.10.24.mp4` 到 `_local/media/`；支持 HTTP Range 续传，部分文件存在而服务器忽略 Range 时拒绝续写。`VLN_URL` 可覆盖 URL。

以下命令在条目根目录（`tools/` 的上一级）执行。

## 步骤

1. **取流与隔离**：

   ```powershell
   python tools/fetch.py
   ```

   实测 HEAD 200，`Content-Length` 223,899,654 B，ETag `d587006-60899eb6be840`；写入 `_local/media/2023.10.24.mp4`。不入仓。

2. **判形态与容器时长**（只写 `_local/frames/probe/`）：

   ```powershell
   python tools/probe.py
   ```

   实测 H.264 640×360、25 fps、142,805 帧；AAC 单声道 32 kHz；容器 5,712.20 s＝01:35:12.20。抽 8 帧判为固定机位实拍实体黑板、无投屏；PACM 课程页上传第 6 条（日期 2023-10-24），黑板开场题 `Laumon's sheaf / Construction`，对应课程主页 Lecture 7: Laumon's sheaf。

3. **按时刻抽关键帧**（只写 `_local/frames/grab/`）：

   ```powershell
   python tools/grab.py 00:00:10 00:03:30 00:07:30 00:11:30 00:15:30 00:19:30 00:23:30 00:27:30 00:31:30 00:35:30 00:39:30 00:43:30 00:47:30 00:51:30 00:55:30 00:59:30 01:03:30 01:07:30 01:11:30 01:15:30 01:19:30 01:23:30 01:27:30 01:31:30
   ```

   时间可写 `hh:mm:ss` 或秒数，产物名 `tHHMMSS.jpg`。本轮抽读 24 个近四分钟间隔的关键帧，加 8 个探针帧中抽读的 4 个（共 26 个时间点；部分用 2 倍放大，均只在 `_local/`），用于核对板书与段落；发布目录不放任何帧图或截图。

4. **GPU ASR（只落 `_local/asr/`）**：

   ```powershell
   $env:VLN_MODEL = '<本机已有的 faster-whisper large-v3 模型目录>'
   python -u tools/asr.py
   python tools/transcript.py
   ```

   默认 outprefix `_local/asr/l1`、chunk 1800 s、语言 en、beam 5、`condition_on_previous_text=False`。本轮 4 块：0–1800、1800–3600、3600–5400、5400–5712.2 s；1,031 原始段、约 9,096 词，`l1.json/.srt` 与 `l1_transcript.txt` 只供定位。ASR 末段补齐缓冲写到 5,738.06 s，略超容器长度；时间轴与引用一律截至 5,712 s。崩了重跑会按已有 JSON 最大 end 跳过完整块。原始转写误听很多，绝不可当逐字稿发布；PACM 口径下 `source/` 只留时间轴与术语。

5. **人工／模型整理**：以 `_local/frames/grab/` 的关键帧与 `_local/ref/LinChenGLC2023_notes.pdf`（戴文晗记录，2025-08-08 修订，85 页）的第 4 章 §4.1–4.6（印刷 pp.26–29；`notes_layout.txt` 为全册只读文本）互证，自撰 `notes/main.tex`、`source/timeline.jsonl`、`source/terms.tsv`。ASR 只定位哪些时段在讲什么；讲义较新的规范化公式不冒充逐字板书，超出录像口述的提示用“整理者按”。参考 PDF 由条目外只读资料复制到本条目 `_local/ref/`，仍被 gitignore。注意本讲只讲到定义 $L_E$（约 01:24:53）；§4.7–4.11 的局部分解与证明是后续内容，未写成本讲成果。

6. **编译两遍**（在 `notes/` 下；中间产物被 `.gitignore` 排除）：

   ```powershell
   xelatex -interaction=nonstopmode -halt-on-error -jobname="VLN-021_讲义导读_v1" main.tex
   xelatex -interaction=nonstopmode -halt-on-error -jobname="VLN-021_讲义导读_v1" main.tex
   ```

   实测两遍 exit 0；输出 12 页 A4；0 error、0 Overfull、0 Missing character、0 undefined references。Underfull 为断行间距提示，hyperref 对含数学的节标题给书签 Unicode 警告，均不溢出、不缺字。成品 `notes/VLN-021_讲义导读_v1.pdf` 可公开；`main.log/aux` 等不入仓。

7. **交付自检**（回条目根目录）：

   ```powershell
   python tools/verify_delivery.py
   ```

   检查元数据、时间轴 24 段连续 0–5712 且 cite 落段内、术语 36 条（20 库内照录状态、16 新词待裁定）、正文 405 个 `\tv{}` 锚点（301 个去重时刻）、八个主题小节、`_local/` 隔离、工具无本机绝对路径、PDF 页数 12 与 XeLaTeX 日志一致。预期输出 `RESULT: PASS`。

## 产物与边界

| 路径 | 是否入仓 | 说明 |
|---|---|---|
| `notes/main.tex`、`notes/VLN-021_讲义导读_v1.pdf` | 是 | 自撰 12 页中文导读；XeLaTeX 两遍；B 级可用待校 |
| `source/timeline.jsonl` | 是 | 24 段整数秒首尾连续 0–5712，含开场、短休与问答 |
| `source/terms.tsv` | 是 | 36 条；20 条库内既有（状态照录），16 条仅本条登记“新词待裁定”；不改全局表 |
| `tools/*.py`、`tools/README.md` | 是 | 取流、判形态、抽帧、ASR、转录整理、交付自检；无本机绝对路径 |
| `_local/media/`、`_local/frames/`、`_local/asr/`、`_local/ref/` | 否 | 录像、帧图、ASR 草稿、只读讲义；全部命中 `_local/` 忽略规则 |

本流程只读参考、只写本条目 `_local/` 与发布目录，不写 `01_corpus_zh/`、`04_playbook/`、`08_source_code/`、`datasets/`，也不改相邻条目或任何正式工程。权利边界见条目 `README.md`：PACM 仅中文导读、术语、时间轴与带 `[t=hh:mm:ss]` 的短小转述，不出逐字稿／英中对照，不转载录像、帧图或板书截图。

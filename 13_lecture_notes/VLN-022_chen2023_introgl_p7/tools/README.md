# VLN-022 工具链

本目录保留可重跑的取流、判形态、抽帧、转写与交付自检脚本。录像、音频、帧图、ASR 草稿、只读讲义与模型权重全部落在条目内 `_local/`（gitignore），不入仓。脚本从自身位置推导路径，不写死本机绝对路径。

## 环境与约定

- Python 3.12、`av`（PyAV）、`numpy`、`faster-whisper`／`CTranslate2`。取流只用标准库 `urllib.request`。
- `VLN_MODEL` 指向本机已有的 faster-whisper `large-v3` 模型目录；未设置时 `paths.py` 默认 `<条目>/_local/models/large-v3`，若不存在则把模型名 `large-v3` 交给缓存。模型权重（约 3 GB）与它的实际机器目录不入仓，也不写进脚本。本次复用同栏既有的本地 large-v3 权重。
- `VLN_REPO`、`VLN_WORK`、`VLN_VIDEO` 可覆盖仓库根、工作区、录像文件名；`VLN_DEVICE=cpu` 可改 CPU（很慢）。本次 `asr.py` 在 CUDA float16 下顺序分 4 块运行，实测显存峰值约 4.7 GB，在 6 GB 卡上通过（脚本源文件保留了同栏模板的 `VLN_BATCH` 变量，当前整块解码调用不使用它；若换更小显存卡，可进一步缩短分块再试）。Windows 下 `add_nvidia_dll_dirs()` 把已安装 `nvidia-*/bin` 的 cuBLAS/cuDNN DLL 加入搜索路径。
- 系统需 `xelatex`（ctexart 所需中文字体）与 `pdfinfo`（交付自检读页数）。
- `fetch.py` 只下本条目对应的 PACM 公开课程录像 `2023.10.26.mp4`，支持 HTTP Range 续传；服务器忽略 Range 时拒绝续写。`VLN_URL` 可覆盖 URL。

以下命令在条目根目录（`tools/` 的上一级）执行。

## 步骤

1. **取流与隔离（只写 `_local/media/`）**

   ```powershell
   python tools/fetch.py
   ```

   实测 HEAD 200，`Content-Length: 294016309`（294,016,309 B），ETag `"11865535-60899ed35abc0"`，`Last-Modified: Thu, 26 Oct 2023 07:57:43 GMT`，`Accept-Ranges: bytes`。下载完整后本地 SHA-256 为 `61113A8749AF24C47D4E94335E15B0DC47F90D52A6CB33EF577E9B80A3D1250B`。

2. **实测容器规格并抽 8 张探针帧（只写 `_local/frames/probe/`）**

   ```powershell
   python tools/probe.py
   ```

   实测 H.264 640×360、25 fps、157,379 帧；AAC 单声道 32,000 Hz；PyAV 容器时长 6,295.16 s＝01:44:55.16≈104.92 min。抽到 `p00_t00124.jpg` 至 `p07_t05664.jpg` 共 8 张。首帧黑板自题 `Laumon's sheaf II`，右下日期戳 `2023-10-26`；全程固定机位实拍绿色实体黑板、无投屏，判为黑板类。PACM 只做自撰中文导读、术语与时间轴，不出逐字稿。

3. **按时刻抽关键帧（只写 `_local/frames/grab/`）**

   ```powershell
   python tools/grab.py 00:00:10 00:04:10 00:08:10 00:12:10 00:16:10 00:20:10 00:24:10 00:28:10 00:32:10 00:36:10 00:40:10 00:44:10 00:48:10 00:52:10 00:56:10 01:00:10 01:04:10 01:08:10 01:12:10 01:16:10 01:20:10 01:24:10 01:28:10 01:32:10 01:36:10 01:40:10 01:44:10
   python tools/grab.py 00:28:45 00:30:20 00:33:00 01:15:30 01:17:20 01:19:20 01:21:30 01:23:45 01:25:20 01:27:20 01:29:30 01:31:00 01:33:00 01:35:00 01:37:30 01:39:30 01:41:00 01:43:00
   ```

   实际文件名取最近可解码帧的时间戳：第一组 27 张（`t000009.jpg` … `t014409.jpg`），第二组 18 张（`t002844.jpg` … `t014259.jpg`），加 8 张探针共 53 帧。整理时逐张抽读，放大/裁切仅存 `_local/frames/up/`，不入仓。帧用于核对：开场旧定义、局部化引理、分拆轨迹图、局部公式及 twist、$E_x^\lambda$ 的 Specht 实现、Springer/幂零模型证明，以及下半场 $R_{\check G,E}$ 板面。

4. **GPU ASR（只落 `_local/asr/`）**

   ```powershell
   $env:VLN_MODEL = '<本机已有的 faster-whisper large-v3 模型目录>'
   python -u tools/asr.py
   python tools/transcript.py
   ```

   默认 outprefix `_local/asr/l1`、语言 en、beam 5、不条件化上文、chunk 1800 s、faster-whisper large-v3 CUDA float16。本轮四块：0–1800、1800–3600、3600–5400、5400–6295.16 s，墙钟约 106、123、104、47 s；970 原始段、10,245 词，最后段止 6,292.0 s。`l1.json/.srt/_transcript.txt` 只在本地作主题与时间定位，**不发布、不当逐字稿**。远场误听严重（Laumon→Mammoth、Springer→stringer 等）；崩了重跑按已有 JSON 最大 end 跳过完整块。休息期间(约00:51:27–00:58:17)有低语与重复幻觉，不入时间轴讲授内容。

5. **只读核对与自撰**

   `_local/ref/LinChenGLC2023_notes.pdf` 与 `notes_layout.txt` 是从同栏既有条目的只读参考复制到本条目 `_local/ref/` 的副本（gitignore）。其为陈麟讲授、戴文晗记录、2025-08-08 修订的 85 页课程讲义。本条目只读其第 4 章 §4.7–4.11（印刷 pp.30–32）规范局部公式与 Springer 证明；复习部分对照 §4.1–4.6（pp.26–29）。后半场录像的口述展望与修订讲义第 5 章起的 Fourier 塔不是同一叙述，未把后者冒充录像内容；讲述不清处在导读中明确标为展望/不确定性。发布层 `notes/main.tex`、`source/timeline.jsonl`、`source/terms.tsv` 全部为自撰。首现术语先查 `01_corpus_zh/数语规范/TERMS.tsv`；新词只在条目 TSV 登记，不改全局表。

6. **编译两遍（在 `notes/` 下；中间产物由 `.gitignore` 排除）**

   ```powershell
   xelatex -interaction=nonstopmode -halt-on-error -jobname="VLN-022_讲义导读_v1" main.tex
   xelatex -interaction=nonstopmode -halt-on-error -jobname="VLN-022_讲义导读_v1" main.tex
   ```

   两遍 exit 0，输出 14 页 A4。最终日志 0 error、0 Overfull、0 Missing character、0 undefined references；8 条 Underfull 断行间距提示（换行留白，不溢出、不缺字）与 hyperref 对含数学的中文标题书签的 Unicode 提示。成品 `notes/VLN-022_讲义导读_v1.pdf` 可公开；`notes/main.log/.aux/.out` 等不入仓。

7. **交付自检（回条目根目录）**

   ```powershell
   python tools/verify_delivery.py
   ```

   检查 README 元数据、时间轴 24 段连续 0–6295、每条 cite 落段内、术语 40 条（18 条库内照录、22 条新词待裁定）、成稿 374 个 `\tv{}` 锚点（280 个不同时刻，最大 01:44:40）、八个主题小节、`_local/` 隔离、工具无绝对路径、PDF 14 页与 XeLaTeX 日志一致。预期 `RESULT: PASS`。

## 产物与边界

| 路径 | 是否入仓 | 说明 |
|---|---|---|
| `notes/main.tex`、`notes/VLN-022_讲义导读_v1.pdf` | 是 | 自撰 14 页中文导读；XeLaTeX 两遍；B 级可用待校 |
| `source/timeline.jsonl` | 是 | 24 段整数秒首尾连续 0–6295，含开场、短休、问答与下半场展望 |
| `source/terms.tsv` | 是 | 40 条；18 条库内既有（等级/状态照录），22 条本条登记“新词待裁定” |
| `tools/*.py`、`tools/README.md` | 是 | 取流、判形态、抽帧、ASR、本地转写整理、交付自检；无本机绝对路径 |
| `_local/media/`、`_local/frames/`、`_local/asr/`、`_local/ref/`、`_local/*.log` | 否 | 录像、帧图、ASR 草稿、只读讲义与编译日志；命中 `_local/` ignore |

本流程只读参考、只写本条目 `_local/` 与发布目录，不写 `datasets/`、`01_corpus_zh/`、`08_source_code/` 的正式工程或相邻条目。PACM 权利口径：仅中文导读、术语、时间轴与带 `[t=hh:mm:ss]` 的短小转述，不出逐字稿/英中对照，不转载录像、帧图或板书截图。

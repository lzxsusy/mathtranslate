# tools · VLN-006 复现

本讲（PACM `2021.12.12-1.mp4`，系列第 5 讲）的取流、判形态、抽帧与转写脚本。路径由 `paths.py` 统一，
录像、抽帧、ASR、模型只落 `_local/`（gitignore）；脚本里不写本机绝对路径。

## 0 依赖

- Python 3.12，`av`（PyAV 19.0.2）、`faster-whisper` 1.2.1（CTranslate2 4.9）。
- ASR 模型 `large-v3`（CTranslate2 格式，约 2.9 GB）。放在 `_local/models/large-v3`，
  或用 `VLN_MODEL` 指向已有的模型目录（本机复用 `VLN-002_gaitsgory2021_cglff/_local/models/large-v3`，
  不必重下）；两者都没有时按 `large-v3` 走 HuggingFace 缓存。

### 0.1 GPU 转写（2026-12-13 夜班实测）

CTranslate2 走 CUDA 时，`cublas64_12.dll`、`cudnn64_9.dll`、`nvrtc64_120_0.dll` 必须在 `PATH` 里，
否则报 `Library cublas64_12.dll is not found or cannot be loaded`（会静默退回 CPU）：

```bash
SP=<python>/Lib/site-packages/nvidia
export PATH="$SP/cublas/bin:$SP/cudnn/bin:$SP/cuda_nvrtc/bin:$PATH"
export VLN_DEVICE=cuda VLN_COMPUTE=float16
```

本机实测（RTX 3060 6 GB）：float16 约 **21 倍实时**（1800 s 音频 70–100 s）；
CPU int8 只有约 2 倍实时（1800 s 音频约 700–850 s）。一讲 100 分钟的视频，
GPU 转写 4–5 分钟即可跑完。

## 1 取视频

PACM 页面里的直链（页面本身只要求免费观看，不得转载）：

```bash
mkdir -p _local/media
curl -C - -o _local/media/2021.12.12-1.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/Classical_and_geometric_Langlands_over_function_fields/2021.12.12-1.mp4'
```

本文件 174,189,474 字节；`curl -I` 的 `Content-Length` 可先核对。

## 2 判形态与抽帧

```bash
python tools/probe.py      # 时长/分辨率 + 等距 8 帧 -> _local/frames/probe/
python tools/frames.py 24  # 等距 24 帧 -> _local/frames/detail/（读手写公式用）
```

本讲实测 1280×960、25 fps、5,792.4 s（01:36:32），形态为 iPad 电子手写（Notability），
竖版白板，右下角有 Notability 页码 `k/N`。

## 3 转写

```bash
VLN_MODEL=<large-v3 目录> VLN_DEVICE=cuda VLN_COMPUTE=float16 python tools/asr.py
```

产物是 `_local/asr/l5.json` 与 `l5.srt`（vad 断句），**只在本机**；
按 PACM 权利口径不出逐字稿、不发布字幕。转写按 1800 s 分块、每块落盘，可断点续跑：
重跑会从已完成的最后一条 `end` 继续。

## 4 带时间戳的逐行转写（只在本机）

```bash
python tools/transcript.py   # -> _local/asr/l5_transcript.txt，每行 "[hh:mm:ss] 英文"
```

写 `source/timeline.jsonl` 时的时间边界逐条回这个文件核对，不要估。

## 5 从转写到笔记

`notes/main.tex` 与 `source/timeline.jsonl`、`source/terms.tsv` 是据转写与抽帧写的，
不含 ASR 全文；公式以抽帧（`read_image` 看原图）核对为准（见 `README.md`「方法与可信度」）。

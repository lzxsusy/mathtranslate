# tools · VLN-007 复现

本讲（PACM `2025.2.25.mp4`，Gan 2025 两讲之一）的取流、判形态、找换页与转写脚本。路径由 `paths.py` 统一，
录像、抽帧、ASR、模型只落 `_local/`（gitignore）；脚本里不写本机绝对路径。

## 0 依赖

- Python 3.12，`av`（PyAV 19.0.2）、`faster-whisper` 1.2.1（CTranslate2 4.9）。
- ASR 模型 `large-v3`（CTranslate2 格式，约 2.9 GB）。放在 `_local/models/large-v3`，
  或用 `VLN_MODEL` 指向已有的模型目录（本机复用
  `13_lecture_notes/VLN-002_gaitsgory2021_cglff/_local/models/large-v3`，不必重下）；
  两者都没有时按 `large-v3` 走 HuggingFace 缓存。

### 0.1 GPU 转写

CTranslate2 走 CUDA 时，`cublas64_12.dll`、`cudnn64_9.dll`、`nvrtc64_120_0.dll` 必须在 `PATH` 里，
否则会静默退回 CPU（或直接报库找不到）：

```bash
SP=<python>/Lib/site-packages/nvidia
export PATH="$SP/cublas/bin:$SP/cudnn/bin:$SP/cuda_nvrtc/bin:$PATH"
export VLN_DEVICE=cuda VLN_COMPUTE=float16
```

本机实测（RTX 3060 6 GB）：float16 约 **21 倍实时**，3,604 s 的音轨约 4 分钟跑完（3 块 × 约 2 分钟）。

## 1 取视频

PACM 页面里的直链（页面本身只要求免费观看，不得转载）：

```bash
mkdir -p _local/media
curl -C - -o _local/media/2025.2.25.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/The_Langlands_program_for_Classical_Groups/2025.2.25.mp4'
```

本文件 535,553,133 字节；`curl -I` 的 `Content-Length` 可先核对。
第二讲是 `2025.2.27.mp4`（1,191,378,232 字节），另开条目 `VLN-008`。

## 2 判形态与找换页

```bash
python tools/probe.py        # 时长/分辨率 + 等距 8 帧 -> _local/frames/probe/
python tools/slides.py       # 5 s 步长、裁投影区、帧差 -> _local/frames/slides/ + shot 表
python tools/frames.py 24    # 需要看具体一页公式时，等距抽 24 张 -> _local/frames/detail/
```

本讲实测 1920×1080、25 fps、3,604.3 s，形态为**投影幻灯片**：左半屏放映、右半屏讲者现场。
`slides.py` 的裁剪框 `BOX=(8,168,1290,928)` 是给这种「左放映右讲者」布局用的；
换讲座要按画面重设，否则前几分钟会场镜头会被判成大量换页（本讲前 6 分钟即有 60 余个假变化点）。
幻灯片没有稳定的「页」，所以本讲**不逐页转写**（PACM 权利口径），只把变化点当章节定位用。

## 3 转写

```bash
VLN_MODEL=<large-v3 目录> VLN_DEVICE=cuda VLN_COMPUTE=float16 python tools/asr.py
```

产物是 `_local/asr/l1.json` 与 `l1.srt`（vad 断句），**只在本机**；
按 PACM 权利口径不出逐字稿、不发布字幕。转写按 1800 s 分块、每块落盘，可断点续跑：
重跑会从已完成的最后一条 `end` 继续。

`asr.py` 顶部 `HOT` 是本讲的术语提示词（讲者名、经典群、内窥、传递因子、Kottwitz–Shelstad 等）；
换讲座时按讲者与主题改写，比留用别讲的提示词更稳。

## 4 带时间戳的逐行转写（只在本机）

```bash
python tools/transcript.py   # -> _local/asr/l1_transcript.txt，每行 "[hh:mm:ss] 英文"
```

写 `source/timeline.jsonl` 时的时间边界逐条回这个文件核对，不要估。

## 5 从转写到笔记

`notes/main.tex` 与 `source/timeline.jsonl`、`source/terms.tsv` 是据转写与抽帧写的，
不含 ASR 全文；幻灯片上的公式与措辞以抽帧（`read_image` 看原图）核对为准（见 `README.md`「已知局限」）。

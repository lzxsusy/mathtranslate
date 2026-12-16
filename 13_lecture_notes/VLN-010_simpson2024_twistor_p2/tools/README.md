# tools · VLN-010 复现

本讲（PACM `2024.5.30.mp4`，Simpson 2024 陈省身讲座第 2 讲）的取流、判形态、
找换页与转写脚本。路径由 `paths.py` 统一，录像、抽帧、ASR、官方讲义 PDF 只落
`_local/`（gitignore）；脚本里不写本机绝对路径。

## 0 依赖

- Python 3.12，`av`（PyAV 19.0.2）、`faster-whisper` 1.2.1（CTranslate2 4.9）。
- ASR 模型 `large-v3`（CTranslate2 格式，约 2.9 GB）。放在 `_local/models/large-v3`，
  或用 `VLN_MODEL` 指向已有的模型目录（本机复用
  `13_lecture_notes/VLN-002_gaitsgory2021_cglff/_local/models/large-v3`，不必重下）；
  两者都没有时按 `large-v3` 走 HuggingFace 缓存。

### 0.1 GPU 转写

CTranslate2 走 CUDA 时，`cublas64_12.dll`、`cudnn64_9.dll`、`nvrtc64_120_0.dll` 必须在 `PATH` 里：

```bash
SP=<python>/Lib/site-packages/nvidia
export PATH="$SP/cublas/bin:$SP/cudnn/bin:$SP/cuda_nvrtc/bin:$PATH"
export VLN_DEVICE=cuda VLN_COMPUTE=float16
```

本机实测（RTX 3060 6 GB）：float16 约 20–30 倍实时，4,519.5 s 的音轨分 3 块约 5 分钟跑完
（chunk 1/2/3 各 131/128/60 s 墙钟）。

## 1 取视频

PACM 页面里的直链（页面本身只要求免费观看，不得转载）：

```bash
mkdir -p _local/media
curl -C - -o _local/media/2024.5.30.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/Twistor_families_of_connections_Higgs_bundle_calculations_and_applications_to_spectral_varieties_in_the_geometric_Langlands_correspondence/2024.5.30.mp4'
```

本文件 1,166,629,335 字节；`curl -I` 的 `Content-Length` 可先核对。
官方讲义 PDF（仅本机核对用，不入仓；与 VLN-009 共用同一 15 页 PDF）：

```bash
mkdir -p _local/deck
curl -sSL -o _local/deck/ymsc_lecture_notes.pdf \
  'https://ymsc.tsinghua.edu.cn/__local/3/B0/44/140FEC5903C23148D351049D0E6_D0480640_5A5F6.pdf'
```

## 2 判形态与找换页

```bash
python tools/probe.py            # 时长/分辨率 + 等距 8 帧 -> _local/frames/probe/
VLN_BOX=10,35,1340,1035 python tools/slides.py   # 5 s 步长、裁幻灯片区、帧差
python tools/frames.py 24        # 需要看具体一页时，等距抽 24 张 -> _local/frames/detail/
```

本讲实测 1920×1080、25 fps、4,519.5 s，形态为**投影幻灯片**（左放映区，右教室机位），
非电子手写。`slides.py` 的裁剪框默认 `BOX=(16,224,1760,1396)`（VLN-009 的 2400×1600
电子白板），本讲必须用 `VLN_BOX=10,35,1340,1035` 覆盖。
5 s 步长共得 156 个变化点；幻灯片有动画 build，核对公式时按转写时间补抽定点帧
（`_local/grab.py <秒>...`，只落 `_local/`，不入仓）。
按 PACM 权利口径**不逐页转写**，变化点只用于章节定位。

## 3 转写

```bash
VLN_MODEL=<large-v3 目录> VLN_DEVICE=cuda VLN_COMPUTE=float16 python tools/asr.py
```

产物是 `_local/asr/l1.json` 与 `l1.srt`（vad 断句），**只在本机**；
按 PACM 权利口径不出逐字稿、不发布字幕。转写按 1800 s 分块、每块落盘，可断点续跑：
重跑会从已完成的最后一条 `end` 继续。

`asr.py` 顶部 `HOT` 为本讲词表（twistor / harmonic bundle / parabolic / wobbly /
Hitchin / Prym / Donagi–Pantev / Drinfeld / Narasimhan–Ramanan / Kummer 等）。
ASR 仍会把专名写错（Cattani–Kaplan–Schmid、Kashiwara–Kawai、Tjurin、Newstead、
Gaitsgory、Arinkin、Grothendieck–Riemann–Roch），写笔记时按讲义与通行拼写回改。

## 4 带时间戳的逐行转写（只在本机）

```bash
python tools/transcript.py   # -> _local/asr/l1_transcript.txt，每行 "[hh:mm:ss] 英文"
```

写 `source/timeline.jsonl` 时的时间边界逐条回这个文件核对，不要估。

## 5 从转写到笔记

`notes/main.tex` 与 `source/timeline.jsonl`、`source/terms.tsv` 是据转写与幻灯片抽帧写的，
不含 ASR 全文；公式与措辞以抽帧（原图）+ 官方讲义 PDF 双锚点核对为准
（见 `README.md`「已知局限」）。两张示意图为整理者自绘 TikZ，非幻灯片复刻。

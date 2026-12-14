# tools · VLN-004 复现

本讲（PACM `2021.12.7-1.mp4`，第 3 讲）的取流、判形态与转写脚本。路径由 `paths.py` 统一，
录像、抽帧、ASR、模型只落 `_local/`（gitignore）；脚本里不写本机绝对路径。

## 0 依赖

- Python 3.12，`av`（PyAV 19.0.2）、`faster-whisper` 1.2.1（CTranslate2 4.9）。
- ASR 模型 `large-v3`（CTranslate2 格式，约 2.9 GB）。放在 `_local/models/large-v3`，
  或用 `VLN_MODEL` 指向已有的模型目录；两者都没有时按 `large-v3` 走 HuggingFace 缓存。

## 1 取视频

PACM 页面里的直链（页面本身只要求免费观看，不得转载）：

```bash
curl -C - -o _local/media/2021.12.7-1.mp4 \
  'https://archive.ymsc.tsinghua.edu.cn/ftp/talk/Classical_and_geometric_Langlands_over_function_fields/2021.12.7-1.mp4'
```

文件 156,712,214 字节；`curl -I` 的 `Content-Length` 可先核对。该系列第 3、4 讲在同一天
（2021-12-07）录制，文件名分别是 `2021.12.7-1.mp4`、`2021.12.7-2.mp4`。

## 2 判形态

```bash
python tools/probe.py
```

输出时长、分辨率，并等距抽 8 帧到 `_local/frames/probe/`。本讲实测
1280×960、30 fps、4,254.9 s（01:10:54），形态为 iPad 电子手写（Notability），
画面为竖版白板，和 VLN-002/003 同一套环境。

## 3 转写

```bash
# 本机 CPU（GPU 缺 cublas64_12.dll，退回 CPU int8）
VLN_MODEL=<large-v3 目录> VLN_DEVICE=cpu VLN_COMPUTE=int8 VLN_THREADS=16 \
  python tools/asr.py
```

产物是 `_local/asr/l3.json` 与 `l3.srt`（vad 断句）；**只在本机**，
按 PACM 权利口径不出逐字稿、不发布字幕。转写按 1800 s 分块、每块落盘，可断点续跑：
重跑会从已完成的最后一条 `end` 继续。

## 4 从转写到笔记

`notes/main.tex` 与 `source/timeline.jsonl`、`source/terms.tsv` 是据转写与抽帧写的，
不含 ASR 全文；公式以抽帧核对为准（见 `README.md` §6「方法与可信度」）。

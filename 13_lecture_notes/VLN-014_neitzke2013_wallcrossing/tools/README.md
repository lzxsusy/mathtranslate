# VLN-014 · 复现与校验

环境：Windows 11 / Python 3.12 / PyAV 19.1 / faster-whisper 1.2.1 / CTranslate2 4.9 / NumPy / Pillow / XeLaTeX（ctex）。所有命令在**本目录**执行；`paths.py` 由脚本位置推导仓库根，不写死本机路径。

## 环境变量

| 变量 | 含义 | 默认 |
|---|---|---|
| `VLN_REPO` | 仓库根 | `tools/../..` 推得 |
| `VLN_WORK` | 本机工作区，均被 `.gitignore` 排除 | `<条目>/_local` |
| `VLN_MODEL` | large-v3 的 CTranslate2 模型目录 | `<工作区>/models/large-v3`（不存在则让库按 `large-v3` 找缓存） |
| `VLN_DEVICE` / `VLN_COMPUTE` | faster-whisper 设备与精度 | `cuda` / `float16` |

## 1. 取流

```powershell
python tools/fetch.py --cookies path/to/bilibili-cookies.txt
```

`fetch.py` 解析 B 站公开播放 API 并下载分开的 DASH 视频、音频到 `_local/media/video.m4s`、`audio.m4s`。1080p 视频流可能需传入自己浏览器的 Netscape cookies（文件只在本地，不入库；不记录或输出 cookie 内容）。无 cookies 仍可得到音频及较低画质视频；原始档案 TIB AV-Portal DOI `10.5446/17056` 是独立的、明示 CC BY 3.0 的来源。音频仅用公开流即可重跑转写。

## 2. 抽帧与读图

```powershell
python tools/grab.py 00:00:16 00:43:00 00:56:29 01:24:59 01:40:14
python tools/scan_slides.py
```

- `grab.py` 把指定时刻原始帧写到 `_local/frames/grab/`，只供核读，不入库。
- `scan_slides.py` 顺序解码视频，每 2 s 留一张 160×90 灰度指纹，写 `_local/frames/scan/scan_step2.npz`（3829 点，7656 s）。用于定位投影换页；指纹受讲者走动/投影动画扰动，只作检索，不当作自动幻灯片转录。最终核读的帧与结论记录在 `source/review_notes.md`。
- `_local/ref/ihes-wallcrossing-alt.pdf` 是作者网站公开的 2011 年旧版 19 页讲义，仅供交叉核对，不是录像 deck，也不入仓。

## 3. 转写

```powershell
$env:VLN_MODEL = '<本机 large-v3 CTranslate2 模型目录>'
python tools/asr.py
```

- 直接由 PyAV 读 `audio.m4s`（独立 DASH 音轨），5 段各 1800 s，可断点续跑；每段追加到 `_local/asr/v3.json/.srt`。
- faster-whisper large-v3、英文、beam 5、`condition_on_previous_text=False`、VAD 关；`initial_prompt` 只给专名表，帮助拼写，不是内容提示。
- Windows 上 CTranslate2 需要 cuBLAS/cuDNN DLL；`asr.py` 会把当前 Python 环境 `site-packages/nvidia/*/bin` 加到 DLL 搜索路径（wheel 自带即可，无须系统 CUDA）。
- 原始转写只在本机；发布层是经人工整理的中译与校注。同一录像在 TIB 档案页还有一份 medium.en 自动字幕（内部互校用，未入库）。

## 4. 编译讲义

```powershell
cd notes
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

得到 `notes/main.pdf`；定稿副本为同目录 `VLN-014_穿墙现象导论_中译讲记_v1.pdf`。中文用 ctexart（XeLaTeX），公式、长表、超链接均内置。如果改过 `main.tex`，必须重新编译并查看实际渲染页，而不能只看编译退出码。

## 5. 交付自检

```powershell
python tools/verify_delivery.py
```

检查：元数据 JSON、术语/时间轴 JSONL、英中逐块文件的行数/ID/时间单调、中文与英文均非空、PDF 魔数与页数、工具脚本不含个人绝对路径、`_local/` 不入库。该脚本不重跑 Whisper；重跑 ASR 的命令与条件见上。

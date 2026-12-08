# KIT-001 工具链

全部脚本走环境变量，不写死路径：

| 变量 | 默认 |
|---|---|
| `KIT_ROOT` | 本条目目录（`tools/` 的上一级） |
| `KIT_SLUG` | `frenkel1` |
| `KIT_PROG` | `KIT-2008` |
| `KIT_MODEL` | `_local/models/large-v3` |
| `KIT_BATCH` | `4`（6 GB 显存上 8 会 OOM） |

| 脚本 | 作用 | 备注 |
|---|---|---|
| `fetch.py` | 从 KITP 拉讲义 PDF / 音频 / 录像 | 单连接被限速到 ~20 KB/s，脚本用 16 路 HTTP range 并发，实测 210 KB/s |
| `get_model.py` | 从 HF 镜像并发拉 faster-whisper 模型 | `hf-mirror.com` 单流会卡在 768 MB，16 路后几分钟 |
| `pages.py` | PyMuPDF 200 dpi 渲染讲义页 → `_local/pages/pNN.png` | 手写扫描页无文字层，靠看图 |
| `frames.py` | 每 10 s 抽帧算帧差，找换板时刻 | 只用于给 `[t=]` 定位，不作证据 |
| `asr.py` | faster-whisper large-v3 转写（分块 + 断点续跑） | Windows 需 `nvidia-cublas-cu12` / `nvidia-cudnn-cu12`，脚本自动加 DLL 目录 |
| `timeline.py` | 按关键词窗口切 5 个章节、写 `KIT-001_timeline.jsonl` | 时间误差 ±10 s |

顺序：`fetch.py` → `pages.py` → `frames.py` → `asr.py` → `timeline.py` → 写 `notes/main.tex`。
转写只在内部用（`.gitignore` 排除），对外只发布中文笔记与时间轴。

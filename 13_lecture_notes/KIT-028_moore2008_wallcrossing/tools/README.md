# KIT-028 工具链

全部脚本走环境变量，不写死本机路径。

| 变量 | 默认 |
|---|---|
| `KIT_ROOT` | 本条目目录（`tools/` 的上一级） |
| `KIT_MODEL` | `../KIT-001_kavli2008_frenkel_intro/_local/models/large-v3` |
| `KIT_BATCH` | `4`（6 GB 显存，8 会 OOM） |

| 脚本 | 作用 | 备注 |
|---|---|---|
| `fetch.py` | 从 KITP 拉讲义 PDF 与音频 | 本讲 `python fetch.py moore1`；链接读自 `queue/KITP讲座索引.tsv`，16 路 range 并发 |
| `get_model.py` | 从 HF 镜像拉 faster-whisper large-v3 | 模型只在 `_local/`，不入库 |
| `pages.py` | PyMuPDF 200 dpi 渲染讲义页 + 写 `source/pageinfo.json` | 本讲 51 页，纯扫描无文字层 |
| `frames.py` | 每 10 s 抽帧算帧差 | 只用于需要画中板书时定位，本讲正文以讲义页为准 |
| `asr.py` | faster-whisper large-v3 转写（分块、断点续跑） | 写 `source/asr.json` / `asr.srt`；两者在 `.gitignore`，仅内部定位 `[t=]` |
| `timeline.py` | 按编辑定的 11 个节起点汇总 ASR 段数 | 写 `source/KIT-028_timeline.jsonl`；边界见脚本 `SECTIONS` |

## 本讲复跑顺序（在 `tools/` 下）

```text
python fetch.py moore1
python pages.py 200
python asr.py
python timeline.py
```

转写用 GPU（large-v3，float16）；没有显存时不能把 ASR 结果当作已复核。ASR 与 `_local/` 都不入库；
对外只发布中文要点、时间轴、术语与卡片。`notes/main.tex` 用 `xelatex main.tex` 编译三遍，把
`notes/main.pdf` 复制为 `notes/KIT-028_讲义笔记_v1.pdf`。

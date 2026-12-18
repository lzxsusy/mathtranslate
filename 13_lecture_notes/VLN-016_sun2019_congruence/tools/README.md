# tools · VLN-016（VLN）

本条目的全部脚本只使用相对路径与环境变量；`_local/` 已被条目 `.gitignore` 排除，绝不入库。

## 环境

- Python 3.12，`av`（PyAV）、`numpy`、`requests`、`faster-whisper` 1.2.1（CTranslate2）、`pdfinfo`/`pdftotext`（poppler）、XeLaTeX（MiKTeX/TeX Live，ctexart）。
- `ENDO_REPO`：仓库根（默认由 `tools/` 上溯两级推断）。
- `ENDO_WORK`：本机私有工作目录（默认 `<条目>/_local`）。
- `ENDO_MODEL`：faster-whisper `large-v3` 模型目录（默认 `<work>/models/large-v3`）。模型权重不入库。

## 复现顺序（在本条目目录下）

```bash
python tools/fetch.py                         # 公开 B 站 progressive MP4 -> _local/media/p03.mp4
python tools/probe.py                         # 只读抽 5–10 张判形态；图片仅在 _local/frames/probe/
python tools/asr.py                           # large-v3（batched（batch 8，silence VAD 500 ms 切 clips））-> _local/asr/p03_v3.json/.srt/.jsonl
python tools/segment.py 45 72                 # 只切块、不改英文 -> _local/work/blocks_raw.jsonl
python tools/export_corpus.py                 # JSONL -> en_zh.md / zh_全译.md / corrections.tsv / notes_map.tsv
cd notes && xelatex -interaction=nonstopmode -halt-on-error main.tex   # 连续三次
python tools/verify_delivery.py --write-report
```

模型目录示例（POSIX）：`ENDO_MODEL=/path/to/large-v3 python tools/asr.py`；PowerShell：先 `$env:ENDO_MODEL='<large-v3目录>'`。
ASR 默认 batched（batch 8，silence VAD 500 ms 切 clips），分 1200 s 块可断点续跑；`en_raw` 原样保留模型输出，轻校后的 `en` 与 `zh` 是人工/智能体逐块编辑，不重写 `en_raw`。

## 各文件

| 文件 | 作用 |
|---|---|
| `paths.py` | 编号、BV/CID/分 P、时长与本地目录约定（已核实值） |
| `fetch.py` | 只取公开 HTML5 MP4；不登录、不用 cookie、不绕付费墙 |
| `probe.py` | 流信息 + 5–10 张审阅帧（仅本地），**不**用图像识别冒充数学底本 |
| `asr.py` | faster-whisper large-v3；固定术语提示；写 raw JSON/SRT/JSONL |
| `segment.py` | 按句末标点与 45–72 s 包成连续块；`en_raw` 逐字取 ASR 拼接 |
| `export_corpus.py` | 从唯一底稿 JSONL 导出人读版、中文全译、`corrections.tsv`、`notes_map.tsv` |
| `verify_delivery.py` | 结构/时序/口径/PDF 抽取文本闸门；`--write-report` 写 `source/verification.txt` |

## 边界

- 本场为投影幻灯片 + 右侧讲者白板/人像机位（已目检）；幻灯片是关键页依据，官方 PDF 只作整理者核对，不转载原页图。`scan_slides.py` 可选地每 sample 秒做一次指纹变化候选扫描（结果只在 `_local/`）；变化数不是页数。
- ASR 时间戳是模型输出，非人工强制对齐；未逐句回听，**B 级可用待校**，不是 A 级可直接引用的定稿。
- 原录像、截图、原始 ASR 草稿只留在 `_local/`；仓内只放自写笔记、校译、术语、时间轴与脚本。引用讲者原话/公式带时间锚点并署名。

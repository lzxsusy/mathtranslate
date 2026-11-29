# tools —— BLK-002 流水线（六讲共用，无本机绝对路径）

所有脚本都从 `paths.py` 取路径；换机器只设环境变量：

| 变量 | 默认 | 说明 |
| --- | --- | --- |
| `BLK_PART` | `p1` | 分讲号，决定 `source/p<N>/` 与 `_local/had/.../p<N>` |
| `BLK_WORK` | `<BLK-002>/_local` | 视频、音频、抽帧、ASR 模型、翻译批次（gitignore） |
| `BLK_MODEL` | `$BLK_WORK/models/large-v3` | faster-whisper 模型目录 |
| `BLK_BATCH` | `8` | faster-whisper 批大小；6G 显存必须降到 4 |
| `BLK_REPO` | 由本目录位置推导 | 仓库根（`13_lecture_notes/` 的上一层） |

依赖：`av`（PyAV，解码用，本机 19.0.2）、`faster-whisper` 1.2.1 + `ctranslate2`（CUDA 可用则 GPU）。
本机实测（RTX 3060 6G，`large-v3` + `float16`，`BLK_BATCH=4`）：121 分钟音频 5 块共约 12 分钟墙钟。

## 脚本

| 脚本 | 作用 |
| --- | --- |
| `dl_parts.py` | 下载某一分讲的 dash 流（未登录上限 480p），写 `_local/had/{video,audio}/p<N>.m4s` |
| `probe_parts.py` | 打印时长/分辨率，抽 8 帧判形态（黑板/幻灯片），帧只进 `_local` |
| `asr.py` | faster-whisper 分块转写，带断点续跑与显存清理 |
| `fix_asr.py` | 按真制表符纠错表改副本（原 ASR 不动） |
| `make_blocks.py` | 按长度/静音切块（BRIEF 的 60–120 块口径） |
| `align.py` | 块 × {page,section,anchor,kind,cards,confidence}，含末尾致谢切分 |
| `translate_batches.py` | 按 `--per` 切翻译批次 + 写 `PROTOCOL.md`（含冻结术语表） |
| `collect_zh.py` | 收回批次译文，按 id 合并；缺 id 直接报错 |
| `build_deliverables.py` | 生成 `corpus_en.md` / `corpus_en_zh.md` / `cards_hits.jsonl` |
| `gen_notes_map.py` | 生成讲义小节 ↔ 视频块 / 卡片对照 |
| `check_anchors.py` | 逐个 anchor 回讲义 tex grep |
| `check_all.py` | 六条自检（结构/锚点/notes_map/中文残留/卡/开头结尾），任一不过非零退出 |
| `gen_video_links.py` | 把对齐结果压成「卡片 ↔ 视频时间轴」索引（给 `datasets/`） |
| `labels.json` | 讲义 SY02-47 的 label → 编号 → 页 → tex 文件表 |

## 命令（以 p1 为例，逐条可复制）

```bash
cd 13_lecture_notes/BLK-002_raskin2026_hadamard
export BLK_PART=p1 BLK_WORK=$PWD/_local BLK_BATCH=4 BLK_MODEL=/path/to/models/large-v3

# 1 下载 + 判形态（p1 的 cid=36633380661）
python tools/dl_parts.py 1 36633380661
python tools/probe_parts.py 1          # 帧在 _local/had/frames/p1/，判完即可

# 2 ASR（断点续跑：中断后原命令重跑会跳过已完成块）
python tools/asr.py $BLK_WORK/had/audio/p1.m4s $BLK_WORK/had/asr/p1 1800

# 3 纠错：手改 source/p1/BLK-002_p1_fixes.tsv（真 TAB），只写副本
python tools/fix_asr.py $BLK_WORK/had/asr/p1.json source/p1/BLK-002_p1_asr_fixed.json

# 4 切块 + 对齐（align.py 里 SPEC_RANGES 按 ASR 段号手工判定）
python tools/make_blocks.py source/p1/BLK-002_p1_asr_fixed.json source/p1/BLK-002_p1_blocks.jsonl 340
python tools/align.py

# 5 翻译：先切批，再把 batch_NN.json 逐批交给翻译代理，收回 batch_NN.zh.json
python tools/translate_batches.py --per 15
python tools/collect_zh.py

# 6 产出 + 自检
python tools/build_deliverables.py && python tools/gen_notes_map.py && python tools/check_all.py
```

`translate_batches.py` 会写 `_local/had/trans/p<N>/PROTOCOL.md`（翻译规则 + 冻结术语表）；交给代理时让它先读这个文件。

见 `PIPELINE_NOTES.md` 的坑清单，别重复踩。

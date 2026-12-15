# tools —— BLK-003 流水线（可重跑，无本机绝对路径）

所有脚本都从 `paths.py` 取路径；要换机器只设环境变量：

| 变量 | 默认 | 说明 |
| --- | --- | --- |
| `BLK_WORK` | `<BLK-003>/_local` | 视频、音频、抽帧、ASR 模型、翻译批次 |
| `BLK_MODEL` | `$BLK_WORK/models/large-v3` | faster-whisper `large-v3` 模型目录 |
| `BLK_BATCH` | `4` | 6 GB 显存上的 batched ASR batch_size |
| `BLK_PART` | `p01` | 分讲号 `p01`…`p11`（十一讲共用本条目） |
| `BLK_REPO` | 由本目录位置推导 | 仓库根 |

依赖：`av`（PyAV 解码）、`faster-whisper` 1.2.1 + `ctranslate2`（CUDA 可用则 GPU）。
ASR 模型用 `large-v3`；本机实测 RTX 3060 Laptop 6 GB，float16，每 1800 s 音频块约 1–2 分钟墙钟。

## 每讲命令（以 p01 为例，其余只改 `BLK_PART`）

```bash
cd 13_lecture_notes/BLK-003_sheridan2013_hms
export BLK_PART=p01
export BLK_MODEL=<path-to-large-v3>          # 或把模型放进 $BLK_WORK/models/large-v3

# 1 取流：$BLK_WORK/hms/{video,audio}/pXX.m4s（B 站 dash，未登录最高 480p）
python tools/dl_parts.py 01 47512384          # 页码 + cid（在本文件 paths.META）

# 2 判形态：只抽 8–10 张黑板帧到 _local，不入仓
python tools/probe_parts.py 01

# 3 ASR：输出 source/pXX/BLK-003_pXX_asr.jsonl + .srt（原始，不修正）
python tools/asr.py _local/hms/audio/p01.m4s source/p01/BLK-003_p01_asr 1800

# 4 纠错：真制表符表，只写副本
python tools/fix_asr.py source/p01/BLK-003_p01_asr.jsonl source/p01/BLK-003_p01_asr_fixed.json

# 5 切块：target=260 字符，静音 >4 s 或 900 字符上限断开
python tools/make_blocks.py source/p01/BLK-003_p01_asr_fixed.json source/p01/BLK-003_p01_blocks.jsonl 260

# 6 主题小节对齐（无配套讲义，page/anchor=null；已有 zh 会保留）
python tools/align.py

# 7 切翻译批（每批 8 块）+ 协议与冻结术语表
python tools/translate_batches.py --per 8

# 8 子代理翻译：对每个 batch_NN.json 产出 batch_NN.zh.json
# 9 合并译文
python tools/collect_zh.py

# 10 生成交付与自检
python tools/build_deliverables.py
python tools/gen_notes_map.py
python tools/check_all.py
```

## 脚本

| 脚本 | 作用 |
| --- | --- |
| `paths.py` | 路径约定与 11 讲 cid/时长元数据（唯一允许出现路径的地方） |
| `dl_parts.py` | B 站 dash 取流（BV1ss411P7Tx，最高 480p） |
| `probe_parts.py` | 抽 8–10 帧判形态（黑板） |
| `asr.py` | PyAV 解码 + faster-whisper large-v3 分块转写，断点续跑；带 HMS 术语 `initial_prompt` |
| `fix_asr.py` | 按 `source/pXX/BLK-003_pXX_fixes.tsv` 纠错；无真 TAB 直接退出 |
| `make_blocks.py` | 合并相邻 ASR 段成内容块（按长度/静音，不按标点） |
| `align.py` | 按 `sections.json` 把主题小节/kind/confidence/cards 写到每块 |
| `translate_batches.py` | 切批 + 生成 `PROTOCOL.md`（嵌 `source/BLK-003_glossary.tsv` 冻结术语表） |
| `collect_zh.py` | 校验并合并各批译文，条数/id/非空任一不过则不写 |
| `build_deliverables.py` | 生成 `corpus_en.md` / `corpus_en_zh.md` / `cards_hits.jsonl` |
| `gen_notes_map.py` | 生成 `notes_map.md`（主题小节 ↔ 块 / 时间） |
| `check_all.py` | 6 条自检（结构 / 主题小节 / notes_map / 中文残留 / 卡片 / 开头结尾） |
| `extract_note_frames.py` | 按小节中点与 “draw/picture/diagram…” 时刻从本地录像抽候选黑板帧到 `_local/notes_frames/pXX/`（不入仓） |
| `note_template.tex` | 听课笔记 LaTeX 模板（ctexart；`\slq` 引文、`\zm` 整理者按、figure 截图环境） |
| `check_notes.py` | 听课笔记自检：8 节齐全、PDF 可开、≥2 张截图且被引用、`figures.json`、时间锚点 |
| `build_notes_book.py` | 合并 11 篇笔记 PDF 为 `notes/BLK-003_听课笔记_合订本_v1.pdf`（11 讲书签）并写 `notes/README.md` |

## 口径与坑

- **黑板类必须 large 级 ASR**（playbook 24 §1.1）：本课程全程黑板，无讲义页，ASR 是唯一底本。
- **无配套讲义**：`page`/`anchor` 留 null；`section` 指向 `sections.json` 的自建主题大纲，逐讲在 `notes_map.md` 里可审计。
- **`initial_prompt` 带 HMS 术语**：`HOT` 内约 170 个术语/人名，压专名错。
- **切块按长度不按标点**：whisper 几乎不输出句末标点。
- **纠错表 TAB 必须是真的 `\t`**。
- **翻译子代理并发上限 8**：每批 8 块，一讲 7–10 批，分批并发。
- **`_local/` 不入仓**：视频、音频、模型、翻译批次都在这里。

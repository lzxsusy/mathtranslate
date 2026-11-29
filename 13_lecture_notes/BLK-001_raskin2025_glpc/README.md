# BLK-001 · Raskin 2025-07-11 · 射影曲线上的几何 Langlands（第五讲）

> 黑板讲座（无讲义页、无官方字幕）→ 英中对照语料，与 `08_source_code/SY02-47_...讲义` 的 §5.1 / §5.2 逐块对齐。
> 与 `VLN-001` 并列的黑板类（BLK）第一份；提取规程见 `04_playbook/24_视频讲义提取与笔记规范_v1.md` §1.1。

## 元数据卡（§4）

| 字段 | 值 |
| --- | --- |
| `id` | `BLK-001` |
| 题名 | Geometric Langlands for projective curves（第五讲：Whittaker 系数 + 范畴化对应） |
| 讲者/机构 | Sam Raskin / Columbia University |
| 场合 | 数学与交叉学科研究院（B站 UP 主）系列报告 · 2025-07 北京 |
| 日期 | 2025-07-11 |
| 来源 | Bilibili `BV1FrugzBEj2`（cid 30978080835，单 P，无官方字幕） |
| 时长 | 01:24:08（5048.1 s） |
| 讲义规模 | 讲者未投屏；对应讲义 §5.1（8 条）+ §5.2（11 条），共 **89 个内容块**、22 个锚点 |
| 语言 | 音轨 en；语料 en + zh |
| 提取日期 | 2026-11-29 |
| 工具链 | PyAV 19.0.2 解码 / faster-whisper 1.2.1 `large-v3`（CUDA, float16）/ 人工纠错表 + 逐块锚点判定 / 子代理分批翻译 |
| 质量等级 | **B（未核）** —— 见下「质量与升级」 |
| 权利 | 转写、对齐、译文：CC BY 4.0；原视频音轨与画面**不入仓**（`_local/` 已 gitignore） |
| 复核 | 2026-11-29 跑 `tools/check_all.py` 6/6；22 个 anchor 全部在讲义 tex 里 grep 到（100%）；未做 §5① 的公式逐符号抽核 |

## 这份语料覆盖讲义的哪一部分

只有**第五讲**：

- **§5.1 Whittaker 系数**（讲义 p16–17，[`def:whittaker0` 5.1.1 → `thm:coeff-ff` 5.1.7]）——本视频 0:00–35:31，块 0–36，共 37 块；
- **§5.2 范畴化的几何 Langlands 等价**（p17–18，[`ex:ev-loc` 5.2.1 → `rem:concrete` 5.2.11]）——35:31–84:02，块 37–88，共 50 块；
- §4.3 的 `thm:gl-general` 在 55:07–56:37 被回顾式提到（块 57–58），归 section `4.3`、页码 16；
- **§1.1–§4.3 的其余部分本视频没有讲**，`source/BLK-001_notes_map.md` 里逐节写「未讲」。

页码口径：`page` 字段一律用**讲义原文页**（与 `04_playbook/24`、`BRIEF` 同一口径）。讲义 tex 里的 `\srcpage{N}`
比它小 1（`s05-whittaker.tex:7` 写 `\srcpage{15}` 而正文页是 16），这个差 1 已在 `notes_map.md` 里注明，不改讲义。

## 产物

| 文件 | 内容 |
| --- | --- |
| `source/BLK-001_asr.jsonl` | 原始 ASR 段（138 段 / 8285 词，0.7–5042.1 s），**不做任何修正** |
| `source/BLK-001_asr.srt` | 同上，SRT 字幕（原始） |
| `source/BLK-001_fixes.tsv` | 人工纠错表（真制表符，`wrong<TAB>right`，52 条规则命中 94 处） |
| `source/BLK-001_asr_fixed.json` | 纠错后的段（派生，可重跑） |
| `source/BLK-001_blocks.jsonl` | 按长度/静音切成 89 块（t0/t1/segs/en） |
| `source/BLK-001_alignment.jsonl` | **主产物**：89 块 × {id,t0,t1,page,section,anchor,kind,en,zh,cards,confidence} |
| `source/BLK-001_corpus_en.md` | 人读版（英文，带时间戳与锚点） |
| `source/BLK-001_corpus_en_zh.md` | 人读版（英中对照，带时间戳与锚点） |
| `source/BLK-001_notes_map.md` | 讲义 §1–§5 十三个小节 ↔ 视频块 / 卡片 的对照表 |
| `source/BLK-001_cards_hits.jsonl` | 语料里被讲到的 `datasets/raskin_glc` 资料卡（9 / 18 张） |
| `tools/` | 流水线脚本（见 `tools/README.md`，无本机绝对路径） |
| `_local/` | gitignore：视频、音频、抽帧、ASR 模型、翻译批次 |

## 复现

```bash
# 0) 环境：PyAV + faster-whisper；模型放 _local/models/large-v3（或 export BLK_MODEL=...）
export BLK_WORK=$PWD/_local           # 视频/音频/模型/翻译批次都落在这里
python tools/asr.py $BLK_WORK/audio/lec1.m4s $BLK_WORK/asr/lec1 1800
python tools/fix_asr.py $BLK_WORK/asr/lec1.json source/BLK-001_asr_fixed.json
python tools/make_blocks.py source/BLK-001_asr_fixed.json source/BLK-001_blocks.jsonl 260
python tools/align.py                 # 89 块 → anchor/kind/page/cards（已有 zh 会保留）
python tools/translate_batches.py --per 11    # 出 8 批，交子代理翻译
python tools/collect_zh.py                    # 合并回 alignment
python tools/build_deliverables.py            # 重写两个 corpus.md 与 cards_hits
python tools/check_all.py                     # 6 条自检
```

截图式黑板内容没有入仓，也不打算入仓：本讲的产物是**转写 + 时间轴 + 锚点**，不是「逐格取图」。
板书公式只记能看清的部分，看不清的写〔?〕。

## 已知问题

1. ASR 噪声：数学术语靠纠错表 + `initial_prompt` 压制，仍有 10 块标 `confidence: low`。
2. 中文里 `〔?〕` 出现 2 处（块 59、65），都是人名声部听不清。
3. 结尾 88 块的 `t0=5029.74` 是按字符比例切分「Thanks so much」得到的**近似值（±1 s）**。
4. 讲者在 0:5x 附近把 5.1.2（G_m）与 5.1.3（PGL_2）的**说话顺序与讲义顺序相反**，本语料按实际说话顺序挂着，未按讲义重排。
5. 18 张卡里只有 9 张与本视频相关，其余 9 张属未讲的 §1–§4，未计入 `cards_hits`。

## 质量与升级

当前 **B**。升 **A** 需要：① 抽核 ≥30 处公式与板书/讲义逐符号一致；② 时间轴随机 5 处与画面吻合；
③ 术语与 `01_corpus_zh` 数语规范对齐。黑板类额外要求：板书公式每处都在 `corpus_en.md` 里标了「板书」来源。
升级后改本文件的「质量等级」与「复核」两行，编号不变。

## 版权

讲者 Sam Raskin（Columbia），笔记作者 Lin Chen；讲义译本见 `08_source_code/SY02-47_.../`。
本目录只含**转写、对齐、译文**（整理者自产，CC BY 4.0），不含视频、音频、画面帧。

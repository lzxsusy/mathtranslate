# BLK-004 · Nekrasov Pre-Strings 2026 · Supersymmetric Gauge Theories, Localization, and Gauge Origami（五讲）

> 黑板讲座（无讲义页、无官方字幕）→ 英中对照语料 + 五讲中文导读笔记。
> 与 `BLK-002`、`BLK-003` 同一生产线：`13_lecture_notes/README.md` 与
> `04_playbook/24_视频讲义提取与笔记规范_v1.md` §1.1（黑板类）。

## 元数据卡（系列级）

| 字段 | 值 |
| --- | --- |
| `id` | BLK-004 |
| 题名 | Supersymmetric Gauge Theories, Localization, and Gauge Origami（Pre-Strings 2026 迷你课程，共 5 讲） |
| 讲者/机构 | Nikita Nekrasov（Bilibili 页面未注明机构；上传方「数学与交叉学科研究院」） |
| 场合 | Pre-Strings 2026（Bilibili 合集 8443525，正片 26 P 中的 5 讲） |
| 日期 | 2026-06-27 至 2026-07-01 |
| 来源 | Bilibili：`BV1i47s6CELn` / `BV14XTM6sEgp` / `BV15AKQ69Ei8` / `BV1x6TF6hEMb` / `BV1hDTv66Eem`（无官方字幕；未登录最多 480p） |
| 总时长 | 8 小时 32 分 40 秒（30760 s） |
| 分讲 | 1/5 6087 s ｜ 2/5 6552 s ｜ 3/5 6302 s ｜ 4/5 6038 s ｜ 5/5 5781 s |
| 语言 | 音轨 en；语料 en + zh |
| 提取日期 | 2026-12-15 |
| 工具链 | PyAV 19.0.2 解码 / faster-whisper `large-v3`（CUDA, float16, 1800 s 分块）/ 人工纠错表 + 逐块锚点判定 / 子代理分批翻译 / 每 240 s 联络表 + 抽帧读板书 |
| 质量等级 | **B（未核）**：流水线跑通、抽帧读过板书、未逐条回放录像 |
| 权利 | 转写、对齐、译文、笔记：CC BY 4.0；原视频、音轨、抽帧**不入仓**（`_local/` 已 gitignore） |

## 分讲进度

| 分讲 | 日期 | 时长 | 视频 cid | 状态 | 产物 |
| --- | --- | ---: | --- | --- | --- |
| 1/5 | 2026-06-27 | 01:41:27 | 39456080846 | **完成**（B 级，124 块） | [`source/p01/`](source/p01/) · [`notes/p01_lecture_note.md`](notes/p01_lecture_note.md) |
| 2/5 | 2026-06-28 | 01:49:12 | 39474758097 | **完成**（B 级，114 块） | [`source/p02/`](source/p02/) · [`notes/p02_lecture_note.md`](notes/p02_lecture_note.md) |
| 3/5 | 2026-06-29 | 01:45:02 | 39507330705 | **完成**（B 级，120 块） | [`source/p03/`](source/p03/) · [`notes/p03_lecture_note.md`](notes/p03_lecture_note.md) |
| 4/5 | 2026-06-30 | 01:40:38 | 39531119807 | **完成**（B 级，114 块） | [`source/p04/`](source/p04/) · [`notes/p04_lecture_note.md`](notes/p04_lecture_note.md) |
| 5/5 | 2026-07-01 | 01:36:21 | 39559890939 | **完成**（B 级，123 块） | [`source/p05/`](source/p05/) · [`notes/p05_lecture_note.md`](notes/p05_lecture_note.md) |

系列总览：[`notes/BLK-004_系列总览.md`](notes/BLK-004_系列总览.md)；五讲合订：
[`notes/BLK-004_五讲笔记合集.md`](notes/BLK-004_五讲笔记合集.md)。术语表 [`source/BLK-004_glossary.tsv`](source/BLK-004_glossary.tsv)（181 条），
参考文献 [`source/BLK-004_references.md`](source/BLK-004_references.md)（37 条，含存疑 6 条）。

## 各讲规模与质量

| 分讲 | ASR 段 | 纠错条数 | 块 | 均块长 | 英文词 | 中文块字符 | 小节 | 笔记汉字 | 自检 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| p01 | 157 | 56 | 124 | 47.4 s | 9316 | 17456 | 8 | 7314 | 6/6 |
| p02 | 148 | 76 | 114 | 51.4 s | 9217 | 16125 | 8 | 5353 | 6/6 |
| p03 | 167 | 75 | 120 | 51.1 s | 9725 | 17198 | 8 | 8787 | 6/6 |
| p04 | 155 | 60 | 114 | 51.0 s | 9089 | 16546 | 8 | 6239 | 6/6 |
| p05 | 156 | 120 | 123 | 45.9 s | 8924 | 17271 | 8 | 8108 | 6/6 |
| **合计** | **783** | **387** | **595** | — | **46271** | **84596** | **40** | **35801** | **30/30** |

每讲 `source/pNN/` 必有的产物：`*_asr.jsonl`（原始，不修正）、`*_asr.srt`、`*_fixes.tsv`（真 TAB）、
`*_asr_fixed.json`、`*_blocks.jsonl`、`*_sections.json`、`*_alignment.jsonl`、`*_notes_map.md`、
`*_corpus_en.md`、`*_corpus_en_zh.md`、`*_cards_hits.jsonl`（本课程无资料卡，空文件）。

## 内容主线（五讲）

1. **p01（06-27）** 总纲：为什么学规范理论（禁闭/质量缺口）→ 超对称作为计算工具与 Q 上同调 → 4d N=2 箭图理论的三种来源（拉氏量、局部 CY 几何工程、C²/Γ 上 D3-膜）→ N=2 超代数、拓扑扭曲、扭曲场表与 Q 恰当拉氏量。
2. **p02（06-28）** 扭理论的形式机器：主丛联络/曲率/示性类 → 场-方程-对称性的一般积分范式 → Q 恰当作用量作为 Euler 类 Mathai–Quillen 代表元 → e₀→0 局域化到反对称瞬子模空间、Atiyah–Hitchin–Singer 复形与费米零模。
3. **p03（06-29）** 瞬子模空间：反自对偶方程、超凯勒商、ADHM 四元组与 U(K) 商、瞬子数与扭量球 → 单圈行列式与重整化标度 → 等变微分形式/等变上同调 → Uhlenbeck 与 Gieseker–Nakajima 紧化、稳定性形变。
4. **p04（06-30）** 等变局域化机器：Duistermaat–Heckman / Atiyah–Bott → N 元 Young 图作为扩大环面下的不动点 → 切空间特征标与 plethystic 指数、Nekrasov 瞬子配分函数 → 内容函数、S±、Barnes 双 Gamma 与 BPS/CFT → 等变形变 Q、Y(x) 与量子 Seiberg–Witten 曲线。
5. **p05（07-01）** 高维与规范折纸：Spin(8) 扭转紧化得到 CY 五维流形 Z_ε 与 D5-膜 → Ω-形变 N=2* 的配分函数与纯 SYM 极限 → qq-character 作为相交膜上秩 1 瞬子求和 → 多组相交 D5-膜＝规范折纸 → ADE 轨道、BPS/CFT 与 BPZ/KZ/KZB、问答。

## 已知问题（写进各块 `confidence` 与笔记「方法与可信度」）

1. **黑板无讲义页**：`page`/`anchor` 一律为 null（playbook 24 §1.1）；`section` 指向由转写内容切出的主题大纲，`notes_map.md` 是块↔节对照。
2. **未登录 480p**：板书公式分辨率有限；主讲人字迹与反光使部分公式只能按口述确认或标 `〔?〕`，笔记中的公式须回原视频核对（B 级）。
3. **ASR 专名错误**：large-v3 加 100+ 术语 `initial_prompt`，仍残留个别术语/人名误听；每讲用 56–120 条纠错规则清洗，原始转写保留可审计。
4. **p02 尾部约 8 分钟静音**：有效语音至 01:41:19，之后为无声画面；`check_all` 首尾覆盖阈值按 600 s 容差。
5. **p05 纠错条数 120**：多为板书缩写/人名的一致写法归一；`〔?〕` 表示 ASR 或板书无法确认，不臆造。
6. **翻译为子代理产出**：逐块对照、术语按冻结表，但未经人类逐条认证，属 **dev 级**；引用前回英文原文与时间戳。

## 复现

见 [`tools/README.md`](tools/README.md)。单讲标准命令链：
`dl_parts.py → asr.py → fix_asr.py → make_blocks.py → align.py → translate_batches.py → collect_zh.py → gen_notes_map.py → build_deliverables.py → check_all.py`。
转写、录像、音轨、抽帧、模型权重只在 `_local/`（已 gitignore），不入仓。

## 引用

> Nekrasov, N. *Supersymmetric Gauge Theories, Localization, and Gauge Origami*（Pre-Strings 2026，5 讲，Bilibili 合集 8443525）。整理笔记与英中对照语料：本仓 BLK-004（转录自公开视频，B 级未核）。

# BLK-007 · Ben-Zvi INI 2022 · The Langlands Program as Electric-Magnetic Duality（四讲）

> **类型**：`video-notes`（黑板讲座，无官方分页讲义、无官方字幕）→ 英中对照语料 + 四讲中文导读笔记。
> **状态**：`notes/` 与 `source/` 已交付；每讲 8 个主题小节、4 张关键帧图；`check_all.py` 四讲均 6/6。
> **质量等级**：**B（未核）**——全片转写 + 纠错 + 逐块翻译 + 抽帧核对；未逐条回放录像。
> **整理日期**：2026-12-16。
> **规范**：`13_lecture_notes/README.md`、`04_playbook/24_视频讲义提取与笔记规范_v1.md` §1.1（黑板类）；与 BLK-004/005 同一工具链，并按用户要求在笔记中插入少量关键帧图。

## 元数据卡（系列级）

| 字段 | 值 |
| --- | --- |
| `id` | BLK-007 |
| 题名 | The Langlands Program as Electric-Magnetic Duality（4 讲） |
| 讲者/机构 | David Ben-Zvi（University of Texas at Austin） |
| 场合 | Isaac Newton Institute（Cambridge）工作坊 **NC2W01** *Making the bridge: Exploring new connections between number theory and physics*（2022-08-01 至 08-05） |
| 日期 | 1/4：2022-08-01 16:00–17:00；2/4：2022-08-02 14:30–15:30；3/4：2022-08-04 11:15–12:15；4/4：2022-08-05 11:15–12:15（均为英国时间） |
| 来源 | Bilibili 转载（上传者「能攻智人」）：`BV1Ng411k7Ux` / `BV1Yg411y7mx` / `BV1DY4y1F7Zu` / `BV18U4y1e78w`；官方 YouTube：`hWjIGAiSmjU` / `1-BPvyDx8lA` / `e1tOtjtcPZM` / `z2wY5fl9QFE`；INI 讲页面 36504 / 36509 / 36517 / 36523 |
| 总时长 | **04:32:34**（16,354 s） |
| 分讲 | 1/4 3809 s（01:03:29）｜2/4 3797 s（01:03:17）｜3/4 4208 s（01:10:08）｜4/4 4540 s（01:15:40） |
| 语言 | 音轨 en；转写与对照为 en + zh；导读中文 |
| 形态 | 黑板；Bilibili 未登录 480p（852×480）；每 60 s 抽帧 + 定点帧核对 |
| 提取日期 | 2026-12-16 |
| 工具链 | PyAV 19.0.2 解码 / faster-whisper `large-v3`（CUDA，float16，1800 s 分块，受并行任务影响本次用 batch=2）/ 人工纠错表（共 236 条）/ 逐块关节文本对齐 / 人工抽帧 (每 60 s) + 定点帧读板书 / 少量 Ben-Zvi–Van Dyke 学期笔记交叉核对 |
| 伴行材料 | Ben-Zvi–Van Dyke, *Between electric-magnetic duality and the Langlands program*（学期课程笔记，2021）；**不是** 2022 这四讲的逐字稿，也未用作 `page`/`anchor` |
| 质量等级 | **B（未核）**：流水线跑通、抽帧读过板书、未逐条回放录像 |
| 权利 | 讲者观点与板书内容归讲者。自撰导读/术语/时间轴/脚本：CC BY 4.0；转写、译文、对照语料为 L2 语料：不代原作者授权，也不另设限制，权利人要求即撤。录像、音轨、全部抽帧只在本机 `_local/`（`gitignore`）。按用户 2026-12-16 指示，`notes/figures/` 每讲保留 2–4 张关键帧并在笔记中注明 `[t=]`；如权利人要求撤下即删。 |

## 分讲进度

| 分讲 | 日期 | 时长 | 视频 cid | 状态 | 产物 |
| --- | --- | ---: | --- | --- | --- |
| 1/4 | 2022-08-01 | 01:03:29 | 798818681 | **完成**（B 级，117 块，8 节，4 图） | [`source/p01/`](source/p01/) · [`notes/p01_lecture_note.md`](notes/p01_lecture_note.md) |
| 2/4 | 2022-08-02 | 01:03:17 | 798820309 | **完成**（B 级，122 块，8 节，4 图） | [`source/p02/`](source/p02/) · [`notes/p02_lecture_note.md`](notes/p02_lecture_note.md) |
| 3/4 | 2022-08-04 | 01:10:08 | 798820950 | **完成**（B 级，134 块，8 节，4 图） | [`source/p03/`](source/p03/) · [`notes/p03_lecture_note.md`](notes/p03_lecture_note.md) |
| 4/4 | 2022-08-05 | 01:15:40 | 798821474 | **完成**（B 级，137 块，8 节，4 图） | [`source/p04/`](source/p04/) · [`notes/p04_lecture_note.md`](notes/p04_lecture_note.md) |

系列总览：[`notes/BLK-007_系列总览.md`](notes/BLK-007_系列总览.md)；四讲合订：[`notes/BLK-007_四讲笔记合集.md`](notes/BLK-007_四讲笔记合集.md)。术语表 [`source/BLK-007_glossary.tsv`](source/BLK-007_glossary.tsv)（235 条）；参考文献 [`source/BLK-007_references.md`](source/BLK-007_references.md)。

## 各讲规模与质量

| 分讲 | ASR 段 | 纠错条数 | 块 | 均块长 | 英文词 | 中文块字符 | 小节 | 笔记汉字 | 图片 | 自检 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| p01 | 128 | 47 | 117 | 31.9 s | 9786 | 17266 | 8 | 7987 | 4 | 6/6 |
| p02 | 127 | 45 | 122 | 30.7 s | 9996 | 17762 | 8 | 7334 | 4 | 6/6 |
| p03 | 140 | 74 | 134 | 30.7 s | 10940 | 19925 | 8 | 7984 | 4 | 6/6 |
| p04 | 153 | 70 | 137 | 32.3 s | 10644 | 19298 | 8 | 7847 | 4 | 6/6 |
| **合计** | **548** | **236** | **510** | **31.4 s** | **41366** | **74251** | **32** | **31152** | **16** | **24/24** |

每讲 `source/pNN/` 的固定产物：`BLK-007_pNN_asr.jsonl`（原始，不修正）、`*_asr.srt`、`*_fixes.tsv`（真 TAB）、
`*_asr_fixed.json`、`*_blocks.jsonl`、`*_sections.json`、`*_alignment.jsonl`、`*_notes_map.md`、
`*_corpus_en.md`、`*_corpus_en_zh.md`、`*_cards_hits.jsonl`（本课程无资料卡，空文件）。
合并语料：[`source/BLK-007_all_en_zh.jsonl`](source/BLK-007_all_en_zh.jsonl)（510 行），
统计：[`source/BLK-007_stats.json`](source/BLK-007_stats.json)。

## 内容主线（四讲）

1. **p01（08-01）建立图景**：把 Langlands 纲领读成四维 $N=4$ 超对称 Yang–Mills 的电磁对偶（Kapustin–Witten）；从自守形式的量子力学版本、Hecke 算子、Satake 同构到 Galois/谱侧，提出 $A_G\simeq B_{G^\vee}$ 的“算术 TQFT”图景。末尾给出全系列路线：按**缺陷的维数 0、1、2、3**读 Langlands。
2. **p02（08-02）准备工具**：TQFT 公理、缺陷与态—算子对应；**算术拓扑词典**（数域 ↔ 三维流形、素数 ↔ 结；Mazur–Morishita–Kapranov–Reznikov–Kim）；函数域情形；用圆群上的 Maxwell 理论演示量子电磁对偶与 A/B 扭化。
3. **p03（08-04）缺陷字典**：几何 Langlands = Hitchin 模空间上的镜像对称；局部 Langlands 的阿代尔语言；零维、一维、二维缺陷分别对应 Coulomb 分支/局部算子、Hecke/'t Hooft/Wilson 圈、水平结构与分歧。
4. **p04（08-05）相对 Langlands 与边界条件**：余维一（三维）缺陷/界面 = Langlands 函子性；BZSV 图景把相对 Langlands 写成“带边界条件的 Langlands 纲领”：Hamilton $G$-空间 $M$ 经自守量子化给出 $P_M$（周期），对偶的 $M^\vee$ 给出 $L_{M^\vee}$（L 函数特殊值）；例子包括常项、Hecke 周期、GGP、Riemann–Tate、theta 对应与超球簇。

## 给 AI 训练 / 检索的用法

- **逐块英中平行语料**：`source/BLK-007_all_en_zh.jsonl`，每行一个块，字段含 `id`、`lecture`、`section`、`section_title`、`t0`、`t1`、`en`、`zh`、`confidence`。可用于对齐、翻译、检索增强；时间戳可回原视频。
- **逐讲关节语料**：`source/pNN/BLK-007_pNN_alignment.jsonl`（字段与上面一致，另有 `page`/`anchor`，本系列均为 `null`）。
- **长文中文讲解**：`notes/pNN_lecture_note.md`（每讲约 7–8 千汉字）；`notes/BLK-007_四讲笔记合集.md` 可按课程读。
- **术语约束**：`source/BLK-007_glossary.tsv`（235 条，三列：英文 / 中文 / 说明）。
- **图像**：`notes/figures/pNN_fig*.jpg` 仅作笔记插图（16 张）；不是 OCR/转写来源，不能替代原文。

## 已知问题

1. **黑板无官方讲义、无官方字幕**：`page`/`anchor` 按黑板类口径留空；`section` 是我们自己按转写切出的主题大纲。伴行笔记 Van Dyke 只核对术语与公式，未把它的章节号当录像页锚点。
2. **ASR 专名/术语错字**：四讲共 236 条纠错（47/45/74/70），只改专名、术语、数学词；原始 ASR 留存可审计。p03 已对残误做短窗复听并补入 11 条（如 `periodic points`→`p-adic points`、`sum manifold`→`submanifold`、`conformal filter`→`conformal field theory`、`churn class`→`Chern class`）。仍有可能误听（例如 p01 的`Beilinson–Drinfeld`、`B_G` 与 `B_{G^\vee}`、虚二次域“正数平方根”；p03 的 `model group`、`where DC is`；p04 的`Gan`/`Guyot` 等），已在各讲的 `〔?〕` 或“方法与可信度”中标出。
3. **480p 转载版**：Bilibili 未登录最高 480p；板书分辨率有限，部分公式只能按口述/伴行笔记确认。原视频、音轨、全部抽帧在 `_local/`，不入仓。
4. **B 站音频相位问题**：本系列下载的 DASH 音频左右声道近似反相（L/R 相关系数约 −0.98），直接 mono 下混会把语音抵消。`tools/asr.py` 的 `load_audio` 已改为取较响的单个声道；这是本条目与 BLK-004/005 的一个实现差异，不影响已生成转写。
5. **2022 讲座 vs 2024 论文**：讲者当时提到的与 Sakellaridis–Venkatesh 的合作后来在 *Relative Langlands Duality*（arXiv:2409.04677，2024）成文；只能作为后续成果与术语核对，不能冒充讲座当时的讲义。
6. **图片例外**：仓库 `13_lecture_notes` 既有红线不发布录像/页面图；本条目按用户 2026-12-16 的明确要求，仅把每讲 2–4 张关键帧放进 `notes/figures/` 并在正文插入（共 16 张），不属于其它栏目或其它条目的先例。其余抽帧不入仓。
7. **未逐条回放**：ASR 时间戳来自模型输出，翻译由子代理逐批生成；引用前请回原视频核对。已知不确认处均以 `〔?〕` 或「整理者按」标明。

## 复现

见 [`tools/README.md`](tools/README.md)。单讲标准命令链（在条目目录内）：

```bash
export BLK_PART=p01
python tools/dl_parts.py
python tools/asr.py _local/ini/audio/p01.m4s source/p01/BLK-007_p01_asr 1800
python tools/fix_asr.py source/p01/BLK-007_p01_asr.jsonl source/p01/BLK-007_p01_asr_fixed.json
python tools/make_blocks.py source/p01/BLK-007_p01_asr_fixed.json source/p01/BLK-007_p01_blocks.jsonl 240
python tools/align.py
python tools/translate_batches.py --per 11
python tools/collect_zh.py
python tools/gen_notes_map.py
python tools/build_deliverables.py
python tools/check_all.py
```

系列合并：`python tools/build_series.py`；合订：`python tools/build_collection.py`；抽帧插图：`BLK_PART=p01 python tools/notes_fig.py 420 p01_fig1 top`。

录像、音轨、原始抽帧、模型权重只在 `_local/`（已 gitignore），不入仓。转写脚本的 `load_audio` 处理了 B 站反相声道（见 `tools/README.md`）。

## 引用

> Ben-Zvi, David. *The Langlands Program as Electric-Magnetic Duality*, I–IV. Isaac Newton Institute, Cambridge, workshop NC2W01, 2022-08-01/02/04/05. 整理：本仓 BLK-007（英中对照语料 + 中文导读，B 级未核；转录自 Bilibili BV1Ng411k7Ux 等四讲）。原视频与音轨不入仓；引用请带 `[t=hh:mm:ss]`。

## 权利

- **自撰**（本条目 README、导读笔记的自写叙述、术语说明、时间轴、工具脚本）：CC BY 4.0，署名「数译 · DeepSeek 生成」。
- **讲者观点与板书内容**归 David Ben-Zvi / INI 录像；**转写、译文、对照语料**属演绎层：本库不代原作者授权，也不另设限制；权利人要求即撤下。
- 原录像、音轨、全部抽帧、模型权重仅存本机 `_local/`，不入仓库。`notes/figures/` 中的 16 张关键帧是按用户指示的笔记图版引用，随笔记使用，不单独成集分发；如权利人要求撤下，删除图与正文引用即可。

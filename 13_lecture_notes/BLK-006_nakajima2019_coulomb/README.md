# BLK-006 · Nakajima ICTP 2019 · Coulomb branches of 3d N=4 gauge theories（三讲）

> 黑板讲座（无讲义页、无官方字幕）→ 英中对照语料 + 三讲中文笔记。
> 工具链与体例同 `BLK-004` / `BLK-005`；规程见 `13_lecture_notes/README.md` 与
> `04_playbook/24_视频讲义提取与笔记规范_v1.md` §1.1（黑板类）。

## 元数据卡（系列级）

| 字段 | 值 |
| --- | --- |
| `id` | BLK-006 |
| 题名 | Coulomb branches of 3d N=4 gauge theories（3 讲） |
| 讲者/机构 | Hiraku Nakajima（中岛启）/ 东京大学 Kavli IPMU（ICTP 日程页亦署 RIMS Kyoto / University of Tokyo / Kavli IPMU） |
| 场合 | ICTP *School and Workshop on Gauge Theories and Differential Invariants*（smr 3326） |
| 日期 | 2019-09-30、10-01、10-02（讲者 researchmap 记录为 09-30 至 10-02） |
| 来源 | Bilibili `BV1u64y1d7QH`（3 P；uploader 阿打凹斯，2021-06-17 上传；无官方字幕；未登录最多 480p） |
| 总时长 | 03:11:54（11514 s） |
| 分讲 | 1/3 4034 s ｜ 2/3 3882 s ｜ 3/3 3598 s |
| 语言 | 音轨 en；语料 en + zh |
| 提取日期 | 2026-12-16 |
| 工具链 | PyAV 19.0.2 解码 / faster-whisper `large-v3`（CUDA, float16；p01 120 s 分块，p02/p03 300 s）/ 纠错表 + 人工段覆写 / 子代理分批翻译 / 笔记 |
| 质量等级 | **B（未核）**：流水线跑通、转写与译文可读，板书公式未逐条回看录像 |
| 权利 | 转写、对齐、译文、笔记：CC BY 4.0；原视频、音轨、抽帧**不入仓**（`_local/` 已 gitignore） |
| 论文核对 | `source/BLK-006_references.md`：Braverman–Finkelberg–Nakajima I/II（arXiv:1503.03676、1601.03586）、BFN 1604.03625、Nakajima 1706.05154、1807.09038；只用于核对术语与公式线索，不冒充逐页对应 |
| 官方活动页 | <https://indico.ictp.it/event/8723/overview> |

## 分讲进度

| 分讲 | 日期 | 时长 | cid | 状态 | 产物 |
| --- | --- | ---: | --- | --- | --- |
| 1/3 | 2019-09-30 | 01:07:14 | 355593111 | **完成**（B 级，72 块、8 节） | [`source/p01/`](source/p01/) · [`notes/p01_lecture_note.md`](notes/p01_lecture_note.md) |
| 2/3 | 2019-10-01 | 01:04:42 | 355595036 | **完成**（B 级，59 块、7 节） | [`source/p02/`](source/p02/) · [`notes/p02_lecture_note.md`](notes/p02_lecture_note.md) |
| 3/3 | 2019-10-02 | 00:59:58 | 355595559 | **完成**（B 级，57 块、6 节） | [`source/p03/`](source/p03/) · [`notes/p03_lecture_note.md`](notes/p03_lecture_note.md) |

系列总览：[`notes/BLK-006_系列总览.md`](notes/BLK-006_系列总览.md)；三讲笔记合集：
[`notes/BLK-006_三讲笔记合集.md`](notes/BLK-006_三讲笔记合集.md)。术语表
[`source/BLK-006_glossary.tsv`](source/BLK-006_glossary.tsv)（85 条），
参考文献 [`source/BLK-006_references.md`](source/BLK-006_references.md)。

## 各讲规模与质量

| 分讲 | ASR 段 | 纠错条数 | 人工段覆写 | 块 | 多数块时长 | 英文词 | 中文块字符 | 小节 | 笔记汉字 | 自检 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| p01 | 105 | 45 | 1 | 72 | 52.3 s | 5029 | 10010 | 8 | 7719 | 6/6 |
| p02 | 96 | 135 | 1 | 59 | 64.0 s | 4919 | 10227 | 7 | 7975 | 6/6 |
| p03 | 85 | 127 | 0 | 57 | 60.6 s | 4541 | 8957 | 6 | 7949 | 6/6 |
| **合计** | **286** | **307** | **2** | **188** | — | **14489** | **29194** | **21** | **23643** | **18/18** |

每讲 `source/pNN/` 必有的产物：`*_asr.jsonl`（原始，不修正）、`*_asr.srt`、`*_fixes.tsv`（真 TAB；
若有）`*_overrides.json`、`*_asr_fixed.json`、`*_blocks.jsonl`、`*_sections.json`、`*_alignment.jsonl`、
`*_notes_map.md`、`*_corpus_en.md`、`*_corpus_en_zh.md`、`*_cards_hits.jsonl`（本课程无伴行卡，空文件）。
合并语料：`source/BLK-006_all_en_zh.jsonl`（188 行）；统计：`source/BLK-006_stats.json`。

## 内容主线（三讲）

1. **p01（09-30）动机与定义**：输入是复约化群 $G$ 与辛表示 $M$（主要情形 $M=N\oplus N^*$）。从物理上的
   Higgs 分支（超 Kähler 商）与 Coulomb 分支讲起，指出 Coulomb 分支的坐标环就是 monopole 算符的手征环；
   用三维 TQFT 的图给出乘法与交换性；回顾 1990 年代用 Seiberg–Witten 方程 / Casson 不变量在 $S^2$ 上
   作模空间同调的尝试，说明可约解与奇点障碍；新构造把 $S^2$ 换成仿射 Grassmannian（$M=0$）或空间
   $R$（$M=N\oplus N^*$），取 $G(\mathcal O)$-等变 Borel–Moore 同调及卷积代数，证明它是交换、有限生成的，
   定义其谱为 Coulomb 分支；环路旋转的等变性给出量子化；最后算 $G=\mathbb C^\times$ 的两个例子。
2. **p02（10-01）性质与衍生话题**：$\mathbb Z$ 分级对应 $\mathbb C^\times$ 作用，超 Kähler 结构下期望的
   SU(2) 作用在定义中看不到；仿射 Grassmannian 的 $G(\mathcal O)$-轨道由支配余权参数化，借部分旗簇上的
   向量丛分层推出 Poincaré 多项式 = monopole 公式（Cremonesi–Zaffaroni）；味的对称性由 $\pi_1(G)$ 分级；
   4d / class S 视角下 Coulomb 分支 = Higgs 丛模空间（Hitchin 纤维化、u-plane、Nekrasov 配分函数）；
   K-理论版本与 $G=\mathbb C^\times$ 时的 Ooguri–Vafa 度量；最后讲无拉氏量的 class S 理论 Higgs 分支：
   对偶化复形、仿射 Grassmannian 上可构造层导出范畴、卷积环对象与几何 Satake。
3. **p03（10-02）经典描述与箭图**：$M_C$ 与 $(T\times T^*)/W$ 双有理，证明用等变局部化与 $T$-不动点；
   量子化的注入、Poisson 交换函数与可积系统（一般纤维是环面）；箭图规范理论的 Coulomb 分支：
   $ADE$ 型 = $\mathbb R^3$ 上带奇点的 $G$-monopole 模空间，Jordan 箭图与仿射 A 型（multi-Taub-NUT 上的
   瞬子模空间）；证明策略与困难（候选、正规性、平坦性）；K-理论 monopole 公式与 Nekrasov 配分函数的
   比较；物质场与辛对偶猜想的 Euler 数检验。

## 已知问题（写进各块 `confidence` 与笔记「方法与可信度」）

1. **480p 且未逐条回看板书**：p01 取了视频但只抽 2 张探针帧判形态；p02/p03 在 2026-12-16 18:00 续做时
   视频下载多次挂起，只成功取得音轨，因此三讲笔记主要依据 ASR、纠错稿与论文核对；板书上的小字、
   上下标无法逐条确认。B 级：引用公式前必须回视频或原论文。
2. **ASR 错误形态是「看着像但差一个指标」**：p01 纠错 45 条 + 1 段人工覆写（下标 89 的 `g g g...` 循环），
   p02 纠错 135 条 + 1 段人工覆写（下标 20），p03 纠错 127 条。`*_fixes.tsv` 与 `*_overrides.json`
   保留可审计；原始 ASR 未改。
3. **ASR 歧义未强改**：例如 p01 的 `Ravioli` → `R`、`Kähler ring` → `chiral ring` 等按上下文更正；
   仍有不少口误、残句与专名仅作标注，不作静默补写。
4. **术语**：Coulomb branch=库仑分支、Higgs branch=希格斯分支、affine Grassmannian=仿射 Grassmann 形、
   perverse sheaf=反常层、geometric Satake=几何 Satake；与 `01_corpus_zh/数语规范/TERMS.tsv` 既有译法对齐，
   本讲新增术语见 `source/BLK-006_glossary.tsv`（只登记，不改全局表既有行）。
5. **笔记为子代理产出**：三讲笔记按 24 号规程由子代理依语料撰写、Lead 复核文件与自检；属 **dev 级**，
   未经人类逐条认证；整理者补充均以「整理者按：」标出。
6. **节数口径**：p01/p02/p03 主题小节分别为 8/7/6 节（`sections.json`）；笔记与 `notes_map.md`
   以该大纲为准。
7. **来源是转存**：B 站版本为 2021-06-17 上传的转存，不是 ICTP 官方频道；官方活动页、讲者主页与论文
   见 `source/BLK-006_references.md`。

## 复现

见 [`tools/README.md`](tools/README.md)。单讲标准命令链：
`dl_parts.py → asr.py → fix_asr.py → make_blocks.py → align.py → translate_batches.py → collect_zh.py → gen_notes_map.py → build_deliverables.py → check_all.py`；
系列合并 `build_series.py`，统计 `stats.py`。转写、录像、音轨、抽帧、模型权重只在 `_local/`（已 gitignore），不入仓。

## 引用

> Nakajima, H. *Coulomb branches of 3d N=4 gauge theories*（ICTP smr 3326，3 讲，2019-09-30 至 10-02；
> Bilibili `BV1u64y1d7QH`）。整理笔记与英中对照语料：本仓 BLK-006（转录自公开视频，B 级未核）。

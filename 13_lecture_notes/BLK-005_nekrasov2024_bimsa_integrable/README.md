# BLK-005 · Nekrasov BIMSA 2024 · Integrable Many-Body Systems and Gauge Theories（五讲）

> 黑板讲座（无官方分讲标题、无官方字幕）→ 英中对照语料 + 五讲中文导读笔记。
> 与 `BLK-004` 同一工具链与规范：`13_lecture_notes/README.md` 与
> `04_playbook/24_视频讲义提取与笔记规范_v1.md` §1.1（黑板类）。

## 元数据卡（系列级）

| 字段 | 值 |
| --- | --- |
| `id` | BLK-005 |
| 题名 | Integrable many-body systems and gauge theories（5 讲） |
| 讲者/机构 | Nikita Nekrasov（Bilibili 页面未注明机构；上传方 BIMSA） |
| 场合 | BIMSA *Beijing Summer Workshop in Mathematics and Mathematical Physics 2024*（北京雁栖湖应用数学研究院，2024-06-24 至 07-05，主题 Integrable Systems and Algebraic Geometry，献给 Igor Krichever） |
| 日期 | 五讲官方日期：2024-06-30、07-01、07-03、07-04、07-05（每天 11:00–12:30，地点 A6-101；B 站上传日期 2024-07-03/05） |
| 来源 | Bilibili：`BV1WS421R7ET` / `BV1CT421k7kd` / `BV16f421z7G7` / `BV1iS421R75L` / `BV1NS411P7rm`（合集 BV15y411i7rU 的 Nekrasov 5 P；无官方字幕；未登录最多 480p） |
| 总时长 | 8 小时 09 分 22 秒（29362 s） |
| 分讲 | 1/5 6002 s ｜ 2/5 6037 s ｜ 3/5 5455 s ｜ 4/5 5909 s ｜ 5/5 5959 s |
| 语言 | 音轨 en；语料 en + zh |
| 提取日期 | 2026-12-15 |
| 工具链 | PyAV 19.0.2 解码 / faster-whisper `large-v3`（CUDA, float16, 1800 s 分块）/ 人工纠错表 + 逐块锚点判定 / 子代理分批翻译 / 每 240 s 联络表 + 抽帧读板书 + 伴行讲义交叉核对 |
| 质量等级 | **B（未核）**：流水线跑通、抽帧读过板书、未逐条回放录像 |
| 权利 | 转写、对齐、译文、笔记：CC BY 4.0；原视频、音轨、抽帧**不入仓**（`_local/` 已 gitignore） |
| 伴行讲义 | Chaban–Nekrasov, *Lectures on Gauge theories and Many-Body systems*, arXiv:2512.23099v2（致谢说明主要据 2024 北京 BMPSW 讲座与 Les Houches 2024 整理；只作核对，**不保证与录像逐页对应**，不入仓） |
| 官方页面 | BIMSA Program / Course Descriptions / 活动页与五讲 YouTube 录像链接见 `source/BLK-005_references.md` §0 |

## 分讲进度

| 分讲 | 日期 | 时长 | 视频 cid | 状态 | 产物 |
| --- | --- | ---: | --- | --- | --- |
| 1/5 | 2024-06-30 | 01:40:02 | 1603497633 | **完成**（B 级，115 块） | [`source/p01/`](source/p01/) · [`notes/p01_lecture_note.md`](notes/p01_lecture_note.md) |
| 2/5 | 2024-07-01 | 01:40:37 | 1603705365 | **完成**（B 级，116 块） | [`source/p02/`](source/p02/) · [`notes/p02_lecture_note.md`](notes/p02_lecture_note.md) |
| 3/5 | 2024-07-03 | 01:30:55 | 1605423587 | **完成**（B 级，109 块、9 节） | [`source/p03/`](source/p03/) · [`notes/p03_lecture_note.md`](notes/p03_lecture_note.md) |
| 4/5 | 2024-07-04 | 01:38:29 | 1605673167 | **完成**（B 级，118 块、10 节） | [`source/p04/`](source/p04/) · [`notes/p04_lecture_note.md`](notes/p04_lecture_note.md) |
| 5/5 | 2024-07-05 | 01:39:19 | 1605939835 | **完成**（B 级，113 块、9 节） | [`source/p05/`](source/p05/) · [`notes/p05_lecture_note.md`](notes/p05_lecture_note.md) |

系列总览：[`notes/BLK-005_系列总览.md`](notes/BLK-005_系列总览.md)；五讲合订：
[`notes/BLK-005_五讲笔记合集.md`](notes/BLK-005_五讲笔记合集.md)。术语表 [`source/BLK-005_glossary.tsv`](source/BLK-005_glossary.tsv)（258 条），
参考文献 [`source/BLK-005_references.md`](source/BLK-005_references.md)（核实 39 条、官方页面与五讲录像链接、存疑 3 条）。

## 各讲规模与质量

| 分讲 | ASR 段 | 纠错条数 | 块 | 均块长 | 英文词 | 中文块字符 | 小节 | 笔记汉字 | 自检 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| p01 | 149 | 42 | 115 | 50.8 s | 7966 | 15245 | 8 | 6225 | 6/6 |
| p02 | 160 | 48 | 116 | 50.7 s | 9003 | 16911 | 8 | 6398 | 6/6 |
| p03 | 137 | 50 | 109 | 48.7 s | 7857 | 14761 | 9 | 5093 | 6/6 |
| p04 | 152 | 61 | 118 | 48.7 s | 8794 | 16358 | 10 | 7033 | 6/6 |
| p05 | 154 | 118 | 113 | 51.5 s | 8735 | 16278 | 9 | 5767 | 6/6 |
| **合计** | **752** | **319** | **571** | — | **42355** | **79553** | **44** | **30516** | **30/30** |

每讲 `source/pNN/` 必有的产物：`*_asr.jsonl`（原始，不修正）、`*_asr.srt`、`*_fixes.tsv`（真 TAB）、
`*_asr_fixed.json`、`*_blocks.jsonl`、`*_sections.json`、`*_alignment.jsonl`、`*_notes_map.md`、
`*_corpus_en.md`、`*_corpus_en_zh.md`、`*_cards_hits.jsonl`（本课程无资料卡，空文件）。
合并语料：[`source/BLK-005_all_en_zh.jsonl`](source/BLK-005_all_en_zh.jsonl)（571 行），统计：
[`source/BLK-005_stats.json`](source/BLK-005_stats.json)。

## 内容主线（五讲）

1. **p01（06-30）直接对应**：为何规范理论↔可积多体系统；有理 Calogero–Moser 的 Lax 对与运动积分；大相空间 $T^*(u(N)\times\mathbb R^N)$ 经 $U(N)$ 矩映射零水平集作辛商得到 CM 哈密顿量；$A_t$ 作为时间方向联络把一维多体系统看成最小规范理论；环代数中心扩张、K-联络、Gauss 定律 $[P,X]\to$ 协变导数、Wilson 线与 2d Yang–Mills；Floquet–Lyapunov 固定 $A_x$ 得 Sutherland 模型；推广表。后三讲转向高维时空的“间接对应”。
2. **p02（07-01）椭圆/复化**：相空间路径空间复化；椭圆 Calogero–Moser（Weierstrass 势）、$(T^*E_\tau)^N/S_N$ 紧化、$N=2$ 的 $A_1$ 奇点局部几何与形变参数 $\zeta$、周期 $4\pi i\zeta$；不变量环、谱曲线、椭圆纤维化；Krichever Lax 表示与复化 2d YM；复规范固定（$\bar A$ 对角化、$\theta$ 函数、Krichever–Lax 矩阵）；谱曲线 genus $N-1$ 与 Jacobian 纤维；椭圆 CM 作为带最小 puncture 的 Hitchin 系统。
3. **p03（07-03）分拆测度与局域化**：杨图、单项式理想 $J_\lambda$、商空间、重言复形、虚拟特征标 $s_\lambda$；4/5/6 维超对称规范理论的瞬子局域化作为多分拆上的测度；$A_0$-hat 测度公式、$\theta$ 函数、臂/腿与 $N=1$ 求和；Plancherel 测度、Vershik–Kerov 极限形状、$\operatorname{Hilb}^n(\mathbb C^2)$ 椭圆上同调；$N=2$ 配分函数与带 puncture 椭圆曲线上 Liouville+自由玻色子共形块；展望 KZ/BPZ、自旋链、SW 预势与椭圆 CM（为下一讲 qq-character 铺路）。
4. **p04（07-04）qq-character 与缺陷**：$Y$ 可观测量的零极点与椭圆上同调；用 $Q/Y$ 项逐级消极点得基本 qq-character，期望值关于谱参数 $x$ 全纯并等于 $\prod_\alpha\theta(x-A_\alpha)$；交叉瞬子（$\mathbb C^4$ 两张正交互补复平面上的 sheaf）与 qqW 代数；无序算符/余维二曲面缺陷、Wilson 线；$\mathbb Z_N$ orbifold 与杨图染色给出曲面缺陷测度及推前；纤维的 quasi-map/Gelfand–Zeitlin 描述与 KZB 方程；OPE/融合问答。
5. **p05（07-05）轨形、矩阵 Lax 与收束**：横截平面取 $\Gamma=\mathbb Z_{r+2}$ 轨形把 $U(N)$ 瞬子变为 $\hat A_r$ 箭图理论，两端 $q=0$ 退化为线性 $A_r$；McKay 图、$A_1$ 测度；带轨形指标的 $Y$ 观测量、着色杨图与基本 qq-character；$\varepsilon_{1,2}\to0$ 极限形状/生成函数/谱曲线；加回面缺陷：分数 qq-character、矩阵化与行列式恒等式；有理解下的有理 Lax 算子、留数与 Garnier–Gaudin 系统；面缺陷期望值、Hamilton–Jacobi 关系、Lagrange 子簇；仿射 $\hat A_0$ 对应 Krichever 椭圆 Calogero–Moser Lax 算子。

## 已知问题（写进各块 `confidence` 与笔记「方法与可信度」）

1. **黑板无官方分讲标题、无讲义页**：`page` 留空；`anchor` 仅在有把握时填伴行讲义章节（如 `ChN §4 p.13`），否则 null；`section` 指向由转写内容切出的主题大纲，`notes_map.md` 是块↔节对照。
2. **日期口径**：B 站上传日期是 2024-07-03/05，官方日程的讲座日期是 06-30、07-01、07-03、07-04、07-05；本条目与各讲笔记用官方日期，并在元数据卡注明上传日期。
3. **未登录 480p**：板书分辨率有限，部分公式只能按口述或伴行讲义确认并标 `〔?〕` 或「整理者按：对照 ChN §x.y」；笔记公式须回原视频核对（B 级）。
4. **ASR 专名错误**：每讲用 42–118 条纠错规则清洗；`fixes.tsv` 中有少数条未命中（如被更长短语覆盖），保留可审计；p05 纠错 118 条最多，多为椭圆/轨形/箭图术语归一。
5. **伴行讲义不是逐字稿**：`ChN`（arXiv:2512.23099v2）据同一系列讲座整理但还合并了 Les Houches 2024 的内容，只用于核对公式/术语/章节对应，不冒充讲者原话。
6. **翻译为子代理产出**：逐块对照、术语按冻结表，未经人类逐条认证，属 **dev 级**；引用前回英文原文与时间戳。
7. **节数口径**：表格「小节」列按 `sections.json` 主题大纲计（8/8/9/10/9）；p03/p04/p05 的中文笔记出于行文把相邻大纲节合并叙述（p03 正文 8 个主题小节对应 9 节大纲；p04 正文 8 个对应 10 节；p05 正文 8 个对应 9 节），块级对应以 `sections.json` / `notes_map.md` 为准。

## 复现

见 [`tools/README.md`](tools/README.md)。单讲标准命令链：
`dl_parts.py → asr.py → fix_asr.py → make_blocks.py → align.py → translate_batches.py → collect_zh.py → gen_notes_map.py → build_deliverables.py → check_all.py`；
系列合并 `build_series.py`，统计 `stats.py`。转写、录像、音轨、抽帧、模型权重、伴行讲义文本只在 `_local/`（已 gitignore），不入仓。

## 引用

> Nekrasov, N. *Integrable many-body systems and gauge theories*（BIMSA BMPSW-2024，5 讲，Bilibili BV1WS421R7ET 等）。整理笔记与英中对照语料：本仓 BLK-005（转录自公开视频，B 级未核）。

# 13_lecture_notes · 视频讲义笔记专栏

> ## ⚠️ 测试项目：整栏可搬走
>
> - **性质**：本栏是**测试项目**，产物只服务于「录像 → 英中对照语料」实验，不是正式语料。
> - **隔离**：与正常语料完全隔离——`08_source_code/`、`01_corpus_zh/`、`datasets/` 中没有任何文件引用本栏；本栏只读取 `datasets/` 的资料卡做核对，产物（含视频锚点索引）全部落在本栏 `cards/`。
> - **整栏撤除**：`git rm -r 13_lecture_notes`（或把整个目录移出仓）后，只需回滚 `00_README.md` 目录表里本栏那一行，以及 `04_playbook/24`、`04_playbook/32` 中提到本栏的段落，其余不受影响。
> - **现有条目**：VLN-001—VLN-020、BLK-001—BLK-014（见下表）；队列与候选表在 `queue/`，逐项清点见 [`清点_2026-11.md`](清点_2026-11.md)。其中 **VLN-020 是首篇科普导论（本科生入门讲座）**，标记口径见规程 24 §1.2。

本专栏收**视频形式**的数学讲义（会议报告、系列课、暑期学校），把「只有录像」的知识变成
可检索、可引用、可训练的文本：**逐页幻灯片转写 + 讲者原话摘录 + 时间轴**。

2026-11-27 新建。规程见 [`04_playbook/24_视频讲义提取与笔记规范_v1.md`](../04_playbook/24_视频讲义提取与笔记规范_v1.md)。

## 为什么单开一栏

录像里至少有三层信息是 PDF 讲义给不了的：

| 层 | 内容 | 怎么来 |
|---|---|---|
| 文字层 | 幻灯片上的正文、公式、图注 | 关键帧逐页视觉转写（公式转 LaTeX） |
| 口述层 | 讲者怎么解释这一页、为什么这么讲、哪里是"我认为"、哪里是"已知" | Whisper 转写 + 术语表清洗 |
| 时间层 | 每一页在录像里的出现时段，把两层按时间对齐 | 帧差分割 + 区间合并 |

第三层是关键：它让「这句英文」和「这页公式」落在同一个时间戳上，于是笔记可以逐段带
`[t=hh:mm:ss]` 出处，读者能立刻回录像核对，机器也能把一段话对到一页幻灯片。

## 编号与目录

```
13_lecture_notes/
  README.md                      本文件（专栏索引）
  queue/                         队列与候选 TSV（视频语料队列、PACM 讲座/课程候选）
  cards/                         视频锚点索引（从 datasets/ 移入，只作建卡参考）
  VLN-<三位序号>_<姓氏><年份>_<短题>/    幻灯片类
    README.md                    元数据卡 + 产物清单 + 复现命令
    notes/main.tex               笔记源码（xelatex/ctexart）
    notes/VLN-xxx_讲义笔记_v1.pdf 成稿 PDF（自撰，随仓公开）
    source/                      语料：逐页 markdown、blocks jsonl、ASR srt/json
    tools/                       本条用的提取脚本（可从模板改）
    _local/                      只在本机：录像、关键帧、原 deck 页面图（gitignore）
  BLK-<三位序号>_<姓氏><年份>_<短题>/    黑板类（无讲义页，见规程 §1.1）
    README.md                    同上，但「讲义规模」栏改写板书覆盖的小节与块数
    source/                      ASR 原始/纠错/切块/锚点对齐/英中对照（无人读版 notes/ 时可省）
    tools/                       转写 + 锚点对齐流水线
```

编号只增不改，`VLN-001` / `BLK-001` 各自起。`_local/` 一律不进仓库（见下"红线"）。

## 现有条目

| 编号 | 讲者 | 题名 | 时长 | 页数 | 块数 | 等级 | 笔记 |
|---|---|---|---|---|---|---|---|
| [VLN-001](VLN-001_witten2021_branes_gl/) | Edward Witten（IAS） | Quantization by Branes and Geometric Langlands | 02:04:53 | 228 | 109 | B | [PDF](VLN-001_witten2021_branes_gl/notes/VLN-001_讲义笔记_v1.pdf) |
| [VLN-002](VLN-002_gaitsgory2021_cglff/) | Dennis Gaitsgory（Harvard） | Classical and geometric Langlands over function fields · 第 1 讲 | 01:25:53 | —（电子手写） | — | B | [PDF](VLN-002_gaitsgory2021_cglff/notes/VLN-002_讲义导读_v1.pdf) |
| [VLN-003](VLN-003_gaitsgory2021_cglff_p2/) | Dennis Gaitsgory（Harvard） | Classical and geometric Langlands over function fields · 第 2 讲 | 01:10:10 | —（电子手写） | — | B | [PDF](VLN-003_gaitsgory2021_cglff_p2/notes/VLN-003_讲义导读_v1.pdf) |
| [VLN-004](VLN-004_gaitsgory2021_cglff_p3/) | Dennis Gaitsgory（Harvard） | Classical and geometric Langlands over function fields · 第 3 讲 | 01:10:54 | —（电子手写） | — | B | [PDF](VLN-004_gaitsgory2021_cglff_p3/notes/VLN-004_讲义导读_v1.pdf) |
| [VLN-005](VLN-005_gaitsgory2021_cglff_p4/) | Dennis Gaitsgory（Harvard） | Classical and geometric Langlands over function fields · 第 4 讲（系列第 3 讲，见条目内「系列说明」） | 01:41:42 | —（电子手写） | — | B | [PDF](VLN-005_gaitsgory2021_cglff_p4/notes/VLN-005_讲义导读_v1.pdf) |
| [VLN-006](VLN-006_gaitsgory2021_cglff_p5/) | Dennis Gaitsgory（Harvard） | Classical and geometric Langlands over function fields · 第 5 讲（系列第 4 讲，最后一讲） | 01:36:32 | —（电子手写） | — | B | [PDF](VLN-006_gaitsgory2021_cglff_p5/notes/VLN-006_讲义导读_v1.pdf) |
| [VLN-007](VLN-007_gan2025_classicalgroups/) | Wee Teck Gan（NUS） | The Langlands program for Classical Groups · 第 1 讲 | 01:00:04 | 106 个变化点（幻灯片） | — | B | [PDF](VLN-007_gan2025_classicalgroups/notes/VLN-007_讲义导读_v1.pdf) |
| [VLN-008](VLN-008_gan2025_classicalgroups/) | Wee Teck Gan（NUS） | The Langlands program for Classical Groups · 第 2 讲 | 01:08:25 | 35 个变化点（幻灯片） | — | B | [PDF](VLN-008_gan2025_classicalgroups/notes/VLN-008_讲义导读_v1.pdf) |
| [VLN-009](VLN-009_simpson2024_twistor/) | Carlos Simpson（Côte d'Azur） | Twistor families of connections… · 第 1 讲（陈省身讲座 2024） | 01:07:11 | 211 个变化点（电子手写板书） | — | B | [PDF](VLN-009_simpson2024_twistor/notes/VLN-009_讲义导读_v1.pdf) |
| [VLN-010](VLN-010_simpson2024_twistor_p2/) | Carlos Simpson（Côte d'Azur） | Twistor families of connections… · 第 2 讲（陈省身讲座 2024） | 01:15:19 | 156 个变化点（投影幻灯片） | — | B | [PDF](VLN-010_simpson2024_twistor_p2/notes/VLN-010_讲义导读_v1.pdf) |
| [VLN-011](VLN-011_simpson2024_nonabelianhodge/) | Carlos Simpson（Côte d'Azur） | Current topics in nonabelian Hodge theory（YMSC 线上报告） | 01:00:16 | 150 个变化点（投影幻灯片 59 页） | — | B | [PDF](VLN-011_simpson2024_nonabelianhodge/notes/VLN-011_讲义导读_v1.pdf) |
| [VLN-012](VLN-012_chen2023_introgl/) | 陈麟（Lin Chen，清华 YMSC） | Introduction to Geometric Langlands Theory · PACM 上传第 1 条（2023-09-21，课堂为几何类域论 GL₁；实体黑板） | 01:16:40 | —（黑板手写；无投屏） | —（中文导读；原始 ASR 仅本地） | B | [8 页 PDF](VLN-012_chen2023_introgl/notes/VLN-012_讲义导读_v1.pdf) · [元数据/时间轴/术语](VLN-012_chen2023_introgl/README.md) |
| [VLN-013](VLN-013_chen2023_introgl_p2/) | 陈麟（Lin Chen，清华 YMSC） | Introduction to Geometric Langlands Theory · PACM 上传第 2 条（2023-09-26，课堂自报第 3 讲：Bun_G、Hecke 叠与特征层；实体黑板） | 01:37:10 | —（黑板手写；无投屏） | —（中文导读；原始 ASR 仅本地） | B | [11 页 PDF](VLN-013_chen2023_introgl_p2/notes/VLN-013_讲义导读_v1.pdf) · [元数据/时间轴/术语](VLN-013_chen2023_introgl_p2/README.md) |
| [BLK-001](BLK-001_raskin2025_glpc/) | Sam Raskin（Columbia） | Geometric Langlands for projective curves · 第五讲 | 01:24:08 | —（黑板） | 89 | B | [英中对照](BLK-001_raskin2025_glpc/source/BLK-001_corpus_en_zh.md) |
| [BLK-002](BLK-002_raskin2026_hadamard/) | Sam Raskin（Columbia） | Hadamard 讲座：几何 Langlands 的若干方面 · 6 讲 | 12:22:44（p1 02:01:44） | —（黑板） | 115（p1） | B | [p1 英中对照](BLK-002_raskin2026_hadamard/source/p1/BLK-002_p1_corpus_en_zh.md) |
| [BLK-003](BLK-003_sheridan2013_hms/) | Nick Sheridan（IAS） | Lectures on Homological Mirror Symmetry · 11 讲 | 15:44:25（p01 00:57:42） | —（黑板） | 671（全 11 讲） | B | [听课笔记索引](BLK-003_sheridan2013_hms/notes/README.md) · [合订本 PDF](BLK-003_sheridan2013_hms/notes/BLK-003_听课笔记_合订本_v1.pdf) · [英中对照](BLK-003_sheridan2013_hms/source/BLK-003_all_en_zh.jsonl) |
| [BLK-004](BLK-004_nekrasov2026_gauge_origami/) | Nikita Nekrasov | Supersymmetric Gauge Theories, Localization, and Gauge Origami · 5 讲 | 08:32:40（p01 01:41:27） | —（黑板） | 595（全 5 讲） | B | [系列总览](BLK-004_nekrasov2026_gauge_origami/notes/BLK-004_系列总览.md) · [p01 英中对照](BLK-004_nekrasov2026_gauge_origami/source/p01/BLK-004_p01_corpus_en_zh.md) · [合并 JSONL](BLK-004_nekrasov2026_gauge_origami/source/BLK-004_all_en_zh.jsonl) |
| [BLK-005](BLK-005_nekrasov2024_bimsa_integrable/) | Nikita Nekrasov | Integrable Many-Body Systems and Gauge Theories（BIMSA 2024 北京雁栖湖）· 5 讲 | 08:09:22（p01 01:40:02） | —（黑板） | 571（全 5 讲） | B | [系列总览](BLK-005_nekrasov2024_bimsa_integrable/notes/BLK-005_系列总览.md) · [p01 英中对照](BLK-005_nekrasov2024_bimsa_integrable/source/p01/BLK-005_p01_corpus_en_zh.md) · [合并 JSONL](BLK-005_nekrasov2024_bimsa_integrable/source/BLK-005_all_en_zh.jsonl) |
| [BLK-006](BLK-006_nakajima2019_coulomb/) | Hiraku Nakajima（东京大学 Kavli IPMU） | Coulomb branches of 3d N=4 gauge theories · 3 讲（ICTP smr 3326，2019-09-30 至 10-02） | 03:11:54（p01 01:07:14） | —（黑板） | 188（全 3 讲） | B | [系列总览](BLK-006_nakajima2019_coulomb/notes/BLK-006_系列总览.md) · [p01 英中对照](BLK-006_nakajima2019_coulomb/source/p01/BLK-006_p01_corpus_en_zh.md) · [合并 JSONL](BLK-006_nakajima2019_coulomb/source/BLK-006_all_en_zh.jsonl) |
| [BLK-007](BLK-007_benzvi2022_emduality/) | David Ben-Zvi（UT Austin） | The Langlands Program as Electric-Magnetic Duality · 4 讲（INI Cambridge NC2W01，2022-08） | 04:32:34（p01 01:03:29） | —（黑板） | 510（全 4 讲） | B | [系列总览](BLK-007_benzvi2022_emduality/notes/BLK-007_系列总览.md) · [p01 英中对照](BLK-007_benzvi2022_emduality/source/p01/BLK-007_p01_corpus_en_zh.md) · [合并 JSONL](BLK-007_benzvi2022_emduality/source/BLK-007_all_en_zh.jsonl) |
| [BLK-008](BLK-008_neitzke2024_bpsgeometry/) | Andrew Neitzke（Yale） | BPS geometry · 4 讲（Les Houches 2024，Week 3，2024-08-13 至 08-16，实体黑板） | 06:23:24（p01 01:36:47） | —（黑板；官方 preliminary notes 18 页，非逐页 deck） | 442（全 4 讲） | B | [四讲合订 PDF](BLK-008_neitzke2024_bpsgeometry/notes/BLK-008_BPS几何_四讲视频讲记_v1.pdf) · [p01 英中对照](BLK-008_neitzke2024_bpsgeometry/source/p01/BLK-008_p01_en_zh.md) · [合并 JSONL](BLK-008_neitzke2024_bpsgeometry/source/BLK-008_en_zh.jsonl) · [书单](BLK-008_neitzke2024_bpsgeometry/书单.md) |
| [BLK-010](BLK-010_witten2018_gauge_gl/) | Edward Witten（IAS） | Gauge Theory, Geometric Langlands, and All That（Perimeter Institute，2018-03-22，纯黑板，无幻灯片） | 01:05:16（3916.368 s；官方 640×360 广角） | —（黑板；官方 PDF 内置 82 张 1920×1080 快照，非 deck） | 110 块英中对照（原始 ASR 1083 段） | B | [中译讲记 PDF 12 页](BLK-010_witten2018_gauge_gl/notes/BLK-010_规范理论与几何Langlands_中译讲记_v1.pdf) · [英中对照](BLK-010_witten2018_gauge_gl/source/BLK-010_en_zh.md) · [中文全译](BLK-010_witten2018_gauge_gl/source/BLK-010_zh_全译.md) · [术语/时间轴/校验](BLK-010_witten2018_gauge_gl/README.md) |
| [BLK-011](BLK-011_feng2018_basechange/) | Tony Feng（Stanford University） | A base change fundamental lemma via the geometry of shtukas（IMS–NUS，2018-12-26，白板） | 01:05:45 | —（白板；无投影幻灯片） | 47 条英中对照 | B | [中译讲记 PDF](BLK-011_feng2018_basechange/notes/BLK-011_notes_zh_v1.pdf) · [英中对照](BLK-011_feng2018_basechange/source/BLK-011_en_zh.md) |
| [BLK-012](BLK-012_oi2018_depth/) | Masao Oi（University of Tokyo） | On depth in the local Langlands correspondence（IMS–NUS，2018-12-26，白板） | 01:00:53 | —（白板；无投影幻灯片） | 48 条英中对照 | B | [中译讲记 PDF](BLK-012_oi2018_depth/notes/BLK-012_notes_zh_v1.pdf) · [英中对照](BLK-012_oi2018_depth/source/BLK-012_en_zh.md) |
| [BLK-013](BLK-013_johnstone2019_symsquare/) | Daniel Johnstone（University of Minnesota；与 Zhilin Luo 合作） | On the stable transfer factor for the symmetric square lifting from GL2 to GL3（IMS–NUS，2019-01-02，白板） | 01:07:26 | —（白板；无投影幻灯片） | 55 条英中对照 | B | [中译讲记 PDF](BLK-013_johnstone2019_symsquare/notes/BLK-013_中译讲记_v1.pdf) · [英中对照](BLK-013_johnstone2019_symsquare/source/BLK-013_en_zh.md) |
| [BLK-014](BLK-014_wang2019_drinfeldgaitsgory/) | Jonathan Wang（MIT） | The Drinfeld-Gaitsgory operator on automorphic functions（IMS–NUS，2019-01-02，白板） | 01:04:07 | —（白板；无投影幻灯片） | 45 条英中对照 | B | [中译讲记 PDF](BLK-014_wang2019_drinfeldgaitsgory/notes/BLK-014_notes_zh_v1.pdf) · [英中对照](BLK-014_wang2019_drinfeldgaitsgory/source/BLK-014_en_zh.md) |
| [VLN-014](VLN-014_neitzke2013_wallcrossing/) | Andrew Neitzke（UT Austin） | Introduction to wall-crossing, in physics and differential equations（IHÉS，2013-11-07，投影＋黑板） | 02:07:37 | —（固定机位报告厅；关键帧核读 18 处，作者 2011 旧讲义非本 deck） | 227 条英中分段 | B | [PDF](VLN-014_neitzke2013_wallcrossing/notes/VLN-014_穿墙现象导论_中译讲记_v1.pdf) |
| [VLN-015](VLN-015_moore2026_gaugedwzw/) | Gregory Moore（Rutgers） | Topological Sector of the Gauged WZW Model（IAS，2026-11-30，投影幻灯片） | 00:59:23 | —（投影幻灯片；284 个变化候选，无公开 deck） | 69 条英中对照 | B | [PDF](VLN-015_moore2026_gaugedwzw/notes/VLN-015_规范WZW模型的拓扑扇区_中译讲记_v1.pdf) · [英中对照](VLN-015_moore2026_gaugedwzw/source/VLN-015_en_zh.md) |
| [VLN-016](VLN-016_sun2019_congruence/) | Binyong Sun（中科院数学与系统科学研究院；与 Jian-Shu Li 合作） | Low degree cohomologies of congruence groups（IMS–NUS，2019-01-02，投影幻灯片） | 00:50:16 | 34 页官方同题讲义（仅核对，原页不入库） | 43 条英中对照 | B | [中译讲记 PDF](VLN-016_sun2019_congruence/notes/VLN-016_notes_zh_v1.pdf) · [英中对照](VLN-016_sun2019_congruence/source/VLN-016_en_zh.md) |
| [VLN-017](VLN-017_chen2023_introgl_p3/) | 陈麟（Lin Chen，清华 YMSC） | Introduction to Geometric Langlands Theory · PACM 上传第 3 条（2023-09-28，课堂自题第 4 讲 Hecke eigenproperty；实体黑板） | 01:33:30 | —（黑板手写；无投屏） | —（中文导读；原始 ASR 仅本地） | B | [10 页 PDF](VLN-017_chen2023_introgl_p3/notes/VLN-017_讲义导读_v1.pdf) · [元数据/时间轴/术语](VLN-017_chen2023_introgl_p3/README.md) |
| [VLN-018](VLN-018_chen2023_introgl_p4/) | 陈麟（Lin Chen，清华 YMSC） | Introduction to Geometric Langlands Theory · PACM 上传第 4 条（2023-10-17，课堂自题第 5 讲 Whittaker；实体黑板） | 01:18:42 | —（黑板手写；无投屏） | —（中文导读；原始 ASR 仅本地） | B | [12 页 PDF](VLN-018_chen2023_introgl_p4/notes/VLN-018_讲义导读_v1.pdf) · [元数据/时间轴/术语](VLN-018_chen2023_introgl_p4/README.md) |
| [VLN-019](VLN-019_witten2013_whysusy/) | Edward Witten（IAS） | Why Supersymmetry is Different（Strings 2013, Seoul，2013-06，投影幻灯片+讲者分屏；公开 PDF 96 页，录像实显 p1–p94） | 00:38:07（2287 s；讲授与致谢约 00:34:14，其余问答） | 96 页官方 Beamer PDF（录像实显 94 个不同页／98 个状态；p95–p96 未显示） | 225 块英中对照（原始 ASR 535 段，约 5534 词） | B | [19 页中译讲记 PDF](VLN-019_witten2013_whysusy/notes/VLN-019_超对称为何与众不同_中译讲记_v1.pdf) · [英中对照](VLN-019_witten2013_whysusy/source/VLN-019_en_zh.md) · [README/术语/时间轴](VLN-019_witten2013_whysusy/README.md) |
| [VLN-020](VLN-020_hu2021_weil/) | 胡昊宇（南京大学数学系） | **【科普导论首篇】** Weil conjectures and étale cohomology／韦伊猜想与平展上同调（南京大学本科生论坛教师系列第13讲，2021-06-02） | 01:39:12（p01 00:54:38 + p02 00:44:34） | 90 页官方 PDF／89 种不同渲染页、134 个投屏状态（含回翻、快进；非幻灯片段 3） | 28 块中文讲授要点（原始 ASR 共 2370 段：p01 1275 + p02 1095） | B | [18 页中文讲记 PDF](VLN-020_hu2021_weil/notes/VLN-020_韦伊猜想与平展上同调_中文讲记_v1.pdf) · [中文语料](VLN-020_hu2021_weil/source/VLN-020_zh.md) |

「页数」是录像里 deck 的实际页数；"块数"是按讲者翻页与逐步显示（build）折叠后的内容块数。
两者不等是正常的：讲者常在同一页停很久，也会一口气翻过去。黑板类（`BLK-`）没有讲义页，
「页数」栏写"—"，改在 README 的「讲义规模」里写**被讲到的讲义小节与块数**。

> **科普导论／本科生入门标记。** 2026-12-21 起，面向本科生或公众、有讲者真实讲解的入门导论可在本栏收录并标“科普导论”（规程 24 §1.2）。它只是内容定位，不另起编号前缀：投影幻灯片仍 `VLN-`，纯黑板仍 `BLK-`。科普条目从 B 起，中文讲授可不造英中逐句对译，但原始 ASR、官方 PPT 对页、八节讲记、术语与边界声明一项不少；`zh` 若是改述必须明示非逐字稿。首篇 VLN-020 的 `zh` 即“讲授要点校订稿”，不是 verbatim。

### 2026-12-25 起·精读v1（Agent 团队取证与独立复测；B 级候选）

| 编号 | 队列 | 讲者 | 题名 | 时长 | 形态/规模 | 等级/版本 | 主读本与证据 |
|---|---|---|---|---:|---|---|---|
| [BLK-018](BLK-018_yale2026_automorphic/) | YL03 / seq66 | 待核 | 从 Eisenstein 级数到 a_G：几何 Langlands 的一条证明路线 | 02:06:58.933 | 实体绿板，1280×720 强压缩；R1 209块，R2 57条，claim 112；20页 | B / 精读v1；独立复核=通过 | [精读笔记 PDF](BLK-018_yale2026_automorphic/notes/BLK-018_精读笔记_v1.pdf) · [README/账本](BLK-018_yale2026_automorphic/README.md) |
| [BLK-019](BLK-019_yale2026_categorical/) | YL04 / seq67 | 待核 | de Rham 几何 Langlands 猜想：一份证明大纲 | 02:00:21.366 | 实体绿板，1280×720 低码率；R1 196块，R2 47条(含勘误)，claim 128；25页 | B / 精读v1；独立复核=通过 | [精读笔记 PDF](BLK-019_yale2026_categorical/notes/BLK-019_精读笔记_v1.pdf) · [README/账本](BLK-019_yale2026_categorical/README.md) |
| [BLK-020](BLK-020_yale2026_poisson/) | YL05 / seq68 | 待核 | 特征 p 的几何 Langlands：范畴的迹、Frobenius 迹定理与特殊化 | 02:13:52.133 | 实体绿板，1280×720 低码率；R1 220块，R2 58条(12主题)，claim 111；27页 | B / 精读v1；独立复核=通过 | [精读笔记 PDF](BLK-020_yale2026_poisson/notes/BLK-020_精读笔记_v1.pdf) · [README/账本](BLK-020_yale2026_poisson/README.md) |
| [BLK-021](BLK-021_yale2026_poschar/) | YL06 / seq69 | 待核 | 正特征几何 Langlands 的谱侧：幂零滤过、Arthur 参数与 G_e-gerbe | 02:11:29.266 | 实体绿板，1280×720 极低码率；R1 220块，R2 48条(12主题，含补核)，claim 115；23页 | B / 精读v1；独立复核=通过 | [精读笔记 PDF](BLK-021_yale2026_poschar/notes/BLK-021_精读笔记_v1.pdf) · [README/账本](BLK-021_yale2026_poschar/README.md) |


## 排队与每日节拍

手上的视频不止这三条，队列账本在 [`视频语料排队_2026-11.md`](视频语料排队_2026-11.md) 与
[`queue/视频语料队列.tsv`](queue/视频语料队列.tsv)（当前 **164 条**：原有 60 条（Gaitsgory 2021、Gan 2025、Simpson 2024、Lin Chen 2023 前七讲、Sheridan 2013 HMS 十一讲、Nekrasov 2026 Gauge Origami 五讲、Nekrasov 其他讲座 18 个候选，见 `queue/Nekrasov视频清单_2026-12.md`）＋ **2026-12-16 新批 93 条**：Nakajima Coulomb branches 3、Yale Geometric Langlands 6、SIMIS 2025 北上暑校 28、Costello 2020 合集 17、Gaiotto 1、Witten 2018 1、Ben-Zvi 2007 Oxford 10、Buzzard MSRI 20、Lafforgue 1、Philsang Yoo 1、Balodis 2、Witten 2021 Knots 1、ICBS 2025 1、Langlands 简介 1；明细见 `queue/新批视频清单_2026-12-16.md`）＋ **2026-12-16 补入 4 条**：Ben-Zvi INI 2022 四讲（BLK-007，已完成）＋ **2026-12-18 补入 4 条**：Andrew Neitzke《BPS geometry》Les Houches 2024 四讲（BLK-008，已完成）＋ **2026-12-18 补入 1 条**：Davide Gaiotto《Complex Chern–Simons Theory and Schur Quantization》IAS 单讲（G02／seq 163，BLK-009，已完成，B 级）。＋ **2026-12-18 补入 1 条**：Gregory Moore《Topological Sector of the Gauged WZW Model》IAS 单讲（MO01／seq 164，VLN-015，已完成，B 级，投影幻灯片）。每天 **22:30 起做两个单元、总时长 ≤180 分钟**（先完整做完第一个单元；单讲 >100 分钟仍按 90 分钟切段），跑不完次日照原单元续做，
不追进度。另：**2026-12-18 Witten 2018《Gauge Theory, Geometric Langlands, and All That》WT01（seq 116）已完成，归 BLK-010_witten2018_gauge_gl**（纯黑板，B 级，110 块英中对照／12 页中译讲记；原 BLK-009 号已由同日较早创建的 Gaiotto 条目占用，本项目按下一可用号 BLK-010 入账）。以后主人给的链接批次**一律全部入队**：去重后按整系列 / 多 P 展开，先进队列，再挑一讲开工。PACM 来源的录像**只做中文导读**（页面明写不得转载），不做逐字稿；只有可自由引用的
公开讲座才走 `BLK-`/逐页转写的全量路线。

## 准入标准

收一条要有：**清晰度够读公式**（≥720p 的屏幕录制）、**讲者本人出镜讲解**（不是配乐幻灯片）、
**内容有分量**（新结果、综述、或把某套工具讲透）。三者缺一就只做索引不做笔记。

## 质量等级

| 等级 | 含义 | 判定 |
|---|---|---|
| A | 可直接引用 | ≥30 条公式逐条回帧核对、≥5 处时间轴回放核对、术语与 `01_corpus_zh/数语规范/` 对齐 |
| B | 可用待校 | 逐页转写完整、公式抽检 10–20 条、时间轴未逐条回放 |
| C | 部分 | 缺页、音频缺失、或只做了章节级摘要 |

等级写在笔记首页与元数据卡里，**引用前先看等级**。

## 红线（与 COMPLIANCE.md §4 一致）

- ✅ 可发布：自己的中文叙述、术语表、时间轴、slide **正文短句**摘录（带时间戳）、公式、自写 LaTeX/PDF。
- ❌ 不发布：录像文件、关键帧、**原 deck 的任何页面图像**（含据此重建的 PDF）、模型权重。
  这些只存在 `_local/`，`.gitignore` 已挡。
- 引用一律短句 + 时间戳；不复刻整页讲稿。讲者若提出撤下，按 COMPLIANCE §9 处理。

## 新增一条的流程

1. 复制 `VLN-template/` 骨架，改编号与短题。
2. 拉录像 → 抽帧（1 fps）→ 帧差分割出页 → 逐页视觉转写（公式转 LaTeX）。
3. 音频切块并行转写（Whisper），用术语表清洗专名（不动原转写）。
4. `merge_corpus.py` 按时间对齐两层，折叠 build 链，产出 `blocks.jsonl` 与逐页 markdown。
5. 写 `notes/main.tex`（结构见规程 §6）→ `xelatex` 两遍 → 填元数据卡 → 跑仓库闸门再提交。

## 与其它专栏的分工

- `05_seminar_witten/`：Witten **论文**的研讨班产出；本栏是**讲座录像**，不重复。
- `08_source_code/`：文献译注工程；本栏不译文献，只记讲者讲了什么。
- `datasets/`：结构化资料卡；本栏的 `blocks.jsonl` 可作为后续建卡的原料，但不直接进 `datasets/`。

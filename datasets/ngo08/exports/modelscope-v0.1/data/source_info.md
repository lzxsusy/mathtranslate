# SY02-85 李代数基本引理（Ngô）

<!-- TRANSLATION-STANDARD:v2.1 -->
## 施工标准

本项目按《数学文献翻译纪律》**v2.1** 执行：先通读后落笔；译注有可追溯来源；不使用知乎、百度百科、CSDN、简书、公众号、博客、视频课笔记等来源。

## 条目

- 原文题名：*Le lemme fondamental pour les algèbres de Lie*
- 作者：Ngô Bảo Châu
- 类型：math.AG 研究论文
- 底本：arXiv:0801.0446v3 [math.AG]，2008-05-02；197 页 PDF，正文原书印刷页 1–192，参考文献 p.193–194；原文 PDF 不入仓
- 中文题名：李代数基本引理
- 口径号：几何 Langlands 的算术底座（内窥/稳定化/ Hitchin 纤维化）
- 推荐等级：**A（主线底座）**——不是几何 Langlands 的直接证明，但“基本引理”是内窥理论的核心；读几何 Langlands 的算术侧（SY01-07、SY02-17）前应先有这张地图
- 权利状态：L2 公开·受限（可撤下）——演绎作品，底本权利归原作者；权利人通知即撤下成品
- 篇幅：原文 197 页；译文 156 页 A4，见 `08_source_code/SY02-85_Ngo_李代数基本引理/成品/SY02-85_Ngo_李代数基本引理_中译注本_2026-12-03.pdf`
- 术语：221 条，见 `工程文件/work/glossary.tsv`
- 编译：xelatex 三遍 0 error、0 Missing character、0 multiply defined、0 Overfull
- 资料卡：`datasets/ngo08/`，目标 30 张；五件套见 `08_source_code/SY02-85.../资料卡/`

## 上传前需补齐的元数据

1. 原书书名、原作者；原出版时间/出版社/版次——arXiv:0801.0446v3 [math.AG]，2008-05-02；无 ISBN
2. 译者署名与翻译所用主要模型——数译（DeepSeek Harness 多 agent 流水线），2026-12-03
3. 译本版本号或最后更新时间——`2026-12-03`（v0.1 初译审校版）

## 译者按

这篇论文是 Ngô Bảo Châu 2008 年证明“基本引理”的原始长文，核心是把 Langlands–Shelstad 的轨道积分恒等式化归为 Hitchin 纤维化的几何稳定化（§6.4.3），再通过点数计数收口（§8）。它不是一本入门书：§1–§4 搭几何底座，§5–§7 是分层与支撑定理，§8 才回到轨道积分。

翻译时严格区分“已证定理”“条件性陈述”“猜想”：Waldspurger 猜想在 §8.8 只作为比较目标出现，译文不写成定理；原文的“基本引理”统一译“基本引理”，不写成“基本定理”。原文法文术语与英文混排，译文保留 `Hitchin`、`Néron`、`Kostant`、`Chevalley`、`Springer` 等专名。

## 与其他工程的关系

- **SY01-07**（Frenkel–Witten，几何内窥与镜像对称）：同一内窥主题的物理/几何入口；Ngo 是算术证明，FW 是镜像对称解释。
- **SY02-17**（仿射 Grassmann 与几何 Satake）：Ngo §3–§4 的几何底座与它有重叠。
- **SY02-76–80**（GLC I–V + FR Whittaker）：几何 Langlands 主线；Ngo 是算术侧的基本引理，不是 GLC 的一部分。
- **SY02-37 / SY02-54 / SY02-61**（Kapustin–Witten / Gaiotto–Witten / Gaiotto）：物理侧 S-对偶与边界条件；Ngo 的 Hitchin 纤维化是这些物理图的数学底座之一。

## 页映射

- `工程文件/work/pages/pNNN.txt` 的 `NNN` = 原书印刷页（`p001` = 原书 p1，`p197` = 原书 p197）。
- 卡片 `sources[].pages` 用原书印刷页；`anchor` 用 `pages/pNNN.txt:Lx-Ly`。
- 中译 PDF 页与原书页不对应，引用时以原书页 + 中译节号为准。

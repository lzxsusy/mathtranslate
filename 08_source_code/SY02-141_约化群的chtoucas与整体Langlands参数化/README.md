# SY02-141 约化群的 chtoucas 与整体 Langlands 参数化

Vincent Lafforgue，*Chtoucas pour les groupes réductifs et paramétrisation de Langlands globale*，arXiv:1209.5352v10（2018-01-10），184 页法文，math.AG / math.RT。

> **状态：进行中（2026-12-27 第二班）**。本卷是**阶段稿**：前班已译无编号**引言 p1–p40**（ch01–ch08）；本班续译**§1–§3**（p41–p64，源行 2079–3242，ch09–ch16）。现共 ch01–ch16，正文 **22,487 汉字**（本班新增 7,884），阶段稿 **61 页**。§4–§16（p64–177）与文献表尚未译，队列第 07 行仍为「进行中」，未登记完成。

- 阶段成品：`成品/SY02-141_约化群的chtoucas与整体Langlands参数化_§1-§3阶段稿.pdf`（61 页，641,396 B，sha256 `ac13a95bc3cd61e31308d20859ea27b42d8a43c4c75b48760ad7f50062b5dd9f`）
- 源码：`源码/main.tex` + `chunks/ch01–ch16.tex` + `front/导读.tex` + `refs.tex`（145 条法文文献原文）；amsart + ctex `fontset=windows` + amscd + `[all]{xy}`
- 资料卡：`资料卡/`（**阶段版，仍只整理引言 p1–p40**；00-速览 / 01-概念 15 条 / 02-命题 14 条 / 03-条款索引 / 04-术语文献勘误）；§1–§3 的条款待后续阶段并入，不是全本资料卡
- 工程记录：`工程文件/BRIEF.md`、`STATUS.md`、`HANDOFF.md`、`00_开工必读.md`、`STYLE_GUIDE.md`；`work/`（通读笔记 + 第二班细读、疑点清单 24 条、术语冻结 + glossary 123 条、definitions 35 条、16 张译前契约、16 张交接卡、QA 报告、`第二班通读_§1–§3.md`）
- 构建：`cd 源码 && xelatex main.tex`（三遍；先清 aux。最终阶段稿 **0 error / 0 Overfull(h,v) / 0 Underfull(h,v) / 0 Missing character / 0 undefined cite / 0 undefined control / rerun 0**；`undefined ref` 63 处、38 个不同 label，全部指向未译的 §4–§16）
- QA：第二班 4 组独立语义 QA（max，逐段非抽样）初判 S=0、G=3、A=17；3 条 G 全为术语词形并已回改（另统一若干前班旧词形），另采纳 5 条 A，余 12 条 A 留档。详见 `工程文件/work/qa/qa_batch2_disposition_lead.md`。前班引言 QA 记 S=0、G=1（已改）、A=30。

## 一句话

设 $X$ 为 $\Fq$ 上一条光滑、射影、几何不可约曲线，$F$ 为函数域，$G$ 为 $F$ 上连通约化群。Lafforgue 不用 Arthur–Selberg 迹公式，而用带多重修正的 $G$-chtoucas 叠的上同调与几何 Satake 等价，证明 $G$ 的整体 Langlands 对应「自守 $\to$ Galois」方向，并得到尖点自守形式空间的典范分解（定理 0.1）：

$$C_c^{\mathrm{cusp}}(G(F)\backslash G(\mathbb A)/K_N\Xi,\overline{\mathbb Q}_\ell)=\bigoplus_\sigma\mathfrak H_\sigma,$$

指标为整体 Langlands 参数 $\sigma:\operatorname{Gal}(\bar F/F)\to\widehat G(\overline{\mathbb Q}_\ell)$ 的共轭类；$\mathfrak H_\sigma=\mathfrak H_\nu$ 由巡游算子生成的交换代数 $\mathcal B$ 的特征标 $\nu$ 与 $\nu(S_{I,f,(\gamma_i)})=f((\sigma(\gamma_i))_{i\in I})$ 刻画，并与各非分歧位处的 Satake 同构相容。

## 本班已续译的范围

| 块 | 底本源行 | PDF 页 | 内容 | 汉字 |
|---|---|---|---|---:|
| ch09 | 2079–2236 | 41–43 | §1 开篇：Bun、Harder–Narasimhan 截断、Hecke 叠、Beilinson–Drinfeld 仿射 Grassmann 形定义前奏 | 1,179 |
| ch10 | 2237–2385 | 44–46 | 形式邻域、Grassmann 形数据、作用与 β 同构 | 1,085 |
| ch11 | 2386–2490 | 47–48 | 有界 Hecke 叠、δ、κ 光滑性、遗忘态射、$W$ 分次 | 563 |
| ch12 | 2491–2610 | 49–52 | 几何 Satake 定理（所需方向）与四条注 | 1,622 |
| ch13 | 2611–2747 | 52–54 | §2 开篇：$G$-chtoucas 叠、可容许性、`prop-chtoucas`、遗忘与 ε | 724 |
| ch14 | 2748–2923 | 54–58 | 两条光滑性命题、一般变体、`thm-locisom` 及其证明 | 1,028 |
| ch15 | 2924–3137 | 58–62 | 变体平展引理、相交层 $\mc F$、IC 外积推论、Hecke 对应 | 1,124 |
| ch16 | 3138–3242 | 62–64 | §3：部分 Frobenius 态射、截断偏移、相交层比较与 CD 交换图 | 559 |
| **本班新增** | **2079–3242** | **41–64** | **8 块** | **7,884** |

p64 的 §3 证明与末注已在本班；同页余下的 §4 从源行 3243 起，留给下一班。工作入轨记录见 `_meta/并行翻译批次_2026-12-27_拉夫格_SY02-141.md`。

## 在系列中的位置

SY02-135（L. Lafforgue，ICM 2002）→ SY02-147（V. Lafforgue，2018 综述）→ SY02-148（59 页讲义，主定理证明想法的英文展开）→ SY02-149/150/151/152（短篇）→ **SY02-141（本卷，184 页 Annals 主文）**。本篇是拉夫格系列的篇幅最大、最核心的原始主文；2026-12-26 中午班接棒拉夫格管线，先译引言；2026-12-27 第二班续译 §1–§3，仍进行中。

## 下一步

`工程文件/HANDOFF.md`（续译入口：**§4 源行 3243，p64 余下部分**）。先读 STATUS/第二班 QA 与 glossary，再从 §4 起续切 ch17…；`page_anchors.tsv` 现到 p64，p65–184 尚待对齐（raw 文件在 p72/p124/p139 有失败页需人工补）。未全译前不登记 `RELEASE_REGISTER.csv`、不改队列为「已完成」。队列第 08 项 SY02-142 仍「待定」缺底本，不开工。

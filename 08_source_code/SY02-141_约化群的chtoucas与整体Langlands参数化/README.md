# SY02-141 约化群的 chtoucas 与整体 Langlands 参数化

Vincent Lafforgue，*Chtoucas pour les groupes réductifs et paramétrisation de Langlands globale*，arXiv:1209.5352v10（2018-01-10），184 页法文，math.AG / math.RT。

> **状态：进行中（2026-12-26 中午班）**。本卷是**阶段稿**：只译出无编号**引言 p1–p40**（ch01–ch08，正文 14,603 汉字；阶段稿 PDF 42 页）。§1–§16（p41–177）尚未翻译；队列第 07 行仍为「进行中」，未登记完成。

- 阶段成品：`成品/SY02-141_约化群的chtoucas与整体Langlands参数化_引言阶段稿.pdf`（42 页，513,213 B，sha256 `c577897af15d1ac4df2c28efcf37d381cf81b10e94bb09959fd822efe4714b4d`）
- 源码：`源码/main.tex` + `chunks/ch01–ch08.tex` + `front/导读.tex` + `refs.tex`（145 条法文文献原文）；amsart + ctex `fontset=windows` + amscd + `[all]{xy}`
- 资料卡：`资料卡/`（**阶段版**：仅引言 p1–p40；00-速览 / 01-概念 15 条 / 02-命题 14 条 / 03-条款索引 / 04-术语文献勘误）
- 工程记录：`工程文件/BRIEF.md`、`STATUS.md`、`HANDOFF.md`、`00_开工必读.md`、`STYLE_GUIDE.md`；`work/`（通读笔记、疑点清单 14 条、术语冻结 + glossary 91 条、definitions 18 条、8 张译前契约、8 张交接卡、qa 报告）
- 构建：`cd 源码 && xelatex main.tex`（三遍；先清 aux。阶段稿 0 error / 0 Overfull / 0 Underfull / 0 Missing character；69 处 undefined ref 全指向未译 §1–§16）

## 一句话

设 $X$ 为 $\Fq$ 上一条光滑、射影、几何不可约曲线，$F$ 为函数域，$G$ 为 $F$ 上连通约化群。Lafforgue 不用 Arthur–Selberg 迹公式，而用带多重修正的 $G$-chtoucas 叠的上同调与几何 Satake 等价，证明 $G$ 的整体 Langlands 对应「自守 $\to$ Galois」方向，并得到尖点自守形式空间的典范分解（定理 0.1）：
$$C_c^{\mathrm{cusp}}(G(F)\backslash G(\mathbb A)/K_N\Xi,\overline{\mathbb Q}_\ell)=\bigoplus_\sigma\mathfrak H_\sigma,$$
指标为整体 Langlands 参数 $\sigma:\operatorname{Gal}(\bar F/F)\to\widehat G(\overline{\mathbb Q}_\ell)$ 的共轭类；$\mathfrak H_\sigma=\mathfrak H_\nu$ 由巡游算子生成的交换代数 $\mathcal B$ 的特征标 $\nu$ 与 $\nu(S_{I,f,(\gamma_i)})=f((\sigma(\gamma_i))_{i\in I})$ 刻画，并与各非分歧位处的 Satake 同构相容。

## 在系列中的位置

SY02-135（L. Lafforgue，ICM 2002）→ SY02-147（V. Lafforgue，2018 综述）→ SY02-148（59 页讲义，主定理证明想法的英文展开）→ SY02-149/150/151/152（短篇）→ **SY02-141（本卷，184 页 Annals 主文）**。本篇是拉夫格系列的篇幅最大、最核心的原始主文；2026-12-26 中午班接棒拉夫格管线，先译引言。

## 下一步

`工程文件/HANDOFF.md`（续译入口：p41 / 源行 2079 起 §1–§16，先补 p42–184 的页锚，再切块/契约/派工）。队列第 08 项 SY02-142 仍「待定」缺底本，不开工。

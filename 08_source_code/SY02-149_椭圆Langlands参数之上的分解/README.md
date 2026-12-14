# SY02-149 椭圆 Langlands 参数之上的分解

Vincent Lafforgue、朱歆文（Xinwen Zhu），*Décomposition au-dessus des paramètres de Langlands elliptiques*，arXiv:1811.07976v2（2019-12-11），15 页法文。

- 成品：`成品/SY02-149_椭圆Langlands参数之上的分解.pdf`（16 页，296,963 字节，sha256 前 16 位 `f2efb9dc2abd32ff`）
- 源码：`源码/main.tex` + `chunks/ch01–ch07.tex` + `front/导读.tex` + `refs.tex`（amsart + ctex `fontset=windows` + `[all]{xy}`）
- 资料卡：`资料卡/`（五件套）
- 工程记录：`工程文件/BRIEF.md`、`工程文件/STATUS.md`、`工程文件/work/`（通读笔记、疑点清单、术语表、定义表、七张译前契约）
- 构建：`cd 源码 && xelatex main.tex`（三遍；0 error / 0 Overfull / 0 Underfull / 0 Missing character）

## 一句话

对函数域上的约化群 $G$，本文证明 [Laf19] 的启发式 (8.3) 在**椭圆** Langlands 参数 $\sigma$ 之上成立：
$$(H^{\cusp}_{I,W})_\sigma=\big(\mathfrak A_\sigma\otimes W_{\sigma^I}\big)^{S_\sigma},$$
其中 $\mathfrak A_\sigma$ 是只依赖 $\sigma$ 的有限维空间。

## 在系列中的位置

SY02-135（L. Lafforgue，ICM 2002）→ SY02-147（V. Lafforgue，2018 综述）→ **SY02-149（本卷）** → SY02-141（184 页 Annals 主文，待译）。本卷把综述里的「启发式」在椭圆参数处变成定理，是系列里唯一一篇「短、可一天读完、但给出精确公式」的文章。

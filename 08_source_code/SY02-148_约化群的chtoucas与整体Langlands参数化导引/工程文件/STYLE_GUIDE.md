# STYLE_GUIDE — SY02-148

> 继承 `01_数学文献翻译纪律.md` 与 `01_corpus_zh/数语规范/README.md`；只写差异。

## 文体

- 底本是讲义式展开（作者自述为法文版的英译），句子长、从句多；按中文语序重写，术语与 02 号一致。
- 数学陈述照底本层次：定理→证明；不把「证明」并入定理。
- 第一人称复数用「我们」。

## 术语（冻结，见 work/glossary.tsv）

- `chtouca`（复数 `chtoucas`）保留原文；`shtuka` 只作英文别名，不混用。
- `excursion operator` 巡游算子；`creation/annihilation operator` 造腿/灭腿算子（首现括注英文）。
- `Hecke-finite` Hecke 有限；`specialization homomorphism` 特殊化同态；`constructible subsheaf` 可构造子层；`fusion` 融合；`modification` 修正；`relative position` 相对位置。
- 人名与专名不音译。

## 公式与记号

- 原文宏一律保留（`\Cht`、`\Bun`、`\Frob`、`\wh`、`\Ql`、`\Fq`、`\ov`、`\mc`、`\mf`、`\mr`、`\mb`、`\mbf`、`\s`、`\isom`、`\restr`）。
- `\begin{CD}` 与 `xymatrix` 照抄；行内公式超宽改显示，编号不变。

## 译注与排版

- 译注 ≤4 条/块，带「来源：原文 §x，p.xx」。
- ctex + fontset=windows；三遍 xelatex 0 error / 0 Overfull / 0 Underfull / 0 Missing character。

# c09 术语提案（vol2 第 9 章 无穷小微分几何）

冻结表 `TERMINOLOGY.md` 已覆盖本章大量术语：幂零闭浸入（:167–168）、滤过对象 / 非负滤过（:279–280）、滤过 ∞-范畴（:67）、左松弛 / 右松弛等变性（:112–118）、相对余维数的正则浸入（:180）、第 n 无穷小邻域（:223）、形式模问题（:263–264）、pro-余切复形（:266–272）、李代数胚（:302）、Hodge 滤过（:250）、Weil restriction（:252，`｜英`）、泛包络（:310）。以下 9 条为本章反复使用、但冻结表未收者，按「英文 | 建议译名 | 出现位置 | 依据」列出，供 lead 决定是否入表。

| 英文 | 建议译名 | 出现位置 | 依据 |
| --- | --- | --- | --- |
| normal bundle | 法丛 | §2 标题「形变到法丛」；§2.4.2（$N(\cX/\cY):=T(\cX/\cY)[1]$）；§7.1（法丛的行列式） | 与已冻结的「正规锥（normal cone）」同族而不同物：本章的 $N(\cX/\cY)$ 是余法丛/法丛（向量丛），不是锥。中文代数几何文献（Fulton 中译、Hartshorne 中译）通作「法丛」，与「余切丛」「切丛」成对 |
| deformation to the normal bundle | 形变到法丛 | §2 标题及全章（§2.1、§2.3、§3.1、§5 引言）；导言 §0.1.2（0.1.2 处与「形变到正规锥」并提） | 原书把经典情形（deformation to the normal cone，形变到正规锥）搬到导出情形时改称 bundle；两者在译名上必须能区分，故 cone→正规锥、bundle→法丛。任务消息亦指定「法丛」 |
| deformation to the normal cone | 形变到正规锥 | 导言 §0.1（第 1 条）、§0.1.2 | 冻结表未收，但经典文献（Fulton, *Intersection Theory* §5）通名；与上一条配对 |
| Bifurc$^\bullet_{\mathrm{scaled}}$ | 分歧群胚（记号 Bifurc 保留英文） | §2.1–§2.5、§3.1–§3.3、§4.3、附录 A.1 | 本书自造记号（bifurcation = 分歧）。不用「分岔」以免与「分岔点（branch point）」混淆；正文首次出现处写「分歧群胚（bifurcation groupoid）」，之后符号照抄 |
| scaled（下标 $A^1_{\mathrm{scaled}}$、$\cX_{\mathrm{scaled}}$、$\Bifurc_{\mathrm{scaled}}$） | 保持英文 scaled | 全章（§2 起，约 60 处） | 是「把 $\bA^1$-族沿缩放作用标记」的构造性下标，译作「缩放」会与 scaling（缩放映射 $\gamma$，§3.2.3）混淆；按任务要求与 `ind-/inf-/pro-` 的处理同理，保留英文 |
| ass-gr（associated graded） | 保持英文 ass-gr | §1.4.4、§3.1.2、§3.2.1、§5.3、§6.1、§7.1.5 | 原书作为函子名 $\mathrm{ass\text{-}gr}$ 使用（带连字符的固定记号），中文若译「伴随分次」需引入连字符不便；首次出现处括注「伴随分次（associated graded）」 |
| AddFil | 保持英文 AddFil | §3.1.1–§3.2.4、§4.1、§5.1 | 本书构造名（把对象沿 $\bA^1$ 加过滤的函子），与 ass-gr 对称；译名会破坏这一对称 |
| Chevenh / coChevenh | 保持英文 | §5.5（(5.2)、5.5.1、5.5.4 证明） | 原文缩合记号（Chevalley–Eilenberg 与 co- 的对偶），人名定理类保持英文；正文写作 $\mathrm{Chevenh}$、$\mathrm{coChevenh}$ |
| P-Alg（算畴 $\cP$ 的代数的范畴） | $\cP\text{-}\Alg$ | 附录 A.3（(A.5)(A.6)） | 与第 6 章 §1.1 的算畴约定一致；preamble 无现成宏，文件内 `\providecommand`（`\cP\text{-}\Alg` 形式写出） |

补充说明：

1. **「滤过」而非「过滤」**：任务消息写 filtration →「过滤」，但 `TERMINOLOGY.md:67,279,280` 与 `:250`（Hodge 滤过）一律作「滤过」，且 `src/vol2/ch08`、`src/vol2/preface.tex`、`part1-intro.tex`、`part2-intro.tex` 全用「滤过」。按「冻结表优先」把 ch09 全部 76 处统一为「滤过」。若 lead 决定反向统一，可整章把「滤过」替换为「过滤」（两词在本章无其它歧义）。
2. **Weil restriction**：冻结表 `:252` 作「Weil 限制 ｜英」，而任务消息要求「保持英文」。本章折中：标题与符号保持 `Weil restriction`（与 `\Weil^{\cZ_1}_{\cZ_2}$ 记号一致），正文首次出现写「Weil restriction（标量限制）」，其后一律用「Weil restriction」。
3. **命题-构造**：原书 `Proposition-Construction` 用 `\propconstr{5.3.2}`（vol1 先例 `src/vol1/ch09/sec-09-04.tex:18`），不另立环境名。
4. **未另立新译、沿用冻结表**：李代数胚、形式模问题、正则浸入、无穷小邻域、幂零闭浸入、幂零同构、平方零扩张、分裂平方零扩张、Hodge 滤过、泛包络代数、PBW 滤过、晶体（crystal）、de Rham 预栈、Dolbeault 退化（Dolbeault 保留英文）。
5. **幂零概形的 ind-概形**（nil-schematic ind-scheme，§2.4.4）：ind- 按 §一.2 保留英文，故写作「幂零概形的 ind-概形（即形式概形）」，不新增条目。

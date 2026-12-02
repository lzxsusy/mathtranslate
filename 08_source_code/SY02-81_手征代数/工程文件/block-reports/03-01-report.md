# 03-01 块报告

## 一、块信息

| 项 | 内容 |
| --- | --- |
| 块号 | 03-01 |
| 作品 | 《手征代数》（Beilinson–Drinfeld, *Chiral Algebras*）中译本 |
| 源文件 | `C:\Users\admin\Downloads\bd_src\chunks_v2\03-01.txt`（UTF-8，655 行） |
| 原书页范围 | p.157 – p.164（PDF 159–166，PDF 页 = 印刷页 + 2） |
| 块首 | `CHAPTER 3 / Local Theory: Chiral Basics`（章标题行起） |
| 块尾 | 3.2.6 末句 `with them.` |
| 交付 | `源码\chapters\03-01.tex` |
| 译文中文 | 3114 字（正文 CJK 字符，不含 `%` 注释行与行内注释） |

## 二、编号段落数核对（任务书 vs 源文逐字）

任务书给出「编号段落数 22」。以源文逐字核对（`grep -nE '^3\.[12]\.[0-9]+\.' 03-01.txt`），**恰为 22 个**，无折行导致的行首交叉引用误计：

```
3.1.1. 3.1.2. 3.1.3. 3.1.4. 3.1.5. 3.1.6. 3.1.7. 3.1.8.
3.1.9. 3.1.10. 3.1.11. 3.1.12. 3.1.13. 3.1.14. 3.1.15. 3.1.16.
3.2.1. 3.2.2. 3.2.3. 3.2.4. 3.2.5. 3.2.6.
```

其中 3.1.10、3.1.11、3.1.14、3.1.15、3.1.16 段内含 (i)(ii)(iii) 小项，按 `\bditem` 之外的连排方式处理（原书为段内编号，未另起 `\srcnum`）。
`\srcnum` 计数 = **22**，与源文一致。

## 三、页标记

`% [p.157]` … `% [p.164]` 共 **8** 个，页数与 PDF 页数一致（`grep -c '% \[p\.'` = 8）。
注：p.163 的页标记落在 3.1.16 末句**段中**（原书此处断页断句），因此该处标记前后不留空行，以保持同一自然段不被拆开。

## 四、公式编号清单（均与源文一致）

| 编号 | 位置 | 内容 |
| --- | --- | --- |
| (3.1.1.1) | 3.1.1 | 手征 $I$-运算的定义 |
| (3.1.2.1) | 3.1.2 | 复合映射 |
| (3.1.2.2) | 3.1.2 | $h_{I,i_0}$ 结构映射 |
| (3.1.4.1) | 3.1.4 | $\varepsilon_I$ 同构 |
| (3.1.10.1) | 3.1.10(i) | $\alpha(I,S)_l$ 典范同构 |
| (3.1.13.1) | 3.1.13(i) | 典范同构（第一次） |
| (3.1.13.1) | 3.1.13 证明 | 短正合列（第二次，见「存疑」1） |
| (3.1.16.1) | 3.1.16 | $(\mathfrak g,K)$-模情形的手征运算 |
| (3.1.16.2) | 3.1.16 | 伪张量函子 |
| (3.2.1.1) | 3.2.1 | $\beta_I$ |
| (3.2.1.2) | 3.2.1 | $\beta$ |
| (3.2.2.1) | 3.2.2 | $\alpha$ |
| (3.2.2.2) | 3.2.2 | $\alpha_I$ |
| (3.2.4.1) | 3.2.4 | 典范满射 |
| (3.2.4.2) | 3.2.4 | 滤过 |
| (3.2.4.3) | 3.2.4 | 典范嵌入 |
| (3.2.5.1) | 3.2.5 | $\mathcal M(X)^{cl}\hookrightarrow\mathcal M(X)^c$ |

无编号的展示公式：3.1.2 的四行链式复合、3.1.5 的 $\kappa$、3.1.11 前后的内联式、3.1.12 的单位运算复合、3.1.15 的 $\operatorname{Hom}_{\mathcal D^{\boxtimes I}_X\boxtimes\mathcal O_X}$ 定义、3.2.2 的复合链。

## 五、存疑与处理（均照录原文，未擅改）

1. **(3.1.13.1) 在原书中重复出现两次**（PDF p.163 已用页面图放大确认）：一次标注 3.1.13(i) 的典范同构，一次标注同一段证明中的短正合列。按「编号必须与源文完全一致」保留两处均为 `(3.1.13.1)`，未擅自改为 (3.1.13.2)。
2. **p.161 印作 $\omega_{X^I}[I]$**（3.1.8：「$C(\omega)_{X^I}$ 是 $\omega_{X^I}[I]$ 在 $\mathcal M(X^I)^{sp}$ 中的一个消解」）。上下文（3.1.9 与 3.1.5 的证明）均作 $\omega_{X^I}[|I|]=(\omega_X[1])^{\boxtimes I}$，此处疑为排版漏掉绝对值竖线。**照录为 `[I]`**，未补 `|·|`。
3. **p.163 前向引用 (3.2.4.1)**：3.1.13 证明中写「由于 $\operatorname{Hom}(\cdots)=0$，(3.2.4.1) 给出典范同构」。按文意应为 (3.1.13.1)（即紧邻的短正合列），(3.2.4.1) 在十余页之后且内容不相关。**照录为 (3.2.4.1)**。
4. **§3.2 节标题**：源文 `Relation to "classical" operations`（字面「与"经典"运算的联系」）。按任务书冻结译名作 `与“经典”情形的联系`，未改。
5. **题词处理**：原书题词为俄文，另附英译脚注。译文按 STYLE_GUIDE 将题词译为中文置于 `quote`，署名行与出处保留原书形式，原书脚注（英译原文）以 `【原书脚注】` 形式保留在 `\footnotetext` 中。俄文原形未排入正文（与 02-01 处理俄文题词的做法一致）。
6. **p.166 末尾出现 §3.3 标题**（`Chiral algebras and modules`），按任务书块尾（`with them.`）**不属于本块**，未译。

## 六、术语

按 `术语表.tsv`（冻结）译：chiral → 手征；chiral algebra → 手征代数；chiral operation → 手征运算；pseudo-tensor category/structure → 伪张量范畴/结构；operad → operad（首见「operad（运算元）」）；étale → étale；de Rham → de Rham；Lie* 代数（星号照录）；D-模；构型空间；Cousin 复形；Chevalley；Harish-Chandra。

本块新增、已在译文中以「中文（English）」首现并登记（表中原无）：

| English | 中文 |
| --- | --- |
| chiral $I$-operation | 手征 $I$-运算 |
| chiral pairing | 手征配对 |
| chiral polydifferential operator | 手征多微分算子 |
| chiral structure | 手征结构 |
| special (filtration) | 特殊的（滤过） |
| unit operation | 单位运算 |
| $L$-compatible | $L$-相容的 |
| classical limit | 经典极限 |
| injective envelope | 内射包 |
| diagonal divisor | 对角除子 |
| trace map | 迹映射 |
| residue morphism | 留数态射 |
| weight filtration | 权滤过 |
| mixed Hodge module | 混合 Hodge 模 |
| configuration space | 构型空间 |
| small disc operad | 小圆盘 operad |

固定不译：operad、Ran 空间、étale、Hodge、Tate、Chevalley、Kazhdan、Gelfand、Harish-Chandra、Riemann-Hilbert、Grothendieck、Jacobi、Leibniz、Chevalley、Moyal（本块未现）、DG、c-栈、c-秩。

## 七、自检结果

```
$ grep -c '\srcnum' chapters/03-01.tex
22
$ grep -c '^% \[p\.' chapters/03-01.tex
8
$ grep -o '% \[p\.[0-9]*\]' | sort -u     → p157 p158 p159 p160 p161 p162 p163 p164
$ \begin / \end 配对：equation* 18/18、aligned 1/1、quote 1/1、flushright 1/1
$ 花括号深度归零（忽略 \{ \} 与注释后扫描）
$ 行内 $ 计数 878（偶数，含 \text 内公式）
$ Markdown 围栏：0
$ \documentclass / \begin{document}：无（仅章节文件）
```

**试编译**：`源码/test_0301.tex`（`\input{preamble}` + `\mainmatter` + `\input{chapters/03-01}`）经 xelatex 两遍，**exit 0，7 页，0 Overfull / 0 Underfull / 0 error**。已逐页目视核对渲染结果（章首题词、18 个展示公式、脚注 1–6、页脚页码）。测试文件已删除。

## 八、内容完整性说明

不省略、不合并、不概括：章首题词与脚注、§3.1 导言段、3.1.1–3.1.16 全部正文与 4 个证明、练习 (i)(ii)、§3.2 导言段、3.2.1–3.2.6、全部 6 个原书脚注，均逐句对译。原书 `EXERCISES.` 以 `\bdhead{练习.}` 起段，`REMARK`/`Proof`/`Proof of Lemma` 分别以 `\bdhead{注.}`/`\bdhead{证明.}`/`\bdhead{引理的证明.}` 起段；带编号的 `THEOREM`/`LEMMA`/`REMARKS`/`VARIANTS`/`The setting of Harish-Chandra modules` 统一写作 `\srcnum{...}\textbf{定理.}` 等行内粗体，全块体例一致。

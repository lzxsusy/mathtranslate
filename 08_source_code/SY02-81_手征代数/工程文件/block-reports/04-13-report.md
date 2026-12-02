# 块报告 · 04-13

> 全书最后一批（第 4 章末块，也是全书末块）。

## 一、页范围与规模

- 底本：`C:\Users\admin\Downloads\bd_src\chunks_v2\04-13.txt`（UTF-8，70 行，4 268 字节）
- 输出：`C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters\04-13.tex`（30 行，5 486 字节）
- 原书印刷页 **p.359–p.360**（PDF p.361–p.362），共 **2 页**
- 编号段落 **4 个**：`4.9.4.`、`4.9.5.`、`4.9.6.`、`4.9.7.`
- 页标记 **2 个**（p.359、p.360）
- 带号公式 **1 个**：(4.9.7.1)
- 中文字数（汉字计，正文不含注释行）：**694**
- 块首：本块从 p.359 中部（4.9.4）起，属**续块**，故首行即 `% [p.359]` + `\srcnum{4.9.4.}`，未补 `\chapter`/`\section`（4.9 节标题 “Chiral Homology of Lattice Chiral Algebras” 及其前几段在 p.358 顶部，属 04-12）。

## 二、编号段落清单

| 编号 | 页 | 内容一句话 |
|---|---|---|
| 4.9.4. | 359 | “定理的证明”：先验证手征同调与 (4.9.3.1) 右端有同样的消没性质——引理 $\delta_\lambda(\gamma)\neq0\Rightarrow C^{ch}(X,A)^\gamma=0$ 及其证明（Lie$^*$ 子代数 $\alpha^\theta:\mathfrak{t}^\theta_{\mathbb{D}}\hookrightarrow A^0$、$\mathfrak{t}=\Gamma(X,h(\mathfrak{t}_{\mathbb{D}}))$ 的伴随作用、特征标 $\kappa(\gamma)$ 与 $-\deg\mathfrak{F}^\vee$） |
| 4.9.5. | 360 | ind-$X^I$-概形 $\mathcal{D}iv(X,\Gamma)_{X^I}$、$\mathbb{S}^\circ$-图表、投影 $\varphi:\mathcal{D}iv\to\mathcal{T}ors(X,T)$（形式光滑）与 $\phi:\mathcal{D}iv\to Tors(X,T)$；固定 $\gamma$ 后置 $\mathcal{P},P,\mathcal{G}_{X^I}$，投影 $\pi$ 与 $\mathcal{G}_{X^\mathbb{S}}\xrightarrow{\varphi}\mathcal{P}\to P$，$\lambda$ 是 $\mathcal{P}$ 上的超线丛 |
| 4.9.6. | 360 | 回顾 [BD] 7.11.4：$\mathcal{O}^!$-模的定义、$L\otimes M$、$p_!M=\bigcup p|_{Z*}M_Z$、$\Gamma_c(Y,M)$；对偶复形 $D_Q$（Cousin 复形，[Ha]）、$D_Y$、迹映射 $\operatorname{tr}_p:p_!D_Y\to D_B$ |
| 4.9.7. | 360 | $\mathcal{G}_{X^I}=\operatorname{Spf}R$ 上的 $\mathcal{O}^!$-模与离散 $R$-模的等同、$\pi_!$ 与右伴随 $\pi^!=\mathcal{H}om_{\mathcal{O}_{X^I}}(R,-)=\bigcup\mathcal{H}om(R_\alpha,-)$；$D_{\mathcal{G}_{X^I}}=\pi^!D_{X^I}$、$\pi_!(\phi^*\lambda\otimes D)$ 是右 $\mathcal{D}_{X^I}$-复形；$!$-复形、可容许性；命题与 (4.9.7.1) |

## 三、新术语（术语表未收，建议 Lead 合并）

| english | 建议中译 | 依据 |
|---|---|---|
| character (of a Lie algebra action) | 特征标（character） | 3.10.9 处 $A^\gamma$ 按 $\kappa(\gamma)\in\Gamma^\vee$ 作用 |
| $\mathcal{O}^!$-module | $\mathcal{O}^!$-模 | 保留上标 `!`，不作“感叹模” |
| ind-finite type | 归纳有限型 | 同 03-14 “归纳有限（ind-finite）” |
| ind-proper | 归纳紧合 | 与 proper=紧合一致 |
| meromorphic trivialization | 亚纯平凡化 | — |
| dualizing complex | 对偶复形 | 术语表 |
| Cousin complex | Cousin 复形 | 保留 Cousin |
| trace map | 迹映射 | — |
| projective limit | 投射极限 | 术语表 |
| discrete $R$-module | 离散 $R$-模 | — |
| invertible topological $R$-module | 可逆的拓扑 $R$-模 | — |
| right adjoint / exact functor | 右伴随 / 正合函子 | — |
| $!$-complex | $!$-复形 | 原书即写 “a !-complex” |
| admissible (right $\mathcal{D}$-complex) | 可容许的（右 $\mathcal{D}$-复形） | 术语表 |
| super line bundle | 超线丛 | 同 03-16 |
| picture（our picture / γ-component） | 图景 / 图景的 $\gamma$-分量 | 全书沿用 |

## 四、存疑公式与记号决定

1. **$\varphi$ 与 $\phi$ 的区分（关键）**：原书 p.360 先写“典范投影 $\varphi=\varphi_I:\mathcal{D}iv(X,\Gamma)_{X^I}\to\mathcal{T}ors(X,T)$”（到**叠** $\mathcal{T}ors$，花体 T），再写“我们的 $\varphi$ 给出投影 $\phi=\phi_I:\mathcal{D}iv\to Tors(X,T)$”（到**粗模空间** $Tors$，正体 T）。二者字形经放大核对：$\varphi$ 为带圈的 varphi，$\phi$ 为竖笔贯穿的 phi；p.360 下半（4.9.7）“acts along the fibers of $\phi$”、“the line bundle $\phi^*\lambda$” 与 (4.9.7.1) 中的 $\phi^*\lambda$ 全部是 **$\phi$**（源文 PDF 文本层误作 `φ`，以页面图为准）。已严格按此区分：`\mathcal{T}ors` vs `Tors`，`\varphi` vs `\phi`。
2. **$\mathfrak{t}$ 与 $\mathbb{D}$**：4.9.4 证明中为 fraktur $\mathfrak{t}$，下标放大核对为 blackboard $\mathbb{D}$（非 fraktur D），故写 `\mathfrak{t}_{\mathbb{D}}`、`\mathfrak{t}^\theta_{\mathbb{D}}`；$\mathfrak{F}$ 亦为 fraktur F（源文本层作 F）。
3. **`\mathbb{S}` 与 $\mathbb{S}^\circ$**：源文 “an $\mathbb{S}^\circ$-diagram”，照录上标 $\circ$，译“$\mathbb{S}^\circ$-图表”。
4. **$\mathrm{CM}(X^{\mathbb{S}})$**：原文印花体 $\mathcal{CM}$，按全书既有约定（04-08.tex 等处统一用 `\mathrm{CM}`）写 `\mathrm{CM}`；$C(A)^\gamma_{X^{\mathbb{S}}}$ 的 $C$ 原文即为正体斜体，未加花体。
5. **$\mathcal{D}iv$ 与 $\mathcal{G}$**：沿用 03-16.tex 的宏 `\DD iv`、`\GG`（= `\mathcal{D}iv`、`\mathcal{G}`），与全书一致。
6. **$D_{X^I}$ 与 $\mathcal{D}_{X^I}$ 不同**：$D$（正体）= 对偶复形；$\mathcal{D}$（花体）= 微分算子环，故写 `D_{X^I}` 与 `\DD_{X^I}`，二者同句出现（“$D_{X^I}$ is a right $\mathcal{D}_{X^I}$-complex”）。
7. **$p_!M$ 的上标 `!` 与 $\bigcup$**：源文为 $\bigcup p|_{Z*}M_Z$（`\bigcup` 无上下限），照录。
8. **$\mathcal{H}om$**：按 02-05.tex 写法 `\HH\mathrm{om}`（$\mathcal{H}\mathrm{om}$）。

## 五、与源文不一致处

- 无省略、无合并、无概括；Lemma./Proof./Proposition. 均译出（`\bdhead{引理.}`、`\bdhead{证明.}`、`\bdhead{命题.}`）。
- **脚注 83、84 未译（须 Lead 留意）**：p.361 页脚有两条脚注——
  `83 I.e., invariant with respect to the involution γ ↦ −γ.`
  `84 The category of A-modules was described in 3.10.13 and 3.10.14.`
  其锚点分别在 **4.9.2 的引理**（“If θ is symmetric,^83”）与 **4.9.3 的 Remarks (iii)**（“with coefficients^84”），均属上一块 **04-12** 的正文范围；源文分块把页脚并按 PDF 页放进了 04-13.txt。查 04-12.txt 结尾止于 “(iii) … left to the inquisitive reader.”，未含脚注正文。为避免与 04-12 重复或错置锚点，本块**不译**这两条，仅在 tex 第 8 行以 `%` 注释留痕。若 04-12 报告确认其亦未译，请 Lead 决定补到 04-12 的对应锚点处。
- 页眉（running head “4.9. CHIRAL HOMOLOGY OF LATTICE CHIRAL ALGEBRAS”/“4. GLOBAL THEORY: CHIRAL HOMOLOGY”）与页码未抄入正文。
- 页界落在段间（p.359→p.360 恰在 4.9.4 证明结束、4.9.5 开始处），页标记独占一行，不打断句子。

## 六、自检结果

- `grep -c '\srcnum'` = **4** ✓（源文编号段落 4 个，与任务书一致）
- `grep -c '% \[p\.'` = **2** ✓（p.359、p.360）
- `grep -c '\tag{'` = **1** ✓（(4.9.7.1)）
- 花括号净差 0 ✓；`\begin{equation*}`/`\end{equation*}` 各 1、配对 ✓；`$` 成对 ✓
- 无 `\documentclass`/`\usepackage`/`\newcommand`/`\label`/`\ref`/`\cite`/Markdown 围栏 ✓；无反斜杠双写 ✓
- 用 `test_0413.tex`（`\input{preamble}` + `\input{chapters/04-13}`）实编译：**xelatex 通过，1 页，0 error，0 Overfull，0 Missing character** ✓
- 通读检查：无整句英文残留（保留 Lie$^*$、Cousin、Spf、ind-、torsor 括注与文献标签 [BD]、[Ha]）

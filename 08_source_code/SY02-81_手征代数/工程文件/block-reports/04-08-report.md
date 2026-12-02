# 块报告 · 04-08

## 一、页范围与规模

- 底本：`C:\Users\admin\Downloads\bd_src\chunks_v2\04-08.txt`（UTF-8，523 行，21 134 字节）
- 输出：`C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters\04-08.tex`（210 行）
- 原书印刷页 **p.323–p.330**（PDF p.325–p.332），共 **8 页**
- 编号段落 **10 个**：`4.3.13.`、`4.4.1`、`4.4.2.`、`4.4.3.`、`4.4.4.`、`4.4.5.`、`4.4.6.`、`4.4.7.`、`4.4.8.`、`4.4.9.`
- 页标记 **8 个**（p.323…p.330）
- 带号公式 **18 个**：(4.4.1.1)–(4.4.1.4)、(4.4.2.1)、(4.4.3.1)–(4.4.3.5)、(4.4.4.1)、(4.4.5.1)、(4.4.6.1)、(4.4.7.1)–(4.4.7.2)、(4.4.8.1)、(4.4.9.1)–(4.4.9.2)
- 另有 **5 个源文无编号的行间公式**（按 `\[ \]` 处理）：p.325 的 Čech 双复形第 $n$ 列、p.327 的 $I(Q)$ 复合与 $\xi$ 复合、p.330 的 $\Gamma(U^{(m+n)},\cdot)\to\Gamma(U^{(m+n)},\cdot)$ 与 $\sum_{m\ge0,n>0}\Gamma(\cdot)$ 展开式（原书前三处为行内公式，为清晰起见改排为行间公式，文字未增删）
- 中文字数（汉字计）：**2885**
- 交换图 **1 个**（(4.4.1.4)，`tikzcd`）

## 二、编号段落数与任务书的差异（须 Lead 留意）

任务书写“编号段落 **9** 个，首 `4.3.13.`，末 `4.4.9.`”，与源文实际 **10** 个不符。原因是机械计数用的正则 `^4\.\d+\.\d+\.` 需要编号后跟句点，而源文 p.324 的
`4.4.1 Correlators.` **编号后没有句点**（该段首行作“4.4.1 Correlators.”，与 4.4.2.、4.4.3. 等写法不同），因此被漏计。

逐页核对：4.3.13.(p.323)、4.4.1(p.324)、4.4.2.(p.325)、4.4.3.(p.325)、4.4.4.(p.327)、4.4.5.(p.327)、4.4.6.(p.328)、4.4.7.(p.328)、4.4.8.(p.329)、4.4.9.(p.329)，无多无少。本块按用户指令“以源文编号段落为准”，写 **10 个 `\srcnum`**，并在 4.4.1 处保留源文的写法 `\srcnum{4.4.1}`（无尾点），其余照录尾点（如 `\srcnum{4.4.2.}`）。

## 三、编号段落清单

| 编号 | 内容一句话 |
|---|---|
| 4.3.13. | 问题：手征 $R$-代数的同调是否关于 $\Spec\langle R\rangle$ 的 Zariski/étale 拓扑有局部来源；RDif-代数、$D_X$-空间 $\mathcal{Y}$、$\mathcal{Y}_{Dif}$ 上的推广 |
| 4.4.1 | 关联子：态射 (4.4.1.1)、相容性 (4.4.1.2)、$n$ 点关联子 (4.4.1.3)、练习图 (4.4.1.4) |
| 4.4.2. | 带支撑上同调定义 $C^{ch}(X,A)_{(x_s)}$，命题 (4.4.2.1) 与 Čech 消解证明 |
| 4.4.3. | $\tilde A_s=\Cone(A\to j_{s*}j^*_sA)$，命题 (4.4.3.1)，(4.4.3.2)–(4.4.3.4)，$P=\bigoplus\Cone(\OO_X\to j_{s*}\OO_{U_s})[-1]$ 与 $A\otimes\Sym P$ 的证明；注 (i)(4.4.3.5)、注 (ii) |
| 4.4.4. | $H^{ch}_0$ 作为余不变量：$H^{ch}_{<0}=0$、$d^1_{1,0}$ 的描述、(4.4.4.1)、与关联子映射一致的注 |
| 4.4.5. | 用生成子 $P_{U_S}$ 计算余不变量：命题 (4.4.5.1) 与证明 (i)(ii)(iii)（含脚注 49、50） |
| 4.4.6. | 相对版本：$P^\natural_{U^{(S)}}$、$A^\natural_{U^{(S)}}$、(4.4.6.1)；例：Kac-Moody $\mathfrak{g}^\kappa_{\mathbb{D}}$ 与 KZ 方程 |
| 4.4.7. | $M\otimes A$ 是手征 $A$-模；命题 (4.4.7.1) 与证明、推论 (4.4.7.2) |
| 4.4.8. | $A^+=A\oplus\omega$：命题 (4.4.8.1)，用 Cousin 滤过与 $\mathrm{gr}_n$ 的证明；关于 $\mathrm{Ho}\mathcal{BV}$/$\mathrm{Ho}\mathcal{BV}_u$ 的注 |
| 4.4.9. | 相对 Chevalley-Cousin 复形 $C(B,A)_{\mathbb{P}\mathbb{Q}}$、(4.4.9.1)，微分与 $\mu_A$，Cousin 谱序列 (4.4.9.2)，命题（嵌入是拟同构）与证明 |

节标题：p.323 的 `4.4. Correlators and coinvariants` 位于本块内部（4.3.13 之后），按任务书标准中译写成 `\section{关联子与余不变量}`；块首本身是编号段落，未补 `\chapter`/`\section`。

## 四、新术语（术语表未收，建议 Lead 合并）

| english | 建议中译 | 依据 |
|---|---|---|
| correlator (function) / $n$-point correlator | 关联子（函数）/ $n$ 点关联子 | 4.4 标题与术语表；函数义处补“函数” |
| coinvariants | 余不变量 | 术语表 |
| conformal block | 共形块 | 术语表；p.324 “space of conformal blocks” |
| (with) support in | 以…为支撑 | 层论标准 |
| $r$-preimage | $r$-原像 | — |
| admissible $D$-complex | 可容许 $D$-复形 | 04-05 已用“可容许” |
| constant $D$-module | 常 $D$-模 | — |
| binary chiral operation | 二元手征运算 | — |
| (commutative) filtration | （交换）滤过 | — |
| increasing filtration / filtered quasi-isomorphism | 递增滤过 / 滤过拟同构 | — |
| Cousin filtration | Cousin 滤过 | 保留 Cousin |
| topological associative algebra | 拓扑结合代数 | — |
| Tor-independent | Tor-无关 | — |
| twisted enveloping algebra | 扭包络代数 | — |
| Kac-Moody extension | Kac-Moody 扩张 | 人名保留 |
| relative Chevalley-Cousin complex | 相对 Chevalley-Cousin 复形 | 保留人名 |
| unit / unital / non-unital | 单位 / 含幺 / 非含幺 | 同 04-05 |
| adding a unit | 添加单位 | 同 04-05 |
| homotopically $\OO_X$-flat | 同伦 $\OO_X$-平坦 | — |
| acyclic off $x_s$ | 在 $x_s$ 之外无环 | 04-05 “无环的” |
| left inverse | 左逆 | — |

## 五、存疑公式与记号决定

1. **p.324，(4.4.1.1)**：$\langle\ \rangle$ 的下标经放大核对为 **$I$**（源文本层亦作 `⟨⟩I`），按原书照录为 `\langle\ \rangle_I`；同页其余无下标的 `⟨ ⟩` 保持无下标。若 04-07 对 4.3 中的同一记号另有写法，请统一。
2. **p.326，(4.4.3.4)**：$\alpha$ 方向为 $C(A,\{\tilde A_s\})\xleftarrow{\alpha}\tilde C\xrightarrow{\beta}C(A)$（$\alpha$ 是逆向箭头），已按图核对。
3. **p.327，(4.4.3.5)** 前一句“{x_t} ⊂ X∖{x_s}”的脚注 49 锚点在 (4.4.4.1) 之后（源文 `(4.4.4.1),49`），照录位置。
4. **p.328，(4.4.6.1)** 与脚注：源文 $A^{as}_{x_{s_0}}$ 的 `as` 上标照录（未改作 $\mathrm{as}$ 或 $A^{\mathrm{ass}}$）。
5. **p.330**：源文 `C(B,A)_{PQ}` 定义于 $X^S$（原文如此，虽上下文按 $X^I$ 逐个定义），照录 $X^S$；同页源文出现 `C^{ch}(X, B.A)_{PQ}`（句点笔误），统一按 `C^{ch}(X,B,A)_{PQ}` 译写并在报告中记录。
6. **上标 $C^{ch}$ 与 $\mathbb{P}\mathbb{Q}$**：本块按原书**排印**一律用上标（$C^{ch}(X,A)$、$\mathbb{P}\mathbb{Q}$，p.327 放大图确认 ch 为上标）。已完成的 04-05.tex 用下标 `C_{ch}` 与 `P Q`（16 处），属全书级不一致，本块未改动 04-05，建议 Lead 统一后再定稿。
7. **p.329 的 $\mathrm{gr}_n$ 两式**：源文一行内含两个长公式，已按行间公式排（`\[ \]` 内两式以 `\xrightarrow{\sim}` 连接），未拆成两个编号。
8. **p.330 的 $\sum_{m\ge0,n>0}$ 展开式**：源文为行间公式，初稿写作行内导致 Overfull（97.7pt），已改为行间公式，编译无 Overfull。

## 六、与源文不一致处

- 无省略、无合并、无概括；无编号的 Remark./Example./Exercise./Proposition./Corollary./Proof. 全部译出。
- 脚注 4 个（47–50）全部译出，用 `\footnote`，编号由 LaTeX 自动（本块为 1–4）。
- 页界落在句中时，页标记以注释行插在句中（`%` 不产生空格，不影响中文连排）：p.324、p.325、p.330 的页界均落在句子中间。
- 页眉（running head “4.4. CORRELATORS AND COINVARIANTS”/“4. GLOBAL THEORY: CHIRAL HOMOLOGY”）与页码未抄入正文。
- p.332（印刷 330）页面上还有 4.5 节标题与开头数段，**不属本块**（源文块尾止于 4.4.9 证明的 □），未译。

## 七、自检结果

- `grep -c '\srcnum'` = **10** ✓（与源文实际编号段落数一致；任务书作 9，差异见第二节）
- `grep -c '% \[p\.'` = **8** ✓（p.323–p.330）
- `grep -c '\tag{'` = **18** ✓
- 花括号 `{`/`}` = 726/726 ✓；`\begin{...}`/`\end{...}` 各 19 个，配对 ✓（18 个 `equation*` + 1 个 `tikzcd`）；`$` 成对 ✓
- 无 `\documentclass`/`\usepackage`/`\newcommand`/`\label`/`\ref`/`\cite`/Markdown 围栏 ✓
- 全文仅 1 处 `\\`，为 `tikzcd` 换行必需，无转义性双反斜杠 ✓
- 用 `test_0408.tex`（`\input{preamble}` + `\input{chapters/04-08}`）实编译：**xelatex 通过，6 页，0 error，0 Overfull** ✓
- 通读检查：无整句英文残留（保留 étale、de Rham、Čech、Hochschild-Serre、Feigin-Fuchs、Knizhnik-Zamolodchikov、Kac-Moody、Cousin 等固定不译词与人名/文献标签）

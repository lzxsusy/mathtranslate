# 校订报告 02-15

- 底本：Beilinson–Drinfeld, *Chiral Algebras*，原书 **p.154–p.156**（PDF p.156–p.158）
- 源文：`bd_src/chunks_v2/02-15.txt`（131 行；页标记 3 个）
- 译稿：`源码/chapters/02-15.tex`（66 行）
- 对照材料：`bd_src/pages/p156.png`–`p158.png`（对 p.155 的 $\dim\mathfrak g/\mathfrak k$、$B_G$、两处 $(p_1(k),p_1(k'))$、$Y$ 与 $\mathcal Y$ 字形，p.156 的 $\operatorname{Sym}$ 式、p.158 的 $B_G$ 与 $\mathcal D$ 作 3–4 倍局部放大）；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`

## 结论

**已修 5 处：P1 3 处，P2 2 处。** 逐段对照源文并回看页面图：3 个编号段落（2.9.10.–2.9.12.）、7 个无编号小节、2 条脚注、3 个页标记全部对应，无漏段、无编号错位、无整段英文残留。P1 均为符号字形错误：例 (ii) 中 $\mathfrak g/\mathfrak k$ 的 $\mathfrak k$（Fraktur k，$K$ 的李代数）误作普通 $k$（本书中 $k$ 是基域，语义不同）；分类叠 $B_G$ 的 $G$ 下标漏成 $BG$（两处）。另修 P2 两处（花体 $\mathcal D$、首句重复拗口）。

## P1 修改（3 处）

### P1-1　原书 p.155（PDF p.157），2.9.10 例 (ii)：$\mathfrak g/\mathfrak k$ 的 $\mathfrak k$ 误作普通 $k$（2 处）

- 原文：For $G$ as in 2.9.7 with $\dim\mathfrak g/\mathfrak k<\infty$ the classifying stack $B_G$ is a c-stack of c-rank equal to $\dim\mathfrak g/\mathfrak k$.
- 原译（行 35）：`若 $\dim\mathfrak g/k<\infty$，则分类叠 $BG$ 是 c-栈，其 c-秩等于 $\dim\mathfrak g/k$。`
- 改后（行 35）：`若 $\dim\mathfrak g/\mathfrak k<\infty$，则分类叠 $B_G$ 是 c-栈，其 c-秩等于 $\dim\mathfrak g/\mathfrak k$。`
- 依据：页面图 p.157 放大 3 倍，分母是 **Fraktur $\mathfrak k$**（$K$ 的李代数）；与同书 `02-14.tex:98`、`02-14.tex:100` 的 $\dim\mathfrak g/\mathfrak k$ 写法一致。原译作普通 $k$，而全书的 $k$ 是基域，$\mathfrak g/k$ 会被误读为“$\mathfrak g$ 模基域”。

### P1-2　原书 p.155（PDF p.157），例 (ii)：分类叠记号 $B_G$ 漏下标

- 原文：the classifying stack $B_G$ is a c-stack of c-rank equal to $\dim\mathfrak g/\mathfrak k$.
- 原译（行 35）：`$BG$`
- 改后（行 35）：`$B_G$`
- 依据：页面图 p.157 明确印作 $B_G$（$G$ 为下标）；$BG$ 与 $B_G$ 在本书记号中不是同一对象。

### P1-3　原书 p.156（PDF p.158），末段 Remark：同一记号 $B_G$

- 原文：… the composition of the pull-back functors for the c-morphisms $X^-\xleftarrow{\ \sim\ }G\setminus Y\to B_G$.
- 原译（行 66）：`… $X^-\xleftarrow{\ \sim\ }G\setminus Y\to BG$ 的拉回函子的复合。`
- 改后（行 66）：`… $X^-\xleftarrow{\ \sim\ }G\setminus Y\to B_G$ 的拉回函子的复合。`
- 依据：页面图 p.158 放大确认 $B_G$ 的 $G$ 为下标。

## P2 修改（2 处）

| # | 位置 | 原文 | 原译 | 改后 | 理由 |
|---|---|---|---|---|---|
| 1 | 行 66（p.156） | the category of left $\mathcal D$-modules $\mathcal M^\ell(X)$ | 左 `$D$-模` | 左 `$\mathcal{D}$-模` | 底本为花体 $\mathcal D$；`02-13.tex`、`02-14.tex` 均作 `\mathcal{D}`，块内须统一 |
| 2 | 行 2（p.154） | a general setting which includes the settings of 2.9.4 and 2.9.7 | 该框架包含 2.9.4 与 2.9.7 的框架 | 该框架涵盖 2.9.4 与 2.9.7 的情形 | “框架包含……的框架”重复拗口；setting 译“情形”，与 2.9.7 标题“Harish-Chandra 模的情形”一致 |

## 遗留疑点（2 处，均照录未改）

1. **“on $Y$”**（原书 p.155，证明第 2 段；译文行 45）。底本作 “a larger formal groupoid $\mathcal G$ on $Y$”，此处 $Y$ 为**罗马体**（页面图放大确认，与同段花体 $\mathcal Y$ 字形不同）。按文意群胚应作用于 $Z$（下文商叠为 $Z/\mathcal G$，$\mathcal G^\ell,\mathcal G^r$ 均为 $Z\times Z$ 上的形式概形），疑为底本把 $Z$ 误排作 $Y$。译文照录“$Y$ 上”，不擅改。
2. **第二处 $(p_1(k),p_1(k'))$**（原书 p.155，证明第 4 段；译文行 51）。$g^\ell$ 与 $g^r$ 两点并列，底本**两处均印作 $p_1$**；按 $\mathcal L_{\mathcal K}=p_1^\dagger\mathcal L_Z=p_2^\dagger\mathcal L_Z$ 及 $\ell/r$ 与 $p_1/p_2$ 的对应，第二处理应为 $p_2$。底本如此，照录未改。

## 覆盖率

- 编号段落：**3/3**（2.9.10.、2.9.11.、2.9.12.；`\srcnum` 计数 3，与源文逐一相符）。任务书未给本块编号段落数，以源文为准；`2.9.3`、`2.9.4`、`2.9.5`、`2.9.6.1`、`2.9.7`、`2.9.8.1`、`2.9.10`、`2.9.11` 均在句中，未被误计为段首编号。
- 无编号小节：**7/7** —— 定义.（行 22，Definition）、注.（行 27，Remarks (i)(ii)）、例.（行 31，Examples (o)(i)(ii)）、命题.（行 41）、证明.（行 43）、命题.（行 62）、注.（行 66，Remark）。
- 页标记：**3/3**（`% [p.154]` 行 1、`% [p.155]` 行 24、`% [p.156]` 行 57），分页位置与底本一致（p.155 断在 Definition 之后“Thus c-stacks…”之前，p.156 断在 2.9.12 之后“For example…”之前）。
- 脚注：**2/2**（131：类对右复合的稳定性；132：“单位元”处的形式完备化）。
- 带号公式：本块源文**无**带号行间公式（0/0）；唯一行间公式为 $\operatorname{Sym}_{\mathcal O_F/\mathcal J}(\mathcal J/\mathcal J^2)\xrightarrow{\ \sim\ }\Sigma\,\mathcal J^a/\mathcal J^{a+1}$（无编号），已对照 p.156 放大核对：$\Sigma$ 未标求和指标，照录。
- 块边界：p.154 顶部 (2.9.9.2) 与 Exercises (i)(ii) 属 02-14（已核 `02-14.tex` 末尾），本块未重复收录，衔接正确。

## 逐条核对记录（六条检查线）

1. **覆盖**：见上（编号 3/3、无编号 7/7、页 3/3、脚注 2/2）；(a)(b)(c) 三段及 “We need a dictionary.” 逐句对应。
2. **公式**（逐条对照 p.156–p.158，必要时 3–4 倍放大）：$\operatorname{Sym}_{\mathcal O_F/\mathcal J}(\mathcal J/\mathcal J^2)\xrightarrow{\sim}\Sigma\,\mathcal J^a/\mathcal J^{a+1}$；$(gr,k)=(g,rk)$（$g\in\hat{\mathcal G}$、$r\in\hat{\mathcal K}$、$k\in\mathcal K$）；$\mathcal G^\ell=\hat{\mathcal G}\times_Z\mathcal K/\!\sim$、$\mathcal G^r=\mathcal K\times_Z\hat{\mathcal G}/\!\sim$；$\nu:\mathcal G^\ell\xrightarrow{\sim}\mathcal G^r$；$\mathcal L_{\mathcal K}=p_1^\dagger\mathcal L_Z=p_2^\dagger\mathcal L_Z$；$f^*N\xrightarrow{\sim}f'^*N$、$(fg)^*N\xrightarrow{\sim}g^*f^*N$；$X^-\xleftarrow{\sim}G\setminus Y\to B_G$——符号、上下标、箭头方向均与底本一致，无 $\boxtimes/\otimes$ 混用（本块无此类符号）。
3. **术语**：c-栈、李代数胚、群胚、形式概形、代数叠、商叠、分类叠、局部自由、拟凝聚、阿贝尔增广复合伪张量范畴、增广伪张量函子均与术语表及 `02-13.tex`、`02-14.tex` 一致；首现括注仅保留在第一次（space morphism、schematic morphism、formal direction、$\mathcal J$-adic topology、c-morphism、c-covering、c-stack），后文未重复；未见张冠李戴。
4. **指代**：2.9.3、2.9.4、2.9.5、2.9.6.1、2.9.7、2.9.8.1 的交叉引用与源文一一对应，未因重排错位。
5. **数学**：$\operatorname{Ker}\phi=0$、$\operatorname{Coker}\phi$ 局部自由秩 $n$ $\Rightarrow$ c-栈 $\mathcal Y/\mathcal L$ 秩 $n$；证明中 $Z\to\mathcal Y$ 光滑覆盖、$\mathcal K=Z\times_{\mathcal Y}Z$、$\hat{\mathcal G}\supset\hat{\mathcal K}$、$\mathcal G^\ell/\mathcal G^r$ 的商与粘合、$\nu$ 良定义；命题“c-栈上 $\mathcal M(\mathcal Q)$ 是阿贝尔增广复合伪张量范畴，c-态射的拉回函子是增广伪张量函子”均与源文一致，假设、量词、左右方向无误。
6. **机械**：66 行不变；`$` 372 个成对；花括号 53/53；无 `\begin/\end` 环境、无 `\tag`、无 `\label/\ref/\cite`、无 Markdown 围栏；无整段英文残留。

## 自检数据

| 项目 | 结果 |
|---|---|
| `\srcnum` 计数 | 3 |
| 页标记 | 3（p.154/155/156） |
| `$` 配对 | 372，偶数，逐行无奇数行 |
| 花括号 | 53/53 |
| 环境/`\tag`/`\label` | 0/0/0 |
| 遗留疑点 | 2（均照录） |

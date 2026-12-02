# 校订报告 01-03（第 1 章 §1.3–§1.4）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.26–34（PDF p.028–p.036）；源文 `bd_src/chunks_v2/01-03.txt`（849 行）
- 译稿：`源码/chapters/01-03.tex`（371 行；`% [p.26]` 的 1.3.6 起，至 1.4.3 例末句"……与作用 $a\mapsto a_{M_{j_0}}\otimes(\otimes \mathrm{id}_{M_j})_{j\neq j_0}$ 一致。"止）
- 对照材料：`bd_src/pages/p028.png`–`p036.png`（含局部放大）；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`

## 结论

**通过（已修 8 处：P1 2 处，P2 6 处）。** 逐段、逐式对照页面图核对：18 个编号段落（1.3.6–1.3.20、1.4.1–1.4.3）与 8 个无编号小节全部对应，编号与源文逐一相符；11 个 `\tag` 公式编号与源文一致；9 个页标记与底本分页一致。未发现漏译、跳号、术语错、量词方向错。唯一的数学错误是 1.4.2 中两处 $\mathcal{E}nd V$ 被写成 $\operatorname{End}V$——前者是 $\mathcal{M}$ 中的内蕴 Hom 对象，后者是 $h$ 作用后的 $k$-模，底本用花体 $\mathcal{E}nd$ 与正体 $\operatorname{End}$ 严格区分，误作正体后 1.4.2 的"$E$ 与 $\mathcal{E}nd V$ 等同"在本范畴内不成立。修改后编译通过：8 页，0 错，0 缺字，无 Overfull/Underfull。

## P1 修改清单（2 处）

### P1-1　原书 p.33（PDF p.035）　1.4.2：$\mathcal{E}nd V$ 误作 $\operatorname{End}V$

- 原文：
```
One often wants to know if the E-action on V identifies E with ℰnd V.
```
- 原译（行 337）：
```
人们常常想知道 $V$ 上的 $E$-作用是否把 $E$ 与 $\End V$ 等同起来。
```
- 改后（行 337）：
```
人们常常想知道 $V$ 上的 $E$-作用是否把 $E$ 与 $\mathcal{E}nd V$ 等同起来。
```
- 依据与验证：放大 p035 该行（"identifies $E$ with $\mathcal{E}nd\,V$"）确认为花体 $\mathcal{E}$。1.4.2 通篇以花体记内蕴 Hom（$\mathcal{H}om(V,B)$、$\mathcal{H}om(V,\mathbf{1})$、$\mathcal{E}nd V$），而以正体记 $h$ 之后的 $k$-模（$h(B\otimes V')\xrightarrow{\sim}\operatorname{Hom}(V,B)$、$h(E)\xrightarrow{\sim}\operatorname{End}V$，p.36 首行）。$E$ 是 $\mathcal{M}$ 的对象，不可能是 $k$-模 $\operatorname{End}V$，故此处必为 $\mathcal{E}nd V$。改后渲染与紧接的 $\operatorname{End}V$ 字形区分正确。

### P1-2　原书 p.33（PDF p.035）　(1.4.2.2)：$E=V\otimes V'\xrightarrow{\sim}\mathcal{E}nd V$ 误作 $\operatorname{End}V$

- 原文：
```
In particular, taking B = 1, we see that V' = ℋom(V,1); i.e., V' equals the * dual V° to V,
and E = V ⊗ V' ∼→ ℰnd V, h(E) ∼→ End V.
```
- 原译（行 353）：
```
并且 $E=V\otimes V'\xrightarrow{\sim}\End V$，
```
- 改后（行 353）：
```
并且 $E=V\otimes V'\xrightarrow{\sim}\mathcal{E}nd V$，
```
- 依据与验证：同 P1-1，放大 p035 的 (1.4.2.2) 行确认为花体 $\mathcal{E}nd V$；同句后半 $h(E)\xrightarrow{\sim}\operatorname{End}V$ 为正体（p.36 首行），译文原即正确，未动。改后渲染为 $E=V\otimes V'\xrightarrow{\sim}\mathcal{E}nd V,\ h(E)\xrightarrow{\sim}\operatorname{End}V$，两字形区分与底本一致。

## P2 修改（6 处）

### 记号（4 处）：$!$-伪张量结构读断句、$\overset{!}{\bigotimes}$ 与 $\bigotimes^{!}$ 混用

底本把 $n$ 元 $!$-张量积写作 $\overset{!}{\otimes}_I$（`!` 在 $\otimes$ 正上方），二元积写作 $\otimes^!$；译文在 1.3.18 节内两种写法混用，且另有两处 `$!$` 与汉字直接相连，渲染成"假设！伪张量结构""注意！伪张量结构"，语义被读成感叹号。

| 行 | 位置 | 改前 | 改后 |
|---|---|---|---|
| 127 | 1.3.12 首句 | `假设 $!$ 伪张量结构是可表的` | `假设 $!$-伪张量结构是可表的` |
| 263 | 1.3.18（(1.3.18.3) 后） | `注意 $!$ 伪张量结构是可表的` | `注意，$!$-伪张量结构是可表的` |
| 268 | (1.3.18.4) 第二因子 | `\bigotimes^{!}_{S}M_s` | `\overset{!}{\bigotimes}_{S}M_s` |
| 273 | 1.3.18.4 合成式首项 | `\bigotimes_{T}\Big(` | `\overset{!}{\bigotimes}_{T}\Big(` |

- 行 268、273 与同式已用的 $\overset{!}{\bigotimes}_{I_t}L_i$ 统一，也与底本 p.33 的 "(⊗⃗!$_{I_t}L_i$, ⊗⃗!$_S M_s$)" 一致；同块其余各处（1.3.12.1 的 $\bigotimes^{!}_{I_t}$ 等）底本确作上标 $\otimes^!$，故保留不动——底本本身两种字形并存，只修同一式内自相矛盾者。
- 行 127、263 改后渲染为"假设 $!$-伪张量结构是可表的""注意，$!$-伪张量结构是可表的"，与 1.3.10 的"$!$-增广函子"、1.3.19 的"$*$-增广复合 operad"写法一致。

### 造句（1 处）+ 术语（1 处）

| # | 页码 | 原文 | 原译 | 改后 |
|---|---|---|---|---|
| 1 | p.31 1.3.18（行 235） | a compound *strict* $R$-operad | 是一复合\emph{严格 $R$-operad} | 是一个复合\emph{严格 $R$-operad} |
| 2 | p.33 1.4（行 317） | Statement 1.4.24(iii) | 命题 1.4.24(iii) | 陈述 1.4.24(iii) |

- 表 1：缺量词"一个"，改后与同句"$\mathcal{B}^{*!}$ 是一个复合 $k$-operad"平行。
- 表 2：底本用 "Statement"（指 1.4.24 这一条编号陈述），不是 Proposition；本项目 02-13、03-11 等块把 statement 一律译"陈述"、Proposition 才译"命题"（本块 1.3.2 的 Proposition 即译"命题"），故改。

## 遗留疑点（5 处，均照录未改）

1. **底本 p.28 页首行不在本块源文内**。"Note that $P^{*!}_{I,\cdot}=P^*_I$, $P^{*!}_{\cdot,J}=P^!_J$." 落在 `01-03.txt` 起点之前（属 01-02 末段，01-02 已译），本块未重复，页标记也未错位。
2. **1.3.19 的映射目标无星号**（p.32）。底本作 $\mathcal{B}^{*}_I\otimes_R\mathcal{B}^{*}_0\to\mathcal{B}_{I\setminus\{i_0\}}$，目标 $\mathcal{B}_{I\setminus\{i_0\}}$ 无 `*` 上标，与 $\mathcal{B}^{*!}$ 的 `*` 结构不一致，疑为底本省略（增广映射本应落在 `*` 结构上）；放大 p034 确认底本确印作无星号，照录未改。
3. **$\mathcal{B}^{*}_{0}$ 与 $\mathcal{B}_{\emptyset}$**（p.32，1.3.19）。底本作 $\mathcal{B}^{*}_0$、$\mathcal{B}^!_0$，译文照录下标 0；01-02 块把同源的 $\mathcal{B}_0$ 规范化为 $\mathcal{B}_\emptyset$，两块写法不一致，属体例取舍，未统一。
4. **1.4.3 的"多重对象"**（p.34）。底本 "$\otimes$ behaves naturally with respect to $*$ actions on multiples"，"multiples" 术语表无条目，暂照原译"多重对象"，可议。
5. **1.3.11 的公式编号跳号**。底本从 (1.3.11.1) 直接跳到 (1.3.11.3)，无 (1.3.11.2)，译文照录。

## 覆盖率

- 编号段落：**18/18**（1.3.6、1.3.7、1.3.8、1.3.9、1.3.10、1.3.11、1.3.12–1.3.20、1.4.1、1.4.2、1.4.3；`\srcnum` 计数 18，与源文一致）。
- 无编号小节：**8/8**——引理 1（1.3.11）、证明 1（1.3.11）、注 3（1.3.11.3 后、1.3.14 末、1.3.15 后）、定义 1（1.4.2）、练习 1（1.4.2）、例 1（1.4.3）。
- 页标记：**9/9**（`% [p.26]`–`% [p.34]`，位置与底本分页一致）。
- 带号公式：**11/11**——(1.3.6.1)、(1.3.11.1)、(1.3.11.3)、(1.3.12.1)、(1.3.18.1)–(1.3.18.4)、(1.4.2.1)、(1.4.2.2)、(1.4.3.1)。
- 脚注：本块 2 个（(1.4.2.1) 的 7 号注 $\mathrm{id}_B\otimes\langle\ \rangle\in P^{*}_2(\{B\otimes V',V\},B)$；p.34 的 8 号注"见 1.2.8"），与底本一致。
- 源文与 PDF 的边界：`01-03.txt` 止于 1.4.3 例末句，PDF p.036 下接的 1.4.4（Lie* 代数及其模，含引理+证明+注）不在本块源文内，归 01-04，非漏译。

## 核对记录

- **公式**：对照 p028–p036 逐符号核对——1.3.6.1 与 $\langle\ \rangle^I_{S,T}$ 的延拓式（$\prod_S P^{*!}_{I_s,H_s}\times\prod_T P^{*!}_{G_t,I_t}\to P^{*!}_{G,H}$，$\{A_g\}$、$\{B_h\}$ 归位正确）；1.3.7 两图（$\prod_V\langle\ \rangle^{I_v}_{H_v,T_v}$、$\langle\ \rangle^I_{S,T}$、$\prod_U\langle\ \rangle^{I_u}_{S_u,G_u}$、$P^{*!}_{T_v,H_v}$、$P^{*!}_{G_u,S_u}$）；1.3.8 (ii) 两条等式（含 $\langle(\varphi_s),(\psi_t)\rangle^I_{S,T}=(\otimes_S\varphi_s)\circ(\otimes_T\psi_t)$）；1.3.9 的图（$\tau^*\times\tau^!$、$\tau^{*!}$）；1.3.10（$\pi_T^{-1}(t_0)=\{i_0\}$、$|\pi_S^{-1}(s_0)|\ge 2$、$I^0:=I\setminus\{i_0\}$、$T^0:=T\setminus\{t_0\}$、$h_{I^0_{s_0,i_0}}$——放大 p029 确认 `I^0` 为下标、`s_0,i_0` 为其下标）；1.3.11 引理、证明（$J:=I^1\sqcup I^2$、$\tilde I=I\sqcup\cdot$、$\pi_I(i^1)=\pi_I(i^2)=i$、$\pi_{\tilde I}(i^1)=i$、$\pi_{\tilde I}(i^2)=\cdot$、$\langle(\kappa_i),(\psi,\mathrm{id}_{L^\circ_i})\rangle^J_{I,\tilde I}$、$\lambda\mapsto h^!_I(\lambda)(\mathrm{id}^{\otimes_I}_{\mathbf{1}})$）；(1.3.11.3)；1.3.12（$P^*_{I,J}(\{L_i\},\{M_j\})=P^*_I(\{L_i\},\otimes^!_J M_j)$）、(1.3.12.1) 与两图；1.3.13（$\otimes^{\{1\},\{2,3\}}_{1,2}$、$\otimes^{I_1,I_2}_{i_1,i_2}$、$I_1\vee I_2$）；1.3.15（两结合律：$\otimes_{i_1,i_2}$、$i^1_2\neq i^3_2$ 与 $\otimes_{i^2_1,i_3}$、$\otimes_{i^2_2,i_3}$、$i^1_2=i^3_2=i_2$ 情形下的交换式）；1.3.16（$\operatorname{End}\mathbf 1$、$P^*_I(\{L_i,\mathbf{1}\otimes^!L_{i_0}\}_{i\neq i_0},\mathbf{1}\otimes^!M)=P^*_I(\{L_i\},M)$）；1.3.17；1.3.18.1–.4（含 $\mathcal{B}^{*}_I$ 为 $(R-R^{\otimes I})$-双模、$\mathcal{B}^!_I$ 为 $(R^{\otimes I}-R)$-双模、1.3.18.2 三行图与右侧长竖箭头）；1.3.19（$h^*(M):=M\otimes_R\mathcal{B}^{*}_0$、$h^!(M)=\operatorname{Hom}_{\mathrm{mod}R}(M,\mathcal{B}^!_0)$）；1.3.20（$\Delta^I_S:=\otimes_S\Delta^{(I_s)}$、$(\otimes r_s)(\otimes r_i)(\otimes r_t):=\Delta^I_S(\otimes r_s)\cdot(\otimes r_i)\cdot\Delta^I_T(\otimes r_t)$、$\nu$、$\langle\ \rangle^I_{S,T}=\nu^{-1}$、$(\mathcal{B}^{*\wedge},\mathcal{B}^{!\wedge},\langle\ \rangle)$）；1.4.2.1；1.4.2.2；1.4.3.1（$\otimes^{I\sqcup J}_{J,\tilde I}$）。均与底本一致。
- **术语**：按 `术语表.tsv`——复合张量范畴/复合伪张量范畴/复合张量函子/复合 pseudo-tensor 结构/增广函子/增广复合张量范畴/强单位对象/非退化（左、右非退化）/投射对象/可靠增广函子/Lie* 代数模/Coisson 代数/cut Lie* 代数胚/de Rham–Chevalley 复形/形式群胚/切 Lie* 代数胚/Hamilton 约化/BRST 约化/余积/余单位/射/$k$-线性。术语表无条目而译法自洽者：compound operad→复合 operad（保 `operad` 不译，与表内 "augmented operad 增广 operad" 一致）、multiple→多重对象（见遗留 4）、compound geometry→复合几何。
- **编译**：在 `源码/` 建临时 `_rev0103.tex`（`\input{preamble}` + `\begin{document}\input{chapters/01-03}\end{document}`），xelatex 两遍 exit 0，**8 页**，`^!` 级错误 0，`Missing character` = 0，无 Overfull/Underfull。
- **渲染复核**：p.5（1.3.17、1.3.18 首段、改后的"注意，$!$-伪张量结构"、(1.3.18.1) 单行、(1.3.18.4) 两个 $\overset{!}{\bigotimes}$）；p.6（1.3.19–1.3.20 的 $\Delta^I_S$、$\nu$、$R^{\otimes I}$ 双模等同链，以及四行合成式的首项 $\overset{!}{\bigotimes}_T$）；p.7（1.4.1、1.4.2 的 $\mathcal{E}nd V$ 与 $\operatorname{End}V$ 字形区分、"陈述 1.4.24(iii)"、脚注 1/2）；p.8（练习、1.4.3、1.4.3.1）。编号、引导词、公式下标与括号层级均正确。
- **未改而核可**：1.3.10 图中两条竖箭头标签 $\langle\ \rangle^{I}_{S,T}$ 与 $\langle\ \rangle^{I^0}_{S,T^0}$（底本即分列左右，非笔误）；1.3.18.1 的 `\langle\ \rangle^{I}_{S,T}\colon\` 行末控制空格（体例性换行，保留）；$\mathrm{mod}R$（底本作 $modR$）；$C\mathcal{M}^{*}$（底本 $C\mathcal{M}^*$）；1.4.2 练习中"每个分量 $\in P^{*}_{2}(\{L'^{n},L^{-n}\},\mathbf{1})$ 都非退化"的压缩语序（底本本身即省略动词，照录）；1.3.12 (i)(ii) 两图底部行节点间距偏紧（版面，非错）。

01-03 校订完成，P1 修 2 处，遗留 5 处

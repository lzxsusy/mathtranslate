# 02-12 校订报告

底本：Beilinson–Drinfeld, *Chiral Algebras*，2.8 节（Tate structures and characteristic classes）
范围：印刷 p.134–p.140（PDF p.136–p.142），2.8.11 起至 2.8.16 的引理 (2.8.16.2) 证明末 □
译稿：`源码/chapters/02-12.tex`（172 行）
对照材料：`bd_src/pages/p136.png`–`p142.png`、`工程文件/术语表.tsv`、`工程文件/STYLE_GUIDE.md`、源文 `chunks_v2/02-12.txt`（597 行）

## 结论

**通过。** P1 修 2 处，P2 修 1 处，遗留 4 处（均为底本排印问题/底本自身疑误，已照录并登记，非译文数学错误）。

- 覆盖：源文 7 个页段的全部版心段落与译文逐段对应，无漏段、无并段、无多余段；6 个编号段落（2.8.11–2.8.16）编号与 \srcnum 完全一致；16 个无编号小节（注 1、定理 1、证明 6、练习 2、引理 3、命题 2、例 1）齐全。
- 公式：9 个带号公式（(2.8.12.1)、(2.8.14.1)、(2.8.15.1)–(2.8.15.5)、(2.8.16.1)–(2.8.16.2)）逐条对照页图，编号、符号、上下标、方向均与原书一致；证明中的行内公式逐条核对（见「核对记录」）。
- 编译：临时包装 `_rev0212.tex` 以 xelatex 两遍编译，6 页、0 错误、0 Overfull/Underfull、0 Missing character；包装与中间文件已删除。

## P1 修改清单

### P1-1　原书 p.136（PDF p.138）　2.8.14(b) 弱 G-等变 Tate 结构

原文：

> Weakly $G$-equivariant Tate structures form a torsor $\mathcal{T}ate(V)^G$ over the groupoid $\mathcal{P}^{cl}(\Theta)^G$ of weakly $G$-equivariant $\mathcal{O}^r_{\mathcal{Y}}$-extensions of $\Theta_{\mathcal{Y}}$.

原译：

> 弱 $G$-等变 Tate 结构构成群胚 $\mathcal{P}^{cl}(\Theta)^G$ 上的主齐性空间（torsor）$\mathcal{T}ate(V)^G$，**后者**是 $\Theta_{\mathcal{Y}}$ 的弱 $G$-等变 $\mathcal{O}_{\mathcal{Y}}$-扩张的群胚。

改后：

> 弱 $G$-等变 Tate 结构构成群胚 $\mathcal{P}^{cl}(\Theta)^G$ 上的主齐性空间（torsor）$\mathcal{T}ate(V)^G$，**这里 $\mathcal{P}^{cl}(\Theta)^G$** 是 $\Theta_{\mathcal{Y}}$ 的弱 $G$-等变 $\mathcal{O}^r_{\mathcal{Y}}$-扩张构成的群胚。

依据：① 「后者」在汉语中回指最近的名词短语 $\mathcal{T}ate(V)^G$，而原书 of 从句修饰的是 groupoid $\mathcal{P}^{cl}(\Theta)^G$——读反则把 Tate 结构说成群胚；② 原译在两个 O 处都丢了上标 $r$，与源文 $\mathcal{O}^r_{\mathcal{Y}}$ 不符，也与本块其余各处（行 141/143/148/150/158 均作 $\mathcal{O}^r_{\mathcal{Y}}$）不一致。页图 p.138 放大确认：`over the groupoid 𝒫^cl(Θ)^G of weakly G-equivariant 𝒪^r_𝒴-extensions of Θ_𝒴`。

### P1-2　原书 p.138（PDF p.140）　两个自然等价

原文：

> There is an obvious identification of $\mathcal{P}(L)^G$ with the Picard groupoid of the $G\times G'$-equivariant Lie$^*$ $\mathcal{O}_{\mathcal{Y}}$-algebra **extensions of** $L\otimes\mathcal{O}_{\mathcal{Y}}$ and the same for $L$ replaced by $L'$; together with $\alpha$, they produce the promised equivalence…

原译：

> 有一个显然的等同，把 $\mathcal{P}(L)^G$ 与 $G\times G'$-等变 Lie\*-$\mathcal{O}_{\mathcal{Y}}$-代数**扩张 $L\otimes\mathcal{O}_{\mathcal{Y}}$** 的 Picard 群胚等同起来，把 $L$ 换成 $L'$ 也一样……

改后：

> 有一个显然的等同，把 $\mathcal{P}(L)^G$ 与 $G\times G'$-等变 Lie\*-$\mathcal{O}_{\mathcal{Y}}$-**代数 $L\otimes\mathcal{O}_{\mathcal{Y}}$ 的扩张**的 Picard 群胚等同起来，把 $L$ 换成 $L'$ 也一样……

依据：原译把中心语错置——“代数扩张 $L\otimes\mathcal{O}_{\mathcal{Y}}$”读作「$L\otimes\mathcal{O}_{\mathcal{Y}}$ 是一个代数扩张」，而原书是「以 $L\otimes\mathcal{O}_{\mathcal{Y}}$ 为底（被扩张对象）的代数扩张」，这类扩张的群胚正是 $\mathcal{P}(L)^G$ 中的 $L^c$ 所对应的对象（与 (2.8.15.3) 的 $\Theta^c_{\mathcal{Y}}=L^c_{\mathcal{O}_{\mathcal{Y}}}$ 一致）。

## P2 修改

1. 行 39：`loc. cit. 中的公式给出` → `2.5.9 的注 (i) 中的公式给出`（原文 the formula in loc. cit.；中译不宜保留拉丁缩略语，且须明确所指为 2.5.9 的注 (i)；紧随其后的重复指称改为「该注」）。

## 遗留疑点（4 处，均非译文数学错误，照录底本）

1. **p.137（PDF p.139）2.8.13 证明末**：原书印作 $\frac{1}{a!}\operatorname{tr}(c(\nabla^v)c(\nabla)_{1,1})=ch_{a+1}(\nabla)$，其中 $c(\nabla^v)$ 无幂次 $a$（上文为 $c(\nabla^v)^a$）。译文照录。疑为原书漏排上标 $a$，未改。
2. **p.137（PDF p.139）(2.8.15.3)**：原书两端作 $\mathcal{P}(\Theta_{\mathcal{Y}})^{G\times G'}$（无 $cl$ 上标），而 (2.8.14.1)、(2.8.15.1) 作 $\mathcal{P}^{cl}$。译文照录，未统一。
3. **p.139（PDF p.141）2.8.16 证明**：原书印作「$A^\flat$ 是 $\mathcal{E}(\Theta_G)^\flat$ 的 Lie\*-子代数胚」，按上下文应为 $\mathcal{E}(\Theta_{\mathcal{Y}})^\flat$（$\Theta_G$ 全块仅此一见）。译文照录，未改。
4. **p.136（PDF p.138）脚注 118**：原书印作 $[\tau(\xi_i),\tau(\eta_j])$，右括号与右方括号不配对（应为 $[\tau(\xi_i),\tau(\eta_j)]$）。译文照录，未改。

## 覆盖率

| 项 | 源文 | 译文 | 结论 |
|---|---|---|---|
| 页段 / 页标记 | 7（p.134–p.140） | 7（行 1/17/47/66/106/126/147） | 齐、位置对 |
| 编号段落 | 6（2.8.11–2.8.16） | 6 \srcnum（行 2/15/25/52/77/137） | 编号一致 |
| 无编号小节 | 16 | 16 \bdhead | 注 1、定理 1、证明 6（27/95/107/122/141/166）、练习 2（75/127）、引理 3（93/117/160）、命题 2（101/139）、例 1（124） |
| 带号公式 | 9 | 9 \tag | 编号、符号一致 |
| 脚注 | 8（112–119） | 8 \footnote | 一一对应 |
| 术语 | — | 按表 | torsor→主齐性空间（首现括注）、bitorsor→双主齐性空间（bitorsor）、rigidified→刚性化的、Baer 和/积、Lie\*-代数（胚）、Picard、余循环、滤过、拟同构 |
| 英文残留 | — | 无 | grep `the/and/of/is/for/with/that/this/we/be/by/from/which` 零命中 |

块边界：2.8.17 及其后内容自 p.142 页末起属 02-13 块；本块止于 (2.8.16.2) 证明的 □，与源文分块一致。

## 核对记录

**逐页对照页图核对（p136–p142）**

- p.134（p136）：$c(\nabla_n)^a\in h(\Omega^{2a}_{\mathcal{Y}_n\times\Delta_n/X}\otimes\mathfrak{gl}(V))$；$\xi^a_n:=d_{\nabla_n}(\chi^a_n)$、$\psi^a_n:=\sum(-1)^i(\partial_i\chi^a_{n-1}-\chi^a_n|_{\Delta_{n-1}})$；$\zeta^a_n:=\rho_n(\xi^a_n)+\rho_{n-1}(\psi^a_n)$；$\chi_0:=\chi$、$\chi_n:=p_0^*\chi_1+d_{\nabla^0}\mu_n+\frac12[\mu_n,\mu_n]$、$\mu_n:=t_1p_{01}^*\mu+\cdots+t_np_{0n}^*\mu$；$H^0(DR_X(\Omega^i_{\mathcal{Y}/X}))=0$（$i>0$）、$DR_{\mathcal{Y}}/H^0(DR_{\mathcal{Y}})\to h(DR_{\mathcal{Y}/X})[-1]$；$H^m(\mathcal{Y},DR^{\geq a}_{\mathcal{Y}/X})\xrightarrow{\sim}H^{m-1}(\mathcal{Y},h(DR^{\geq a}_{\mathcal{Y}/X}))$ 除 $a=m=0$ 外；脚注 112。
- p.135（p137）：注（de Rham 上同调 Chern 类）；(2.8.12.1) 前后项；定理 2.8.13 的 $\frac12ch_a(F)ch_1(\omega_X)$ 系数、$ch^D_1(V)$ 一句；证明中 $\Omega^2_{\mathcal{Y}}=\Omega^2_{\mathcal{Y}/X}\oplus\Omega^1_{\mathcal{Y}/X}\otimes\pi^*\Omega^1_X$、$ch_{a+1}(\nabla)$ 的像、$\nabla^v:(\nabla^v)_{\mathcal{D}}:V\to\Omega^1_{\mathcal{Y}/X}\otimes V$、$\kappa=(\cdot,\cdot)$、$(a,a)=-\operatorname{tr}(a^2)$、$\chi^a:=s_{\nabla^h}(\frac{1}{a!}c(\nabla^v)^a)$、$d_{\nabla^V}(\chi_a)=d^\kappa_{\nabla^v}s_{\nabla^h}(\cdots)=-(\nabla_{Conn}(\nabla^h),\frac{1}{a!}c(\nabla^v)^a)$；脚注 114–116。
- p.136（p138）：(b) 段 $\nabla_n:=\sum t_i\nabla_i$、$ch_a(\nabla_n):=\frac{1}{a!}c(\nabla_n)^a$（原书确无 $\operatorname{tr}$）、积分映射 $\rho_n$、Čech 余循环 $\sum\rho_n(ch_a(\nabla_n))$；脚注 117。
- p.137（p139）：(2.8.14.1)；练习；2.8.15 双主齐性空间段、(2.8.15.1)–(2.8.15.3)、引理与证明（$\mathcal{P}^{cl}(\Theta_{\mathcal{Y}})^{G'}\to\mathcal{P}(L)$ 的逆函子取 $G'$-不变量、$\mathcal{T}ate(\mathcal{Y})^{G'}\to\mathcal{P}(L)$ 取 $\tau_\Theta$ 的拉回）、$ad^\flat:L^\flat\to\mathfrak{gl}(L)^\flat$、(2.8.15.4) $L'^{Tc}\xrightarrow{\sim}L'^{c'+\flat}$。
- p.138（p140）：$j'=\tau'\otimes\tau'^\circ$、$j'^\flat:\mathfrak{gl}(L')^\flat\xrightarrow{\sim}(\mathfrak{gl}(\Theta)^\flat)^G$、$(\tau',j'):L'\ltimes\mathfrak{gl}(L')\xrightarrow{\sim}(\mathcal{E}(\Theta)^c)^G$、$\tau'_\Theta=\nabla_\tau\tau'+j'ad'$；强 $G$-等变定义；两个等价与 (2.8.15.5) $(L^c)'\xrightarrow{\sim}L'^{-c'}$；例 $\mathcal{E}(\Theta)^\flat_{a,a'}$ 与 $L^{a\flat}\hookrightarrow\mathcal{E}(\Theta)^\flat_{a,a'}\hookleftarrow L'^{a'\flat}$；脚注 118。
- p.139（p141）：练习 (i)(ii)(iii)，$L^{T(Tc)}\simeq L^{T(c'+\flat)}\simeq L^{(c'+\flat)'+\flat}\simeq L^{c''-\flat+\flat}\simeq L^c$、$\flat'=-\flat$、$c''=c$、$\tilde\tau^c_\Theta:L^{c+Tc}\to\mathcal{E}(\Theta)^c$；2.8.16 命题与证明、$B\subset A^\flat\subset\mathcal{E}(\Theta_{\mathcal{Y}})^\flat$、$\Theta_{\mathcal{Y}/\mathcal{Z}}$、脚注 119。
- p.140（p142）：$A/B\xrightarrow{\sim}\mathcal{E}(\Theta_{\mathcal{Y}/\mathcal{Z}})\times_{\Theta_{\mathcal{Y}}}\mathcal{E}(\pi^*\Theta_{\mathcal{Z}})$、$C:=(\pi_*A/B)^G$、$C^\flat:=(\pi_*A^\flat/B)^G$、$i_\alpha$、$\mathcal{E}(\Theta_{\mathcal{Z}})^\flat_\alpha:=C^\flat/i_\alpha(L'_{\mathcal{Z}})$、(2.8.16.1) $\phi(L)\to\mathcal{P}^{cl}(\Theta_{\mathcal{Z}})$、引理 (2.8.16.2) $\mathcal{E}(\Theta_{\mathcal{Z}})^\flat_{\alpha+\phi}\xrightarrow{\sim}\mathcal{E}(\Theta_{\mathcal{Z}})^{\flat+\phi}_\alpha$（左 $\alpha+\phi$ 下标、右 $\flat+\phi$ 上标）、$\chi:C^\flat\to\mathcal{E}(\Theta_{\mathcal{Z}})^{\flat+\phi}_\alpha$ 的构造 $(\eta,\epsilon)$ 与 Baer 和投影。

**符号与排版**

- 全块无 $\boxtimes$，无 $\otimes/\boxtimes$ 混用；$\otimes$ 均用于张量积（$L\otimes\mathcal{O}_{\mathcal{Y}}$、$\Omega^1_{\mathcal{Y}/X}\otimes\mathfrak{gl}(V)$ 等）。
- $D$ 与 $\mathcal{D}$ 按原书区分：正文「$D_X$-模/概形/丛」与原书 $D_X$ 一致，$\mathcal{D}$-模处用 $\mathcal{D}$。
- 方向/左右：$DR_X(DR^{\geq a}_{\mathcal{Y}/X})\to h(DR^{\geq a}_{\mathcal{Y}/X})[-1]$、$L^c\mapsto(L^c)'$、$\mathcal{P}(L)\to\mathcal{T}ate(\mathcal{Y})^{G'}$、$A^\flat/B\to\mathfrak{gl}(\Theta_{\mathcal{Y}/\mathcal{Z}})\times\mathfrak{gl}(\pi^*\Theta_{\mathcal{Z}})$ 均与原书同向。
- 机械：花括号 1045/1045、`\begin`/`\end` 10/10、`$` 偶数；未新增/删除 \srcnum，未添加 \label/\ref。

**编译**

- 包装文件 `源码/_rev0212.tex`：`\input{preamble}` + `\begin{document}\input{chapters/02-12}\end{document}`；xelatex 两遍 → `Output written on _rev0212.pdf (6 pages)`，0 error、0 Overfull/Underfull、0 Missing character。核对后已删除 `_rev0212.tex/.aux/.log/.pdf/_b0212.txt`。

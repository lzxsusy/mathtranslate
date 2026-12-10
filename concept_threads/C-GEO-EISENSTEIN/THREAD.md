# Eisenstein 函子与常数项：整体 Langlands 归纳的抛物部分

整体 Langlands 函子在 Eisenstein 方向的相容性由半无限核、Ran 插入与 Whittaker 系数的几何方块证明；常数项方向则需 Kac–Moody–Whittaker 对偶与手征方法。

## 概念

对抛物子群 $P\subset G$（Levi 商 $M$），自守 Eisenstein 函子 $\operatorname{Eis}_P:\DMod(\Bun_M)\to\DMod(\Bun_G)$ 与常数项函子 $\CT_P:\DMod(\Bun_G)\to\DMod(\Bun_M)$ 在整体 Langlands 函子下与谱侧对应相容。

Eisenstein 方向的关键不是只有半无限核：源文 L38 明确指出证明归约到“Whittaker 系数的几何方块”和“表示的谱方块”两块；半无限核/Ran 插入是谱侧的技术核心，Casselman–Shalika 等价把几何侧化成 Whittaker 系数的抛物限制。

## 一句话边界

Eisenstein 方向与常数项方向是两张不同的相容图表；不是互逆函子，也不等于整体 Langlands 定理本身。

## 证据

| ID | 源文行 | PDF 页 | 作用 |
|---|---:|---:|---|
| E1 | 28-38 | 76–77 | 定义自守/谱侧 Eisenstein 与常数项函子，并给出 (16.1)(16.2) 的目标；图表本身是图片，quote 只保留文字与公式。 |
| E2 | 44-54 | 77 | 引理 16.3.1 + Ran 插入定义；这是谱侧方块的技术核心，不是 Eisenstein 函子本身的定义。 |
| E3 | 64-69 | 78 | 给出 Chevalley 函子的显式链复形公式，以及由取对偶得到 Eisenstein 方向的步骤。 |
| E4 | 73-90 | 78 | 几何侧：半无限核 SI_P^- 与 J^- 的定义；J^- 是 r_P^- 的伴随，不是同一个函子。 |
| E5 | 92-119 | 79 | 用 SI_P^- 的谱描述证明 (16.1)；关键边界情形 P=G 退化为导出 Satake。 |
| E6 | 121-135 | 79–80 | 常数项方向的难点：箭头反向；用 Kac–Moody–Whittaker 对偶 + 手征方法，不能由 (16.1) 直接取对偶。 |
| E7 | 137-146 | 80 | Eisenstein 生成子范畴与可约轨迹；(16.5) 在“所有真 Levi 已证”的条件下给出直和因子上的等价。 |

### E1 定义自守/谱侧 Eisenstein 与常数项函子，并给出 (16.1)(16.2) 的目标；图表本身是图片，quote 只保留文字与公式。

```latex
令 $P\subset G$ 为 Levi 商为 $M$ 的抛物子群，并令 $\check P\subset\checkG$ 为对偶抛物子群。忽略标准的移位与扭转，自守 Eisenstein 函子和常数项函子为
\[\operatorname{Eis}_P:\DMod(\Bun_M)\longrightarrow\DMod(\Bun_G),\qquad
\CT_P:\DMod(\Bun_G)\longrightarrow\DMod(\Bun_M).\]
在谱侧，它们由以下对应定义：
\[\LocSys_{\check M}\xleftarrow{q}\LocSys_{\check P}\xrightarrow{p}\LocSys_{\checkG}.\]
目标陈述是以下两个图表交换：
\origdiagramtag{p076-eis.pdf}{0.4645}{16.1}{eq:16.1}
以及
\origdiagramtag{p076-ct.pdf}{0.4713}{16.2}{eq:16.2}
\srcpage{77}
按\cite{CCF24}的形式，\eqref{eq:16.1}的证明归约到两个方块：一个涉及 Whittaker 系数的几何方块，以及一个涉及表示的谱方块。在几何 Casselman–Shalika 等价下，$\Whit(H)_x\simeq\Rep(\check H)_x$，所以这一比较变为 Whittaker 系数的抛物限制与表示上的相应 Chevalley 函子之间的相容性。
```

### E2 引理 16.3.1 + Ran 插入定义；这是谱侧方块的技术核心，不是 Eisenstein 函子本身的定义。

```latex
\begin{lemma}{}{16.3.1}
假设 $H_1\to H_2$ 的核为幂幺群。令 $\operatorname{Ran}_{x,c}:=\{I\in\operatorname{Ran}(X)\mid x\in I\}$。则下面的图表交换：
\origdiagramtag{p077-general.pdf}{0.4713}{16.3}{eq:16.3}
\end{lemma}

这里，$\operatorname{inv}^+$ 先将对象插入标记点，再对幂幺核取导出不变量，等价地，取 Chevalley 上链。具体地，若 $V_x\in\Rep(H_1)_x$，则在点 $(x,y_1,\ldots,y_m)\in\operatorname{Ran}_{x,c}$，插入为

\begin{transnote}{含糊点拨}
先插入再取不变量，是为了与 Ran 空间的因子化结构相容：插入点 $x$ 上多出一个因子，再取幂幺核的导出不变量（即 Chevalley 上链 $C^{\bullet}(\check{\mathfrak u},-)$），剩下的正好是 Whittaker 归一化。每个插入点各带一个这样的因子，所以后文的公式是逐点乘起来的，而不是全局取一次。[依据：原书 p.77 本段；并见 [CCF24]。]
\end{transnote}
\[\operatorname{ins}(V_x)_{(x,y_1,\ldots,y_m)}=V_x\otimes\mathbf1_{y_1}\otimes\cdots\otimes\mathbf1_{y_m}.\]
```

### E3 给出 Chevalley 函子的显式链复形公式，以及由取对偶得到 Eisenstein 方向的步骤。

```latex
再与 $\LocSys_{\check P}\to\LocSys_{\checkG}$ 复合，便得到常数项方向的谱方块
\origdiagram{p078-ct.pdf}{0.4690}
这里 $\operatorname{Chev}^+$ 是 Chevalley 函子。若 $V_x\in\Rep(\checkG)_x$，则示意地，
\[\operatorname{Chev}^+(V_x)_{(x,y_1,\ldots,y_m)}=
C^\bullet(\check{\mathfrak u},V_x)_x\otimes C^\bullet(\check{\mathfrak u})_{y_1}\otimes\cdots\otimes C^\bullet(\check{\mathfrak u})_{y_m},\]
其中 $\check{\mathfrak u}=\operatorname{Lie}(\check U)$ 是 $\check P$ 的幂幺根基的 Lie 代数。取对偶之后，等价地，在表示侧转到左伴随之后，出现相反的幂幺根基，给出 Eisenstein 方向的方块
```

### E4 几何侧：半无限核 SI_P^- 与 J^- 的定义；J^- 是 r_P^- 的伴随，不是同一个函子。

```latex
几何侧是下面的方块：
\origdiagram{p078-geometric.pdf}{0.4485}
这里，$J^-:\Whit(M)_{\mathrm{Ran}_{x,c}}\to\Whit(G)_x$ 是 Eisenstein 方块中诱导方向的函子。同一个半无限核先给出局部限制函子 $r_P^-:\Whit(G)\to\Whit(M)$；正如第二伴随性所预言的，$J^-$ 是它的伴随形式。
\Needspace{4\baselineskip}
在局部，识别
\[\Whit(G)=\DMod(\Gr_G)^{LN,\chi_G},\qquad
\Whit(M)=\DMod(\Gr_M)^{LN_M,\chi_M}.\]
核从负半无限范畴构造：
\[\begin{aligned}
\operatorname{SI}_P^-&:=\DMod(\Gr_G)^{LN^-\cdot L^+M}\\
&\simeq(\DMod(\Gr_G)\otimes\DMod(\Gr_M))^{LP^-}\\
&\simeq\operatorname{Fun}^{LP^-}(\DMod(\Gr_G),\DMod(\Gr_M)).
\end{aligned}\]
因此，任意 $LP^-$-线性函子 $F:\DMod(\Gr_G)\to\DMod(\Gr_M)$ 都给出一个限制型函子
\[r_F:\DMod(\Gr_G)^{LN,\chi_G}\longrightarrow\DMod(\Gr_M)^{LN_M,\chi_M}.\]
上面使用的函子 $J^-$，是与 $\operatorname{SI}_P^-$ 的单位对象对应的伴随，即与轨道
\[LN^-\cdot1\cdot L^+G/L^+G\subset\Gr_G\]
上的标准对象对应的伴随。
```

### E5 用 SI_P^- 的谱描述证明 (16.1)；关键边界情形 P=G 退化为导出 Satake。

```latex
然后，将 Whittaker 特征标 $\chi_G$ 退化为一个在 $P$ 的幂幺根基上平凡、并在 $LN_M$ 上诱导 $\chi_M$ 的特征标 $\chi_P$。这给出局部模式
\[\DMod(\Gr_G)^{LN,\chi_G}\xrightarrow{\text{邻近圈}}\DMod(\Gr_G)^{LN,\chi_P}\longrightarrow\DMod(\Gr_M)^{LN_M,\chi_M}.\]
半无限对应使用 $P^-$，而特征标退化使用 $P$，这是第二伴随性的一个表现。

令 $\operatorname{Chev}^-:=(\operatorname{Chev}^+)^L$。在 Casselman–Shalika 等价下，所需的顶面方块如下：
\origdiagram{p079-chevalley.pdf}{0.4440}
证明使用 $\operatorname{SI}_P^-$ 的谱描述：
\begin{equation}
\begin{split}
\operatorname{SI}_P^-\simeq\QCoh^!\bigl(
\LocSys_{\checkG}(D)\times_{\LocSys_{\checkG}(D^\circ)}\LocSys_{\check P}(D^\circ)\\
\times_{\LocSys_{\check M}(D^\circ)}\LocSys_{\check M}(D)\bigr).
\end{split}
\tag{16.4}\label{eq:16.4}
\end{equation}

\begin{transnote}{含糊点拨}
四个因子依次读：$D$ 上的整体局部系统、它到 $D^\circ$ 的限制、$P$ 的抛物约化、$M$ 侧的局部系统。$P=G$ 时 $\LocSys_{\check P}=\LocSys_{\check G}$，右端退化为导出 Satake 的谱侧——这正是检验半无限范畴与谱侧对应是否正确的边界情形。[依据：原书 p.79 本式；并见 [CCF24]。]
\end{transnote}
当 $P=G$ 时，这恰好是导出 Satake 的谱侧。更一般地，它是导出 Satake 的抛物半无限对应版本。

局部 Langlands 的直观思想是：一个 $LG$-模范畴应当对应于 $\LocSys_{\checkG}(D^\circ)$ 上的范畴层。将环路群从 $G$ 限制到 $M$，对应于沿 $\LocSys_{\check M}(D^\circ)\to\LocSys_{\checkG}(D^\circ)$ 拉回。因此，预期有
\[\begin{aligned}
\DMod(\Gr_G)&\rightsquigarrow\QCoh(\LocSys_{\checkG}(D)),\\
\DMod(\Gr_M)&\rightsquigarrow\QCoh(\LocSys_{\check M}(D)),\\
\DMod(\Gr_G)^{LM}&\rightsquigarrow\QCoh\bigl(\LocSys_{\checkG}(D)\times_{\LocSys_{\checkG}(D^\circ)}\LocSys_{\check M}(D^\circ)\bigr).
\end{aligned}\]
在两侧计算 $\operatorname{Fun}(\text{--},\text{--})$，就得到\eqref{eq:16.4}，从而证明 Eisenstein 相容性\eqref{eq:16.1}。
```

### E6 常数项方向的难点：箭头反向；用 Kac–Moody–Whittaker 对偶 + 手征方法，不能由 (16.1) 直接取对偶。

```latex
\section{为何常数项更困难}\label{sec:16.5}\index{Kac–Moody–Whittaker 对偶|hyperpage}
证明\eqref{eq:16.1}的方法不能直接证明常数项相容性\eqref{eq:16.2}。在 Eisenstein 图表中，所有箭头都指向推前所需的方向。对于 $\CT_P$，必须反转这些箭头，而简单的几何论证不再适用。

替代方法是 Kac–Moody–Whittaker 对偶。在非临界水平，比较
\origdiagram{p079-noncritical.pdf}{0.4599}
特殊化到临界水平，等价地，特殊化到 FLE 退化中量子参数的边界值后，局部 Whittaker 范畴被球面临界 Kac–Moody 范畴替换。在 $\IndCoh$ 约定下，FLE 将它们识别为非分歧 oper：
\[\operatorname{KL}_{G,\mathrm{crit}}\simeq\IndCoh(\Op^{\mathrm{unr}}_{\checkG}),\qquad
\operatorname{KL}_{M,\mathrm{crit}}\simeq\IndCoh(\Op^{\mathrm{unr}}_{\check M}).\]
相应的局部函子为
\[r_P^{\mathrm{KM}}:\operatorname{KL}_{G,\mathrm{crit}}\longrightarrow\operatorname{KL}_{M,\mathrm{crit}},\qquad
M\longmapsto C^{\infty/2}(\mathfrak u((t)),M),\]
\srcpage{80}
其中 $\mathfrak u$ 是 $P$ 的幂幺根基的 Lie 代数。它的谱对应物是函子
\[r_{\check P}^{\mathrm{op}}:\IndCoh(\Op^{\mathrm{unr}}_{\checkG})\longrightarrow\IndCoh(\Op^{\mathrm{unr}}_{\check M}),\]
由 $\operatorname{SI}_{\check P^-}^{\mathrm{spec}}$ 中的单位对象给出。这些函子证明了常数项立方体的顶面与侧面\cite{CCF24}。剩余的前面与后面并非仅由半无限论证推出，而是通过手征方法证明。这就完成了常数项相容性\eqref{eq:16.2}的证明。
```

### E7 Eisenstein 生成子范畴与可约轨迹；(16.5) 在“所有真 Levi 已证”的条件下给出直和因子上的等价。

```latex
\section{伴随与 Eisenstein 生成的部分}\label{sec:16.6}\index{Eisenstein 生成子范畴|hyperpage}\index{可约局部系统轨迹|hyperpage}\index{不可约局部系统轨迹|hyperpage}
Eisenstein 论证的最后部分解释，相容性\eqref{eq:16.1}和\eqref{eq:16.2}如何进入整体归纳。令 $\DMod(\Bun_G)_{\mathrm{Eis}}$ 为由真抛物子群 $P$ 对应的 $\operatorname{Eis}_P(\DMod(\Bun_M))$ 生成的子范畴，令 $\LocSys^{\mathrm{red}}_{\checkG}\subset\LocSys_{\checkG}$ 为可约轨迹，即所有真抛物子群 $\check P$ 对应的 $\LocSys_{\check P}\to\LocSys_{\checkG}$ 的像的并。等价地，这些局部系统容许真抛物约化。其补集是不可约轨迹 $\LocSys^{\mathrm{irr}}_{\checkG}$。

需要证明粗函子 $\mathbb L_G^0$ 有左伴随。要点是，只需在生成对象上构造左伴随。在谱侧，生成对象来自 $\operatorname{Eis}^{\mathrm{spec}}_{\check P}(\QCoh(\LocSys_{\check M}))$，而 Eisenstein 相容性通过从 $M$ 输运伴随，给出所需的自守函子。等价地，使用以下事实：转到 Ran 作用描述后，粗函子已经有左伴随；$\Rep(\check M)_{\mathrm{Ran}}$ 作用于自守侧，而商 $\Rep(\check M)_{\mathrm{Ran}}\to\QCoh(\LocSys_{\check M})$ 识别谱作用。

因此，假设每个真 Levi 子群 $M$ 的 Langlands 等价已经成立，则函子 $\mathbb L_G$ 在 Eisenstein 直和因子上诱导等价\cite{CCF24}：
\begin{equation}
\mathbb L_G:\DMod(\Bun_G)_{\mathrm{Eis}}\xrightarrow{\sim}\QCoh^!(\LocSys_{\checkG})_{\mathrm{red}}.
\tag{16.5}\label{eq:16.5}
\end{equation}
```

## 跨源关系

| 从 | 到 | 关系 | 说明 |
|---|---|---|---|
| E1 | E2 | `mechanism` | 引理 16.3.1 是证明 (16.1) 谱侧的技术机制；不是 E2 单向输入 (16.1)。 |
| E2 | E3 | `application` | 把引理用于抛物商 $\check P\to\check M$，得到 Chevalley 公式。 |
| E1 | E4 | `mechanism` | E4 是 (16.1) 几何侧的半无限核实现，不是从定义直接推出。 |
| E4 | E5 | `mechanism` | E5 用 $SI_P^-$ 的谱描述证明 (16.1)。 |
| E3 | E5 | `application` | Chevalley 显式公式进入几何/谱方块比较。 |
| E1 | E6 | `boundary` | (16.2) 是另一张图；E6 说明它不能由 (16.1) 的几何论证直接得到。 |
| E5 | E6 | `mechanism` | (16.1) 的证明给 Eisenstein 方向；常数项方向需额外 KM 对偶输入。 |
| E6 | E7 | `application` | E6 的证明完成后，E7 把相容性用于 Eisenstein 直和因子与可约轨迹；是应用/推论，不是单纯细化。 |

## 任务

### T01 notation_repair

写出自守 Eisenstein 函子 $\operatorname{Eis}_P$ 与常数项函子 $\CT_P$ 的源/目标；源文对谱侧 q,p 只给了什么？不要补源文没写的方向语义。

要点：
- $\operatorname{Eis}_P:\DMod(\Bun_M)\to\DMod(\Bun_G)$。
- $\CT_P:\DMod(\Bun_G)\to\DMod(\Bun_M)$。
- 源文只写 $\LocSys_{\check M}\xleftarrow{q}\LocSys_{\check P}\xrightarrow{p}\LocSys_{\check G}$ 的箭头，未给 q/p 的函数方向语义；不要自行补 $q^!p_*$ 或把 q 说成拉回、p 说成推前。
- 不要写成 $\operatorname{Eis}_P$ 与 $\CT_P$ 互逆；源文只断言两个图表交换。

### T02 state_theorem

陈述 (16.1) 与 (16.2) 的含义；为什么它们不是同一个陈述？源文正文有没有写出复合等式？

要点：
- (16.1) 是 Eisenstein 方向的相容图表；(16.2) 是常数项方向的相容图表。
- 源文把两者分开画；E6 明确说 (16.1) 的证明不能直接用于 (16.2)。
- 图表是图片；正文没有写出 $\mathbb L_G\circ\operatorname{Eis}_P\simeq\operatorname{Eis}^{\mathrm{spec}}_{\check P}\circ\mathbb L_M$ 的逐字复合等式，不能把推断当源文公式。
- 不要把 (16.1)(16.2) 当成整体 Langlands 定理本身。

### T03 state_theorem

叙述引理 16.3.1，并解释 $\operatorname{inv}^+$ 与 Ran 插入的关系。

要点：
- 设 $H_1\to H_2$ 的核为幂幺群；$\operatorname{Ran}_{x,c}=\{I\mid x\in I\}$。
- $\operatorname{inv}^+$ 先插入标记点，再对幂幺核取导出不变量（Chevalley 上链）。
- 插入公式 $\operatorname{ins}(V_x)_{(x,y_1,\ldots,y_m)}=V_x\otimes\mathbf1_{y_1}\otimes\cdots\otimes\mathbf1_{y_m}$。
- 每个插入点带一个因子，因此公式逐点相乘，不是全局取一次。

### T04 explain_mechanism

写出 $\operatorname{Chev}^+(V_x)$ 的显式公式，并说明 $\check{\mathfrak u}$ 是什么。

要点：
- $\operatorname{Chev}^+(V_x)_{(x,y_1,\ldots,y_m)}=C^\bullet(\check{\mathfrak u},V_x)_x\otimes C^\bullet(\check{\mathfrak u})_{y_1}\otimes\cdots\otimes C^\bullet(\check{\mathfrak u})_{y_m}$。
- $\check{\mathfrak u}=\operatorname{Lie}(\check U)$，$\check U$ 是 $\check P$ 的幂幺根基。
- 取对偶后在表示侧转到左伴随，出现相反的幂幺根基，给出 Eisenstein 方向。
- 不要把 $\operatorname{Chev}^+$ 与 $\operatorname{Chev}^-$ 混为同一个函子。

### T05 boundary

验证 $P=G$ 时 (16.4) 的右端退化为导出 Satake 的谱侧；这说明什么？

要点：
- $P=G$ 时 $\LocSys_{\check P}=\LocSys_{\check G}$，四因子中抛物约化退化。
- 右端退化为 $\QCoh^!(\LocSys_{\check G}(D))$ 的导出 Satake 谱侧。
- 这说明 $\operatorname{SI}_P^-$ 的谱描述与已知的导出 Satake 相容，是边界检验。
- 不能把 $P=G$ 的退化当成整个抛物情形的证明。

### T06 explain_mechanism

解释 $J^-$ 与 $r_P^-$ 的关系；为什么源文说这是第二伴随性的表现？

要点：
- $r_P^-:\Whit(G)\to\Whit(M)$ 是局部限制函子。
- $J^-:\Whit(M)_{\operatorname{Ran}_{x,c}}\to\Whit(G)_x$ 是 $r_P^-$ 的伴随形式，不是同一个函子。
- 半无限对应使用 $P^-$，特征标退化使用 $P$；这是第二伴随性。
- 不要写成 $J^-=r_P^-$ 或 $J^-$ 是 $r_P^-$ 的逆。

### T07 evaluate_argument

为什么常数项方向 (16.2) 不能用 (16.1) 的方法直接证明？源文用了什么替代？

要点：
- 在 Eisenstein 图表中箭头都指向推前方向；对 $\CT_P$ 必须反转箭头，简单几何论证失效。
- 替代方法是 Kac–Moody–Whittaker 对偶：$\operatorname{KL}_{G,\mathrm{crit}}\simeq\IndCoh(\Op^{\mathrm{unr}}_{\check G})$，$\operatorname{KL}_{M,\mathrm{crit}}\simeq\IndCoh(\Op^{\mathrm{unr}}_{\check M})$。
- 局部函子 $r_P^{\mathrm{KM}}:M\mapsto C^{\infty/2}(\mathfrak u((t)),M)$ 与谱侧 $r_{\check P}^{\mathrm{op}}$ 对应。
- 剩余的前面/后面不是仅由半无限论证推出，而是手征方法；不能把 (16.2) 说成 (16.1) 的推论。

### T08 state_theorem

叙述 (16.5) 与 Eisenstein 生成子范畴、可约/不可约轨迹的关系。

要点：
- $\DMod(\Bun_G)_{\mathrm{Eis}}$ 由真抛物 $P$ 的 $\operatorname{Eis}_P(\DMod(\Bun_M))$ 生成。
- $\LocSys^{\mathrm{red}}_{\check G}\subset\LocSys_{\check G}$ 是可约轨迹，即所有真抛物 $\check P$ 的像的并；补集是 $\LocSys^{\mathrm{irr}}_{\check G}$。
- 假设每个真 Levi $M$ 的 Langlands 等价已成立，则 $\mathbb L_G:\DMod(\Bun_G)_{\mathrm{Eis}}\xrightarrow{\sim}\QCoh^!(\LocSys_{\check G})_{\mathrm{red}}$（16.5）。
- 这是条件性归纳步骤；尖点部分在 E7 之外的 L147-156，本 thread 不覆盖。

### T09 boundary

源文标题是“整体猜想的证明”；本 thread 能声称什么、不能声称什么？尖点部分的输入在哪一段？

要点：
- 本 thread 能声称：E1–E7 覆盖 Eisenstein 方向、常数项方向与 (16.5) 的抛物归纳，且 7 条证据逐字可核。
- 不能声称：本 thread 已独立证明整体定理；整体定理的标题/摘要陈述不在 E1–E7 的 quote 内，尖点部分在 L147-156，也不在本 thread 证据内。
- 不能把图表 (16.1)(16.2) 的交换当成整体等价本身；它们只是归纳中的抛物部分。
- 源文的“证明”依赖 [CCF24] 等外部论文；本 thread 只核对源文陈述与局部机制。

### T10 cross_source_synthesis

把本 thread 与几何 Satake / FLE 的关系说清楚。

要点：
- $P=G$ 时 (16.4) 退化为导出 Satake 的谱侧；这是边界情形。
- 常数项证明把局部 Whittaker 范畴替换为临界 Kac–Moody 范畴，并用 FLE 识别为非分歧 oper。
- 本 thread 不重复几何 Satake 的证明，也不把 FLE 当成 Eisenstein 相容性的唯一输入。
- 跨源关系应标 boundary/input，而不是 equivalent。

## 坑

- 源文的 (16.1)(16.2) 是图片图表；本 thread 只引用正文的文字/公式，不把图片中的箭头细节补成未写出的等式。
- Eisenstein 与常数项不是互逆函子；源文只断言两个相容图表，不能写成 $\CT_P=\operatorname{Eis}_P^{-1}$。
- E4 的 $J^-$ 是 $r_P^-$ 的伴随，不是 $r_P^-$ 本身；半无限对应用 $P^-$，特征标退化用 $P$。
- E6 的常数项证明依赖 Kac–Moody–Whittaker 对偶与手征方法；半无限论证只覆盖顶面/侧面，不能单独完成 (16.2)。
- E7 的 (16.5) 是假设所有真 Levi 的 Langlands 等价已成立时的归纳步骤；不是无条件整体定理。
- 整体定理的尖点部分另有输入（重数一定理等）；本 thread 只覆盖抛物/Eisenstein 部分。
- 源文用“立方体”的顶面/侧面/前面/后面作比喻，但未定义六面；本 thread 只按原文引用，不把该比喻展开成额外图表。
- page_pdf 按原书 85 页 PDF 的物理页/最近 \srcpage 记：E1 76-77、E2 77、E3 78、E4 78、E5 79、E6 79-80、E7 80；卡 eisenstein-compatibility 的 [76,77] 与 E1/E2 一致。
- THREAD.md 的页表只作索引；若 quote 跨页，以 thread.json 的 page_pdf 为准。
- 源文多处把 $\check G$ 排成 $\checkG$（如 E1/E3/E5/E7）；quote 为逐字保留，渲染/检索时应归一为 $\check G$，不要据此认为公式本身错。

## 质量记录

B0 21/25（已读）；B2 复评 28/30，0 hard failure（eisenstein-b2）；M1 E7 缺 `\end{equation}` 已修；M2-M6 已随修。KaTeX 待复跑。source_checked 7/7；PDF 页按原书 85 页底本物理页/最近 `\srcpage` 记，B2 已核 7/7；human_reviewed=false（按用户标准不作硬门槛）。

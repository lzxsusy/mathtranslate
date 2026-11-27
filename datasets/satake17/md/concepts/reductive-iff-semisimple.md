# 约化 $\iff$ 表示范畴半单

> `satake17/concept/reductive-iff-semisimple` · 轨道 D · Tannakian 重构 · 状态 dev

> **先自测**：为什么「$G$ 约化」这个几何条件，恰好等价于「$\Rep_k(G)$ 半单」这个范畴条件？

## 一句话

特征 $0$ 上连通的仿射群概形 $G$ 约化当且仅当 $\Rep_k(G)$ 半单。正方向靠环面乘半单导群的分解，反方向用单能根与 Lie–Kolchin；它是几何 Satake 收尾时判定 $\widetilde G$ 约化的依据。

## 定义

设 $G$ 是特征 $0$ 域 $k$ 上连通的仿射群概形，$\Rep_k(G)$ 是其有限维 $k$-表示范畴。定理 9.8：$\Rep_k(G)$ 半单当且仅当 $G$ 约化（即单能根 $N\triangleleft G$ 平凡）。证明分三条引理：可设 $k$ 代数闭（9.9）、半单 Lie 代数的有限维表示半单（9.10）、闭正规子群上的限制仍半单（9.11）。

**记号**：$N$ 为单能根（unipotent radical）；$Z$ 为极大环面、$G'=[G,G]$ 为导群；Lie–Kolchin 定理指可解群可写成上三角矩阵群。

## 要点（为什么需要它）

1. 正方向（$G$ 约化 ⇒ 半单）：$G=Z\cdot G'$，$Z$ 环面、$G'$ 半单；先把 $X$ 按 $Z$ 分解成 $G'$-稳定的 $Z$-子表示 $X_i$，再用 $G'$ 半单（引理 9.10）得每块半单。
2. 反方向（半单 ⇒ 约化）走单能根：取忠实表示 $V$，由引理 9.11 $V$ 作为 $N$-模半单，故是单 $N$-模之和；Lie–Kolchin 使每个单 $N$-模一维，于是 $N$ 有不动向量、$V$ 是平凡 $N$-表示；$V$ 忠实迫使 $N$ 平凡。
3. 引理 9.11 的机制值得记住：若 $V$ 在 $G$ 下半单，取非零单 $N$-子模 $Y$，则 $\sum_{g\in G(k)}gY$ 是 $G$-稳定的非零子空间，必为 $V$，故 $V$ 是单 $N$-模之和。
4. 可设 $k$ 代数闭（引理 9.9）：半单性在纯量扩张下不变（对 Lie 代数 $U(\mathfrak g)$ 的表示判断），故基域不影响结论。
5. 在几何 Satake 中的作用：$\mathrm{Sat}_G$ 半单（命题 12.1）⇒ 重构群 $\widetilde G$ 约化（命题 12.7）⇒ $G^\vee$ 是约化群，这才是「Langlands 对偶是约化群」的来源。

## 核心公式

$$
\Rep_k(G)\ \text{半单}\iff G\ \text{约化}\qquad(k\ \text{特征 }0,\ G\ \text{连通仿射群概形})G=Z\cdot G',\qquad Z\ \text{环面},\quad G'=[G,G]\ \text{半单}V\ \text{半单}\ N\text{-模}\ \xrightarrow{\ \text{Lie–Kolchin}\ }\ V=\bigoplus_i V_i,\ \dim V_i=1
$$

$$
G=Z\cdot G',\qquad Z\ \text{环面},\quad G'=[G,G]\ \text{半单}
$$

$$
V\ \text{半单}\ N\text{-模}\ \xrightarrow{\ \text{Lie–Kolchin}\ }\ V=\bigoplus_i V_i,\ \dim V_i=1
$$

## 定理与证明（或缺口）

### 约化判据（定理 9.8）

设 $G$ 是特征 $0$ 域上连通的仿射群概形，则 $\Rep_k(G)$ 半单当且仅当 $G$ 约化。

None. 化到 $k$ 代数闭（引理 9.9）：半单性在纯量扩张下不变。
   - *为什么*：使后续可以自由使用代数闭域上的 Lie 代数与 Lie–Kolchin 工具。
None. 正方向：写 $G=Z\cdot G'$，把任意 $X\in\Rep_k(G)$ 按 $Z$ 分解为 $G'$-稳定子表示，再用 $G'$ 半单得 $X$ 半单。
   - *为什么*：环面 + 半单导群的分解把问题归约到半单 Lie 代数（引理 9.10）。
None. 反方向：取忠实表示 $V$，由引理 9.11 得 $V$ 是单 $N$-模之和；Lie–Kolchin 给每个单 $N$-模一维。
   - *为什么*：把「半单」这个范畴条件翻译成单能根 $N$ 作用的具体形式。
None. 一维单 $N$-模给出不动向量，故 $V$ 是平凡 $N$-表示；$V$ 忠实迫使 $N$ 平凡，即 $G$ 约化。
   - *为什么*：这是反方向的收尾，也是全书把「$\mathrm{Sat}_G$ 半单」转成「$\widetilde G$ 约化」的那一步。

出处：`A p.27`

## 常见误解

- 定理 9.8 证明末句原文写「so $G$ is semisimple」，由 $N$ 平凡只能推出 $G$ 约化；底本笔误，勿据此把结论记成「半单」（译校报告已加译注）。
- 「约化」不等于「半单」：$\mathbb G_m$ 约化但非半单，$\Rep(\mathbb G_m)\cong\mathrm{GrVect}$ 半单；单能根平凡才是定义。
- 特征 $0$ 不可去：模特征下 $\Rep(G)$ 会失去半单性，需把 $IC$ 换成奇偶层（脚注 28）；证明中 $U(\mathfrak g)$ 的半单性也依赖特征 $0$。
- 反方向要求 $G$ 连通且有限型（先化到代数闭、再取忠实表示 $V$）；非连通群要逐分支处理，「连通」这一条不能从记忆中省略。

## 相关卡

[中性 Tannakian 范畴](../concepts/tannakian-category.md) · [代数包络](../concepts/algebraic-envelope.md) · [用 Tannaka 重构认出 $G^\vee$](../derivations/tannaka-recover-g.md)

## 出处（印刷页）

- A p.27（A p.27）
- A p.27（A p.27）
- A p.27（A p.27）

> 说明：据底本 p.27（§9 定理 9.8、引理 9.9–9.11 及其证明）改写；末句 semisimple/reductive 的笔误按 `工程文件/reports/s09-s10-tannakian-convolution.md` ③-7 处理。

# 反常层

> `satake17/concept/perverse-sheaf` · 轨道 C · 反常层、导出范畴与分解定理 · 状态 dev

> **先自测**：为什么奇异空间上的局部系统必须被「反常层」取代，而不能停在普通的可构造层？

## 一句话

奇异空间上取代局部系统的对象：分层上各记一个局部系统、层间延拓由反常度控制；它是 $D^b(X)$ 上反常 t-结构的心，有限长度且单对象是相交复形，Verdier 对偶保持它。

## 定义

设 $X$ 是带分层 $\Lambda=\{X_\lambda\}$ 的空间。$D^b(X)$ 上的反常 t-结构（逐层把标准 t-结构平移 $-d_\lambda$，$d_\lambda=\dim X_\lambda$）的心 $P(X)$ 中的对象叫反常层；等价地，它是「在每个层上记一个局部系统，层间如何粘贴由奇点的严重程度（反常度）决定」的复形：反常层是局部系统的奇异版本。

**记号**：$P(X)=P_\Lambda(X)$（依分层），$D^b(X)$ 为可构造层的有界导出范畴，$IC(Y,L)$ 为相交复形，${}^pD^{\le0}$、${}^pD^{\ge0}$ 为反常 t-结构的两个半边。

## 要点（为什么需要它）

1. 来源是局部系统的延拓问题：把光滑开集 $U$ 上的局部系统延拓到奇异 $X$ 上，得到的不再是局部系统，而是反常层；口号「反常层是局部系统的奇异版本」即指此。
2. $P(X)$ 是 $D^b(X)$ 某个 t-结构的心（$D(X)^\heartsuit\simeq P(X)$），因此是 abelian 范畴，可以在其中谈扩张、Ext 与子商——这是它能充当「表示范畴」的前提。
3. $P(X)$ 有限长度：单对象恰是相交上同调复形 $IC(Y,L)$（$Y$ 光滑局部闭、$L$ 不可约局部常值），任意对象是单对象的逐次扩张；但它一般不半单，仿射 Grassmann 簇是原文点名的例外。
4. 判据（命题 6.12）：$F\in P(X)$ 当且仅当 $\dim\mathrm{supp}\,H^i(F)\le i$ 且 $\dim\mathrm{supp}\,H^i(\mathbb DF)\le -i$；两个不等式分别控制 $F$ 与它的 Verdier 对偶，缺一不可。
5. Verdier 对偶 $\mathbb D$ 交换 ${}^pD^{\le0}$ 与 ${}^pD^{\ge0}$，故保持 $P(X)$（定理 6.11），这就是 Poincaré 对偶在奇异簇上的替代形式。

## 核心公式

$$
D(X)^\heartsuit\simeq P(X),\qquad P(X)=\varinjlim_{\Lambda'\,\ge\,\Lambda}P_{\Lambda'}(X)F\in P(X)\iff \dim\mathrm{supp}\,H^i(F)\le i\ \text{且}\ \dim\mathrm{supp}\,H^i(\mathbb D F)\le -i\ \ (\forall i)\mathbb D\bigl({}^pD^{\le0}\bigr)={}^pD^{\ge0},\qquad \mathbb D\bigl(P(X)\bigr)=P(X)
$$

$$
F\in P(X)\iff \dim\mathrm{supp}\,H^i(F)\le i\ \text{且}\ \dim\mathrm{supp}\,H^i(\mathbb D F)\le -i\ \ (\forall i)
$$

$$
\mathbb D\bigl({}^pD^{\le0}\bigr)={}^pD^{\ge0},\qquad \mathbb D\bigl(P(X)\bigr)=P(X)
$$

## 定理与证明（或缺口）

### 单对象分类（定理 6.17）

$P(X)$ 的单对象恰为相交复形 $IC(Y,L)$，其中 $Y\hookrightarrow X$ 是光滑局部闭子簇、$L$ 是 $Y$ 上不可约局部常值层。

> 证明状态：**cited**。原文只陈述；证明要用 $IC(Y,L)$ 的极小延拓刻画（命题 6.16）与 $\Ext^k_{P(X)}=0\,(k<0)$（推论 6.18）。

出处：`A p.19`

### 对偶不变性（定理 6.11）

$\mathbb D$ 交换 ${}^pD^{\le0}$ 与 ${}^pD^{\ge0}$，故保持心 $P(X)$，并在 $P(X)$ 上是 involution。

> 证明状态：**cited**。原文无证明；可由 $\mathbb D^2\simeq\mathrm{id}$ 与逐层平移的相容性直接读出。

出处：`A p.19`

## 常见误解

- 反常层不是「层」：$P(X)$ 是 $D^b(X)$ 的满子范畴，对象是复形；不能像对层那样逐点取截面，只能取上同调层 $H^i$。
- 「心」不等于「半单」：$P(X)$ 是 abelian 且有限长度，但一般不半单；半单性是仿射 Grassmann 簇这类特殊情形的额外结论（脚注 17）。
- 反常层依赖分层：$P_\Lambda(X)$ 与 $P_{\Lambda'}(X)$ 只在公共加细上可比，$P(X)$ 是所有加细的余极限；说「两个反常层同构」必须指明在某个公共加细上。
- 底本 p.13 定义 5.6 误印「is dneoted」；p.13 开篇引语在「and they're also not」处截断（底本如此，非译者删节）。

## 相关卡

[相交上同调与相交复形](../concepts/intersection-cohomology.md) · [t-结构与心](../concepts/t-structure.md) · [反常分解定理](../concepts/decomposition-theorem.md)

## 出处（印刷页）

- A p.13（A p.13）
- A p.14（A p.14）
- A p.19（A p.19）

> 说明：据底本 pp.13–14（§5 定义 5.1–5.6、例 5.7 前的形式性质）与 pp.19（§6 定理 6.11、命题 6.12、定理 6.17）改写；术语照 `work/glossary.tsv`（perverse sheaf 反常层、t-structure t-结构、heart 心）。

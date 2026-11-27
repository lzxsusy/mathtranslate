# 几何 Satake 定理

> `satake17/concept/geometric-satake` · 轨道 O · 总览与主定理 · 状态 dev

> **先自测**：几何 Satake 定理为什么是从 $G$ 到 $G^\vee$ 的桥？

## 一句话

约化群 $G$ 的仿射 Grassmann 簇上 $G(O)$-等变反常层范畴，在卷积下对称幺半，并经纤维函子 $H^\bullet$ 等价于对偶群 $G^\vee$ 的有限维表示范畴。

## 定义

设 $G$ 是域 $k$ 上的约化群。$G$ 的仿射 Grassmann 簇 $G(K)/G(O)$ 上 $G(O)$-等变反常层构成的范畴，在卷积下是对称幺半范畴，连同纤维函子 $H^\bullet(-)$，作为对称幺半范畴等价于 $(\mathrm{Rep}^{\mathrm{fd}}G^\vee,\otimes)$，其中 $G^\vee$ 是 Langlands 对偶群；并且纤维函子就是到 $\mathrm{Vect}_k$ 的遗忘函子。

**记号**：$\mathrm{Sat}_G:=P_{G(O)}(Gr_G)$，$Gr_G=G(K)/G(O)$，$K$ 是 $\mathbb F_p((t))$ 型完备离散赋值域，$O$ 为其整数环。

## 要点（为什么需要它）

1. 两侧都是对称幺半范畴：左侧张量积是卷积 $\star$，单位元为 $IC_{e_0}$；右侧是 $\mathrm{Rep}^{\mathrm{fd}}G^\vee$ 与通常的 $\otimes$。
2. 纤维函子 $H^\bullet(-)$ 对应遗忘函子——这正是 Tannaka 重构的输入，所以定理顺带给出 $G^\vee$ 的「来源」，而不只是陈述两个范畴同构。
3. 定理对任意系数环 $R$ 成立；代数几何仍在 $\mathbb C$ 上做，$k$ 只是「表示取在哪个环上」的记号（原文脚注同名，见 04 勘误）。
4. $K$ 取 $\mathbb F_p((t))$ 一类局部域，绝不是 $\mathbb Q_p$ 或 $\mathbb Z_p$；$p$ 进版本是另外的结果（原文提到 Scholze）。
5. $GL_1$ 情形退化为 $Gr\simeq\mathbb Z$、$\mathrm{Sat}_{GL_1}\simeq\mathrm{GrVect}\simeq\mathrm{Rep}\,G_m$，即 Fourier 变换把 $\mathbb Z$ 上的函数换成 $S^1$ 的表示。

## 核心公式

$$
\mathrm{Sat}_G=P_{G(O)}(G(K)/G(O))\;\simeq\;(\mathrm{Rep}^{\mathrm{fd}}G^\vee,\otimes)H^\bullet:\mathrm{Sat}_G\longrightarrow\mathrm{Vect}_k\quad\text{对应遗忘函子}Gr_{GL_1}\simeq\mathbb Z,\qquad \mathrm{GrVect}\simeq\mathrm{Rep}\,G_m
$$

$$
H^\bullet:\mathrm{Sat}_G\longrightarrow\mathrm{Vect}_k\quad\text{对应遗忘函子}
$$

$$
Gr_{GL_1}\simeq\mathbb Z,\qquad \mathrm{GrVect}\simeq\mathrm{Rep}\,G_m
$$

## 定理与证明（或缺口）

### 几何 Satake（定理 1.1）

约化群 $G$ 的 $G(O)$-等变反常层范畴 $(\mathrm{Sat}_G,\star)$ 与 $(\mathrm{Rep}^{\mathrm{fd}}G^\vee,\otimes)$ 对称幺半等价，且 $H^\bullet$ 对应遗忘函子。

> 证明状态：**cited**。本讲只陈述。证明在 §12：先用 Tannaka 重构得到某个 $\widetilde G=\mathrm{Aut}^\otimes(H^\bullet)$，再用 Borel–环面塔与 Mirković–Vilonen 定理把它认成 $G^\vee$。

出处：`A p.1`

## 常见误解

- 底本定理 1.1 的脚注把底域 $k$ 又用作系数环（\"arbitrary ring $k$\"），正文与脚注同名；译文脚注按原意写作 $R$，读原文时不要以为底域可以随便换。
- $G(K)/G(O)$ 里的 $K$ 不是「任意域扩张」：必须是完备离散赋值域（如 $\mathbb F_p((t))$、$\mathbb C((t))$），否则 $Gr_G$ 的 ind-概形结构不成立（见 §3）。
- 原文在例 1.2 前把紧群 $SU_n$ 与复化群 $GL_n,SL_n,PGL_n,Sp_n$ 并列（\"complexifications of compact groups\"），$SU_n$ 本身不是复化；读时按上下文理解。

## 相关卡

[Langlands 对偶群](../concepts/langlands-dual-group.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md) · [用 Tannaka 重构认出 $G^\vee$](../derivations/tannaka-recover-g.md) · [Mirković–Vilonen 定理](../concepts/mirkovic-vilonen.md)

## 出处（印刷页）

- A p.1–2（A p.1）

> 说明：据底本 p.1 定理 1.1 与译注本 §1 改写；$k$/$R$ 同名、$SU_n$ 并列两处已登记在 `资料卡/04-术语文献勘误.md`。

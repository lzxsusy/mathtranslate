# $K^2$ 中的格与主除子定理

> `satake17/concept/lattice-in-k2` · 轨道 A · 经典 Satake 与 Bruhat–Tits 树 · 状态 dev

> **先自测**：为什么任意两个 $K^2$ 中的格都可以用同一个基、只差两个素元幂次来比较？

## 一句话

格是满足满秩条件的 $O_K$-子模，等价于取 $K$-基生成的 $O_K$-span；主除子定理说任两格可用同一组基配上两个素元幂次相互过渡，这是 Bruhat–Tits 树加边与双陪集分类的线性代数基础。

## 定义

设 $K$ 为完备离散赋值域，$O_K$ 为整数环，$\pi$ 为素元，$\mathfrak m=(\pi)$ 为极大理想。$K^2$ 中的格是 $O_K$-子模 $\Lambda\subseteq K^2$，满足 $\Lambda\otimes_{O_K}K=K^2$；等价地 $\Lambda=O_Kv_1+O_Kv_2$，其中 $\{v_1,v_2\}$ 是 $K^2$ 的一组基。两格 $L_1,L_2$ 称为相似的，若 $L_1=\pi^\ell L_2$ 对某 $\ell\in\mathbb Z$ 成立。

**记号**：$\Lambda$：格；$\Lambda_0=O_K^2$ 为标准格；$v(\Lambda)$：$t^{v(\Lambda)}$ 是 $\Lambda$ 某组基的行列式（定义 3.5）。

## 要点（为什么需要它）

1. 「$\Lambda\otimes_{O_K}K=K^2$」就是满秩条件：它排除 $O_Ke_1$ 这类秩一子模，也排除 $K$ 中非有限生成的 $O_K$-子模；只写「$O_K$-子模」会把这些非格对象混进来。
2. 格的集合与 $GL_2(K)/GL_2(O_K)$ 同构：$GL_2(K)$ 在基上传递作用，格的稳定化子是 $GL_2(O_K)$——这正是几何 Satake 中仿射 Grassmann 簇的格模型。
3. 主除子定理（定理 2.5）：存在 $L_1$ 的基 $\{e,f\}$ 与 $m,n\in\mathbb Z$，使 $\{\pi^me,\pi^nf\}$ 是 $L_2$ 的基。证明是离散赋值环上的线性代数（Smith 标准形），底本称这是全节唯一用到剩余域有限的地方。
4. 把格按 $L_1=\pi^\ell L_2$ 缩成相似类后，稳定化子从 $GL_2$ 变成 $PGL_2$，相似类的空间是 $PGL_2(K)/PGL_2(O_K)$——树的顶点集。
5. 对 $GL_1$ 同样的论证退化为 $GL_1(K)/GL_1(O_K)\cong\mathbb Z$，即 $Gr_{GL_1}\cong\mathbb Z$；这是「$G_m$ 的表示 = 分次向量空间」的几何来源。

## 核心公式

$$
\Lambda\subseteq K^2,\quad \Lambda\otimes_{O_K}K=K^2L_2=\pi^mO_Ke\oplus\pi^nO_Kf,\qquad \{e,f\}\ \text{是}\ L_1\ \text{的基}\mathrm{Latt}(K^2)/\!\sim\;\cong\;PGL_2(K)/PGL_2(O_K)
$$

$$
L_2=\pi^mO_Ke\oplus\pi^nO_Kf,\qquad \{e,f\}\ \text{是}\ L_1\ \text{的基}
$$

$$
\mathrm{Latt}(K^2)/\!\sim\;\cong\;PGL_2(K)/PGL_2(O_K)
$$

## 定理与证明（或缺口）

### 定理 2.5（主除子定理）

设 $L_1,L_2$ 为 $K^2$ 中的格，则存在 $L_1$ 的基 $\{e,f\}$ 与 $m,n\in\mathbb Z$，使 $\{\pi^me,\pi^nf\}$ 是 $L_2$ 的基。

> 证明状态：**sketch**。底本只说「证明是线性代数，掺了离散赋值环的细节」，未写出 Smith 标准形的约化步骤；本卡不补全证明。

出处：`A p.3`

## 常见误解

- 满秩条件不可省：只要求 $O_K$-子模会把 $O_Ke_1$、$\pi O_K^2$ 之外的许多非格对象放进来；格必须是秩二的。
- 相似（$L_1=\pi^\ell L_2$）不是同构：它把 $GL_2$ 的格空间商成 $PGL_2$ 的空间，稳定化子由 $GL_2(O_K)$ 变为 $PGL_2(O_K)$；把两者混同会算错顶点集。
- 底本 p.3 在定义素元处印作「a generator of p」，同页下文又改用 $\pi$；这是同一素元的两写（勘误卡 uniformizer-p），不是两个对象。
- 底本 p.6 脚注 10 把 $\Lambda\otimes_{O_K}K=K^n$ 误印成 $=L^n$（页图），读一般 $n$ 的情形时按 $K^n$ 理解。

## 相关卡

[Bruhat–Tits 树](../concepts/bruhat-tits-tree.md) · [仿射 Grassmann 簇](../concepts/affine-grassmannian.md) · [ind-射影 ind-概形](../concepts/ind-projective.md) · [几何 Satake 定理](../concepts/geometric-satake.md)

## 出处（印刷页）

- A p.3（A p.3）
- A p.3–4（A p.3）

> 说明：据底本 §2（pp.3–4）与译注本 §2 改写；素元 $p$/$\pi$ 两写与 p.6 脚注的 $L^n$ 笔误均已在 `资料卡/04-术语文献勘误.md` 登记。

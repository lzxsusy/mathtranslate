# ind-射影 ind-概形

> `satake17/concept/ind-projective` · 轨道 B · 仿射 Grassmann 簇 · 状态 dev

> **先自测**：为什么仿射 Grassmann 簇必须做成 ind-概形，而不能像有限维 Grassmann 簇那样做成一个概形？

## 一句话

ind-概形是一族按闭浸入相容的概形之余极限；每个成员都射影时称 ind-射影。仿射 Grassmann 簇正是如此：$Gr_{GL_n}=\bigcup Gr^{\ell,a}$ 用 Grassmann 簇逼近，而 $Gr_{GL_1}\cong\mathbb Z$ 是最简例子。

## 定义

ind-概形是形如 $X=\varinjlim_iX_i$ 的函子，其中 $X_i$ 为概形、转移映射 $X_i\hookrightarrow X_{i+1}$ 为闭浸入。若每个 $X_i$ 都是射影簇，则称 $X$ 为 ind-射影 ind-概形（ind-projective ind-variety，定义 3.9）。

**记号**：$\varinjlim$：余极限（colimit），不是 $\varprojlim$；$J_{a,n}$：$t^{-a}\Lambda_0/t^a\Lambda_0\cong\mathbb C^{2an}$ 的 Grassmann 簇。

## 要点（为什么需要它）

1. ind-概形是余极限不是极限：$\mathbb A^\infty=\mathrm{Spec}\,\mathbb C[x_1,x_2,\dots]$（无限多个坐标的仿射空间）本身是概形，但 $K:R\mapsto R((t))$ 只是仿射空间的余极限，不是概形；无限层面上的极限与余极限不再对应。
2. $Gr_{GL_n}=\bigcup_{\ell,a}Gr^{\ell,a}_{GL_n}$，其中 $Gr^{\ell,a}_{GL_n}$ 是满足 $v(\Lambda)=\ell$ 且 $t^a\Lambda_0\subseteq\Lambda\subseteq t^{-a}\Lambda_0$ 的格；经 $\Lambda\mapsto\Lambda/t^a\Lambda_0$ 它嵌入 Grassmann 簇 $J_{a,n}$，故是射影簇。
3. $Gr_{GL_1}\cong\mathbb Z$ 是可数无穷个点的无交并：它是 ind-射影 ind-概形，却不是概形；把它写成 $\mathrm{Spec}(\prod\mathbb C)$ 是错的——余积与积只在有限层面对应。
4. 「ind-射影」比「ind-真」强：要求每个 $X_i$ 射影（有极丰线丛），这保证每个 $Gr^{\ell,a}$ 上的反常层与相交上同调都是有限维可算的。
5. 一般 $G$：嵌入 $G\hookrightarrow GL_n$ 后取 $Gr_G\to Gr_{GL_n}$ 的像，仍得 ind-射影 ind-概形（定理 3.13）；正定部分（有限个坐标）是好的，负尾产生 ind-性。

## 核心公式

$$
X=\varinjlim_iX_i,\quad X_i\ \mathrm{projective}Gr_{GL_n}=\bigcup_{\ell,a}Gr^{\ell,a}_{GL_n},\qquad Gr^{\ell,a}_{GL_n}\hookrightarrow J_{a,n}Gr_{GL_1}\cong\mathbb Z=\coprod_{n\in\mathbb Z}\mathrm{pt}
$$

$$
Gr_{GL_n}=\bigcup_{\ell,a}Gr^{\ell,a}_{GL_n},\qquad Gr^{\ell,a}_{GL_n}\hookrightarrow J_{a,n}
$$

$$
Gr_{GL_1}\cong\mathbb Z=\coprod_{n\in\mathbb Z}\mathrm{pt}
$$

## 定理与证明（或缺口）

### 定理 3.10（ind-射影性）

仿射 Grassmann 簇 $Gr_{GL_n}$ 是 ind-射影 ind-概形。

> 证明状态：**sketch**。底本只给「用 $J_{a,n}$ 逼近」的思路，未验证转移映射确为闭浸入；本卡不补细节。

出处：`A p.6`

## 常见误解

- 不要把 ind-概形与形式概形混为一谈：$L(G)$ 是 ind-概形但不是形式概形（底本 p.5 脚注 8 明说），$\mathrm{Spf}$ 那套语言在这里不适用。
- $Gr_{GL_1}\cong\mathbb Z$ 的 ind-结构是「可数无交并」，不是「直积」；$\mathrm{Spec}(\prod\mathbb C)$ 与它不同构，这正是底本 Remark 强调的有限层面对应。
- 「ind-射影」要求每个 $X_i$ 射影，只要求「ind-真」或「ind-有限型」不够；用错定义会让相交上同调的有限性论证失效。
- 底本 §3 先给 $Gr_G$ 的集合描述（格或 torsor），再补拓扑与 ind-结构；不要以为 $Gr_G$ 一开始就带着概形结构，也不要以为集合描述已含几何信息。

## 相关卡

[仿射 Grassmann 簇](../concepts/affine-grassmannian.md) · [一致化定理（Beauville–Laszlo）](../concepts/uniformization.md) · [Schubert 胞腔与维数公式 $\langle2\rho,\mu\rangle$](../concepts/schubert-cell.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md)

## 出处（印刷页）

- A p.6–7（A p.6）
- A p.6（A p.6）

> 说明：据底本 §3（pp.6–7）与译注本 §3 改写；定义 3.9 与 $Gr_{GL_1}\cong\mathbb Z$ 的 Remark 均据页图 p.6 核对。

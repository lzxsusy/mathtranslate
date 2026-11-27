# 仿射 Grassmann 簇

> `satake17/concept/affine-grassmannian` · 轨道 B · 仿射 Grassmann 簇 · 状态 dev

> **先自测**：为什么 $G(K)/G(O)$ 既是格的空间又是 $G$-丛的模空间，并且能做成 ind-射影概形？

## 一句话

$Gr_G=LG/L^+G=G(K)/G(O)$ 是格的模空间：$GL_n$ 时就是 $K^n$ 中的满秩格，一般 $G$ 是圆盘上在穿孔处平凡化的 $G$-丛。它是 ind-射影 ind-概形，按支配余权分层为 Schubert 胞腔。

## 定义

设 $K=\mathbb C((t))$、$O_K=\mathbb C[[t]]$，$G$ 为约化群。仿射 Grassmann 簇定义为 $Gr_G:=L(G)/L^+(G)=G(K)/G(O_K)$。函子式定义：$Gr_G(R)$ 为 $R((t))^n$ 的有限生成投射 $R[[t]]$-子模 $\Lambda$ 且 $\Lambda\otimes_{R[[t]]}R((t))\cong R((t))^n$ 之集；等价地 $Gr_G(R)=\mathrm{Bun}_G(D_R,D_R^\circ)$，即形式圆盘上的 $G$-丛连同穿孔圆盘上的平凡化。

**记号**：$LG=G(K)$、$L^+G=G(O_K)$；$D_x=\mathrm{Spec}\,\mathbb C[[t]]$、$D_x^\circ=\mathrm{Spec}\,\mathbb C((t))$；$Gr_\lambda$：Schubert 胞腔。

## 要点（为什么需要它）

1. $G=GL_n$ 时 $Gr_{GL_n}$ 就是 $K^n$ 中满秩格之集：$GL_n(K)$ 在格上传递作用，格的稳定化子是 $GL_n(O_K)$（底本 p.6 脚注 10）。
2. 拓扑模型：$Gr_G\simeq\Omega K$（$K$ 为紧极大子群），而 $\Omega K\simeq\Omega^2BK$，故 $Gr_G$ 是「圆盘上的 $G$-丛、在边界平凡化」的模空间；这也解释了它的 $E_2$-结构。
3. 分层：$G(K)=\bigsqcup_{\lambda\in X_*(T)^+}G(O_K)t^\lambda G(O_K)$，即 $Gr_G=\bigsqcup_\lambda Gr_\lambda$；这是「集合论版 Satake」——支配余权索引 $G^\vee$ 的不可约表示。
4. 结构：$Gr_{GL_n}$ 是 ind-射影 ind-概形（定理 3.10），用 $Gr^{\ell,a}_{GL_n}\hookrightarrow J_{a,n}$（Grassmann 簇）逼近；一般 $G$ 通过嵌入 $G\hookrightarrow GL_n$ 得到同样结论（定理 3.13）。
5. $Gr_{GL_1}\cong\mathbb Z$：$\mathbb Z$ 上的函数对偶地给出 $G_m$ 的表示，这是定理 1.1 的 Fourier 对偶雏形。

## 核心公式

$$
Gr_G:=LG/L^+G=G(K)/G(O_K)Gr_G(R)=\mathrm{Bun}_G(D_R,D_R^\circ)Gr_G=\bigsqcup_{\lambda\in X_*(T)^+}Gr_\lambda
$$

$$
Gr_G(R)=\mathrm{Bun}_G(D_R,D_R^\circ)
$$

$$
Gr_G=\bigsqcup_{\lambda\in X_*(T)^+}Gr_\lambda
$$

## 定理与证明（或缺口）

### 定理 3.10 / 定理 3.13（ind-射影性）

$Gr_{GL_n}$ 是 ind-射影 ind-概形；一般约化群的 $Gr_G$ 亦然。

> 证明状态：**sketch**。底本只给「用 $J_{a,n}$ 逼近」的思路，并说一般 $G$ 通过 $G\hookrightarrow GL_n$ 归约；闭浸入与转移映射的细节未写。

出处：`A p.6`

### 定理 3.4（一致化）

存在叠的等价 $L_XG\backslash LG/L^+G\cong\mathrm{Bun}_G(X)$，把曲线上的 $G$-丛与局部修改数据等同。

> 证明状态：**cited**。

出处：`A p.6`

## 常见误解

- $Gr_G$ 不是概形而是 ind-概形；名字里的「仿射」指仿射 Weyl 群（带平移），不是仿射空间——它一点也不仿射（底本 p.6 脚注 9 明说）。
- $K$ 必须是 $\mathbb C((t))$ 型完备离散赋值域；换成 $\mathbb Q_p$ 是另一套理论（底本脚注提到 Scholze 的 $p$ 进版本），不能把 $\mathbb Z_p$/$\mathbb Q_p$ 当 $O_K$/$K$ 直接代入。
- 函子式定义里 $\Lambda$ 必须「有限生成投射」且张量积后满秩；只写「$R[[t]]$-子模」会漏掉这两个条件，得到的不是 $Gr_G$。
- 底本 p.6 脚注 10 把 $\Lambda\otimes_{O_K}K=K^n$ 误印成 $=L^n$（页图），按 $K^n$ 理解。

## 相关卡

[ind-射影 ind-概形](../concepts/ind-projective.md) · [Schubert 胞腔与维数公式 $\langle2\rho,\mu\rangle$](../concepts/schubert-cell.md) · [一致化定理（Beauville–Laszlo）](../concepts/uniformization.md) · [几何 Satake 定理](../concepts/geometric-satake.md)

## 出处（印刷页）

- A p.5–6（A p.6）
- A p.7（A p.7）

> 说明：据底本 §3（pp.5–7）与译注本 §3 改写；脚注 9 的命名说明、脚注 10 的 $L^n$ 笔误据页图 p.6 核对。

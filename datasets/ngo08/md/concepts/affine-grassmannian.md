# 仿射 Grassmann 形（grassmannienne affine）

> `ngo08/concept/affine-grassmannian` · 轨道 §3.1 · 状态 dev

> **先自测**：Hitchin 纤维在一点处的局部模型为什么是 ind-概形而不是概形？$\mathcal G_v$ 的点到底参数化什么？

## 一句话

仿射 Grassmann 形 $\mathcal G_v$ 是 $v$-进圆盘上 $G$-挠子的模空间：它把 $X_v\times\hat S$ 上的 $G$-挠子连同去心圆盘 $X_v^\bullet\times\hat S$ 上的平凡化放在一起，是被 ind-概形严格表示、甚至是 ind-射影的 ind-对象；$G$ 纤维连通时 $\mathcal G_v(k)=G(F_v)/G(\mathcal O_v)$，$G=GL_r$ 时就是 $\mathcal O_v$-格的空间。

## 定义

固定闭点 $v\in X$，记 $X_v=\operatorname{Spec}(\mathcal O_v)$ 为形式圆盘、$X_v^\bullet=\operatorname{Spec}(F_v)$ 为去心圆盘。对 $k$-概形 $S$，$\mathcal G_v(S)$ 是以 $X_v\times\hat S$ 上的 $G$-挠子 $E_v$ 为对象、以 $E_v$ 在 $X_v^\bullet\times\hat S$ 上的平凡化为附加结构的群胚。这种自同构自动平凡，故它是离散范畴，可换成同构类集。原文据 [4][21] 指出：$\mathcal G_v$ 由 $k$ 上 ind-概形严格表示；更精确地，它是一列射影 $k$-概形沿闭浸入的归纳极限。

**记号**：$X_v=\operatorname{Spec}(\mathcal O_v)$，$X_v^\bullet=\operatorname{Spec}(F_v)$，$\hat S$ 为沿 $v$ 的形式完备化；$G$ 是 $k$ 上连通约化群，$F_v$ 是 $v$ 的完备分式域，$r=\operatorname{rank}G$。

## 要点

1. 定义是「挠子 $+$ 去心平凡化」，不是「向量空间 $+$ 格」；后者只是 $GL_r$ 情形下的描述。
2. 严格表示（strictly representable）指点函子取值为集合而非群胚——自同构自动平凡是关键。
3. $G$ 纤维连通时 $\mathcal G_v(k)=G(F_v)/G(\mathcal O_v)$，即把双陪集 $G(F_v)/G(\mathcal O_v)$ 几何化为一个 ind-概形。
4. $GL_r$ 时 $\mathcal G_v(k)$ 等同于 $F_v^{\oplus r}$ 中的 $\mathcal O_v$-格；这是把仿射 Springer 纤维写成格空间的入口（§3.6）。
5. 在 $\bar k$ 上按 $v$ 的嵌入分解：$\mathcal G\otimes_k\bar k=\bigsqcup_{\bar v:k_v\to\bar k}\mathcal G_{\bar v}$。
6. 仿射 Springer 纤维经遗忘映射闭浸入 $\mathcal G_v$（命题 3.2.1），这就是「局部模型」的确切含义。

## 核心公式

\mathcal G_v(k)=G(F_v)/G(\mathcal O_v)

\mathcal G_v(k)\cong\{\mathcal O_v\text{-格 }L\subset F_v^{\oplus r}\}\qquad(G=GL_r)

\mathcal G\otimes_k\bar k=\bigsqcup_{\bar v:k_v\to\bar k}\mathcal G_{\bar v}

## 定理与证明（或缺口）

### §3.1（$\mathcal G_v$ 的 ind-射影表示）

$\mathcal G_v$ 被 $k$ 上 ind-概形严格表示；更精确地，它是一列射影 $k$-概形（过渡映射为闭浸入）的归纳极限。

> 证明状态：**cited**。原文归引 [4] 与 [21]，本文不证；卡只记录这一引用事实。

出处：`§3.1，原书 p.42`

## 常见误解

- ind-概形不等于概形：$\mathcal G_v$ 不能由单个有限型概形表示；逐点写 $G(F_v)/G(\mathcal O_v)$ 只描述 $k$-点，不给出函子结构，也不说明 $\bar k$-点。
- 不要把 $\mathcal G_v$ 与整体仿射 Grassmann 形 $\operatorname{Gr}_{G,X}$（Beilinson–Drinfeld）混同：后者活在整条 $X$ 上、参数化带 Hecke 修正的挠子，$\mathcal G_v$ 只看见一个形式圆盘。
- 「严格表示」是技术条件：$\mathcal M_v(a)$ 这类纤维是群胚值函子，只有其遗忘函子的像才是严格表示的 ind-概形。

## 相关卡

- [仿射 Springer 纤维（fibre de Springer affine）](../concepts/affine-springer-fiber.md)

## 出处（印刷页）

- §3.1 仿射 Grassmann 形的回顾 / p.42（`工程文件/work/pages/p042.txt:L44-L45`）
  > D’après [4] et [21], on sait que Gv est strictement représentable par un ind-schéma sur k.
- §3.1 $k$-点与 $GL_r$ 的格描述 / p.43（`工程文件/work/pages/p043.txt:L6-L11`）
  > Comme G est un schéma en groupes de fibres connexes, l’ensemble des k-points de Gv s’exprime comme un quotient Gv (k) = G(Fv )/G(Ov ). Quand G = GLr , cet ensemble s’identifie naturellement à l’ensemble des Ov -réseaux dans le Fv -espace vectoriel Fv⊕r .

> 说明：依据工程 pages/p042.txt–p043.txt（BOOK PAGE 42–43）与 §3.1 译文；页码取 pages 文件的 BOOK PAGE，与 SCHEMA §3 B 表所列 33–34 属不同版次编页。

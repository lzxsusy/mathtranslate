# 几何 Langlands 对应

> `gaiotto16/concept/geometric-langlands-correspondence` · 轨道 §1.1.4 · 状态 dev

> **先自测**：本文如何用 S-对偶与镜像对称把 BBB 膜、BAA 膜分别翻译成 $\mathrm{Loc}_G(C)$ 上的层与 $\mathrm{Bun}_G(C)$ 上的 D-模？对应中的「核」由什么对象给出？

## 一句话

几何 Langlands 对应说的是 $\mathrm{Bun}_G(C)$ 上的 D-模与 $\mathrm{Loc}_G(C)$ 上的层之间的对应，Hecke 函子作用在 D-模一侧、在层一侧成为本征条件。本文不证明它，而是用四维 $\mathcal N=4$ 规范理论的 S-对偶与二维镜像对称给出物理构造：BBB 膜给出层，BAA 膜经典范余各向同性膜量子化后给出 D-模，S-对偶把 Dirichlet 条件的像送到 Hecke 特征层，后者充当该对应的「核」。

## 定义

设 $C$ 为紧 Riemann 面，$G$ 为复化约化群。几何 Langlands 对应所联系的两类对象是：$\mathrm{Bun}_G(C)$（$C$ 上 $G$-丛的模空间）上的（扭化）D-模，与 $\mathrm{Loc}_G(C)$（$C$ 上 $G$-局部系统的模空间）上的层。本文的物理版本是：把四维 $\mathcal N=4$ 超 Yang–Mills 沿 $C$ 扭化紧化，半 BPS 边界条件在二维理论中成为膜；BBB 扭化（三个复结构下都是 B 型）给出 $\mathrm{Loc}_G(C)$ 上的层，BAA 扭化（复结构 $I$ 下 B、$J$ 与 $K$ 下 A）给出复拉格朗日子流形支撑上的膜，再把后者经「典范余各向同性膜」量子化为 $\mathrm{Bun}_G(C)$ 上的（扭化）D-模。对应本身在原文中是「expected」的物理期望，不是数学定理。

**记号**：$C$：紧 Riemann 面；$G$：复化约化群；$\mathrm{Bun}_G(C)$（原文记 $\mathrm{Bun}(C,G)$）：$G$-丛模空间；$\mathrm{Loc}_G(C)$（原文记 $\mathrm{Loc}(C,G)$）：$G$-局部系统模空间；$\mathcal M_H(C,G)$：Hitchin 模空间；$D_\mu$：以 $\mu\in\mathcal M_H(C,G)$ 为标签的 Dirichlet 边界条件；$\vee D_\mu$：其 S-对偶像；$F_p$：支撑在余切丛纤维上的辅助 BAA 膜；$\zeta$：twistor 球坐标。

## 要点

1. 原文把几何 Langlands 定位为镜像关系背后的数学：「The Geometric Langlands program is expected to encode mathematical aspects of the mirror relationship...」（p.4，逐字见 sources）——语气是期望，不是已证定理。
2. 两侧对象按扭化区分：BBB 膜（三个复结构下都是 B 型，原型是带超全纯联络的 Chan–Paton 丛）对应 $\mathrm{Loc}_G(C)$ 上的层；BAA 膜（$I$ 下 B、$J$ 与 $K$ 下 A，支撑为复拉格朗日子流形）经典范余各向同性膜量子化为 $\mathrm{Bun}_G(C)$ 上的 D-模（p.4）。
3. S-对偶把 Dirichlet 条件的 BAA 扭化送到 Hecke 特征层 $\vee D_\mu$，把其 BBB 扭化送到辅助 BBB 膜 $\vee F_p$；后者是「核」：$\mathrm{Hom}_B(\vee F_p,E)$ 给出对偶 D-模在任意层 $E\in\mathrm{Loc}(C,G)$ 处的茎（p.5）。
4. 另一条等价视角用辅助 BAA 膜 $F_p$：D-模的茎就是 $\mathrm{Hom}_A(F_p,B)$，即从 $F_p$ 到所论 BAA 膜 $B$ 的 A-模型态射空间；$F_p$ 支撑在 $\mathrm{Bun}(C,G)$ 上点 $p$ 处余切丛的纤维上（p.5）。
5. 在 B 侧，§10 给出 $\mathrm{Loc}(C,G)$ 上层的显式构造：取 Dirac–Higgs 丛在复结构 $J$ 下的 de Rham 上同调，(10.1) 把它写成 Fock 空间；有边界规范场时期望该层是边界物质层的卷积（p.33）。

## 核心公式

$\mathcal M_H(C,G)\;\simeq\;T^*\mathrm{Bun}_G(C)$（复结构 $I$ 下的粗略等同，p.4）

$$
\mathrm{BBB}\ \leftrightarrow\ \mathrm{Loc}_G(C)\ \text{上的层},\qquad \mathrm{BAA}\ \leftrightarrow\ \mathrm{Bun}_G(C)\ \text{上的 D-模}
$$

$V(C,G,M)=(\det H^1_{\mathrm{deRham}}(C,G,N))^{-1/2}\,\Lambda^* H^1_{\mathrm{deRham}}(C,G,N)$（(10.1)，$M=N\oplus N^*$，p.33）

## 定理与证明（或缺口）

### 原文未编号（几何 Langlands 对应的物理构造）

四维 $\mathcal N=4$ 规范理论的 S-对偶与二维镜像对称给出如下期望：BBB 膜（B 型，三个复结构下）对应 $\mathrm{Loc}_G(C)$ 上的层，BAA 膜对应 $\mathrm{Bun}_G(C)$ 上的 D-模；S-对偶的 Dirichlet 边界条件 $\vee D$ 在 BAA 扭化下成为对偶 BBB Dirichlet 条件 $\vee D_\mu$ 的 Hecke 特征层，在 BBB 扭化下成为提供「核」的 BBB 膜 $\vee F_p$。

> 证明状态：**none**。原文只给物理构造与期望（expected / should），未编号、未证明；本卡不把它当作已证定理。

出处：`§1.1.2–§1.1.4 / 原书 p.4–5`

## 常见误解

- 常见误读：把几何 Langlands 对应当成本文证明的定理。原文用「is expected to encode」「should have the property」，且该段没有编号（p.4–5）；正文另明说一般 BBB 膜的必要数学条件「We do not know」（p.4）。
- 常见误读：把两侧方向弄反。D-模在 $\mathrm{Bun}_G(C)$ 一侧（A-型/BAA 扭化，经典范余各向同性膜量子化），层在 $\mathrm{Loc}_G(C)$ 一侧（B-型/BBB 扭化）（p.4–5）。
- 常见误读：以为「核」是某个固定空间。$\vee F_p$ 是一族以 $p\in\mathrm{Bun}(C,G)$ 为参数的 BBB 膜，只有把 $\mathrm{Hom}_B(\vee F_p,E)$ 对 $p$ 取到时才给出对偶 D-模的茎（p.5）。
- 注意 $\mathcal M_H(C,G)\simeq T^*\mathrm{Bun}_G(C)$ 只是「roughly」的等同，用于把 BAA 膜量子化成 D-模；不要把它当作整体同构（p.4）。

## 相关卡

- [Hecke 特征层](../concepts/hecke-eigensheaf.md)
- [本征膜](../concepts/eigenbrane.md)
- [BBB 膜范畴](../concepts/bbb-brane-category.md)
- [opers（保留英文）](../concepts/oper.md)

## 出处（印刷页）

- §1.1.2 BBB branes / §1.1.3 BAA branes / p.4（`工程文件/work/pages/p005.txt:L4-L7`）
  > Mirror symmetry relates BPS boundary conditions in the two sigma models. The Geometric Langlands program is expected to encode mathematical aspects of the mirror relationship between two speciﬁc classes of half-BPS boundary conditions: BBB and BAA branes.
- §1.1.4 Twisted compactiﬁcation / p.5（`工程文件/work/pages/p006.txt:L24-L27`）
  > The latter branes should have the property that B-model morphisms HomB(∨Fp, E) are the stalks of the D-module dual to any sheaf E on Loc(C, G), i.e. should be “kernels” for the Geometric Langlands duality.
- §10.2 Boundary gauge theories / p.33（`工程文件/work/pages/p034.txt:L20-L22`）
  > We expect that in the presence of boundary gauge ﬁelds, the sheaf on Loc(C, G) will be the convolution of the sheaf V(C, G×GB, M) on Loc(C, G)×Loc(C, GB) built from the boundary matter ﬁelds and the structure sheaf on Loc(C, GB).

> 说明：据原书 §1.1.2–§1.1.4（p.4–5）与 §10（p.33）重写；术语按工程 glossary.tsv（局部系统、D-模、Hecke 特征层、典范余各向同性膜、超全纯）。原文给的是物理构造与期望，本卡未写成已证定理。

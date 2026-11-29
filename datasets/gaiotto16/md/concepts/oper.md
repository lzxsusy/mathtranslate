# opers（保留英文）

> `gaiotto16/concept/oper` · 轨道 §10.2 · 状态 dev

> **先自测**：本文哪里出现了与 opers 对应的几何？既然正文不用 oper 一词，读本文时应当把 opers 放在什么位置，才不至于把背景数学误当成原文结论？

## 一句话

oper 是几何 Langlands 一侧的标准数学对象：$C$ 上带完整旗结构的主丛联络，其模空间落在 Hitchin 纤维化的典范截面上，并与局部系统模空间中的半维拉格朗日子簇对应。本文正文并不使用 oper 这个词（工程术语表记为「本文未使用；仅作预备，保留英文」）；本卡只作预备说明，并指出原文中最接近的现象是极大 Nahm pole 的 BAA 膜支撑——「Hitchin 纤维化的典范截面」。

## 定义

本文不定义 oper，也没有使用这个词（正文只有 operator）。按标准数学（背景，非原文论断）：$C$ 上的 $G$-oper 指主 $G$-丛配一个联络 $\nabla$ 与一个 Higgs 场 $\Phi$，使 $\nabla$ 保持一条完整的子丛旗、且 $\Phi$ 相对该旗取正则奇异形式；等价地，opers 是 $\mathrm{Loc}(C,G)$ 中一类半维（拉格朗日）子簇，并构成 Hitchin 纤维化的一个典范截面。原文中与之呼应的是 $\S$D.2 的结论：当 $\rho$ 为极大嵌入时，Nahm pole 的 BAA 膜支撑「就是 Hitchin 纤维化的典范截面」（p.52），而 S-对偶一侧的 BBB 像是整个 Hitchin 模空间的结构层 $\mathcal O$，沿纤维的 T-对偶把 $\mathcal O$ 映到该典范截面。原文并未把这个截面叫作 opers，也没有断言它就是全部 opers——这层等同属于几何 Langlands 的背景知识。

**记号**：$C$：紧 Riemann 面；$G$：规范群；$\nabla$：$C$ 上的联络；$\Phi$：Higgs 场；$\mathrm{Loc}(C,G)$：$G$ 局部系统模空间；$\mathrm{Bun}(C,G)$：$G$-丛模空间；$\mathcal O$：Hitchin 模空间上的结构层；$\rho$：$\mathfrak{su}(2)\to\mathfrak g$ 的嵌入。

## 要点

1. 事实先行：本文正文没有出现独立的 oper 一词（只有 operator），工程 glossary.tsv 明确记「本文未使用；仅作预备，保留英文」。因此本卡不能给出「原文定义 oper」的引文。
2. 原文中与 opers 最接近的陈述在 p.52：$\rho$ 为极大嵌入时，Nahm pole 的 BAA 膜支撑是 Hitchin 纤维化的典范截面；而 S-对偶的极大 Nahm pole 边界条件对偶于纯 Neumann 边界条件，其 BBB 像是整个 Hitchin 模空间的结构层 $\mathcal O$。
3. 同一段的 T-对偶陈述给出几何图像：沿 Hitchin 纤维的 T-对偶把 $\mathcal O$ 映到典范截面——这正是「点状对象 ↔ 半维截面」的镜像式对应，属物理构造与期望。
4. 背景数学里 opers 是 $\mathrm{Loc}(C,G)$ 中的半维拉格朗日子簇、落在 Hitchin 纤维化的典范截面上；把 p.52 的「典范截面」直接等同于全部 opers 需要额外论证，原文没有做。
5. 写卡纪律：本卡凡属背景数学的句子都标注「非原文论断」；不要把 opers 写成本文的定理或构造。

## 核心公式

$\mathrm{Op}_G(C)\;\subset\;\mathrm{Loc}(C,G)$：半维拉格朗日子簇（背景数学，非原文）

$$
\text{极大 }\rho:\quad \mathrm{supp}\,\text{BAA}=\text{Hitchin 纤维化的典范截面}\quad(\text{p.52})
$$

## 常见误解

- 不要把 oper 写成「本文的对象」。全文正文无此词，唯一相关处是 p.52 的「canonical section of the Hitchin fibration」；说「Gaiotto 构造了 opers」是错的。
- 不要把 p.52 的典范截面无条件等同于全部 opers：原文只在 $\rho$ 为极大嵌入时给出该截面，且从未使用 oper 这一术语。
- 注意 S-对偶的方向：原文说极大 Nahm pole 的 S-对偶是纯 Neumann，其 BBB 像是整个 Hitchin 模空间的 $\mathcal O$；是 T-对偶沿纤维把 $\mathcal O$ 送到典范截面，顺序不能反。
- opers 住在 $\mathrm{Loc}(C,G)$ 一侧（半维拉格朗日），不要把它塞进 Hitchin 模空间的纤维里当作一个点；p.52 的截面是 Hitchin 纤维化的截面，两者是不同模空间上的对象。

## 相关卡

- [谱曲线](../concepts/spectral-curve.md)
- [几何 Langlands 对应](../concepts/geometric-langlands-correspondence.md)

## 出处（印刷页）

- §1.1.4 Twisted compactiﬁcation（脚注 2） / p.5（`工程文件/work/pages/p006.txt:L35-L36`）
  > In complex structure I the spectral data of the pair (A, Φ) gives a complex Lagrangian submanifold in T ∗Bun(C, G) equipped with a line bundle.
- §D.2 Nahm pole boundary conditions and interfaces / p.52（`工程文件/work/pages/p053.txt:L10-L15`）
  > If ρ is a maximal embedding, then the support of the BAA brane is simply the canonical section of the Hitchin ﬁbration. This statement is compatible with S-duality: the S-dual of the maximal Nahm pole boundary condition is a pure Neumann boundary condition, whose BBB image is the structure sheaf O of the whole Hitchin moduli space. T-duality along the ﬁbers of the Hitchin ﬁbration indeed maps O to the canonical section of the Hitchin ﬁbration.

> 说明：本文正文未使用 oper 一词（经全文检索确认；glossary.tsv 第 112 行记「本文未使用；仅作预备，保留英文」）。本卡据 §1.1.4 脚注（p.5）与 §D.2（p.52）重写，opers 的标准定义与「半维拉格朗日」性质标为背景数学，非原文论断。

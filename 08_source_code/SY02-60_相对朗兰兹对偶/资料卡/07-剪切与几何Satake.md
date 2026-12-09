---
卡号: 07
主题: 剪切（shearing）与几何 Satake
英文原题: Shearing and geometric Satake (Derived Geometric Satake, Theorem 6.6.1)
底本: arXiv:2409.04677v1（474 页）
页码: p124–125, p127, p138–139, p141
可信度: A（定理有证明/引用 [BF08]、[AG15]，但"大版本"的范畴选择有约定）
---

# 07 剪切与几何 Satake

## 一句话主旨

"剪切"把分次对象按同调次数重新定 degree（$M=\oplus_i M_i\mapsto M^{\mathrm{shear}}:=\oplus_i M_i[i]$），它把自守侧球 Hecke 范畴变成谱侧 $\check G$-等变相干层范畴——这就是相对几何 Satake；整本书的"局部对偶"就是这台机器。

## 定义 / 陈述

**剪切**（§6.1–6.3）：对带 $\mathbb G_m$-作用的（分次）向量空间/范畴，
$$M=\bigoplus_{i\in\mathbb Z}M_i\ \longmapsto\ M^{\mathrm{shear}}:=\bigoplus_{i\in\mathbb Z}M_i[i],$$
即把权重 $i$ 与同调移位 $[i]$ 配对。对范畴逐对象做此操作，得到 $D^{\mathrm{shear}}$；它保持 trace（p125）。

**几何 Satake（小版本）**：$\mathrm{Sph}_G\simeq \mathrm{Perf}(k[\check{\mathfrak g}_X]^{\mathrm{shear}}/\check G)$。
**几何 Satake（大版本，Theorem 6.6.1, p139）**：存在幺半大范畴的等价
$$(\mathcal H_G,\star)\ \simeq\ \mathrm{QC}^{\mathrm{shear}}(\check{\mathfrak g}^\vee/\check G),$$
右边是 $\mathrm{QC}(\check{\mathfrak g}^\vee/\check G)$ 的剪切。

**关键点**：右边只取幺半结构，不取对称幺半结构；对称结构的导出替代是 $\mathcal H$ 上的 $E_3$/factorization 结构（§17.1）。

## 与本书主线的关系

- 它把 Part 1 的"哈密顿空间对偶"翻译成 Part 2 的"范畴等价"，进而使 Part 3 的周期层能在谱侧被 $L$-层与 Hecke 作用刻画。
- 没有剪切，$\mathrm{Sph}_G$ 与 $\mathrm{QC}(\check{\mathfrak g}^\vee/\check G)$ 差一个同调移位；所有 Tate twist、$\varepsilon$-因子、$b_G$ 常数都从这里来。
- 相对版本：把 $G$ 换成 $G_X$（$X$ 的稳定化子），球 Hecke 范畴换成 $X$ 的相对 Grassmannian $\mathrm{Gr}_X$ 上的范畴。

## 证据（英文原文 + 中文对照）

> "In this section we discuss the operation of shearing with respect to $\mathbb G_m$-actions, in which the weights of the $\mathbb G_m$-action are paired with cohomological shifts."（p124）
>
> 中文：本节讨论关于 $\mathbb G_m$-作用的剪切操作，其中 $\mathbb G_m$-作用的权重与同调移位配对。

> "It is studied explicitly in the work of Arinkin and Gaitsgory ... but note that [AG] shear by 2, while we shear by 1, hence the appearance of super-signs."（p124）
>
> 中文：该操作在 Arinkin–Gaitsgory 的工作中有明确研究……但请注意 [AG] 剪 2，而我们剪 1，因此出现超符号。

> "There is an equivalence of monoidal large categories $(\mathcal H_G,\star)\simeq \mathrm{QC}^{\mathrm{shear}}(\check{\mathfrak g}^\vee/\check G)$."（p139，Theorem 6.6.1 大版本）
>
> 中文：存在幺半大范畴的等价 $(\mathcal H_G,\star)\simeq \mathrm{QC}^{\mathrm{shear}}(\check{\mathfrak g}^\vee/\check G)$。

## caveat（适用范围 / 未决点 / 不确定处）

- **只幺半、非对称**：定理不断言对称幺半等价（p139 Remark 6.6.2）；对称结构的替代（$E_3$）在 §17.1 才处理，且属 Part 4 的技术性讨论。
- **大小版本之分**：小版本用 ind-finite（renormalized）可构造层，大版本涉及"取极限的顺序"这一约定（p138）；换一种约定，陈述要相应改变。
- **底域**：$F=\mathbb C$ 时 de Rham/Betti/常层三种理论等价；$F=\mathbb F_q$ 时用 $\mathbb Q_\ell$-étale 层（p138）。
- **相对版本的 $\mathrm{Gr}_X$**：仅在 $X$ affine/quasi-affine 时可表为 ind-闭/局部闭子概形（p178）；一般 $X$ 需约化。

## 关联卡

- [[06-超球对偶总览]] — 三种表述中的第 2 种
- [[08-Plancherel代数与公式]] — Satake 之后"基本对象"的自同态代数
- [[10-相对L函数与L层]] — 剪切如何进入 $L$-层的定义
- [[15-附录工具速查]] — 附录 B 的层论约定

## 延伸

- §6.4（p133）"几何中的剪切"：$T^*X$ 的 $\mathbb G_m$-作用与 $\lambda$-联络。
- §6.5（p135）交换几何 Satake：$\mathrm{Rep}(\check G)\simeq \mathrm{Perv}_{G_{\mathcal O}}(\mathrm{Gr}_G)$ 的非导出版。
- §6.7（p140）有限域上的 Satake：Frobenius 的半线性化与"arithmetic action"。

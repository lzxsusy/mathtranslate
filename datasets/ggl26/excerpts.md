# 第 26 篇 · 关键段落精译

[p.13]
GL 扭化理论的玻色场包括规范场 $A_\mu$（主 $G$-丛 $P$ 上的联络）、取值于 $\mathrm{Ad}(P)$ 的 1-形式 $\varphi$，以及取值于 $\mathrm{Ad}(P)_{\mathbb C}$ 的 0-形式 $\sigma$。费米场包括一对 $\mathrm{Ad}(P)_{\mathbb C}$ 值的 1-形式 $\psi,\tilde\psi$，一对 0-形式 $\eta,\tilde\eta$，以及一个 2-形式 $\chi$。$A$ 与 $\varphi$ 的 ghost number 为 0，$\psi,\tilde\psi$ 为 1，$\eta,\tilde\eta,\chi$ 为 $-1$，$\sigma$ 为 2。BRST 变换由一个复参数 $t$ 控制，$t$ 取遍 $\mathbb C\cup\{\infty\}$。这些变换把 ghost number 提高 1，并在 $t=\pm i$ 以外可以用辅助场在壳外实现幂零。当 $t\ne\pm i$ 时，作用量可写成 BRST-恰当项加上一个只依赖丛的拓扑项，其系数由典范参数 $\Psi=\frac{\theta}{2\pi}+\frac{4\pi i}{e^2}\frac{t^2-1}{t^2+1}$ 给出；$t=\pm i$ 时 $\Psi$ 发散，作用量不能再这样拆分。作用量中 $V$ 的具体形式可在 [15] 中找到，本文不重复；我们只用到它的 BRST-恰当性与拓扑项系数。

[p.16]
在 $t=i$ 时，三维理论分成两个独立部门：靶为 $T^*\mathbb C^*$ 的 Rozansky–Witten 模型，以及一个拓扑 $U(1)$ 规范理论。RW 模型的玻色场是 $\mathbb C^*$ 值标量 $h=e^{-2\pi\tau}$ 与复标量 $\sigma$，其辛形式为 $d\tau\wedge d\sigma$。该模型最简单的边界条件是靶空间的复 Lagrangian 子流形。若还要求保持 ghost number（即对 rescaling $\sigma\mapsto\lambda^2\sigma$ 不变），则这样的子流形只能是 $\mathbb C^*$ 中某个复子流形的余法丛；由于 $\mathbb C^*$ 是一维的，只剩零截面 $\sigma=0$ 或纤维 $\tau=\tau_0$ 两类。零截面边界条件记作 $X_0$，其上的边界线算子范畴等价于 $D^b(\mathrm{Coh}\,\mathbb C^*)$。更一般地，任一另外的边界条件 $X$ 由 module 范畴 $V_{XX_0}$ 刻画；[13,12] 进一步断言整个边界条件 2-范畴等价于 $D^b(\mathrm{Coh}\,\mathbb C^*)$ 上 module categories 的导出 2-范畴。

[p.20]
Gukov–Witten 曲面算子依赖一个复参数 $h_0=e^{-2\pi(\alpha-i\gamma)}$，取值于 $\mathbb C^*$。从三维视角看，$h_0$ 固定了 RW 部门中标量 $h$ 的边界值，而另一个标量 $\sigma$ 仍然自由；因此 RW 部门的边界条件对应于 $T^*[2]\mathbb C^*$ 中 $h=h_0$ 的纤维。规范部门取 Neumann 条件，没有非平凡参数，也没有边界自由度。用代数的语言，这可以描述为 $\mathbb C^*$ 上一个 DG-范畴的摩天楼层：其支撑点在 $h_0$，该点的 stalk 是 $\mathbb C^*$ 等变复形的范畴 $D^b_{\mathbb C^*}(\mathrm{Coh}\,\bullet)$。monoidal 范畴 $D^b_{\mathbb C^*}(\mathrm{Coh}\,\mathbb C^*)$ 通过把对象限制到 $h=h_0$ 作用在它上面。不同支撑点的摩天楼层之间没有态射，所以两个不同的 Gukov–Witten 算子不能沿 boundary-changing line 相接；同一个摩天楼层的自同态才给出该曲面算子上的线算子。

[p.43]
从数学角度看，关于 braided monoidal 2-范畴等价的陈述可以视为几何 Satake 对应的 2-范畴化。原始的几何 Satake 对应可看成关于四维 TFT 赋给 $S^2\times S^1$ 的交换代数的 $K$-理论陈述；把它范畴化一步，把 $S^2\times S^1$ 换成 $S^2$，对应研究四维 TFT 中线算子的对称 monoidal 范畴；再范畴化一步，把 $S^2\times S^1$ 换成 $S^1$，对应研究曲面算子的 braided monoidal 范畴。本文的 Montonen–Olive 对偶正是最后这一步的物理来源。反过来，若停在 $S^2$ 这一层，就只能看到线算子的对称 monoidal 范畴，看不到曲面算子 2-范畴的 braided 结构；因此本文的等价比通常的几何 Satake 对应高了一阶。

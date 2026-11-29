# 界面与畴壁

> `gaiotto16/concept/interface-domain-wall` · 轨道 §2.2 · 状态 dev

> **先自测**：论文如何定义界面（matter interface），它与边界条件在 2d 图像中有什么本质区别？界面在 BAA/BBB 扭转下对应什么对象，S-对偶又如何作用于 D5/NS5 界面？

## 一句话

界面是余维 1 的缺陷：四维规范场定义在整个时空上，3d $\mathcal N=4$ SQFT 只在超曲面上与规范多重态的限制耦合，这就是论文的 matter interface。紧化到 $\Sigma\times C$ 后，单个边界条件给出一个 Hitchin 模空间中的膜，而界面给出两个模空间乘积中的膜，可解释为对应（correspondence）或函子。BAA 扭转下界面给出拉格朗日对应 $E=E'$、$\Phi=\Phi'+\mu(Z)$；BBB 扭转下则是把同一个超全纯层放在对角上再做张量积。D5/NS5 界面提供了另一类构造，S-对偶把 D5 与 NS5 互换。

## 定义

matter interface 的定义是：四维规范场定义在整个时空上，3d $\mathcal N=4$ SQFT 与四维规范多重态在某个超曲面上的限制耦合（p.8）。因此界面两侧是同一个四维理论（或两个四维理论），界面本身不引入新的 4d 动力学。紧化到 $\Sigma\times C$ 后，边界条件给出单个 $M_H(C,G)$ 中的膜，而界面给出 $M_H(C,G)\times M_H(C,G)$ 中的膜，论文把后者解释为对应或函子（p.25）。在 BAA 扭转下，带超多重态的 matter interface 给出两个 $M(C,G)$ 副本之间的拉格朗日对应：$E=E'$、$\Phi=\Phi'+\mu(Z)$（p.11）。在 BBB 扭转下，把同一个超全纯层放在 $M_H(C,G)\times M_H(C,G)$ 的对角上，界面作用就是把膜与该层做张量积（p.12）。更一般的边界规范理论可写成“界面 + 纯 Neumann”的复合（p.13）。

**记号**：$\mu(Z)$：超多重态 $Z$ 的矩映射；$M(C,G)$：Hitchin 模空间的复结构中的全纯描述；$M_H(C,G)$：Hitchin 模空间；$\mathcal B_M$：界面层。

## 要点

1. 定义：3d $\mathcal N=4$ SQFT 只在超曲面上与 4d 规范多重态的限制耦合；$SO(3)_C$ 标量仍充当质量参数，$SO(3)_H$ 标量在界面两侧不连续、跳跃量等于矩映射（p.8）。
2. 2d 图像：边界条件 ↦ 单个 Hitchin 模空间中的膜；界面 ↦ 两个模空间乘积中的膜，可解释为对应/函子（p.25）。
3. BAA：界面给出 $M(C,G)\times M(C,G)$ 上的拉格朗日对应，$E=E'$ 而 $\Phi=\Phi'+\mu(Z)$（2.5）（p.11）。
4. BBB：界面层是放在 $M_H\times M_H$ 对角上的同一个超全纯层，界面的作用是与该层张量积（p.12）。
5. 复合：带边界规范群 $G_B$ 的边界理论 = 界面 + $G_B$ 纯 Neumann 边界条件（p.13）。
6. D5/NS5 构造：NS5 界面提供双基本超多重态，D5 界面提供额外基本超多重态；S-对偶通过把 D5 映为 NS5、NS5 映为 D5 来实现（p.24）。

## 核心公式

$E=E',\qquad \Phi=\Phi'+\mu(Z)$（2.5，matter interface 的 BAA 拉格朗日对应，p.11）

$\text{interface}\ \subset M_H(C,G)\times M_H(C,G),\qquad \text{action}=\text{tensor by }\mathcal B_M$（p.12）

$\text{boundary theory}=\text{interface}+\text{pure Neumann for }G_B$（p.13）

## 常见误解

- 论文只用 interface（界面）一词，没有使用 domain wall（畴壁）作为并行的技术术语；把两者当同义词引用原文时须注明这是中文标题的扩展说法。
- 界面的 BAA 对应不是“两侧完全等同”：$E=E'$ 但 $\Phi$ 相差矩映射 $\mu(Z)$；漏掉 $\mu(Z)$ 就退化为恒等对应（p.11）。
- 两侧规范群可以相同（$G=G$），此时界面是同一理论的自对偶缺陷；不要默认界面两侧群一定不同（p.8 脚注：matter interface 是 $G$ 与 $G$ 之间、界面处取对角 $G\subset G\times G$ 的界面）。
- S-对偶作用于界面不是把它映成边界条件，而是交换 D5 与 NS5 并重排其相对顺序（Hanany–Witten）（p.24）。
- 论文明确把“把 Hanany–Witten 关系翻译成几何 Langlands 的卷积”列为未解决问题（p.24），不要写成已建立。

## 相关卡

- [三基本界面](../concepts/tri-fundamental-interface.md)

## 出处（印刷页）

- §2 Neumann-like boundary conditions and matter interfaces / p.8（`工程文件/work/pages/p009.txt:L19-L22`）
  > Another simple system one can associate to a N = 4 SQFT with G global symmetry is a “matter interface”: the four-dimensional gauge ﬁelds are deﬁned on the whole of space-time and the thee-dimensional N = 4 SQFT is coupled to the restriction of the four-dimensional gauge multiplet to a hyper-surface.
- §2.2.1 BAA twist / p.11（`工程文件/work/pages/p012.txt:L5-L8`）
  > Similar considerations apply for a matter interface consisting of 3d hypermultiplets coupled to the gauge theory at an interface. The interface will give a Lagrangian correspondence between two copies of M(C, G):
- §2.2.2 BBB twist / p.12（`工程文件/work/pages/p013.txt:L28-L29`）
  > For a matter interface, we would place the same sheaf upon the diagonal in MH(C, G)× MH(C, G).
- §2.3 Boundary gauge theories / p.13（`工程文件/work/pages/p014.txt:L4-L8`）
  > A more general class of boundary conditions may be obtained by coupling the boundary hypermultiplets to some GB boundary gauge ﬁelds. We can describe this system as the composition of an interface with boundary hypermultiplets coupled to G and GB four-dimensional gauge ﬁelds and a GB pure Neumann boundary condition.
- §5.4 Hanany-Witten moves / p.24（`工程文件/work/pages/p025.txt:L10-L10`）
  > S-duality is implemented by mapping D5 to NS5 and viceversa.
- §7 Tri-fundamental SU(2) × SU(2) × SU(2) interface / p.25（`工程文件/work/pages/p026.txt:L15-L18`）
  > Until now we have considered either boundary conditions for a single four-dimensional gauge theory, leading to branes in a single Hitchin moduli space, or interfaces between two four-dimensional gauge theories, leading to branes in the product of two Hitchin moduli spaces, possibly interpreted as correspondences or functors.

> 说明：中文改写自 arXiv:1609.09030v2 第 2 节（印刷页 8）、第 2.2.1–2.3 节（印刷页 11–13）、第 5.4 节（印刷页 24）与第 7 节开头（印刷页 25）；术语依 glossary.tsv（interface 界面、matter interface、Hanany–Witten move、D5/NS5 interface）。

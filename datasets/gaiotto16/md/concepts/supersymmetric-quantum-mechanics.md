# 超对称量子力学（SQM）

> `gaiotto16/concept/supersymmetric-quantum-mechanics` · 轨道 §B · 状态 dev

> **先自测**：$\mathcal N=2$ 与 $\mathcal N=4$ 超对称量子力学如何编码一个边界条件（膜）？为什么「基态 = 上同调」这一步需要能隙假设，而 $\mathcal N=4$ 的 twistor 族 $Q_\zeta$ 又给出什么额外结构？

## 一句话

超对称量子力学（SQM）由超荷 $Q$ 与 $Q^\dagger$ 描述，满足 $Q^2=0$、$H=\{Q,Q^\dagger\}$；有能隙时，超对称基态等价于 $Q$-上同调。本文把 SQM 当作二维 sigma 模型的边界自由度：膜的局部数据就是有限维 SQM，基态随形变参数形成丛，从而给出 Berry 联络与各类膜。$\mathcal N=4$ 情形有四个 Hermite 超荷与一整族复超荷 $Q_\zeta=Q_1+\zeta Q_2$，是超全纯 Berry 联络与 BBB 膜范畴的技术基础。

## 定义

一个超对称量子力学由两个超荷 $Q$、$Q^\dagger$ 定义，满足 $Q^2=0$ 与 $H=\{Q,Q^\dagger\}$（p.35，式 (B.1)）。超对称基态同时被两个超荷湮灭；若系统有能隙，超对称基态可等价地描述为 Hilbert 空间的 $Q$-上同调（p.35）。例子：de Rham SQM 取 $Q=d$、$Q^\dagger=d^\dagger$，基态为 de Rham 上同调（p.36）；Morse–Witten 形变取 $Q=d+dh\wedge$（p.36）；Dolbeault SQM 取 $Q=\bar\partial_E$，基态为 Dolbeault 上同调（p.37）。$\mathcal N=4$ 情形有四个 Hermite 超荷 $\tilde Q_i$，$\{\tilde Q_i,\tilde Q_j\}=\delta_{ij}H$（p.39，式 (B.11)）；令 $Q_1=\tilde Q_1+i\tilde Q_2$、$Q_2=\tilde Q_3+i\tilde Q_4$，则 $\{Q_\alpha,Q_\beta\}=0$、$\{Q_1,(Q_1)^\dagger\}=\{Q_2,(Q_2)^\dagger\}=H$、$\{Q_\alpha,\bar Q_\beta\}=\epsilon_{\alpha\beta}H$（p.39–40）。任意线性组合 $Q_\zeta=Q_1+\zeta Q_2$ 都满足 $Q_\zeta^2=0$、$\{Q_\zeta,\bar Q_\zeta\}=0$，且 $(\bar Q_\zeta)^\dagger=\zeta^\dagger Q_{-1/\zeta^\dagger}$（p.40）；基态可等同于任意 $Q_\zeta$ 的上同调（p.40）。在本文中这些 SQM 是边界自由度：用来给八超荷的二维 sigma 模型定义膜（p.48）。

**记号**：$Q,Q^\dagger$：超荷；$H$：Hamiltonian；$|i\rangle$：基态；$Q_\zeta=Q_1+\zeta Q_2$：twistor 族复超荷；$\tilde Q_i$：四个 Hermite 超荷；$\bar Q_\zeta$：$Q_\zeta$ 的伴随；$d$：外微分；$\bar\partial_E$：全纯向量丛 $E$ 上的 Dolbeault 算子。

## 要点

1. 定义 (B.1)：$Q^2=0$、$H=\{Q,Q^\dagger\}$；超对称基态须同时被 $Q$ 与 $Q^\dagger$ 湮灭（p.35）。
2. 有能隙时基态 = $Q$-上同调；这一等价是后文「基态复形」「Berry 联络」全部构造的前提（p.35）。
3. 基本例子：$Q=d$（de Rham）、$Q=d+dh\wedge$（Morse–Witten）、$Q=\bar\partial_E$（Dolbeault）；它们分别给出 de Rham 上同调、Morse 理论基态与 Dolbeault 上同调（p.36–37）。
4. $\mathcal N=4$：四个 Hermite 超荷，复超荷 $Q_1,Q_2$ 满足 (B.12)–(B.14)；twistor 族 $Q_\zeta=Q_1+\zeta Q_2$ 满足 $Q_\zeta^2=0$、$\{Q_\zeta,\bar Q_\zeta\}=0$，且基态 = 任意 $Q_\zeta$ 的上同调（p.39–40）。
5. 在本文里 SQM 不是主理论而是边界自由度：用来给二维八超荷 sigma 模型的膜提供局部描述，把 $\mathcal N=2$ 的陈述推广到 $\mathcal N=4$（p.48）。

## 核心公式

$$
Q^2=0,\qquad H=\{Q,Q^\dagger\}
$$

$$
\{\tilde Q_i,\tilde Q_j\}=\delta_{ij}H,\qquad Q_1=\tilde Q_1+i\tilde Q_2,\ \ Q_2=\tilde Q_3+i\tilde Q_4
$$

$$
\{Q_\alpha,Q_\beta\}=0,\qquad \{Q_\alpha,\bar Q_\beta\}=\epsilon_{\alpha\beta}H
$$

$$
Q_\zeta=Q_1+\zeta Q_2,\qquad Q_\zeta^2=0,\qquad \{\bar Q_\zeta,Q_\zeta\}=0,\qquad (\bar Q_\zeta)^\dagger=\zeta^\dagger Q_{-1/\zeta^\dagger}
$$

## 定理与证明（或缺口）

### 原文未编号（有能隙时基态 = 上同调）

若超对称量子力学有能隙，则其超对称基态与 Hilbert 空间的 $Q$-上同调等价；对 $\mathcal N=4$ 情形，基态可等同于任意 $Q_\zeta=Q_1+\zeta Q_2$ 的上同调。

> 证明状态：**sketch**。原文以一句话陈述「If the system has a gap, supersymmetric ground states have an equivalent description as the Q-cohomology of the Hilbert space」，未展开 Hodge 型论证；本卡照录，不补充证明。

出处：`§B.1 Supersymmetric Berry connection / 原书 p.35、p.40`

## 常见误解

- 「基态 = 上同调」需要能隙假设；原文明确写「If the system has a gap」。无能隙时只能谈基态本身，不能直接换成上同调（p.35）。
- 超对称基态要同时被 $Q$ 与 $Q^\dagger$ 湮灭；只说 $Q$-闭（上同调类）会漏掉 $Q^\dagger$ 条件，二者在有能隙时才等价（p.35）。
- $\mathcal N=4$ 的 twistor 族里，基态上同调与 $\zeta$ 的选取无关，但超荷 $Q_\zeta$ 本身依赖 $\zeta$，且 $(\bar Q_\zeta)^\dagger=\zeta^\dagger Q_{-1/\zeta^\dagger}$——不要把它当成与 $\zeta$ 无关的固定超荷（p.40）。
- 本文的 SQM 是边界自由度，不是被紧化的二维理论本身；把 SQM 的 Hilbert 空间与二维理论的 Hilbert 空间混同会误读「膜的局部数据」（p.48）。
- de Rham、Morse–Witten、Dolbeault 三个例子对应不同的 $Q$；不要用同一个上同调名字概括它们（p.36–37）。

## 相关卡

- [Berry 联络](../concepts/berry-connection.md)

## 出处（印刷页）

- §B.1 Supersymmetric Berry connection / p.35（`工程文件/work/pages/p036.txt:L6-L8`）
  > Consider a Supersymmetric Quantum Mechanics, deﬁned by two supercharges Q and Q†, with Q2 = 0 and Hamiltonian H = {Q, Q†}
- §B.2 Hyper-holomorphic Berry connections / p.40（`工程文件/work/pages/p041.txt:L2-L4`）
  > In particular, the supersymmetric ground states can be identiﬁed with the cohomology of Q1, or the cohomology of Q2, or the cohomology of any other linear combination Qζ = Q1 + ζQ2 = Qαζα.
- §B.3.6 From N = 4 SQM to branes / p.48（`工程文件/work/pages/p049.txt:L4-L6`）
  > The N = 4 SQM systems discussed above can be used as boundary degrees of freedom in deﬁning branes for two-dimensional sigma models with eight supercharges, generalizing the statement for N = 2 SQM systems.

> 说明：据原书附录 B（p.35–40）与 §B.3.6（p.48）重写，含 (B.1)、(B.4)、(B.8)、(B.11)–(B.16)；术语按工程 glossary.tsv（超对称量子力学、超荷、Berry 联络）。

# BBB 膜范畴

> `gaiotto16/concept/bbb-brane-category` · 轨道 §C · 状态 dev

> **先自测**：为什么 BBB 膜不能直接看成 Hitchin 模空间上的相干层复形？附录 C 用 $\mathcal N=4$ SQM 数据替代全纯向量丛，得到的结构是什么，原文对它有多大把握？

## 一句话

附录 C 讨论 BBB 膜应当组成什么样的范畴，并给出一个期望答案：不是普通的相干层导出范畴，而是「超全纯完美复形」——开集 $U_i$ 上的一族 $\mathcal N=4$ SQM 数据 $(V_i,\delta_{\alpha,i})$，在交叠上具有相同的超对称基态。原文用的是「we expect」「some sort of」，这是物理构造与期望，不是已证定理。

## 定义

起点是普通 B-膜：在固定复流形上，B-膜由相干层的导出范畴描述；把 B-膜映进导出范畴的标准做法是取一段区间，一端放 Dirichlet 条件 $D_x$、另一端放 $B$，得到以 $x$ 的 B-type 形变空间为参数的 $\mathcal N=2$ SQM，其基态就是复形 $(V_0,\delta_{x_0,x})$ 的上同调（p.49）。对 BBB 膜，同样的构造把 $\mathcal N=2$ 换成 $\mathcal N=4$ SQM，$x$ 成为 BBB-type 形变空间（p.50）。于是期望的答案是：开集 $U_i$ 上的复形 $(V_i,\delta_i)$（全纯向量丛 + 全纯微分）配交叠上的相容拟同构——数学上叫 perfect complex（p.50）；BBB 版本则把全纯向量丛换成有限维 $\mathcal N=4$ SQM $(V_i,\delta_{\alpha,i})$，并要求它们在交叠上有相同的超对称基态（p.50）。原文把结果称为「some sort of hyper-holomorphic perfect complex」，并说这个描述还应进一步改进（p.50）。

**记号**：$X$：复流形（本例为 $M_H(C,G)$）；$B$：B-膜；$D_x$：点 $x$ 处的 Dirichlet 条件；$(V_0,\delta_{x_0,x})$：基态复形；$U_i$：开覆盖；$(V_i,\delta_i)$：全纯向量丛及其微分；$\delta_{\alpha,i}$：$\mathcal N=4$ SQM 的超荷；$\zeta$：twistor 坐标。

## 要点

1. 普通 B-膜的数学描述：固定复流形上的相干层导出范畴；其子范畴 perfect complex = 开集 + 全纯向量丛复形 + 交叠上的相容拟同构（p.50）。
2. 把单点 $x$ 的 B-膜映进导出范畴的办法：一段区间，一端 $D_x$、一端 $B$，得到 $\mathcal N=2$ SQM；其基态是复形 $(V_0,\delta_{x_0,x})$ 的上同调，微分对 $x$ 全纯（p.49）。
3. BBB 版本把 $\mathcal N=2$ 换成 $\mathcal N=4$：$x$ 变成 BBB-type 形变空间，局部数据是有限维 $\mathcal N=4$ SQM $(V_i,\delta_{\alpha,i})$（p.50）。
4. 原文的期望表述：「some sort of hyper-holomorphic perfect complex」——每个复结构下都全纯、微分带 $\zeta$ 依赖；原文同时说这个描述还应改进（p.50）。
5. 脚注 8 交代来源：这段论证来自与 M. Del Zotto、L. Bhardwaj 的进行中合作，不是已完成的定理（p.49）。

## 核心公式

$$
\text{perfect complex}=\{(U_i,\,(V_i,\delta_i),\ \text{交叠上的相容拟同构})\}\subset D^b(\mathrm{Coh}\,X)
$$

$$
\text{BBB 版}:\ \{(U_i,\,(V_i,\delta_{\alpha,i})\ )\},\quad \delta_{\alpha,i}\ \text{为 }\mathcal N=4\ \text{超荷（期望）}
$$

## 定理与证明（或缺口）

### 原文未编号（BBB 膜范畴的期望描述）

BBB 膜应当由「超全纯完美复形」描述：开集 $U_i$ 上的一族有限维 $\mathcal N=4$ SQM $(V_i,\delta_{\alpha,i})$，$U_i$ 是 BBB-type 形变空间，且这些数据在开集交叠上具有相同的超对称基态。

> 证明状态：**sketch**。原文明确用「Intuitively, we expect to find some sort of …」引出，且脚注 8 说明论证来自与 M. Del Zotto、L. Bhardwaj 的进行中合作；没有完整定义、没有定理陈述、没有证明。

出处：`§C The category of BBB branes / 原书 p.49–50`

## 常见误解

- 这是期望不是定理：原文写「Intuitively, we expect to find some sort of complexes」，又说「It should be possible to improve this description further」；不可写成「本文证明 BBB 膜范畴 = 超全纯完美复形」。
- 不要把 hyper-holomorphic perfect complex 与普通 perfect complex 混同：前者在每个复结构下都全纯、微分带 $\zeta$ 依赖，局部数据是 $\mathcal N=4$ SQM 而不是全纯向量丛（p.50）。
- 脚注 8 说明该论证出自进行中的合作（M. Del Zotto、L. Bhardwaj），引用时应保留这一限定（p.49）。
- 「开集上相同的基态」是粘合条件，不是要求复形本身同构；把交叠条件写成同构会过度强化原文（p.50）。

## 相关卡

- [几何 Langlands 对应](../concepts/geometric-langlands-correspondence.md)
- [B-模型膜（BBB 膜）](../concepts/b-model-brane.md)

## 出处（印刷页）

- §C The category of BBB branes / p.49（`工程文件/work/pages/p050.txt:L32-L35`）
  > Intuitively, we expect to find some sort of complexes of hyper-holomorphic coherent sheaves with ζ-dependent diﬀerentials which are holomorphic in every complex structure.
- §C The category of BBB branes / p.50（`工程文件/work/pages/p051.txt:L13-L15`）
  > The result is some sort of hyper-holomorphic perfect complex: a collection of open sets Ui and N = 4 SQM (Vi, δα,i) with Ui as spaces of BBB-type deformations which have the same supersymmetric ground states on the intersection of open sets.
- §C The category of BBB branes / p.50（`工程文件/work/pages/p051.txt:L5-L5`）
  > Perfect complexes are a nice sub-category of the derived category of coherent sheaves.

> 说明：据原书附录 C（p.49–50）重写；术语按工程 glossary.tsv（完美复形、超全纯、BBB 膜）。原文对该范畴的描述是期望（expect / some sort of / should be possible to improve），本卡按此语气记录，未升级为定理。

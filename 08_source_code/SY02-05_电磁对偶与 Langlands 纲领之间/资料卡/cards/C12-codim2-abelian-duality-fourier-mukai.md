---
id: C12
title: "余维 2 的阿贝尔对偶：局部系统范畴的 Fourier–Mukai 等价"
type: "结果"
sources:
  - "PDF pp.82–84，(6.50)–(6.67)，(6.68)–(6.74)"
  - "PDF p.84，Remark 27–29"
related: [C08, C11, C17, C25, C35, C54, C57]
status: "已核；Betti/GL1 的范畴对偶（原文明记忽略自同构）；终稿对齐：R1 N12 可见；点的 BC× 叠说明为阅读补充"
---

# C12｜余维 2 的阿贝尔对偶：局部系统范畴的 Fourier–Mukai 等价

## 一句话

四维拓扑 Maxwell 降到二维曲面 $\Sigma$ 的线缺陷时，A 侧的局部系统范畴 $\operatorname{Loc}(\operatorname{Pic}\Sigma)$ 与 B 侧的拟凝聚层范畴 $\operatorname{QC}(\operatorname{Loc}_{\mathbb C^\times}\Sigma)$ 等价：这是把 Fourier 级数范畴化后的第一个 Fourier–Mukai 变换，也是 $G=GL_1$ 的 Betti 几何 Langlands。

## 精确内容

- A 侧取场空间 $\operatorname{Pic}\Sigma=\operatorname{Map}(\Sigma,BU(1))$（把线丛及其自同构都保留为叠；p.82 (6.52)）。取复结构后有 $\operatorname{Jac}\Sigma\simeq H^1(\Sigma,\mathbb R)/H^1(\Sigma,\mathbb Z)$，$\pi_1(\operatorname{Jac})\simeq H_1(\Sigma,\mathbb Z)\simeq\Lambda$，且 $0\to\operatorname{Jac}\to\operatorname{Pic}\xrightarrow{\deg}\mathbb Z\to0$（(6.53)–(6.57)）。于是
  $$\operatorname{Loc}(\operatorname{Pic}\Sigma)\simeq \mathrm{Vect}^{\mathbb Z\text{-gr}}\otimes\operatorname{Loc}(\operatorname{Jac}\Sigma)\simeq \mathrm{Vect}^{\mathbb Z}\otimes\operatorname{Rep}_\mathbb Z(\Lambda).\qquad (6.58)\text{–}(6.60)$$
- B 侧取 $\operatorname{Loc}_{\mathbb C^\times}(\Sigma)=\operatorname{Hom}(\pi_1(\Sigma),\mathbb C^\times)/\mathbb C^\times=\operatorname{Hom}(H_1(\Sigma,\mathbb Z),\mathbb C^\times)/\mathbb C^\times$。其函数环 $\mathbb C[\operatorname{Loc}_{\mathbb C^\times}(\Sigma)]=\mathbb C[H^1(\Sigma,\mathbb Z)]$（群代数），故
  $$\operatorname{QC}(\operatorname{Loc}_{\mathbb C^\times}\Sigma)\simeq\mathbb C[\Lambda]\text{-}\mathbf{mod}\otimes\operatorname{Rep}(\mathbb C^\times),\qquad (6.64)\text{–}(6.65).$$
  这里 $\mathbb C[\Lambda]$ 用逐点乘法，而 A 侧用卷积；Fourier 级数把两者互换（C05）。
- 主结论：
  $$\boxed{\operatorname{Loc}(\operatorname{Pic}\Sigma)\simeq\operatorname{QC}(\operatorname{Loc}_{\mathbb C^\times}\Sigma)}\qquad (6.67)$$
  （原书写 $\operatorname{Loc}\operatorname{Pic}(\Sigma)\simeq\operatorname{QC}(\operatorname{Loc})$）。
- **点的模型/为何必须用叠**（R1 C12）：在第一个二维例子中 A 侧 $\mathcal F(-)=\operatorname{Maps}(-,\mathbb Z)$ 给 $Z(\mathrm{pt})=\operatorname{Shv}(\mathbb Z)\simeq\mathrm{Vect}^{\mathbb Z\text{-gr}}$；B 侧若只取 $\mathbb C^\times$ 的集合只是一个点，不匹配。必须取分类叠 $B\mathbb C^\times=\mathrm{pt}/\mathbb C^\times$，其层/表示 $\operatorname{Shv}(B\mathbb C^\times)\simeq\operatorname{Rep}(\mathbb C^\times)\simeq\mathrm{Vect}^{\mathbb Z\text{-gr}}$，把分次 $V=\bigoplus_{n\in\mathbb Z}V_n$ 解释为 $\mathbb C^\times$ 的自同构荷。第一个与第二个二维例子的对偶分别把“逐点乘法↔卷积”与“卷积↔逐点”对调，不是同一对代数，引用时勿并成一句。
- 带分歧时 Fourier–Mukai 还给出
  $$\Gamma(\operatorname{Pic}(M_0^3),\pi^*E)\simeq\Gamma(\operatorname{Loc}_{\mathbb C^\times}(M),\pi^{\vee*}E^\vee),\qquad (6.74)$$
  其中 $E$、$E^\vee$ 是两侧边界条件数据，$\pi$ 来自把结挖掉后的三维 $M_0$、$\Sigma=\partial M_0$。

## 为何重要

这是第一次把“余维 2 缺陷的范畴”而非其上的函数作为输出；与第7章几何类域论的 $(\operatorname{Pic}(C))^\vee\simeq\operatorname{Loc}_1 C$ 相比，它保留了所有表示/层范畴的信息，并且用 Fourier–Mukai 把 $B$ 侧的 $\mathbb C^\times$ 自同构作用也纳入。第8章把它升级为一般的 1-移位 Cartier 对偶（C17）。

## 前置

C05、C07、C08、C11；基本群表示与 $\operatorname{QC}$ 作为模范畴；Fourier 级数对格与环面。

## 常见混淆

- **把等价读成“对所有栈不差一个 $\mathbb C^\times$ 因子”。** p.82 Remark 27 明说忽略了线丛自同构的 $B\mathbb C^\times$ 因子；只在适当理想化的 Betti 层范畴中得到 (6.67)，严格版本需导出/等变处理（第8章）。
- **分不清 $\operatorname{Loc}(\operatorname{Pic})$ 与 $\operatorname{Loc}_1$。** 前者是 $\operatorname{Pic}$ 上所有局部系统的范畴/函子，后者是 $\operatorname{Pic}$ 的角色空间/秩一对象；第7章的 CFT 是从前者挑出乘法对象。
- **把 $\mathbb C[\Lambda]$ 的卷积与逐点乘法搞混。** A 侧来自叠的群乘法故为卷积；B 侧函数逐点相乘；Fourier 变换正是两者之间的等距。

## 讨论题

当 $\Sigma$ 亏格为 $g$ 时，两侧的“分次”各有多少个额外生成元？为什么 $\operatorname{Jac}$ 的 $\operatorname{Loc}$ 要与 $\operatorname{Vect}^{\mathbb Z\text{-gr}}$ 张量？如果 $\operatorname{Pic}$ 是叠而非粗模空间，漏掉 $B\mathbb C^\times$ 会在 (6.67) 的哪一侧造成不等价？

相关卡：C08、C11、C17、C25、C35。

---
id: C08
title: "四维 Maxwell 的 A/B 拓扑扭转：Pic 的拓扑对 Loc 的代数"
type: "概念"
sources:
  - "PDF pp.57–59，(4.68)–(4.76)，表4.1"
  - "PDF p.57，Remark 19"
related: [C07, C12, C35, C50]
status: "已核为原文的物理构造与口号；严格层论版本见后文"
---

# C08｜四维 Maxwell 的 A/B 拓扑扭转：Pic 的拓扑对 Loc 的代数

## 一句话

对超对称 Maxwell 取两种拓扑扭转：A 扭转把三维流形送到等变上同调 $H^\bullet_{U(1)}(\mathcal C(M))$，即 $\operatorname{Pic}$ 的拓扑；B 扭转把 $\nabla+i\sigma$ 看成复 $\mathbb C^\times$-联络，送到 $\operatorname{Loc}_{\mathbb C^\times}(M)$ 的代数几何；电磁对偶交换二者。

## 精确内容

- 从 $\mathcal N=4$ GL-扭转的超 Maxwell 出发，加 Higgs 场 $\sigma$ 等，使应力张量 $Q$-恰当、度规依赖在 $Q$-上同调中消失；参数空间是 $\mathbb P^1$，A/B 是两个极点（p.57–58，Remark 19）。
- **A 扭转**：Hilbert 空间为
  $$\mathcal H=H^\bullet_{U(1)}(\mathcal C(M)),\qquad (4.68)\text{–}(4.69)$$
  即 $\operatorname{Pic}(M)$ 的等变（de Rham 型）上同调。度数 0 部分 $H^0(\operatorname{Pic}(M))=\mathbb C[\pi_0\mathcal C(M)]=\mathbb C[H^2(M,\mathbb Z)]$（(4.71)–(4.72)）；完整上同调还含来自 $T=H^1(M,U(1))$ 的外代数以及来自 $BU(1)$ 的对称代数因子（p.58 (4.73)）。
- **B 扭转**：把 $\nabla+i\sigma=d+(A+i\sigma)$ 看成 $\mathbb C^\times$-联络（(4.70)），得到 $\operatorname{Loc}_{\mathbb C^\times}(M)$ 上 Dolbeault/全纯函数的导出版本。忽略导出因子，$\operatorname{Loc}_{\mathbb C^\times}(M)\simeq T_{\mathbb C}^\vee$ 是双环面；度数 0 的配对是
  $$\Lambda=H^2(M,\mathbb Z)\quad\longleftrightarrow\quad T_{\mathbb C}^\vee=|\operatorname{Loc}_{\mathbb C^\times}(M)|.\qquad (4.75)\text{–}(4.76)$$
  额外的 $H^2(M,\mathbb C)$ 因子对应 A 侧外代数，$H^3(M,\mathbb C)$ 因子对应 A 侧对称代数（p.58）。
- 口号：A 侧研究 $\operatorname{Pic}(M)$ 的拓扑；B 侧研究 $\operatorname{Loc}_{\mathbb C^\times}(M)$ 的代数几何；电磁对偶交换它们（表4.1，p.59）。

## 为何重要

它把只能形式上谈的 $L^2$ 场空间替换成可层论化的等变上同调，使第6章的“余维 2 边界层”、第10章的 B 模型以及几何 Langlands 的 A/B 侧形变有明确起点；也是为什么后面说“$A$ 侧给拓扑，$B$ 侧给代数答案”。

## 前置

超对称/BRST 扭转的物理直观（可只记“取 $Q$-上同调杀掉度规依赖”）；C07；等变上同调与局部系统。

## 常见混淆

- **把 $H^\bullet_{U(1)}$ 的上标仅仅当作普通 de Rham 上同调。** 等变参数带来 $BU(1)$ 的因子；B 侧的导出因子正是与之配对，不能只保留度数 0 的 $H^2(M,\mathbb Z)$。
- **把扭转当成数学上已证明的等同。** 作者给的是物理构造与口号；严格数学版本需要选定层论/导出设置，且原始 Maxwell 的算子在等变上同调中不交换。
- **把 $\operatorname{Loc}_{\mathbb C^\times}(M)$ 当作同构类集合。** 它是叠；取 $T_{\mathbb C}^\vee$ 忽略了自同构，后面必须用更精细的 $\operatorname{QC}$ 或导出修正。

## 讨论题

为什么 A 侧的 $T=H^1(M,U(1))$ 贡献外代数，而 B 侧相应因子出现在别处？若不取等变上同调，$\operatorname{Pic}$ 的 $B\mathbb C^\times$ 自同构会如何破坏两边计数？从 $\mathbb P^1$ 参数看，$A$、$B$ 极点之间是否还有真正不同的拓扑理论？

相关卡：C07、C12、C35、C50。

---
id: C17
title: "1-移位 Cartier / Fourier–Mukai 对偶：把 Fourier 提升到层范畴"
type: "论证桥"
sources:
  - "PDF pp.100–102，(8.43)–(8.70)"
  - "PDF pp.102–103，(8.84)；pp.111–112，(8.136)–(8.142)"
related: [C05, C12, C16, C18, C27, C31, C53]
status: "已核；定义、公式与 Abel 簇/Mukai 定理（原文主路线）；C53 给非移位 Cartier 的形式群例"
---

# C17｜1-移位 Cartier / Fourier–Mukai 对偶：把 Fourier 提升到层范畴

## 一句话

将群代数替换为层范畴 $(\operatorname{Shv}(G),\ast)$，Tannakian 重构给出 $1$-移位对偶 $G^\vee[1]:=\operatorname{Spec}(\operatorname{Shv}(G),\ast)$；沿万有线丛的积分变换 $\mathcal F\mapsto\pi_{2*}(\pi_1^*\mathcal F\otimes\mathcal L)$ 实现它，对 Abel 簇退化为 Mukai 的导出等价 $\operatorname{QC}(A)\simeq\operatorname{QC}(A^\vee[1])$。

## 精确内容

- 定义：$G$ 交换时层范畴以卷积 $\ast$ 为张量积，令
  $$G^\vee[1]:=\operatorname{Spec}(\operatorname{Shv}(G),\ast).\qquad (8.44)$$
  例 $G=\mathbb Z$：$\operatorname{Shv}(\mathbb Z)=\mathrm{Vect}^{\mathbb Z\text{-gr}}$、卷积即分次张量积，故 $\operatorname{Spec}=\mathrm{B}\mathbb G_m$（(8.45)–(8.46)），比普通对偶 $\mathbb G_m$ 多一个取分类空间的 $B$。
- 对有限群 Cartier 适用时 $\operatorname{Rep}(G)\simeq\operatorname{QC}(BG)$，故 $\operatorname{QC}(G^\vee)\simeq\operatorname{QC}(BG)$（(8.48)–(8.50)），这就是“1-移位 Cartier 对偶”的名字来源。一般点 $G^\vee[1](k)$ 是张量函子 $\operatorname{Shv}(G)\to\mathrm{Vect}_k$，限制到可逆层得到同态 $G\to B\mathbb G_m$，即乘法线丛/扩 $0\to\mathbb G_m\to E\to G\to0$（(8.58)–(8.65)）。
- **Fourier–Mukai 积分变换**：在 $G\times G^\vee[1]$ 上有万有线丛 $\mathcal L$，由投影 $\pi_1,\pi_2$ 定义
  $$\mathrm{FM}:\operatorname{QC}(G)\longrightarrow\operatorname{QC}(G^\vee[1]),\qquad \mathcal F\longmapsto \pi_{2*}(\pi_1^*\mathcal F\otimes\mathcal L).\qquad (8.66)\text{–}(8.67)$$
- **Abel 簇定理**：对 Abel 簇 $A$，对偶 $A^*\simeq A^\vee[1]$（(8.68)）；Fourier–Mukai 是导出范畴等价
  $$\mathcal D(A)\xrightarrow{\sim}\mathcal D(A^*),\qquad \text{书写作 }\operatorname{QC}(A)\xrightarrow{\sim}\operatorname{QC}(A^\vee[1]).\qquad (8.69)\text{–}(8.70)$$
  因 $A$ 的纤维是环面而非仿射，$\pi_{2*}$ 必须导出化；作者随后统一用 $\operatorname{QC}$ 表导出范畴。
- **de Rham 类比**：对 de Rham 空间 $X_{dR}=X/\widehat\Delta$，$\operatorname{QC}(X_{dR})\simeq D_X\text{-}\mathbf{Mod}$（(8.84)）；对 $\operatorname{Jac}(C)$ 导出等价可写成 $D_{\operatorname{Jac}}\text{-}\mathbf{mod}\simeq\operatorname{QC}(\operatorname{Conn}^{\flat}_1C)$（(8.142)）。

## 为何重要

它把第5–7章的 Fourier 对偶升级到“范畴的谱”，并成为几何 Satake 的技术原型：那里把 $\operatorname{Shv}(G)$ 换成等变层范畴 $\operatorname{Shv}_{G(\mathcal O)}(\mathrm{Gr}_G)$，得到的不再是移位环面而是 $\operatorname{Rep}(G^\vee)$（C27）。同时它是“几何 CFT 的 Betti/de Rham 两条路线”的统一入口（C18）。

## 前置

C05、C12、C16；导出范畴/卷积；Poincaré 线丛。对 Abel 簇只需知道 $A^\vee=\operatorname{Pic}^0(A)$ 与 Fourier–Mukai 的核是 Poincaré 线丛。

## 常见混淆

- **把 $[1]$ 当作普通平移/度数。** 它在导出层范畴中是同调移位；$\operatorname{Spec}(\operatorname{Shv}(G),\ast)$ 是导出意义下的群叠，所以 $B\mathbb G_m$ 出现。忘记移位会导致维度/范畴层级不匹配。
- **以为 $G^\vee[1]$ 总是普通群。** 通常它是导出栈；只有特定情形（如 Abel 簇对偶）可与经典对偶对象识别。
- **把任意积分变换都叫 Fourier–Mukai。** Remark 37 明确限制：这里的 Fourier–Mukai 应交换乘法与卷积，如 Poincaré 线丛核那样；不是所有核都行。
- **把 $\operatorname{QC}(A)$ 当阿贝尔相干层非导出。** 必须保留导出范畴；否则 $\pi_{2*}$ 不精确、环面纤维造成问题。

## 讨论题

对 $G=\mathbb Z$，$G^\vee[1]=B\mathbb G_m$ 的 $\operatorname{QC}$ 为什么等价于分次向量空间？Abel 簇的 Fourier–Mukai 核是什么，怎样在纤维上退化到 Fourier 级数？为什么对 $G=G_m$ 的普通 Cartier 对偶是 $\mathbb Z$，而这里出现的是 $B\mathbb Z$ 型的移位？

相关卡：C05、C12、C16、C18、C27、C31。

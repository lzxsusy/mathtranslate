---
id: C23
title: "易错：dim V 是三角恒等式的公共复合，不是错误交换方块"
type: "易错点"
sources:
  - "PDF p.134，(10.12)"
  - "PDF p.210，(12.26)；吸收自原料_R2 C07"
related: [C12, C17, C31, C39, C42]
status: "已核；终稿对齐：(10.12)由 D3 重绘为正确三角图、错误旧注重写、R2 N07 可见；旧方块只作误排史"
---

# C23｜易错：$\dim V$ 是三角恒等式的公共复合，不是错误交换方块

## 一句话

对有限维 $V$，余求值与求值的复合 $\mathbb C\xrightarrow{\mathrm{coev}}V\otimes V^*\xrightarrow{\mathrm{ev}}\mathbb C$ 与 $\mathbb C\xrightarrow{1\mapsto\mathrm{id}_V}\operatorname{End}(V)\xrightarrow{\mathrm{Tr}}\mathbb C$ 都等于 $\dim(V)\cdot\mathrm{id}_{\mathbb C}$；$V\otimes V^*\simeq\operatorname{End}(V)$ 是两条路径的桥，不是方块的两条平行边。

## 精确内容

- 取基 $\{e_i\}$ 与对偶基 $\{e^i\}$：$\mathrm{coev}(1)=\sum_i e_i\otimes e^i$，$\mathrm{ev}(e_i\otimes e^j)=\delta_i^j$，所以 $\mathrm{ev}\circ\mathrm{coev}=\sum_i1=\dim V$；$\operatorname{Tr}(\mathrm{id}_V)=\sum_i1=\dim V$。交换图/恒等式 (10.12) 的节点是 $\mathbb C$、$V\otimes V^*\simeq\operatorname{End}(V)$，边为 $\mathrm{coev}$、$\mathrm{ev}$、$\mathrm{Tr}$、$\mathrm{id}$（$1\mapsto\mathrm{id}_V$）。
- 同一恒等式的正确旋转版本见 p.210 (12.26)：底边 $\mathbb C\xrightarrow{\mathrm{id}}\operatorname{End}(V)$，左边斜上 $\sum e_i\otimes e^i:\mathbb C\to V\otimes V^*$，右边 $\operatorname{Tr}:\operatorname{End}(V)\to\mathbb C$，顶边 $\mathrm{ev}$。
- **旧译误排与终稿状态**：旧稿曾把四个映射摆成一般双方块（上 $\mathrm{ev}$、下 $\sum e_i\otimes e^i$、左右 $\mathrm{Tr}/\mathrm{id}$），并让旧注逐边赋义。R2 核原图 p.134 确认原书是三角/星形图，旧方块按字面不交换（两条复合分别是 $\mathrm{ev}$ 与标量乘 $\mathrm{id}$），已列为确定误排。**终稿对齐：D3 已把 (10.12) 重绘为正确三角图，错误的旧 Tutor Note 已撤销并重写为准确几何说明，R2 N07 可见注紧邻该式（R2 §7.1）。上段“旧译误排”是校史，不是终稿现状。**

## 为何重要

“求值—余求值”不只是线性代数恒等式，而是 $V$ 可对偶的 Zorro/zig-zag 条件与迹的范畴定义（C31）；后续把 $\dim$ 看成与 $S^1$ 作积、把 trace 看成映射环面，都从此例长出。记错图会连带把旧注中的“Trace 从 $V\otimes V^*$ 打到 $\mathbb C$”当作解释，掩盖了真正结构。

## 前置

有限维向量空间、对偶基、迹；张量积与线性映射的复合。范畴语言可先跳过。

## 常见混淆

- **把 $\mathrm{id}:\mathbb C\to\operatorname{End}(V)$ 与 $\mathrm{Tr}:\operatorname{End}(V)\to\mathbb C$ 放成同一竖直列。** 它们方向相反；图中正确位置是右边 $\mathrm{Tr}$ 从 $\operatorname{End}(V)$ 指回 $\mathbb C$，左下 $\mathrm{id}$ 从 $\mathbb C$ 指向 $\operatorname{End}(V)$。
- **认为 $V\otimes V^*\simeq\operatorname{End}(V)$ 对无限维也给出迹。** 无限维时 $\sum_i e_i\otimes e^i$ 不是有限支撑张量，无限矩阵的迹不总是有定义/有限；对偶性、coev 与 trace 需额外条件（如迹类/dualizable）。
- **把 $\dim(V)$ 只当非负整数。** 在分次/导出范畴中它是欧拉特征/带符号的迹，可为负、可为复形；不要把有限维正数直觉普遍化。

## 讨论题

若 $\dim V=2$，分别用两组基具体计算 $\mathrm{ev}\circ\mathrm{coev}$ 与 $\mathrm{Tr}\circ\mathrm{id}$。若去掉 $\mathrm{coev}$ 中的一项 $e_2\otimes e^2$，两复合还相等吗？在无限维可分 Hilbert 空间中，Schatten 类的哪些迹类条件能让同样的图形公式成立？

相关卡：C12、C17、C31、C39、C42。

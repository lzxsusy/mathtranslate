---
id: C05
title: "有限交换群的 Fourier 变换就是群代数谱"
type: "结果"
sources:
  - "PDF pp.30–33，(3.12)–(3.25)、(3.31)–(3.33)"
  - "吸收自原料_R1 C03（归一化与共轭横线核对，review_R1§3）"
related: [C03, C06, C16, C17, C20, C53]
status: "已核；有限维代数定理；终稿对齐：R1 N1/N4/N5 可见注；本卡用酉归一化并注明原印共轭横线/(3.32)省略"
---

# C05｜有限交换群的 Fourier 变换就是群代数谱

## 一句话

有限交换群 $G$ 的复表示论由角色群 $G^\vee$ 完全读出：$(\mathbb CG,\ast)\simeq(\mathcal O(G^\vee),\cdot)$，Fourier 变换把卷积代数变成逐点乘法，把函数展开成角色基。

## 精确内容

- 群代数以 $\delta_g$ 为基，乘法为卷积 $\delta_f\ast\delta_g=\delta_{fg}$（(3.12)）；$G$ 交换当且仅当该代数交换。此时
  $$\operatorname{Spec}(\mathbb CG,\ast)=G^\vee=\{\chi:G\to\mathbb C^\times\ \text{群同态}\},\qquad (3.19)\text{–}(3.21).$$
- 取角色基的酉归一化 Fourier 公式（标准约定；$|G|$ 有限）：
  $$\widehat f(t)=\sum_{g\in G}f(g)\overline{\chi_t(g)},\qquad f(g)=\frac1{|G|}\sum_{t\in G^\vee}\widehat f(t)\,\chi_t(g),\qquad (3.31)\text{–}(3.32)\ \text{的酉归一化}.$$
  原书 (3.31) 印本带共轭横线（R1 在 p.32 页图确认；文本抽取会丢横线）；(3.32) 印本省略 $1/|G|$，把 $f$ 视作测度/用计数归一化时可吸收该常数，但课堂计算必须固定约定。于是角色正交给 $\widehat{f\ast h}=\widehat f\cdot\widehat h$，平移 $g$ 对应乘特征标 $t\mapsto\chi_t(g)$（(3.22)、(3.24)），特征标对应点 (3.20)–(3.21)、(3.23) 展开是同一等价的三种说法。
- 对偶群自身按逐点乘法成群，且 $G\xrightarrow{\sim}G^{\vee\vee}$ 是自然同构（p.32 (3.25)–(3.26)）；因此 Fourier 变换是自反的、可逆的。
- 对任意有限交换 $G$ 的表示 $V$ 有角色分解 $V=\bigoplus_{t\in G^\vee}V_{\chi_t}$（(3.33)），这正是 C03 的模层化。

## 为何重要

这是“交换性从哪里来”的第一个可计算答案：不是从非交换的 $G$ 硬造谱，而是从交换的群代数 $\mathbb CG$ 出发。后续 Cartier 对偶是它的代数群版本（C17），而几何 Satake 要把非交换的球面 Hecke 范畴恢复成某个对偶群表示范畴（C27），都在重复/升级这个母题。

## 前置

有限交换群、角色正交关系、群代数；不用有限 Fourier 的解析版本。

## 常见混淆

- 把 $G^\vee$ 的逐点乘法与 $\mathbb CG$ 的卷积搞混：谱中点的运算是函数逐点乘法，原代数运算是卷积，Fourier 正好交换二者。
- 对非交换有限群仍写 $\operatorname{Spec}(\mathbb CG,\ast)$：此时群代数非交换，普通交换谱失效；须转向表示范畴/叠或 Hecke 范畴。
- 把 $f(g)$ 写成“系数”却忘记逆元：傅里叶反演与卷积约定差 $g^{-1}$ 时会有符号，但群交换时问题较小；讨论时宜先固定约定。

## 讨论题

取 $G=\mathbb Z/n$，写出 $G^\vee$ 与正交关系的显式公式，并选择一组非平凡函数验证 $\widehat{f\ast h}=\widehat f\,\widehat h$。为什么“角色基”是理解 Fourier 变换最简洁的方式，而 Fourier 变换到连续情形必须改成直积分？

相关卡：C03、C06、C16、C20。

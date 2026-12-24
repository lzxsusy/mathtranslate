---
id: C16
title: "Tannakian 重构：几何叠由拟凝聚层张量范畴完全决定"
type: "结果"
sources:
  - "PDF p.97，(8.20)；p.98，Theorem 4/(8.27)"
  - "吸收自原料_R2 C03；旧概括反转适用范围见 review_R2 D02"
related: [C03, C05, C17, C27, C33]
status: "已核；终稿对齐：ch8 章首旧概括已直接改正、R2 N03 可见；Theorem4 对几何叠结论不变"
---

# C16｜Tannakian 重构：几何叠由拟凝聚层张量范畴完全决定

## 一句话

对拟紧且对角为仿射的几何叠 $X$，典范映射 $X\xrightarrow{\sim}\operatorname{Spec}\operatorname{QC}(X)$ 是同构，即 $X$ 是 Tannakian/范畴仿射的；拟凝聚层张量范畴连同张量积完全恢复 $X$。

## 精确内容

- 令 $\operatorname{QC}:\mathrm{Stacks}\to(\otimes\text{-}\mathrm{Cat})^{\mathrm{op}}$ 发送 $X\mapsto\operatorname{QC}(X)$。其右伴随 $\operatorname{Spec}$ 由
  $$\operatorname{Hom}_{\mathrm{Stacks}}(X,\operatorname{Spec}\mathcal C)=\operatorname{Hom}_{\otimes\text{-}\mathrm{Cat}}(\mathcal C,\operatorname{QC}(X)),\qquad (8.15)$$
  等价地 $(\operatorname{Spec}\mathcal C)(R)=\operatorname{Hom}_{\otimes\text{-}\mathrm{Cat}}(\mathcal C,R\text{-}\mathbf{mod})$（(8.19)）。对任何 $X$ 有典范映射 $X\to\operatorname{Spec}\operatorname{QC}(X)$（(8.20)）。
- **Theorem 4（p.98）**：若 $X$ 是几何叠（原文定义：拟紧叠且对角仿射），则 $X\xrightarrow{\sim}\operatorname{Spec}\operatorname{QC}(X)$（(8.27)）。作者说这包括实践中遇到的拟紧概形等；直观上把 $X$ 写成仿射 $U$ 对仿射群胚的商，层范畴记住了群胚关系与“推前/分布”，而普通函数只能看到窄的仿射化 $X\to\operatorname{Spec}\mathcal O(X)$。
- 低一层对照：对交换环 $S$，$\operatorname{Spec}(S\text{-}\mathbf{mod})=\operatorname{Spec}S$（(8.25)）；但一般 $X\to\operatorname{Spec}\mathcal O(X)$ 不是同构（(8.26)）。范畴化的 $\operatorname{Spec}$ 把“点”升级为纤维函子 $\operatorname{QC}(X)\to\mathrm{Vect}_k$（(8.28)）。

## 为何重要

这是“见交换性即见几何”的范畴版本：表示范畴 $\operatorname{Rep}(G)$ 或球面 Hecke 范畴 $\mathcal S\mathrm{ph}_G$ 本身就是某个叠的 $\operatorname{QC}$，于是可反向构造出 $G$ 或 $G^\vee$（C27）。它也解释为什么普通表示环 $K_0$ 不够、必须保留整个张量范畴（C32、C33）。

## 前置

对称幺半范畴、张量函子、拟凝聚层；若只想直观，用 $\operatorname{Rep}(G)\simeq\operatorname{QC}(\mathrm{pt}/G)$ 作为例子。几何叠的严格定义可先接受。

## 常见混淆

- **把适用范围说成“只有 1-仿射叠”或“一般几何叠只有映射不是同构”。** R2 核对原定理与旧稿正文后确认：**所有几何叠**（拟紧、仿射对角）都同构；只是不要把“任意叠/前叠”无条件外推。
- **把 $\operatorname{Spec}\operatorname{QC}(X)$ 当普通函数谱。** 它取的是张量范畴的函子，不是 $\mathcal O(X)$ 的素谱；否则会误得 $X\to\operatorname{Spec}\mathcal O(X)$ 通常不同构。
- **把 $\operatorname{QC}(X)$ 只当阿贝尔范畴。** 张量积是关键结构；只记对象集合或 $K_0$ 无法进行 Tannakian 重构。

## 讨论题

对 $X=\mathrm{pt}/G$，$\operatorname{QC}(X)\simeq\operatorname{Rep}(G)$，为什么从张量函子 $\operatorname{Rep}(G)\to\mathrm{Vect}$ 能恢复一个 $G$-挠子？去掉“拟紧”或“仿射对角”时，Tannakian 重构可能在哪个层面失败？为什么作者说函数只“看”仿射化，而层范畴可以“推”？

相关卡：C03、C05、C17、C27、C33。

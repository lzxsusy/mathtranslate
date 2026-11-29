# 对偶群：单链假设与非单链的 $\lambda$ 扭化

> `witten09/concept/dual-group` · 轨道 §5.5.3 · 状态 dev

> **先自测**：非单链群为什么必须用 $(G,\lambda)$ 描述，扭化在两种描述里分别变成什么？

## 一句话

前面的比较默认 $G$ 单链，此时 $G$ 与 $G^\vee$ 同 Lie 代数。对非单链群 $H$，取单链 $G$ 与其外自同构 $\lambda$，使 $H$ 由 $(G,\lambda)$ 描述；六维理论绕 $S^1$ 用 $\lambda$ 扭化，低能给出 $H$ 规范理论，对偶侧是 $\lambda$-扭化的 Kac–Moody。

## 定义

原文的比较限制在 $G$ 单链：此时 $G$ 与 $G^\vee$ 有相同 Lie 代数，故可用 $G_{\mathrm{ad}}$ 丛加特征类 $a$ 统一处理。对非单链的单 Lie 群 $H$，取单链 $G$ 与 $H$ 对应的外自同构 $\\lambda$，把 $H$ 写成 $(G,\\lambda)$；六维 $(0,2)$ 型 $G$ 理论在 $M_5\times S^1$ 上绕 $S^1$ 用 $\\lambda$ 扭化，低能极限给出 $H$ 规范理论（$\\tau=iR/S$）。取 $M_6=\mathbb R\times S^1\times\mathrm{TN}_k$ 时，小 $S$ 给 $H^\\vee$ 瞬子，小 $R$ 给 $\\lambda$-扭化 Kac–Moody；GNO 对偶把 $H^\\vee$ 的 Kac–Moody 群送到 $G$ 的 $\\lambda$-扭化版本。

**记号**：$H$：非单链群；$G$：对应的单链群；$\lambda$：外自同构；$H^\vee$：对偶群；$\tau=iR/S$。

## 要点

1. 单链：$G$ 与 $G^\vee$ 同 Lie 代数，比较 $G_{\mathrm{ad}}$ 丛 + $a$ 即可。
2. 非单链：$H\leftrightarrow(G,\lambda)$，绕 $S^1$ 用 $\lambda$ 扭化。
3. 小 $S$：$H^\vee$ 瞬子；小 $R$：$\lambda$-扭化 Kac–Moody。
4. GNO 对偶：$H^\vee$ 的 KM 群 ↔ $G$ 的 $\lambda$-扭化 KM 群（[24]）。

## 核心公式

$$
H\ \longleftrightarrow\ (G,\lambda),\qquad \lambda\in\mathrm{Out}(G)
$$

$$
\text{小 }S:\ H^\vee\ \text{instantons};\qquad \text{小 }R:\ \lambda\text{-twisted KM}(G)
$$

## 常见误解

- 不要把 $\lambda$ 扭化与 $U$ 扭化混淆：前者是绕 $S^1$ 的外自同构，后者是无穷远和乐。
- 注 5.4：$\mathrm{TN}_k$ 无穷远圆可缩，故没有对应的 $\lambda$ 扭化类比。

## 相关卡

- [描述 II：级 1 仿射 Kac–Moody 模](../concepts/description-ii.md)
- [两套计算的相等：(5.17) 与几何 Langlands](../concepts/bps-algebra-isomorphism.md)
- [六维 (0,2) 型超共形理论](../concepts/six-dimensional-theory.md)

## 出处（印刷页）

- §5.5.3 对偶群（p.26） / p.27（`工程文件/work/pages/p027.txt:L34-L35`）
  > The reason for this is that for simplicity, we have limited ourselves to the case that G is simply-laced.

> 说明：据 §5.5.3（p.26–27）重写；术语按工程 glossary.tsv（对偶群、外自同构、GNO 对偶）。

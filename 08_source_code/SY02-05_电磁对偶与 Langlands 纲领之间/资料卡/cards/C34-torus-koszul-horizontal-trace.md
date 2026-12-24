---
id: C34
title: "易错：环面局部 Langlands 的稳定子与“水平迹”"
type: "易错点"
sources:
  - "PDF p.239，(13.107)–(13.110)"
  - "PDF p.240，(13.111)–(13.117)"
  - "吸收自原料_R3 C12；原印记号的校订见 review_R3 A05"
related: [C16, C18, C32, C35, C38, C49]
status: "已核；终稿对齐：(13.107)余特征格与(13.111)Rep(T∨)正文已校正、R3 N13-2 可见、旧注重写"
---

# C34｜易错：环面局部 Langlands 的稳定子与“水平迹”

## 一句话

对环面 $T$，把非分歧局部 Langlands 只写成 $\operatorname{QC}(T^\vee)\simeq\Lambda\text{-}\mathbf{mod}$（$\Lambda=X_*(T)=X^*(T^\vee)$）只能得到 $\operatorname{QC}(\operatorname{Loc}^{\mathrm{unram}}_{T^\vee})$ 的全子范畴；非分歧对偶局部系统叠是 $\operatorname{Loc}^{\mathrm{unram}}_{T^\vee}=[T^\vee/T^\vee]\simeq T^\vee\times BT^\vee$，故完整范畴为 $\operatorname{QC}(T^\vee)\otimes\operatorname{Rep}(T^\vee)$。多出的 $\operatorname{Rep}(T^\vee)$ 正是被忽略的稳定子。

## 精确内容

- 对分裂环面，$\mathrm{Gr}_T=T(K)/T(\mathcal O)\simeq X_*(T)$ 是余特征格；令该格为 $\Lambda$，则 $\operatorname{QC}(T^\vee)\simeq\Lambda\text{-}\mathbf{mod}$。原书 (13.107) 误称 $\Lambda$ 为 character lattice，且 (13.111) 左下印 $\operatorname{Rep}(T)$，应校正为余特征格及 $\operatorname{Rep}(T^\vee)$。**终稿对齐：R3 已直接在正文校正这两处对偶记号与 (13.111) 图，原位附 N13-2 可见注记录原文误及理由，旧注同步重写（review_R3_stage2 §3.2）；本卡即终稿校正版。**
- 非分歧 $T^\vee$-局部系统由 Frobenius 的像决定，但仍有自同构；作为叠 $\operatorname{Loc}^{\mathrm{unram}}_{T^\vee}=T^\vee/T^\vee\simeq T^\vee\times\mathrm{pt}/T^\vee$（(13.109)）。于是
  $$\operatorname{QC}(\operatorname{Loc}^{\mathrm{unram}}_{T^\vee})\simeq\operatorname{QC}(T^\vee)\otimes\operatorname{QC}(\mathrm{pt}/T^\vee)\simeq\Lambda\text{-}\mathbf{mod}\otimes\operatorname{Rep}(T^\vee).\qquad (13.111)\text{–}(13.112),(13.116)$$
  原书 (13.112) 明写 $\operatorname{Rep}(T^\vee)=\operatorname{QC}(\mathrm{pt}/T^\vee)$，恰好自证对偶记号。
- **两种迹**：竖直/朴素去范畴化把表示范畴当普通范畴取 $\dim$，得 $\dim\operatorname{Rep}(T^\vee)=|\operatorname{Rep}(T^\vee)|=\mathcal O(T^\vee)$，再取模只给 $\operatorname{QC}(T^\vee)$（(13.113)–(13.114)）。水平/聪明迹把 $\operatorname{Rep}(T^\vee)$ 当张量范畴取 Hochschild 型迹，几何上取环路空间 $\mathcal L(\mathrm{pt}/T^\vee)=T^\vee/T^\vee$，给 $\operatorname{QC}(T^\vee/T^\vee)$（(13.115)）。二者并不相等，只有包含
  $$\operatorname{QC}(T^\vee)\hookrightarrow\operatorname{QC}(T^\vee/T^\vee),\qquad\text{口号： }\mathcal O(G^\vee/G^\vee)\text{-}\mathbf{mod}\neq\operatorname{QC}(G^\vee/G^\vee).\qquad (13.116)\text{–}(13.117)$$

## 为何重要

这是“为什么局部 Langlands 的自守侧要取全 $G(K)$-表示/层范畴，而不能只取环面式朴素谱”的最小反例；也说明第12章的 $K_0$/维数去范畴化会在哪里丢信息。V. Lafforgue 的 excursion operators 与 AGK 的谱分解正是为了补回水平迹的稳定子数据。

## 前置

C16、C32；环面的特征/余特征格对偶、叠商与环路空间的基本直觉。读 (13.116) 时记住 $T^\vee/T^\vee$ 第一个是作用叠，不可与粗商点混。

## 常见混淆

- **把 $\Lambda$ 当特征格 $X^*(T)$。** 对偶群满足 $X^*(T^\vee)=X_*(T)$；$T(K)/T(\mathcal O)$ 由余特征格给，用错格会翻转对偶方向。
- **把 $\operatorname{QC}(T^\vee)$ 等同于整个 $\operatorname{QC}(\operatorname{Loc}^{\mathrm{unram}})$。** 前者只看到 Frobenius 的像（粗参数），漏掉 $BT^\vee$ 的稳定自同构；因此只是全子范畴，不是等价。
- **把“水平迹”当更精细的普通 $\operatorname{Tr}$。** 它是把张量范畴取 Hochschild/自由圈的范畴化迹，输出是范畴/层而不只是函数；与 $K_0$ 的账本不同。

## 讨论题

为什么 $\operatorname{QC}(T^\vee/T^\vee)$ 多出的因子是 $\operatorname{Rep}(T^\vee)$ 而不是 $\operatorname{Rep}(T)$？若只保留 Frobenius 像的共轭类来参数化非分歧表示，会漏掉哪些自同构信息？在 $T=GL_1$ 时把 $\Lambda=\mathbb Z$、$T^\vee=GL_1$ 代入，比较两侧的分次/表示因子。

相关卡：C16、C18、C32、C35、C38、C49。

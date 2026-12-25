---
id: C45
title: "基于一点的环路与 Koszul 对偶：导出自交怎样长出对称的“偶翅膀”"
type: "论证桥"
sources:
  - "PDF pp.268–271，(16.28)–(16.50)"
  - "吸收自原料_R3 C03（同稿 p.274 的总结）"
related: [C16, C40, C43, C44, C46, C49]
status: "已核；终稿对齐：(16.38) H^* 正文已校+R3 N16-0 可见；Koszul/导出自交计算无悬置"
---

# C45｜基于一点的环路与 Koszul 对偶：导出自交怎样长出对称的“偶翅膀”

## 一句话

对向量空间 $V$，导出自交 $\mathrm{pt}\times_V\mathrm{pt}$ 的函数环是外代数 $\wedge^\bullet V^*$，而其增广模 $k$ 的自同态代数却是 $S=\operatorname{Sym}(V[-2])=\mathcal O(V^*[2])$；用导出版拟凝聚层 $\operatorname{QC}^!$ 修正后 $\operatorname{QC}^!(\mathrm{pt}\times_V\mathrm{pt})\simeq S\text{-}\mathbf{mod}$，在此等价下环路拼接（卷积）对应 $S$ 上的张量积。外代数变成对称代数，正是“偶方向翅膀”的代数来源。

## 精确内容

- 取 $V$ 向量空间、原点的导出自交 $0\cap_V0=\mathrm{pt}\times_V\mathrm{pt}$。由派生张量积/Koszul 解消
  $$\mathcal O(\mathrm{pt}\times_V\mathrm{pt})=k\otimes_{\mathcal O(V)}k=k\otimes_{\operatorname{Sym}V^*}k\simeq\wedge^\bullet V^*=\operatorname{Sym}(V^*[1])\qquad (16.28)\text{–}(16.31).$$
  它是分次交换 dga；有环路拼接乘法，等价地基点环路空间 $\Omega_0V$ 的群结构（(16.32)）。
- 增广模 $k$（外代数生成元均作用为 0）是卷积单位。它在 $\mathrm{Coh}_{\wedge^\bullet V^*}$ 中不是完美/紧对象，但 $\operatorname{End}_\Lambda(k)$ 通过 Koszul 对偶为
  $$S:=\operatorname{End}_{\wedge^\bullet V^*}(k)\simeq\operatorname{Sym}(V[-2])=\mathcal O(V^*[2]),\qquad (16.36)\text{–}(16.46)$$
  其生成元在次数 $+2$（偶！）。这里 $V[-2]$ 的负移位把生成元移到 cohomological degree $2$。
- 把通常相干层换成 IndCoh/带奇点的 $\operatorname{QC}^!$，使增广模变为紧对象，得到
  $$\operatorname{QC}^!(\mathrm{pt}\times_V\mathrm{pt})\simeq\operatorname{Mod}_S,\qquad \text{卷积}\longleftrightarrow S\text{-模的张量积}.$$
  原文接下来将其 $G^\vee$-等变化并取 $\operatorname{Sym}\mathfrak g^\vee[-2]$，就是 (16.49)–(16.50) 的 $\mathcal M^1_B$（C44）。
- 与 C43 的 $\operatorname{Ext}^{\mathrm{even}}(\mathcal O_0,\mathcal O_0)\simeq k[t]$ 是同一现象的镜像：$\operatorname{QC}$ 只看外代数时漏掉紧的增广模/多项式偶翅膀，$\operatorname{QC}^!$ 修正后恢复；此即 Koszul 对偶把“卷积一侧”换成“张量一侧”的最具体模型。

## 为何重要

它给出第16–17章反复出现的两类代数 $\wedge^\bullet\mathfrak g$（Koszul 对偶一端）与 $\operatorname{Sym}\mathfrak g[-2]$（谱/局部算子一端）之间的严格转换。它也解释为什么必须用 $\mathrm{IndCoh}/\operatorname{QC}^!$ 而非普通 $\operatorname{QC}$：否则会丢掉奇点处无穷维自同态所对应的偶方向；这是“导出几何 Langlands 的线算子测奇异支撑”的局部代数引擎。

## 前置

外代数/Koszul 复形、导出张量积、紧对象与 $\operatorname{End}$；C43 的节点例子。若只需记结论：外代数（Koszul 端）↔对称多项式（自同态端），次数移动 2。

## 常见混淆

- **把 $\wedge^\bullet V^*$ 与 $S=\operatorname{Sym}(V[-2])$ 当同一个代数。** 它们是 Koszul 对偶的两端，一个有限维外代数、一个无限维多项式代数；$\operatorname{End}_\Lambda(k)=S$ 不是 $\Lambda$ 本身。
- **把 $k$ 当完美复形。** 在 $\mathrm{Perf}_\Lambda$ 中 $k$ 不紧（无有限自由解消）；必须用 $\mathrm{IndCoh}=\operatorname{QC}^!$ 才能把 $k$ 变紧并得到 $S\text{-}\mathbf{mod}$ 等价。
- **把 $V[-2]$ 的生成元当奇/次数 1。** 负移位后它在次数 $+2$，是“偶”方向；误记次数会与奇异支撑中额外对称多项式部分矛盾。
- **忽略 $\operatorname{QC}^!$ 的上标。** 普通导出相干层/完美复形会丢掉该理论要探测的奇异层；这不是记号洁癖，而是实质范畴差别。

## 讨论题

直接计算 $\operatorname{Ext}^\bullet_{\wedge^\bullet V^*}(k,k)$，验证它是以 $V[?]$ 为生成元的多项式代数并确定每个生成元的次数。若把 $V$ 换成一维，比较 $\operatorname{Mod}_{\wedge^\bullet V^*}$ 与 $\operatorname{Mod}_{k[t]}$ 的对象；哪一侧的 $k$ 不是紧对象？为什么卷积在谱侧变张量积？（提示：函数环上的 Hopf 代数/Koszul 对偶。）

相关卡：C16、C40、C43、C44、C46、C49。

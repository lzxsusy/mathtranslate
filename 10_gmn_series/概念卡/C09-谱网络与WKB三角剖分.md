---
id: C09
zh: 谱网络与 WKB 三角剖分
en: spectral networks and WKB triangulations
aliases: [谱网络, WKB triangulation, 有限 WKB 曲线, TWKB]
layer: L2
prereqs: [C03, C07]
sources:
  - GMN2 §6–§7（WKB 曲线、三角剖分、TWKB）
  - GMN3 §9.1、§10.6（TWKB 与 N_f=4 算例）
  - GMN1 §5（RH 侧的对应物）
status: draft
review: 待复核
glossary_refs: [spectral network, WKB curve, WKB triangulation, wall segment, BPS ray]
symbols_refs: [λ, ϑ, T_WKB, X^ϑ_γ, γ_E]
updated: 2026-11-28
---

# C09 谱网络与 WKB 三角剖分

## 1. 一句话

谱网络是曲线 $C$ 上所有 WKB 曲线的并；WKB 三角剖分是从中选出的一组边，把 $C$ 切成胞腔，每个胞腔含一个转向点；它给出电荷格的一组达布坐标 $X^\vartheta_\gamma$，穿墙时三角剖分做 flip。

## 2. 是什么（定义）

**WKB 曲线。** 设 $C$ 是带穿刺点的紧 Riemann 面，$\lambda$ 是 $C$ 上的全纯 1-形式（Hitchin 谱曲线上的 Seiberg–Witten 微分）。固定相位 $\vartheta$，一条 WKB 曲线是 $C$ 上的实曲线，满足

$$
\lambda\cdot\partial_t\in e^{i\vartheta}\mathbb R^\times,
\tag{6.3}
$$

即沿曲线切向 $t$，$\lambda$ 的取值落在一条过原点的射线上（GMN2 译本 p71）。等价地，$\operatorname{Im}(e^{-i\vartheta}\lambda)=0$ 且 $\operatorname{Re}(e^{-i\vartheta}\lambda)\ne0$。

**转向点。** $\lambda^2$ 的单零点；在转向点附近，WKB 曲线呈三叉形（三条分界线）。

**WKB 曲线的分类**（GMN2 §6.3 p72）：

- **一般**：两端都终止于奇点；
- **分离**：一端转向点、一端奇点；
- **有限**：两端都是转向点，或闭合；
- **发散**：伸向无穷。

**谱网络。** 固定 $(u,\vartheta)$，所有 WKB 曲线的并（带转向点与奇点）叫谱网络。它是 $C$ 上的一个图，边是 WKB 曲线，顶点是转向点/奇点。

**WKB 三角剖分**（GMN2 §6.4 p73）。在每个胞腔中选一条一般 WKB 曲线作为边，使得：

- 每个面恰含一个转向点；
- 边构成 $C$ 的一个三角剖分（按同痕类）；
- 顶点是奇点/渐近端点。

**装饰**（GMN2 §6.5 p74）。在三角剖分的每个顶点（奇点）附近选一个小平坦截面：沿进入奇点的 WKB 曲线指数式小的本征截面。装饰后的三角剖分记作 $T_{\mathrm{WKB}}(\vartheta,\lambda^2)$。

**坐标。** 对每条边 $E$，定义

$$
X^\vartheta_{\gamma_E}:=X^{\mathrm{TWKB}}_E,
\tag{7.3}
$$

其中 $\gamma_E$ 是 $E$ 对应的电荷（GMN2 p81）。这些坐标满足

$$
X_{\gamma+\gamma'}=X_\gamma X_{\gamma'},\qquad
\{X^\vartheta_\gamma,X^\vartheta_{\gamma'}\}=\langle\gamma,\gamma'\rangle X^\vartheta_{\gamma+\gamma'}.
\tag{7.4–7.5}
$$

渐近：

$$
X^\vartheta_\gamma\sim c_\gamma\exp\bigl(\zeta^{-1}\pi R Z_\gamma\bigr),
\tag{7.11}
$$

$c_\gamma$ 与 $\zeta$ 无关（p82）。实性：

$$
X^{\mathrm{TWKB}(\vartheta)}_E(\zeta)=X^{\mathrm{TWKB}(\vartheta+\pi)}_E(-1/\bar\zeta).
\tag{7.8}
$$

**穿墙 = flip。** 当 $\vartheta$ 越过一条 BPS 射线时，一条有限 WKB 曲线出现，三角剖分做一次 flip；坐标变换是

$$
X^+_\gamma=X^-_\gamma\bigl(1+X^-_{\gamma_{\mathrm{hyper}}}\bigr)^{\langle\gamma,\gamma_{\mathrm{hyper}}\rangle},
\tag{7.33}
$$

p86；$\gamma_{\mathrm{hyper}}$ 是翻转的边对应的电荷。矢量多重态对应无穷多次 flip，结果是 $(1-X)^{-2\langle\gamma,\gamma_v\rangle}$（(7.56) p89）。

## 3. 为什么重要

1. **它把 KS 公式几何化。** KS 公式说「乘积不变」；在 WKB 三角剖分里，乘积就是 flip 的复合；穿墙公式变成「flip 的坐标变换与 KS 因子相同」。GMN2 的核心计算就是证明这一点。
2. **它给出 $X_\gamma$ 的显式构造。** GMN1 的 RH 问题只有在大 $R$ 时可解；GMN2 用 WKB 三角剖分给出一组 $X^\vartheta_\gamma$，它们在 $R\to\infty$ 时与 RH 解一致，且对一切 $R$ 有定义（作为 Hitchin 系统的数据）。
3. **它是簇代数的几何来源。** 三角剖分的 flip 就是簇变异；$X^\vartheta_\gamma$ 就是簇坐标；$\langle\gamma,\gamma'\rangle$ 就是交换矩阵。GMN3 §5 的簇代数性质就是在这个几何里陈述的。
4. **它把 BPS 态变成曲线。** 当 $K=2$ 时，BPS 态与有限 WKB 曲线一一对应；中心荷 $Z_\gamma=\pi^{-1}\oint_\gamma\lambda$ 是曲线的周期。这是 GMN2 的「BPS 弦 ↔ WKB 曲线」对应（§3.1 p22）。

## 4. 本系列里怎么用

**GMN2**

- §6.1 p71：(6.3) WKB 曲线；(6.4) 奇点附近的 $\varepsilon(\vartheta)=\operatorname{sgn}\operatorname{Re}(e^{-i\vartheta}m)$；(6.5) 对数螺线。
- §6.2 p71–72：转向点、三叉形；WKB 曲线的分类。
- §6.3 p72：一般/分离/有限/发散；无有限曲线时无发散，胞腔为菱形/圆盘。
- §6.4 p73：WKB 三角剖分的定义。
- §6.5 p74：(6.6)–(6.9) 小平坦截面；(6.10) 单值 $\mu=\exp[-2\pi i\varepsilon(\vartheta)(R\zeta^{-1}m-2m^{(3)}-R\zeta\bar m)]$；$T_{\mathrm{WKB}}$ 的装饰。
- §6.6 p75：BPS 超多重态处一条有限 WKB 曲线出现，$T_{\mathrm{WKB}}$ 经历 flip；闭合 WKB 曲线的条件 $me^{-i\vartheta}\in i\mathbb R$。
- §7.2 p81：(7.3)–(7.4) $X^\vartheta_{\gamma_E}$ 与乘法性。
- §7.3 p81：(7.5) 泊松括号；(7.6) $X^\vartheta_{C_i}=\mu_i^2$；(7.7) $A(\zeta)=-A(-1/\bar\zeta)$。
- §7.4 p82：(7.8)–(7.11) 实性与渐近。
- §7.5 p84–86：(7.23)–(7.33) flip 的显式公式；(7.33) 是超多重态情形；(7.56) p89 是矢量多重态。

**GMN3**

- §9.1 p73：TWKB 的技术回顾；(9.1) $\varphi_2\sim m^2dz^{\otimes2}/z^2$（正则奇点）；(9.2) 单值 $\mu=\exp[\pm2\pi i(R\zeta^{-1}m-2m^{(3)}-R\zeta\bar m)]$。
- §9.4 p82：叶层的定义；(9.11) 开路径因子 $(s_1\wedge s_2)^k$；叶层与单线算子的猜想。
- §10.6 p94：$N_f=4$，$C=\mathbb{CP}^1$ 带 4 个正则奇点，四面体三角剖分；(10.43) 迹公式；(10.44) 七项式，支持 7 个 BPS 态。

**GMN1**

- §5 p34–39：RH 问题与 $X_\gamma$；它是 WKB 三角剖分的「解析对应物」。
- (5.13) p37：积分方程；与 GMN2 的 $X^\vartheta_\gamma$ 在 $R\to\infty$ 时一致。

## 5. 最小例子

**例：$N_f=4$ 的四面体。** 取 $C=\mathbb{CP}^1$ 带 4 个正则奇点（$N_f=4$ 的 class S 理论）。WKB 三角剖分是四面体：4 个面、6 条边。每条边对应一个电荷 $\gamma_E$；$X^\vartheta_{\gamma_E}$ 是边的坐标。穿墙时一条边翻转，四面体的三角剖分变成另一种（flip）；坐标变换由 (7.33) 给出。GMN3 §10.6（p94）算出

$$
\langle L_*\rangle=\operatorname{Tr}\bigl(L_{M_{23}}R_{M_{13}}L_{M_{14}}R_{M_{24}}\bigr),
\tag{10.43}
$$

并得到七项式 (10.44)，支持 7 个 BPS 态。这个例子是「谱网络 → 三角剖分 → 坐标 → 穿墙」的完整链条。

**例：4-punctured sphere 的 flip。** 取 $C=\mathbb{CP}^1$ 去掉 4 个点，两种三角剖分由一次 flip 相连；FG 坐标的变换是 (5.15)–(5.19)（GMN2 p65）：

$$
X^T_E=(X^{T'}_{E'})^{-1},\qquad
X^{T'}_{E_{12}}=X^T_{E_{12}}(1+X^T_E),
$$

等等。这是 WKB 三角剖分在 $R\to\infty$ 的组合影子；它说明 flip 不是 WKB 近似特有的，而是三角剖分的组合操作。

## 6. 常见误解

1. **「谱网络就是 WKB 三角剖分。」** 不。谱网络是所有 WKB 曲线的并；三角剖分是从中选一组边，使每个面含一个转向点。三角剖分是谱网络的「骨架」，不是网络本身。
2. **「WKB 三角剖分就是 FG 三角剖分。」** 不。FG 三角剖分是组合数据（与 $\vartheta$ 无关）；WKB 三角剖分依赖 $(u,\vartheta)$，它的边是 WKB 曲线。两者在 $R\to\infty$ 时对应，但有限 $R$ 时不同。
3. **「三角剖分的边是边缘稳定墙。」** 不。边是 $C$ 上的 WKB 曲线（壁段/wall segment）；边缘稳定墙是 $B$ 中的 locus。术语上要严格区分（见术语表「壁段」条）。
4. **「每条 WKB 曲线都对应一个 BPS 态。」** 只有**有限** WKB 曲线才对应 BPS 态，而且只在 $K=2$ 时有一一对应；一般情形是「BPS 态 ↔ 有限 WKB 曲线的组合」。
5. **「三角剖分是固定的。」** 不。它随 $(u,\vartheta)$ 变；穿墙时做 flip。谱网络本身也随 $\vartheta$ 变。
6. **「$X^\vartheta_\gamma$ 就是 RH 解 $X_\gamma$。」** 不。$X^\vartheta_\gamma$ 是 WKB 三角剖分的坐标，只在 $R\to\infty$ 时与 RH 解渐近一致；有限 $R$ 时它们是不同的对象（一个是 Hitchin 数据，一个是 RH 解）。

## 7. 与相邻概念的关系

- **KS 穿墙公式（C03）**：flip 的坐标变换 (7.33) 就是 KS 因子；三角剖分的 flip 复合给出 KS 公式。
- **KS 因子（C04）**：flip 的变换是 $K_{\gamma_{\mathrm{hyper}}}$ 的显式形式。
- **黎曼–希尔伯特问题（C08）**：$X^\vartheta_\gamma$ 是 RH 解在 $R\to\infty$ 的渐近；两者在 $R$ 大时一致。
- **超凯勒流形（C07）**：WKB 曲线是 Hitchin 模空间上 $\lambda$ 的积分曲线；三角剖分是 $\mathcal M$ 的「叶子」。
- **簇代数（C11）**：三角剖分的 flip = 簇变异；$X^\vartheta_\gamma$ = 簇坐标。
- **叶层（C12）**：叶层是三角剖分的「连续极限」；线算子的几何对应。
- **BPS 态（C01）**：有限 WKB 曲线 ↔ BPS 态（$K=2$）。

## 8. 形式化线索（只记不证）

- 谱网络是 GMN 的 1204.4824 一文的核心对象；它把 4d 的 BPS 谱与 2d 的 WKB 曲线联系起来。
- WKB 三角剖分是「exact WKB」的几何版本；它的坐标 $X^\vartheta_\gamma$ 是「量子环面」的经典极限。
- 形式化时要注意：WKB 曲线的定义 (6.3) 依赖 $\lambda$ 的相位；$\lambda$ 是谱曲线 $\Sigma\subset T^*C$ 上的 Seiberg–Witten 微分，不是 $C$ 上的任意 1-形式。
- 三角剖分的「装饰」是选择小平坦截面；不同的装饰给出不同的 $X^\vartheta_\gamma$，但物理不变。此条只记线索。

## 9. 来源（A/B/I 分级）

**A 级**

- GMN2, arXiv:0907.3987v2：§6.1–§6.6 p71–75；§7.2–§7.5 p81–86；§7.6 p89（(7.56)）。
- GMN3, arXiv:1006.0146v2：§9.1 p73（(9.1)–(9.2)）；§9.4 p82（(9.11)）；§10.6 p94（(10.43)–(10.44)）。
- GMN1, arXiv:0807.4723v3：§5 p34–39（RH 侧的对应物）。

**B 级**

- GMN, *Spectral networks*, arXiv:1204.4824：谱网络的系统文献；B 级背景（本卡未逐条对照页码）。
- nLab: `spectral network`、`WKB approximation`（条目级索引；未逐条核对）。

**I 级**

- 无。

## 10. 待核

1. (6.3) 的 WKB 曲线定义：本卡写 $\lambda\cdot\partial_t\in e^{i\vartheta}\mathbb R^\times$；GMN2 原文可能用 $\lambda\in e^{i\vartheta}\mathbb R$ 的积分形式，符号/相位约定需要核对。
2. 三角剖分的「每个面恰含一个转向点」是否对所有 $(u,\vartheta)$ 都成立；GMN2 §6.4 说「同痕类」，但没有给出存在性证明。
3. (7.3) 的 $X^{\mathrm{TWKB}}_E$ 与 (7.11) 的渐近 $c_\gamma$：$c_\gamma$ 是否与 $\vartheta$ 无关，原文说「与 $\zeta$ 无关」，但没说不依赖 $\vartheta$；本卡按「与 $\zeta$ 无关」写。
4. (7.33) 的 $\gamma_{\mathrm{hyper}}$ 与 $\Omega=1$ 的选取：本卡按超多重态写；矢量多重态的 (7.56) 是极限，但「无穷 flip」的收敛性未核。
5. $N_f=4$ 的七项式 (10.44)：本卡只写了「支持 7 个 BPS 态」，没有逐项列出七项；若要作为完整算例，需要补 (10.44) 的显式。
6. 谱网络与叶层（C12）的精确关系：GMN3 §9.4 p82 的猜想是「叶层 ↔ 单线算子」，不是「叶层 ↔ 谱网络」；本卡把叶层作为三角剖分的连续极限，这是一个类比，不是原文的定理。

## 11. 变更记录

- 2026-11-28，v0.1：初稿。WKB 曲线、谱网络、三角剖分、flip、$N_f=4$ 例子、六个误解、跨三篇用法、来源与待核。状态 `draft`。

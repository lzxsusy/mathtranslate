# S-对偶与四维 N=4 规范理论

> `gaiotto16/concept/s-duality-n4` · 轨道 §1 · 状态 dev

> **先自测**：S-对偶在本文中承担什么角色，它为什么能把四维半 BPS 边界条件与几何 Langlands 的两类对象对应起来？

## 一句话

四维 $\mathcal N=4$ 规范理论的 S-对偶把规范群 $G$ 与 Langlands 对偶群 ${}^{\vee}G$ 互换、强弱耦合互换，并交换 Wilson 线与 't Hooft 线；本文以它为几何 Langlands 词典的物理来源，只处理其中可用拉氏量描述的半 BPS 边界条件。

## 定义

设 $G$ 为紧致单连通单群，${}^{\vee}G$ 为其 Langlands 对偶群。四维 $\mathcal N=4$ 超对称规范理论的 S-对偶（Montonen–Olive 对偶）指：规范群为 $G$ 与规范群为 ${}^{\vee}G$ 的两个理论在强弱耦合互换下描述同一物理；在对偶下 Wilson 线与 't Hooft 线互换。本文使用其边界条件版本：$G$ 理论的半 BPS 边界条件 $B$ 映为 ${}^{\vee}G$ 理论的半 BPS 边界条件 ${}^{\vee}B$，特别地 Dirichlet 边界条件 $D$ 的像 ${}^{\vee}D$ 称为 S-对偶边界条件。

**记号**：$G$：紧致单连通单群；${}^{\vee}G$：Langlands 对偶群（原文记 $\vee G$）；$\tau$：规范耦合；$D$：Dirichlet 边界条件；${}^{\vee}D$：其 S-对偶像；$\mathcal N=4$：四维极大超对称。

## 要点

1. 原文开篇把 Kapustin–Witten [1] 的词典概括为「四维 $\mathcal N=4$ 的 S-对偶与几何 Langlands 对偶之间的丰富字典」，并声明本文要解释半 BPS 边界条件在其中的作用（p.1）。
2. 几何 Langlands 的两范畴对应被解释为二维镜像对称，而该镜像对称「follows from the S-duality between the $G$ and ${}^{\vee}G$ gauge theories」（p.1，逐字引文见 sources）。
3. S-对偶交换 Wilson 线与 't Hooft 线；Wilson 线以张量积作用于膜的 Chan–Paton 丛，'t Hooft 线以 Hecke 对应作用，因此 $D$ 的特征膜性质在 ${}^{\vee}D$ 上变成 Hecke 特征层（p.2）。
4. 本文不直接构造 ${}^{\vee}D$：它由三维 $\mathcal N=4$ SCFT $T[G]$ 定义，而 $T[G]$ 没有简单的 UV 拉氏描述；本文只处理有有效拉氏描述的那部分边界条件（p.2）。

## 核心公式

$G \;\longleftrightarrow\; {}^{\vee}G$，强弱耦合互换

$$
\text{Wilson line} \;\longleftrightarrow\; \text{'t Hooft line}
$$

${}^{\vee}D \;\Longrightarrow\; \text{Hecke eigensheaf}$（∨D 是 't Hooft 线的特征膜）

## 定理与证明（或缺口）

### 原文未编号（S-对偶交换 Wilson 线与 't Hooft 线）

四维 $\mathcal N=4$ 的 S-对偶交换 Wilson 线与 't Hooft 线；因此 Dirichlet 边界条件 $D$ 的 S-对偶像 ${}^{\vee}D$ 对 't Hooft 线的作用给出 Hecke 特征层。

> 证明状态：**cited**。原文 p.2 直接陈述，依据 [1]（Kapustin–Witten）的词典与 [4,5] 对半 BPS 边界条件 S-对偶的分析；本文不复述证明。

出处：`§1 / p.2`

## 常见误解

- 常见误读：把本文的 S-对偶当作已证的数学定理。原文只把它作为物理对偶使用，几何 Langlands 一侧的对应在原文是「expected」（p.4–5）；本卡不声称证明了几何 Langlands。
- 原文记号是前缀上标 $\vee G$（排版作 ${}^{\vee}G$，工程契约统一为 ${}^{\vee}G$），不要写成 $G^{\vee}$；与 $\check G$ 混用时须说明二者指同一对偶群。
- S-对偶交换的是 Wilson 线与 't Hooft 线，但二者的作用方式并不对称：Wilson 线张量 Chan–Paton 丛，'t Hooft 线才是 Hecke 对应（p.2）。
- 本文的 S-对偶只作用在有有效 UV 拉氏描述的半 BPS 边界条件上，不能由此推出任意边界条件（尤其 ${}^{\vee}D$ 本身）都已构造出来（p.2）。

## 相关卡

- [半 BPS 边界条件](../concepts/half-bps-boundary-condition.md)
- [扭化紧化](../concepts/twisted-compactification.md)
- [BAA 膜](../concepts/baa-brane.md)
- [BBB 膜](../concepts/bbb-brane.md)

## 出处（印刷页）

- §1 Introduction and conclusions / p.1（`工程文件/work/pages/p002.txt:L32-L34`）
  > In turn, the duality between the two categories is a form of two-dimensional mirror symmetry which follows from the S-duality between the G and ∨G gauge theories [3].
- §1 Introduction and conclusions / p.2（`工程文件/work/pages/p003.txt:L10-L11`）
  > S-duality exchanges Wilson lines and ’t Hooft lines.

> 说明：据原文 §1（p.1–2）中文重写；术语按工程 glossary.tsv（S-对偶、半 BPS、Hecke 特征层、特征膜、Langlands 对偶群）。

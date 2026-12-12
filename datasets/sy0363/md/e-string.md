# E-弦理论与小 E₈ 瞬子

- **id**：`sy0363/concept/e-string`
- **类型**：concept
- **节**：§3
- **问题**：E-弦理论的物理定义与 F-理论几何描述如何对应，它为什么充当粘合各 NHC 的“胶水”？

> E-弦理论是异质 E₈ 小瞬子的六维理论；几何上由底 O(−1)→P¹ 把 P¹ 缩到零得到，E₈ 成为味对称。

## 定义

E-弦理论可定义为异质 $E_{8}\times E_{8}$ 弦论中一个小的 $E_{8}$ 瞬子的六维理论；在该描述里，异质侧的 $E_{8}$ 规范对称性变成超共形理论的味对称。F-理论的几何描述是：取底 $B=\mathcal{O}(-1)\to\mathbb{P}^{1}$，把 $\mathbb{P}^{1}$ 缩到零尺寸到达共形相。局部 Weierstrass 模型为 $y^{2}=x^{3}+z^{\prime}z^{5}$（式 (3.4)），交点 $z^{\prime}=z=0$ 是小瞬子所在；吹胀该交点引入一条额外的 $\mathbb{P}^{1}$，局部几何为 $\mathcal{O}(-1)\to\mathbb{P}^{1}$，沿 $z=0$ 有一张非紧七膜给出 $E_{8}$ 味对称。

**记号**：$(z,z^{\prime})$：$\mathbb{C}^{2}$ 坐标；$\mathcal{O}(-1)\to\mathbb{P}^{1}$：底的局部几何；$\mathfrak{e}_{8}$：味对称代数。

## 关键点

- $E_{8}$ 在这里是味对称而非规范对称；用 $-1$ 曲线粘两个 NHC，等于规范化 $\mathfrak{e}_{8}$ 的一个乘积子代数（p.9–10）。
- 同一奇点还可用 $y^{2}=x^{3}+f_{4}(z,z^{\prime})x+g_{6}(z,z^{\prime})$ 描述（式 (3.5)，$f_{4},g_{6}$ 为 4、6 次齐次）；不同写法只差 6D 理论的无关形变（p.10）。
- 在 $T^{2}$ 上紧化给出具有 $E_{8}$ 味对称的四维 $\mathcal{N}=2$ Minahan–Nemeschansky 理论（p.2）。
- 在 $n=9,10,11$ 的极小模型里，小瞬子表现为 $g_{3}(z^{\prime})$ 的零点；吹胀这些零点得到一条 $-12$ 曲线加 $12-n$ 条 $-1$ 曲线（p.6）。

## 公式

```latex
y^{2}=x^{3}+z^{\prime}z^{5}
y^{2}=x^{3}+f_{4}(z,z^{\prime})x+g_{6}(z,z^{\prime})
```

## 常见错误

- E-弦 $\ne$ $E_{8}$ 味对称本身；$E_{8}$ 是味对称，不是该 SCFT 的规范对称（p.2、p.9）。
- small instanton 与 probe five-brane 是两件事：后者只在椭圆纤维化平凡时才能加，否则五膜身份被 $SL(2,\mathbb{Z})$ 单值性模糊（p.7–8；疑点清单 C9）。
- 同一奇点的不同 Weierstrass 写法不是不同理论；(3.4) 与 (3.5) 的差别只是无关形变，不要据此说“两个 E-弦理论”（p.10）。

## 出处

- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §1 引言（印刷页 2；PDF 页 3）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_01.tex:19-19`
  - 引文：The most well-known example of this type is the E-string theory, which can be defined as the theory of a small E8 instanton in heterotic E8 × E8 string theory [3–5].
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §3.2 E-弦理论（印刷页 9；PDF 页 10）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_03.tex:55-63`
  - 引文：Perhaps the simplest example of this type is the E-string theory defined by the base O(−1) →P1. We reach the conformal phase by shrinking the P1 to zero size.
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §3.2 E-弦理论（无关形变）（印刷页 10；PDF 页 11）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_03.tex:65-71`
  - 引文：However, all of these different choices amount to irrelevant deformations of the 6D theory.

加工说明：据底本 §1、§3.2、§2 重写；(3.4)(3.5) 与 PDF p.10–11 对照，small instanton 的 n=9,10,11 描述取 PDF p.7。

---
权利：`rewritten`；状态：`dev`；核验：`source-verified`。

# F-理论六维极限与非紧底

- **id**：`sy0363/concept/f-theory-six-dim-limit`
- **类型**：concept
- **节**：§1–§2
- **问题**：六维超共形场论如何从 F-理论的几何极限中出现，几何数据与场论数据怎样对应？

> F-理论在椭圆纤维化 Calabi–Yau 三维体上、底为非紧复曲面；底上紧 2-圈缩到零尺寸时得到六维超共形场论。

## 定义

设 $\pi\colon X\to B$ 是带截面的椭圆纤维化 Calabi–Yau 三维体，$B$ 为非紧复曲面。把不交截面的纤维分量吹落，得到 Weierstrass 方程 $y^{2}=x^{3}+fx+g$，其中 $f$、$g$ 分别是 $\mathcal{O}(-4K_{B})$、$\mathcal{O}(-6K_{B})$ 的截面；判别式 $\Delta=4f^{3}+27g^{2}$ 的零点轨迹标记奇异纤维的位置，也就是七膜所在。取 $B$ 上一组紧 2-圈同时缩到零尺寸的极限，缠在这些 2-圈上的 D3-膜变成无张力弦，得到六维 $(1,0)$ 或 $(2,0)$ 超共形场论；$B$ 非紧保证引力退耦。

**记号**：$\pi\colon X\to B$：椭圆纤维化；$K_{B}$：$B$ 的典范丛；$f,g,\Delta$：Weierstrass 数据；$\Sigma\subset B$：七膜所缠的紧曲线；$(\operatorname{ord}_{\Sigma}f,\operatorname{ord}_{\Sigma}g)$：决定规范代数的消失阶。

## 关键点

- 六维共形不动点没有紫外拉氏量描述，低能理论包含无张力弦；这是本文分类对象的物理特征（p.2）。
- $B$ 非紧时六维超引力理论的紧致性限制不适用，因此容易造出大量椭圆模型（p.5）。
- 每条判别式分支对应一叠七膜，规范代数由 $f,g,\Delta$ 沿曲线的消失阶决定；非奇异模型要求沿每条曲线 $f$ 的阶小于 4 或 $g$ 的阶小于 6（p.5）。
- 底上每条紧曲线贡献一个张量多重态，纤维的 2-圈贡献无质量粒子；两类 2-圈叠加产生丰富的六维理论（p.2、p.5）。

## 公式

```latex
y^{2}=x^{3}+fx+g,\qquad f\in\mathcal{O}(-4K_{B}),\ g\in\mathcal{O}(-6K_{B})
\Delta=4f^{3}+27g^{2}
```

## 常见错误

- 七膜的身份在椭圆纤维化非平凡时会被 $SL(2,\mathbb{Z})$ 单值性模糊；探针五膜只在纤维化平凡时才能加（p.7–8；疑点清单 C9）。
- Weierstrass 变量的权是 $x$ 权 2、$y$ 权 3、$f$ 权 4、$g$ 权 6；把 $f,g$ 当普通函数会算错消失阶（疑点清单 A12）。
- 本文只在规范代数层面陈述结论；规范群的全局结构另有微妙（p.5 脚注，疑点清单 B3），不要自行升格为群。

## 出处

- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §1 引言（印刷页 2；PDF 页 3）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_01.tex:25-25`
  - 引文：The basic idea will be to consider F-theory on an elliptically fibered Calabi-Yau threefold π : X →B over a non-compact complex surface B. Gravity also decouples in such cases.
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §2 来自 F-理论的 6D 理论（印刷页 4；PDF 页 5）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_02.tex:11-13`
  - 引文：Blowing down all fiber components which do not meet the section leads to a singular fibration π : X →B which always has an equation in Weierstrass form:

加工说明：据底本 §1–§2 重写；公式 (2.1)(2.2) 与消失阶判据逐条对照 PDF p.5–6，术语从《工程文件/术语表.md》。

---
权利：`rewritten`；状态：`dev`；核验：`source-verified`。

# 张量分支、希格斯分支与本文的“库仑分支”

- **id**：`sy0363/concept/tensor-higgs-branch`
- **类型**：concept
- **节**：§4
- **问题**：本文的“库仑分支”“最大希格斯化”与今天所说的张量/希格斯分支是什么关系？

> 六维 (1,0) 理论有张量分支与希格斯分支；本文的“库仑分支”即后来文献的张量分支，“最大希格斯化”是希格斯分支的 generic point。

## 定义

六维 $(1,0)$ 超共形场论的模空间有两类分支：张量分支的标量来自张量多重态，几何上是底上紧曲线的体积（Kähler 形变）；希格斯分支的标量来自超多重态，几何上是复结构形变。本文没有使用 “tensor branch” 一词：它用 “Coulomb branch” 指底中所有消解都完成之后的相（即后来文献的张量分支），用 “maximally Higgsed” 指所有超多重态 VEV 都打开、规范代数最小的相（希格斯分支的 generic point）。

**记号**：$\mathcal{C}_{\text{sing}}$：吹落后的奇异构型；$N$：底 $B_{N}$ 上紧曲线的条数，每条曲线贡献一个张量多重态；与 §5 作为族参数的 $N$ 不是同一个量。

## 关键点

- 全文 “tensor branch” 出现 0 次；“Coulomb branch” 出现 3 次，其中 1 处实质使用（p.12），另 2 处在同一脚注（p.8）讨论五维紧化；其余语境一律说库仑分支（PDF 全文 grep）。
- 本文的库仑分支句子是：“在底中所有消解都完成之后，我们到达了某个 6D SCFT 的库仑分支”（p.12）。
- 在吹胀后的相中，底 $B_{N}$ 有 $N$ 个张量多重态，规范多重态由各曲线上的 Kodaira–Tate 奇异型决定（p.34）。
- “最大希格斯化”= 激活所有超多重态 VEV；此后非阿贝尔规范对称性只能支撑在刚性曲线上（p.5）。
- T-brane 数据属于希格斯分支，引入质量标度但不改变 IR 不动点（p.29 脚注）。

## 公式

```latex
\#\{\text{tensor multiplets}\}=\#\{\text{compact curves in }B_{N}\}
\text{tensor branch}\ \leftrightarrow\ \text{Kähler deformations},\qquad \text{Higgs branch}\ \leftrightarrow\ \text{complex structure deformations}
```

## 常见错误

- 不要把本文的“库仑分支”理解成四维理论的库仑分支：在六维，底上曲线的体积对应张量分支；本文自己也用脚注把“纤维的吹胀不属于库仑分支”单独说明（p.8）。
- “张量分支”是后世文献的术语，不是本文用词；翻译时不能把它塞回原文（原文 0 次），只在译注里对照。
- “最大希格斯化”不等于“没有规范群”：最大希格斯化后仍可能保留不可希格斯化簇的规范代数（p.5–6）。

## 出处

- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §4 极小模型的分类（库仑分支）（印刷页 12；PDF 页 13）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_04.tex:69-69`
  - 引文：After all resolutions in the base have been performed, we have reached the Coulomb branch of some 6D SCFT.
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §2（最大希格斯化）（印刷页 5；PDF 页 6）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_02.tex:25-25`
  - 引文：In the maximally Higgsed phase, i.e., after activating all possible hypermultiplet vevs, it is possible to classify the resulting models in terms of the geometry of the base B [21].
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §7 经由吹落的流（张量多重态计数）（印刷页 34；PDF 页 35）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_10.tex:25-25`
  - 引文：In the blown up phase, the F-theory model defined by (fN , gN ) has N tensor multiplets.

加工说明：据底本 §2、§4、§7 重写；正文术语按原文（库仑分支/最大希格斯化），张量分支作为译注对照写入 key_points，不替换原文。

---
权利：`rewritten`；状态：`dev`；核验：`source-verified`。

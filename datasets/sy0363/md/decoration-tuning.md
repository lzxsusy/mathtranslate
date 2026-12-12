# 装饰（decoration）与调节（tuning）

- **id**：`sy0363/concept/decoration-tuning`
- **类型**：concept
- **节**：§6
- **问题**：怎样从极小 6D SCFT 系统生成非极小理论，装饰与额外吹胀各自对应什么？

> 在极小模型上把某条曲线的 Kodaira–Tate 纤维调得更奇异，等于用更高阶规范代数装饰该曲线，得到非极小理论。

## 定义

给定端点构型，可以在某条曲线上提高 $f$、$g$、$\Delta$ 的消失阶，使 Kodaira–Tate 纤维更奇异；这称为用规范代数装饰（decorate）该曲线，相应的纤维型称为被调节（tuned）过的。例如 A 型 $(2,0)$ 的 $2\cdots2$ 构型可以保持不装饰，也可以每条曲线都装 $\mathfrak{su}(m)$（式 (6.1)）。超过极小奇异型后，粘合条件不再是被 $-1$ 曲线分开的两个代数之和嵌入 $\mathfrak{e}_{8}$，而是嵌入某个父代数（如 $\mathfrak{so}(m)\oplus\mathfrak{so}(n)\subset\mathfrak{so}(m+n)$）。

**记号**：$\mathcal{C}_{\text{generic}}$：未装饰构型；$\mathcal{C}_{\text{tuned}}$：调节后的构型；$\mathfrak{su}(m)$：装饰用的规范代数；$\operatorname{ord}_{\Sigma}(f,g,\Delta)$：消失阶。

## 关键点

- 原文自陈 “by abuse of notation”：装饰时并没有真的“有”那个代数，只是用它若消解会给出的规范对称性来标号（p.30；疑点清单 B10）。
- 两条加料途径是额外吹胀（物理上多带 E-弦理论）与装饰（更奇异纤维），二者通常相互关联（p.29–30）。
- 超过极小奇异型后还需要额外的相容条件；作者明说完整条件“值得将来完整给出”（p.30）。
- T-brane 数据属于希格斯分支：它引入质量标度与七膜通量，但不改变 IR 不动点的规范代数（p.29 脚注）。

## 公式

```latex
\mathcal{C}_{\text{generic}}=\underbrace{2\cdots2}_{N}\quad\text{vs}\quad \mathcal{C}_{\text{tuned}}=\underbrace{\mathfrak{su}(m)\cdots\mathfrak{su}(m)}_{N}
\mathfrak{so}(m)\oplus\mathfrak{so}(n)\subset\mathfrak{so}(m+n)
```

## 常见错误

- “装饰”不是文风上的修饰：它指提高消失阶、换更奇异的 Kodaira–Tate 纤维（p.30；疑点清单 C4）。
- 不能在任何情形都套 $\mathfrak{e}_{8}$ 粘合条件：它只对最大希格斯相（极小奇异型）成立，超过后要换成父代数条件（p.30）。
- 把 tuning 译成“微调”会与 fine-tuning 混淆；本项目统一用“调节/调节过的”（《工程文件/术语表.md》）。

## 出处

- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §6 对极小模型的补充（印刷页 29；PDF 页 30）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_08.tex:97-108`
  - 引文：Now, it is sometimes possible to make the Kodaira-Tate fiber more singular on a given curve, i.e., by increasing the order of vanishing of f, g and ∆ over a given curve.
- Heckman–Morrison–Vafa, On the Classification of 6D SCFTs and Generalized ADE Orbifolds, arXiv:1312.5746v3（JHEP 05 (2014) 028） §6 式 (6.1) 与粘合条件的升级（印刷页 30；PDF 页 31）
  - 锚点：`08_source_code/SY03-63_六维SCFT分类与广义ADE轨形/源码/sections/chunk_09.tex:1-42`
  - 引文：Note that if the Kodaira-Tate fiber is more singular than the generic model with a given base, then the gluing condition will not involve a product algebra inside of e8. Rather, it will involve a product contained in a parent simple gauge algebra.

加工说明：据底本 §6 重写；(6.1) 与父代数段落对照 PDF p.31，术语“装饰/调节”从《工程文件/术语表.md》。

---
权利：`rewritten`；状态：`dev`；核验：`source-verified`。

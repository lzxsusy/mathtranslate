---
id: C32
title: "易错：K₀ 与 Hochschild 同调是两种账本，不是同一个不变量"
type: "易错点"
sources:
  - "PDF pp.210–212，(12.27)–(12.33)，Warning 1，Remark 87"
  - "吸收自原料_R2 C13"
related: [C16, C26, C31, C33, C42]
status: "已核；终稿对齐：Warning1 原正文保留“K0 更精细”措辞（R2 A03 指其易误读）；本卡按二者保留结构不同解释，不宣称普遍精细包含"
---

# C32｜易错：$K_0$ 与 Hochschild 同调是两种账本，不是同一个不变量

## 一句话

$K_0(\mathcal C)$ 记录对象的 Grothendieck 类（有限群时是表示环，带乘法），Hochschild 同调 $\mathrm{HH}_*(\mathcal C)$ 记录范畴的迹/自由圈（有限群时是类函数向量空间）；二者不是同一个不变量。对表示论中常见的范畴，张量 $\mathbb C$ 后常有向量空间同构 $\mathbb C\otimes_\mathbb ZK_0(\mathcal C)\simeq\mathrm{HH}_*(\mathcal C)$，但这不表示它们作为环/范畴信息相同。

## 精确内容

- 对结合代数 $A$ 视作 Morita 范畴的对象，其对偶 $A^{op}$，其“范畴维数”为
  $$\dim(A)=A\otimes_{A\otimes A^{op}}A=:\mathrm{HH}_*(A)\qquad (12.27),$$
  并给普适迹 $\tau:A\to\mathrm{HH}_*(A)$，$a\mapsto a\otimes1$，满足 $\tau(ab)=\tau(ba)$（(12.28)–(12.31)）。若 $\mathcal C=A\text{-}\mathbf{mod}$，定义 $\dim(\mathcal C)=\mathrm{HH}_*(\mathcal C):=\mathrm{HH}_*(A)$（(12.32)）。
- **Warning 1（p.211）** 明说这不是由 Grothendieck 群给出的维数；旧译/综述中“$K_0$ 比 $\mathrm{HH}_*$ 精细得多”的措辞被 R2 标为易误读（A03）；**终稿仍保留正文“Grothendieck 群是比 $\mathrm{HH}_*$ 精细得多的不变量”的原句（R2 §7 未把它列为直接改动），故这里按 R2 A03 的推荐解释，不把它当严格包含定理。** 应说二者保留的结构不同：$K_0$ 是对象加性生成群的账本，$\mathrm{HH}_*$ 是带循环/自由圈/导出版本的信息。对交换环 $A$ 的非导出世界 $\mathrm{HH}_*(A)=A$；导出时可能多个外代数/分次副本（例 $k[x]$ 见 p.212 (12.34) 前例87）。
- **Remark 87（p.211）**：多数表示论范畴有 $k\otimes_\mathbb ZK_0(\mathcal C)\xrightarrow{\sim}\mathrm{HH}_*(\mathcal C)$（(12.33)）。有限群 $G$：$K_0(\operatorname{Rep} G)$ 是表示环，基为不可约表示，张量 $\mathbb C$ 后维数 $=$ 不可约表示数；$\mathrm{HH}_*(\operatorname{Rep} G)$ 是类函数空间，维数 $=$ 共轭类数；两个数相等，且都有自然环/代数结构，但一般不给出环同构或范畴同构。$\mathrm{HH}_*(A,M)=\operatorname{Tr}(M)=M\otimes_{A\otimes A^{op}}A$ 是带系数版本（(12.38)–(12.39)）。

## 为何重要

R3 的局部 Langlands 环面例子（C34）正是“只取 $K_0$/表示环会丢稳定子，需要水平迹/全叠范畴”的教训；几何 Satake 的强度也在于保留整个张量范畴而不是只保留经典表示环（C33）。理解两种去范畴化可以避免把“张成范畴的 Grothendieck 类”误当“自由圈迹”的通用替换。

## 前置

Grothendieck 群、张量范畴、Hochschild 同调的最小定义；有限群表示/共轭类数；C31。无需掌握导出代数几何全套。

## 常见混淆

- **把“张量 C 后同构”当成自然/环同构。** (12.33) 只是特定范畴的向量空间识别；$K_0$ 的乘法（张量积）与 $\mathrm{HH}_*$ 的代数结构来源不同，不能据此宣称二者等价地记录范畴。
- **把 $K_0(\operatorname{Rep} G)$ 当作无结构的向量空间。** 它本身是表示环；其加法基是不可约表示，乘法来自张量积。忘记环结构就看不到与类函数空间的差别。
- **用数值维数相等推断信息相同。** 对有限群两者维数都等于 $\#\mathrm{Irr}(G)=\#\mathrm{Conj}(G)$，但一个记加法/张量分解，一个记自由圈/迹；反例和进一步结构见 p.212 例87及导出 HH。

## 讨论题

对 $G=S_3$，分别列出 $K_0(\operatorname{Rep} G)$ 的基与 $\mathrm{HH}_*(\operatorname{Rep} G)$ 的基，并解释为什么维数都为 $3$。若只看这两个向量空间的同构，能否恢复 $G$ 的表示张量积规则？为什么第13章局部 Langlands 需要 $\operatorname{QC}$ 而不是仅 $\mathcal O(G^\vee/G^\vee)$-模（C34）？

相关卡：C16、C26、C31、C33、C34、C42。

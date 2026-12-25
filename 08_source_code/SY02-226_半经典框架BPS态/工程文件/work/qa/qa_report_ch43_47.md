# SY02-226《半经典框架 BPS 态》语义审校报告：ch43–ch47

## 总览

**S = 0；G = 1；A = 6。** 按独立缺陷计数；G-01 是同一术语在 5 行、6 处的重复出现，合并为一条。

结论：五块均为完整译文，未发现数学/内容错误或漏译（S=0），也未发现改变命题、否定、因果、量词或推导方向的误译。唯一需回改的实质问题是 ch46 中 `Killing vector` 的译名未遵守术语冻结；其余为不阻断理解的可读性、统一性建议。本次只审不改，仅新增本报告。

核验方式：通读 BRIEF、术语冻结及 ch43–ch47 交接；逐行对照五对源摘录与译文，并辅助提取公式、标签、引用和文本宏做完整性核对。对审校范围内全部行间公式、行内公式多重集及引用序列作了核对，而非只依赖交接中的自检数字。

## 一、G 级问题（术语冲突）

### G-01 `ch46:1、4、46、67、114`（共 6 处）——“Killing vector”多处脱漏“场”

- **原文证据**：
  - ch46:1 `Spatial rotation Killing vectors and angular momentum`
  - ch46:4 `we have a triplet of Killing vectors`；同段 `a rotated triplet of Killing vectors`
  - ch46:46 `$\tilde{K}^3$ is a holomorphic Killing vector`
  - ch46:67 `The Noether charges associated these Killing vectors $K^r$`
  - ch46:114 `The relationship between the Killing vectors $\tilde{K}^r$ and the K\"ahler forms`
- **译文证据**：
  - ch46:1“空间旋转的 **Killing 向量**与角动量”
  - ch46:4“**Killing 向量**三重态”“旋转后的 **Killing 向量**三重态”
  - ch46:46“$\tilde{K}^3$ 是全纯 **Killing 向量**”
  - ch46:67“与这些 **Killing 向量** $K^r$ 相联系的 Noether 荷”
  - ch46:114“**Killing 向量** $\tilde{K}^r$ 与凯勒形式之间的关系”
- **依据**：`工程文件/work/术语冻结.md:38` 明定 `Killing vector=Killing 向量场`；`glossary.tsv` 的 `Killing vector` 行同为“Killing 向量场”。ch45:155、158、197、205、234 等均已按“Killing 向量场”处理，ch46 的五处标题/正文则一律省成“Killing 向量”，形成硬术语冲突和块间不一致。
- **问题类型**：G，术语冲突（硬约束；不改变数学内容）。
- **建议改法**：统一补“场”。例如标题作“空间旋转的 **Killing 向量场**与角动量”，第 4 行两处作“**Killing 向量场**的三重态”“旋转后的 **Killing 向量场**三重态”，第 46 行作“全纯 **Killing 向量场**”，第 67、114 行同改。无需动任何公式或标签。附带说明：ch45:165 的“Killing 向量方程”是方程名称，不是对本术语的省译，不应机械改写。

## 二、S 级问题（数学/内容错误或漏译）

无。五块的公式、引文、脚注、限制条件和结论均与源文一致，未发现可列为 S 的条目。源文自身的笔误及一处疑似变量混淆均照录，见末节“通过项与源文存疑”。

## 三、A 级建议（非阻断）

### A-01 `ch44:47、74`——公式下标中的英文缩写可改为中文说明

- **原文证据**：ch44:47 `L_{\rm van}\bigg|_{\textrm{c.c.ans.}}`；ch44:74 `\bigg|_{\textrm{c.c.~ansatz}}`。
- **译文证据**：ch44:47、74 原样保留 `\textrm{c.c.ans.}`、`\textrm{c.c.~ansatz}`；正文第 85 行已用“集体坐标拟设”表达同一短语。
- **问题类型**：A，公式内说明文字的可读性（缩写不是单纯数学符号；保留也不致误算）。
- **建议改法**：可分别写成 `\textrm{集体坐标拟设}`（或统一为“集体坐标拟设”的简洁缩写并在首次出现处点明）。仅改 `\textrm{}` 内文字，不碰算子、上下标。

### A-02 `ch44:127`——“以……表示的等价表示”语义重复

- **原文证据**：ch44:127 `we provide some details on an equivalent representation in terms of complex differential forms (valued in the square root of the canonical bundle)`。
- **译文证据**：ch44:127“我们给出**以**复微分形式（取值于典范丛的平方根）**表示的等价表示**的一些细节”。
- **问题类型**：A，病句/行文重复，不造成误读。
- **建议改法**：改为“本附录给出用复微分形式（取值于典范丛的平方根）作等价表示的一些细节”，或“本附录对以复微分形式表述的等价表示略作说明”。

### A-03 `ch44:127、129`（3 处）——“Kähler 流形”宜与全书“凯勒流形”统一

- **原文证据**：ch44:127 `harmonic spinors on a K\"ahler manifold`；ch44:129 `On a K\"ahler manifold of complex dimension $D$`、`The K\"ahler manifold is spin if and only if ...`。
- **译文证据**：ch44:127“Kähler 流形上的调和旋量”；ch44:129“在复维数为 $D$ 的 Kähler 流形上”“Kähler 流形是自旋流形”。
- **问题类型**：A，非阻断的术语统一建议。冻结表与 glossary 明列的是 `Kähler form=凯勒形式`、`hyperkähler manifold=超凯勒流形`，未单列 `Kähler manifold` 硬条；但同块第 129 行下文已用“超凯勒”，相邻已译块也作“凯勒流形”。保留拉丁名不算误译，只是不统一。
- **建议改法**：三处均改为“凯勒流形”。保留变音符的拉丁拼写可在需要时括注首次出现，不必改动公式。

### A-04 `ch47:106`——“处于一般位置的单根”措辞不自然

- **原文证据**：ch47:106 `Pairing both sides with a generic simple root $\alpha_I$ and using \eqref{YtildeY}, we have`。
- **译文证据**：ch47:106“将两边与一个**处于一般位置的单根** $\alpha_I$ 配对，并利用 \eqref{YtildeY}，我们有”。
- **问题类型**：A，非阻断措辞。“处于一般位置”通常指几何对象 general position；这里的 `generic` 是“一般的/任取的”，简单根本身是固定的有限根系元素。
- **建议改法**：改为“将一个一般的单根 $\alpha_I$ 与两边配对”或“任取一个一般单根 $\alpha_I$，将两边与之配对”。不改变随后的等式与结论。

### A-05 `ch47:112`——定中结构过长，修饰范围可更清楚

- **原文证据**：ch47:112 `the components of $\Re(a(u_{0}^{(t')}))$ and $\YY_\infty$ orthogonal to the magnetic charge with respect to the Killing form must agree at leading order.` 紧接下句 `The component of $\YY_\infty$ orthogonal to the magnetic charge is precisely the math data $\YY_0$.`
- **译文证据**：ch47:112“换言之，$\Re(a(u_{0}^{(t')}))$ 与 $\YY_\infty$ 关于 Killing 型正交于磁荷的分量，必须在最低阶一致。”
- **问题类型**：A，长修饰语易产生“正交的对象是谁”的暂时歧义；结合下一句仍可读懂，且不等于把结论译反。
- **建议改法**：拆开修饰，如“换言之，$\Re(a(u_{0}^{(t')}))$ 与 $\YY_\infty$ 各自关于 Killing 型与磁荷正交的分量，在最低阶必须一致。”保持原文的“分量一致”而非“两者彼此正交”。

### A-06 `ch47:142`——“不可能同时满足”缺少同时发生的另一事件

- **原文证据**：ch47:142 `However in the second case it is not possible to have simultaneously that $\Im(Z_{\gamma_1} \overline{Z_{\gamma_2}}) = 0$, for this would imply ...`。
- **译文证据**：ch47:142“然而，在第二种情形下，不可能**同时满足** $\Im(Z_{\gamma_1} \overline{Z_{\gamma_2}}) = 0$，因为这将蕴含……”。
- **问题类型**：A，搭配略生硬；“同时”在原句中修饰“在该情形下还出现该等式”，译文易读成同时满足单条等式。后文的反证关系完整，不阻断理解。
- **建议改法**：改为“然而，在第二种情形下，也不可能同时有 $\Im(Z_{\gamma_1} \overline{Z_{\gamma_2}}) = 0$，因为……”或“在该情形下也不可能还满足……”。保留 $\Im$、$\gamma_{1,2}$ 等数学式不动。

## 四、通过项简记与源文存疑

- **ch43（附录 C.3）通过**：34 个行间公式（equation 20、align 14）、97 个行内公式；label 9、eqref 10，均与源一致。11 处 `\textrm` 说明（when/otherwise/with/and/for）译为中文，宏内嵌数学未动；`\emph{integral}` 的强调落在“整系数”。核/像、Bézout 构造、$U_{(1)}$ 的逆、$\beta_A$ 对偶分解的因果与范围均忠实。源第 17 行 $x_{\ell^1\ell^2},y_{\ell^1\ell^2}$ 少逗号（与同行首处及第 20 行不一致）系源笔误，译文照录，不记译者问题。
- **ch44（附录 D、E 引言）通过**：15 个行间公式（equation 3、align 12）、68 个行内公式；label 17、eqref 28、ref 1、cite 2（三键）、footnote 1。涉及全导数、边界项抵消、集体坐标拟设、$\theta_0$ 项、旋量丛/平方根典范丛、Dolbeault 上同调的陈述均无漏译、增译或错位；脚注的限制“Only when discussing...”准确译为“只有在……时”。仅列 A-01～A-03。源第 110 行 `if follows`、第 36 行疑将 $\delta^{(2)}\hat A_b$ 指向 `magkin` 等属源问题，译文保留引用、按 `it follows` 语义译出，恰当。
- **ch45（附录 E.1–E.3.1）通过**：30 个行间公式（equation 21、align 8、eqnarray 1）、96 个行内公式；label 13、eqref 15、ref 1、cite 1、footnote 1。所有 `Killing vector` 的术语落点均用“Killing 向量场”（含标题）；厄米性、内乘与分次 Leibniz 法则、$R$-对称生成元、投影 Lie 导数与对角子群的限定均保留。源第 133 行 `\bfnbar{q}`、第 221 行 `K_{+}^{\bfpbar}` 的疑似笔误以及 `\raisetag` 均照录，未擅改数学。
- **ch46（附录 E.3.2、E.4、F 引言）通过（除 G-01）**：23 个行间公式（equation 16、align 7）、66 个行内公式，顺序亦全同；label 6、eqref 16、ref 2、cite 1、footnote 0。旋转 Killing 三重态、$\tilde K^3$ 的散度、投影 Lie 导数交换子、$\hat{\widetilde{\II}}_\pm$ 与 $\hat J$、$F^r$ 的 $(1,1)$ 型、$\hat{\QQ}$/$\hat{\SS}$ 为扭曲 Dolbeault 型等均准确；`\emph{in all complex structures}` 的强调位置正确。源第 67 行脱 `with`、第 46 行 `Since...` 句读小疵按原意处理，未改公式。唯一实质项即 G-01。
- **ch47（附录 F.1、F.2、G 引言）通过**：25 个行间公式（equation 14、align 11）、178 个行内公式；label 12、eqref 28、pageref 1、cite 4、footnote 1。仅把 `\textrm{where}` 译为“其中”，`\emph{non-negative}` 的强调与“只能是……非负整数线性组合”的排他范围均保留。弱耦合极限、实/虚部发散与有限性、$\zeta_{\rm van}$、优选对偶标架、$\vartheta$ 所参数化的原像、halo 荷符号与反证方向均无错译。ch47:191 前称虚部解精确、后称实部解对 $t>t'_\ast$ 收敛（前文为 $t'$），以及 ch47:202、207 的 $Z_\gamma$ 与 $Z_{\gamma_{\rm h}}$ 不一致，均为源文既有疑点，译文照录，不记译者问题；其余如 $O(1/t))$ 多括号（43、173）、第 118 行 $\Re(a(\cdots)$ 少右括号也照录，交接所记与核对相符。

## 五、复核摘要

| 块 | 行间公式（源/译） | 行内公式（源/译，多重集） | label / eqref | 语义结论 |
|---|---:|---:|---:|---|
| ch43 | 34 / 34 | 97 / 97 | 9 / 10 | 通过 |
| ch44 | 15 / 15 | 68 / 68 | 17 / 28 | 通过；A-01～A-03 |
| ch45 | 30 / 30 | 96 / 96 | 13 / 15 | 通过 |
| ch46 | 23 / 23 | 66 / 66 | 6 / 16 | 内容通过；G-01 |
| ch47 | 25 / 25 | 178 / 178 | 12 / 28 | 通过；A-04～A-06 |

除上表外，`\ref`、`\pageref`、`\cite` 的键与出现顺序均一致；行内公式的次序差别仅来自中文语序调整，逐处核对后不改变运算对象、量词或因果方向。ch43、ch47 的公式内说明文字改动仅限 `\textrm` 内可译词；其余行间公式逐字一致。

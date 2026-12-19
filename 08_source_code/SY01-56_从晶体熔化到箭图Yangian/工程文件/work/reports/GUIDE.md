# 《从晶体熔化到箭图 Yangian》中文翻译组工作手册

## 任务与底本

- 英文原题：**Quiver Yangian from Crystal Melting**
- 作者：Wei Li, Masahito Yamazaki（作者姓名保留原文，不推定中文写法）
- 底本：arXiv:2003.08909v3（2022-02-21 修订；JHEP 11 (2020) 035）
- 目标：**完整、忠实地译成简体中文学术论文**，不是摘要、摘译或科普改写。
- 主控文件：`work/zh/QuiverYangianV3-minimal.tex`（只读参考，组员不要直接改）。
- 每位组员**只修改**分给自己的 `work/parts/zh/partNN.tex`。英文分块在 `work/parts/en/partNN.tex`，两份起稿逐行相同。不要修改英文原件、其他组员的文件、`source/` 或主控文件。

## 硬性规则

1. **全文翻译，不删节。** 正文、摘要、节标题、小节标题、图题（`\caption`）、脚注（`\footnote`）、致谢、附录中的自然语言都要译出。参考文献条目（由 `.bbl` 自动生成）不译；作者姓名、邮箱、`\label`、`\ref`、`\eqref`、`\cite` 的键名不译。
2. **保持 LaTeX 结构不变。** 不增删环境、花括号、行间公式、`\label`、`\cite`、`\ref`、`\eqref`、`\includegraphics`、分页/间距命令；不要重排公式或引用。允许为了中文语序在同一个句子内移动文字，但公式、引用命令应留在原来的逻辑位置，尽量不要跨句搬动。
3. **公式本体一字不改。** 包括上下标、符号、括号、`&`、`\\`、`\,`、`\quad` 等。唯一允许改动的公式内部文字，是 `\textrm{...}` / `\text{...}` / `\mbox{...}` 中明显给读者看的自然语言标签，例如 `\textrm{with}`、`\textrm{Initial:}`、`\textrm{\bf melting rule:}`；把这些英文词译成中文，保留外层命令与内部数学符号。`\mathrm{...}`、`\operatorname{...}`、`\boldsymbol` 内的算子名/符号（如 `Tr`、`sign`、`diag`）不要动。若拿不准，保留原样并在回报中列出。
4. **只译自然语言。** 不把技术名词硬译得难懂；必要的专名（Yangian、Calabi-Yau、BPS、Serre、Drinfeld、MacMahon、Hall、Young、Kähler、Jacobi 等）保留拉丁字母。普通词汇按下方术语表译出。首次出现且可能不熟悉的术语可用“中文（English）”形式，但不要每个词都加括注。
5. **中文风格。** 用简洁、准确、连贯的学术中文，以“我们”译 we；避免逐词硬译和机器翻译腔，但不得增加解释、评价或原文没有的论断。保留原文的逻辑限定（may、should、conjecture、in general、roughly speaking 等）。中文行文用全角标点（，。；：！？、“”），数学公式周围的标点服从公式和句子结构；英文并列、缩写、数学表达式仍用半角。中文引号用 “ ”，不要用 TeX 反引号。原文的破折号可用“——”。
6. **格式。** 输出 UTF-8（无 BOM）、LF 换行。一般不要新增 LaTeX 命令或自定义宏；需要强调时保留原有 `\emph`、`\textit`、`\textbf`，只改其文字。`\texorpdfstring{排版版}{书签纯文本版}` 的两个参数都要译（数学符号保持原样，书签参数中不要引入脆弱的数学命令）。不要改 `\%`、`\_`、`\&`、`\#` 等转义，也不要让中文紧邻的 `%` 意外注释掉源码。
7. **完整性自检。** 译完后通读一遍，检查：没有整句漏译；没有留下英文句子；所有 `\begin`/`\end` 成对；所有 `$` 成对；`\cite/\ref/\label/\includegraphics` 未丢失；中文没有破坏花括号或数学模式。

## 书名与前置部分

- 中文书名统一为：**从晶体熔化到箭图 Yangian**（`\title{从晶体熔化到箭图 Yangian}`）。
- 作者名保留原文；单位可译为“中国科学院理论物理研究所，北京 100190，中国”“东京大学 Kavli 宇宙物理与数学研究所（WPI），日本千叶县柏市 277-8583”；邮箱不变。
- 摘要里的 “BPS states” 译 “BPS 态”，“toric Calabi-Yau threefolds” 译 “环面 Calabi-Yau 三维簇”。

## 统一术语表（必须遵守）

### 几何、弦论与 BPS

| English | 中文 |
|---|---|
| BPS state / BPS degeneracy | BPS 态 / BPS 简并度 |
| toric Calabi-Yau threefold | 环面 Calabi-Yau 三维簇 |
| non-compact / compact | 非紧 / 紧致 |
| toric diagram | 环面图 |
| compact 4-cycle / holomorphic cycle | 紧致 4-闭链 / 全纯闭链 |
| D-brane / D0-, D2-, D4-brane / flavor brane | D-膜 / D0、D2、D4 膜 / 味膜 |
| BPS state counting | BPS 态计数 |
| BPS partition function | BPS 配分函数 |
| BPS wall crossing | BPS 穿墙 |
| chamber of moduli space | 模空间的室 |
| moduli space / vacuum moduli space | 模空间 / 真空模空间 |
| quiver quantum mechanics | 箭图量子力学 |
| topological vertex formalism | 拓扑顶点形式 |
| M-theory | M 理论 |
| generalized conifold / resolved conifold | 广义 conifold / 解奇 conifold（可保留 conifold 原词） |
| orbifold | 轨形 |
| Suspended Pinched Point (SPP) geometry | 悬挂夹点几何（Suspended Pinched Point，SPP） |
| Kähler moduli space | Kähler 模空间 |
| McKay quiver | McKay 箭图 |

### 箭图、晶体与组合

| English | 中文 |
|---|---|
| quiver / quiver diagram | 箭图 |
| vertex / arrow / edge | 顶点 / 箭头 / 边 |
| source / target | 起点 / 终点 |
| loop / closed loop / self-loop | 回路 / 闭合回路 / 自环 |
| chiral | 手征的 |
| periodic quiver | 周期箭图 |
| superpotential | 超势 |
| path algebra / Jacobian algebra | 路径代数 / Jacobian 代数 |
| relation / F-term relation (equation) | 关系 / F 项关系（方程） |
| gauge group / global symmetry / gauge symmetry | 规范群 / 整体对称性 / 规范对称性 |
| quiver gauge theory | 箭图规范理论 |
| vector multiplet / chiral multiplet | 矢量多重态 / 手征多重态 |
| bifundamental matter (field) | 双基本物质（场） |
| Seiberg duality / quiver mutation | Seiberg 对偶 / 箭图变异 |
| bipartite graph | 二部图 |
| dual graph | 对偶图 |
| brane tiling | 膜铺砌（brane tiling） |
| dimer (model) | 二聚体（模型） |
| perfect matching | 完美匹配 |
| reference matching | 参考匹配 |
| height function | 高度函数 |
| periodic region / fundamental region | 周期区域 / 基本区域 |
| torus / triangular lattice / hexagonal tiling | 环面 / 三角格点 / 六边形铺砌 |
| face / polygon | 面 / 多边形 |
| BPS crystal melting | BPS 晶体熔化 |
| crystal / crystal configuration | 晶体 / 晶体构型 |
| colored crystal / color | 有色晶体 / 颜色（色） |
| molten crystal | 熔融晶体 |
| melting rule | 熔化规则 |
| atom / box | 原子 / 方块 |
| plane partition / 2-colored plane partition | 平面分拆 / 双色平面分拆 |
| Young diagram | Young 图 |
| partition of an integer | 整数的分拆 |
| trivial asymptotics | 平凡渐近行为 |
| growth (of crystal) | （晶体的）生长 |
| corner / addable / removable | 角点 / 可添加的 / 可移除的 |
| MacMahon function / MacMahon module | MacMahon 函数 / MacMahon 模 |

### 代数、表示与本文构造

| English | 中文 |
|---|---|
| quiver Yangian / BPS quiver Yangian | 箭图 Yangian / BPS 箭图 Yangian |
| affine Yangian / rational Yangian | 仿射 Yangian / 有理 Yangian |
| universal enveloping algebra | 泛包络代数 |
| universal central term | 泛中心项 |
| central term / central element / center | 中心项 / 中心元 / 中心 |
| generator / defining relation | 生成元 / 定义关系 |
| Serre relation | Serre 关系 |
| grading / filtration / degree | 分次 / 滤过 / 次数（度） |
| Z_2-grading / Bose-Fermi statistics | Z_2 分次 / 玻色-费米统计 |
| bosonic / fermionic | 玻色的 / 费米的 |
| superalgebra / Lie superalgebra | 超代数 / 李超代数 |
| commutator / anti-commutator | 对易子 / 反对易子 |
| vacuum / vacuum module / vacuum representation | 真空 / 真空模 / 真空表示 |
| vacuum charge | 真空荷 |
| charge function / coordinate function | 荷函数 / 坐标函数 |
| Fock space / highest-weight | Fock 空间 / 最高权 |
| character / vacuum character | 特征标 / 真空特征标 |
| state / level / spin | 态 / 能级（level）/ 自旋 |
| creation operator / annihilation operator | 产生算符 / 湮灭算符 |
| OPE / operator product expansion | OPE / 算符乘积展开 |
| mode expansion / modes | 模式展开 / 模式 |
| ansatz / bootstrap | 拟设 / 自举 |
| spectral shift / gauge-symmetry shift | 谱移位 / 规范对称性移位 |
| parameter | 参数 |
| truncation / multiple truncations | 截断 / 多重截断 |
| ideal / quotient | 理想 / 商 |
| rational algebra | 有理代数 |
| vertex constraint / loop constraint | 顶点约束 / 回路约束 |
| Bethe subalgebra | Bethe 子代数 |
| bond factor / bonding | 键因子 / 成键 |
| adding-pole / removing-pole | 添加极点 / 移除极点 |
| pole / residue | 极点 / 留数 |
| numerator / denominator | 分子 / 分母 |
| sign factor | 符号因子 |
| framing | 框架（framing） |
| cohomological Hall algebra (CoHA) | 上同调 Hall 代数（CoHA） |
| Drinfeld double | Drinfeld 双 |
| NS sector / Ramond sector | NS 扇区 / Ramond 扇区 |
| W_{1+∞}-algebra / affine Weyl group | W_{1+∞} 代数 / 仿射 Weyl 群 |
| dual algebra / gluing construction | 对偶代数 / 粘合构造 |

## 常用句式

- “In this section we …” → “本节中，我们……”
- “Let us consider …” → “让我们考虑……”或“下面考虑……”（不要通篇用“让我们”）。
- “It is worth noting that …” → “值得注意的是，……”
- “In other words, …” → “换言之，……”
- “This is consistent with …” → “这与……一致。”
- “We leave … for future work.” → “我们把……留待未来研究。”
- “The rest of this paper is organized as follows.” → “本文其余部分安排如下。”
- “See … for an example / for a review.” → “例子见……/ 综述可参见……”。

## 回报要求

完成后向组长返回：译稿文件路径；大致字数/完成度；不确定的术语、公式标签或排版风险；是否完成逐段通读。不要在最终回报中粘贴整篇译文（直接写文件）。

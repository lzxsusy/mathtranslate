# 翻译工作须知：arXiv:2303.05538 *BPS States Meet Generalized Cohomology*

## 项目与成品题名

- 作者：Dmitry Galakhov（姓名保留拉丁字母；邮箱、单位地址中的地名可译）。
- 中文题名固定为：**BPS 态遇见广义上同调**（标题页第 325 行英文整句替换为这十个汉字；不要动该行前后的排版命令）。
- 目标：完整、忠实的简体中文学术译本，不是摘要或改写。
- 你只修改分工指定的 `work/zh/partNN.tex`；`work/en/partNN.tex` 是只读对照。不要碰别人的分块、prefix、suffix、工具、源文件，不要运行 git，不要改目录外文件。

## 硬规则

1. **逐行对齐。** 输入、输出行数必须完全相同；每条源行对应一条译分行。一行英文句子若跨数行，可把整句中文按原换行数分配到这些行，但每行的命令/公式归属与顺序不变。不要增删空行、注释行、环境或 `\item`。
2. **公式零改动。** `$...$`、`\[...\]`、`equation` 等数学环境中的符号、上下标、花括号、`\\`、`\,`、`\left/\right` 一律原样。数学模式里的自然语言标签是唯一例外：`\mbox{...}`、`\text{...}`、`\textrm{...}` 中明显给读者看的英文（如 `\mbox{Chern class}`、`\mbox{\it Does it exist?}`、`\mbox{equator}`、`\mbox{Field}`）应译成中文，但保留外层命令、`\it`、`\raisebox`、嵌套花括号等；算子名/名称（如 `\mathrm{Tr}`、`\operatorname{rk}`、`\mathrm{dim}`、`\mathrm{Ad}`、`\mathrm{Id}`、`\mathrm{GL}`、`\mathrm{BPS}`）不要译。拿不准是不是普通词时，宁可保留并报告。
3. **命令与键名零改动。** `\label`、`\ref`、`\eqref`、`\cite`、`\begin`、`\end`、`\section`、`\subsection`、`\emph`、`\textit`、`\textbf`、`\footnote`、`\item`、`\input`、`\bibliography` 等命令保持原样、原位置、原顺序、原次数。不要新增 LaTeX 命令（包括 `\textcolor`、`\textbf`、`\quad`），不要改注释（`%` 后的内容），不要动 `\begin{comment}...\end{comment}` 整块。
4. **只译自然语言。** 正文、标题页、摘要、节/小节标题、图题、脚注、列表、致谢、附录自然语言全译。作者姓名、邮箱、arXiv 编号、URL、引用键不译；单位名称翻译成通顺中文（可保留缩写 ITET、IITP、NRC、Kurchatov 等）。
5. **中文风格。** 简洁准确的物理/数学学术中文，用“我们”译 we；全角标点（，。；：！？“”（）——），中文与拉丁术语/公式之间可留一个半角空格。保留 may、should、can、conjecture、in general、roughly speaking 等语气；不添原文没有的解释或评价。原文笔误照实译并可回报，不静默改公式。
6. **公式内 `\mbox` 标签**可译，例如 `\mbox{Cohomological theory}` → `\mbox{上同调理论}`；`\mbox{\it Does it exist?}` → `\mbox{\it 它是否存在？}`；但 `\Box`、`\raisebox` 等纯符号/宏保持原样。
7. **不要翻译参考文献条目**（本刊由 `.bbl` 自动生成；你分块内一般没有，若出现 `\bibitem` 内容则不动）。

## 冻结术语

| English | 中文 |
|---|---|
| BPS state / BPS Hilbert space / BPS algebra | BPS 态 / BPS 希尔伯特空间 / BPS 代数 |
| generalized cohomology (theory), GCT | 广义上同调（论） |
| equivariant generalized cohomology | 等变广义上同调 |
| Dolbeault cohomology / K-theory / elliptic cohomology | Dolbeault 上同调 / K 理论 / 椭圆上同调 |
| cobordism / algebraic cobordism | 配边 / 代数配边 |
| generalized cohomological Hall algebra | 广义上同调 Hall 代数 |
| cohomological Hall algebra (CoHA) | 上同调 Hall 代数（CoHA） |
| supersymmetric quiver theory / quiver QFT | 超对称箭图理论 / 箭图量子场论 |
| effective supersymmetric quiver theory with 4 supercharges | 具有 4 个超荷的有效超对称箭图理论 |
| supercharge / R-charge / fermion number | 超荷 / R 荷 / 费米子数 |
| BPS instanton / instanton amplitude | BPS 瞬子 / 瞬子振幅 |
| interface defect / Berry connection / Berry phase | 界面缺陷 / Berry 联络 / Berry 相位 |
| Fourier–Mukai transform | Fourier–Mukai 变换 |
| quiver representation moduli space | 箭图表示模空间 |
| quiver Yangian / quiver BPS Yangian algebra | 箭图 Yangian / 箭图 BPS Yangian 代数 |
| toroidal / elliptic quiver Yangian | 环面 / 椭圆箭图 Yangian |
| toric Calabi–Yau threefold (CY3) | 环面 Calabi–Yau 三维簇（CY3） |
| one-loop determinant / generalized genus | 单圈行列式 / 广义亏格 |
| Higgs chiral supermultiplet | Higgs 手征超多重态 |
| vector multiplet / chiral multiplet | 矢量多重态 / 手征多重态 |
| rational/trigonometric/elliptic hierarchy | 有理/三角/椭圆层级 |
| formal group law / logarithm | 形式群律 / 对数 |
| Lazard ring / algebraic cobordism ring | Lazard 环 / 代数配边环 |
| Chern class | Chern 类 |
| equivariant localization / fixed point | 等变局部化 / 不动点 |
| tangent space / weight / Euler class / equivariant integral | 切空间 / 权 / Euler 类 / 等变积分 |
| Higgs branch / Coulomb branch | Higgs 分支 / 库仑分支 |
| Nakajima quiver variety / quiver variety | Nakajima 箭图簇 / 箭图簇 |
| D-brane / holomorphic cycle / coherent sheaf | D-膜 / 全纯闭链 / 凝聚层 |
| superpotential / F-term / D-term | 超势 / F 项 / D 项 |
| gauge group / global symmetry / gauge symmetry | 规范群 / 整体对称性 / 规范对称性 |
| dimensional reduction / compactification | 维数约化 / 紧化 |
| de Rham–Dolbeault equivariant differential | de Rham–Dolbeault 等变微分 |
| Witten index / Morse theory / Morse function | Witten 指标 / Morse 理论 / Morse 函数 |
| cohomology / homology / cocycle / coboundary | 上同调 / 同调 / 上闭链 / 上边缘 |
| cup product / Thom class / pushforward | 杯积 / Thom 类 / 前推 |
| classifying space / Borel equivariant cohomology | 分类空间 / Borel 等变上同调 |
| universal enveloping algebra / highest weight / Fock space | 泛包络代数 / 最高权 / Fock 空间 |
| wall-crossing / chamber / stability | 穿墙 / 室 / 稳定性 |
| partition function / character | 配分函数 / 特征标 |
| crystal / melting rule / molten crystal | 晶体 / 熔化规则 / 熔融晶体 |

未列术语按通行中文学术译法；首次出现且可能不熟的专名可写“中文（English）”，此后统一。不要把人名/理论名（BPS、Yangian、Hall、Nakajima、Hilbert、Euler、Chern、Dolbeault、Morse、Witten、Fourier–Mukai、Berry、Riemann、Calabi–Yau、Higgs、Coulomb、Fock、Lazard、Thom、Borel、de Rham）硬译成汉字。

## 自检与回报

完成后在 PowerShell 运行（把 `partNN` 换成自己的编号）：

```powershell
$env:PYTHONIOENCODING='utf-8'
& 'C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe' 'C:\Users\admin\Downloads\_series_work\tools\validate_parts.py' 2303.05538 partNN
```

目标输出 `PASS`（退出码 0）。它会检查行数、环境、标签/引用/命令次数、公式骨架、括号配平，以及每条含英文散文的源行是否已有汉字。若报错，只改自己的 `work/zh/partNN.tex` 直到通过。最后回报：文件路径、校验结果行、汉字数、术语疑点或原文笔误。正文不要粘贴进回报。

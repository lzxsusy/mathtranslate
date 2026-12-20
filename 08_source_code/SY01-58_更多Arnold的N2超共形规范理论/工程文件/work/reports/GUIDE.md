# 翻译工作须知：arXiv:1110.3826 *More Arnold's N=2 superconformal gauge theories*

## 项目与成品题名

- 作者：Michele Del Zotto（姓名保留拉丁字母；邮箱不译）。
- 中文题名固定为：**更多 Arnold 的 $\cn=2$ 超共形规范理论**。`\title{...}` 中只替换自然语言，保留 `$\cn=2$`。
- 目标：完整、忠实的简体中文学术译本，不是摘要或改写。
- 你只修改分工指定的 `work/zh/partNN.tex`；`work/en/partNN.tex` 是只读对照。不要碰别人的分块、prefix、suffix、工具、源文件，不要运行 git，不要改目录外文件。

## 硬规则

1. **逐行对齐。** 输入、输出行数必须完全相同。长句跨行时把整句中文按原换行数分配，不要合并/增加行；环境、空行、`\item` 位置不变。
2. **公式零改动。** `$...$`、`\[...\]`、`equation`/`align`/`eqnarray`/`xy`/`matrix` 等数学环境中的符号、上下标、花括号、`\\`、`\,`、`\left/\right`、`\ar@...` 图箭头一律原样。数学模式里的自然语言标签是唯一例外：`\text{...}`、`\textrm{...}`、`\mbox{...}` 中明显给读者看的英文应译成中文（保留外层命令和内部结构）；但算子名/缩写/名称（`\text{rk}`、`\textrm{tr}`、`\text{tr}`、`\text{dim}`、`\text{Ad}`、`\text{Id}`、`\text{rank}` 作算子时、`\mathrm`、`\operatorname` 内的名称）不要译。例如 `\text{ and }`→`\text{ 与 }`，`\text{simple factors of G}`→`\text{G 的简单因子}`，`\text{ if there is one arrow between }`→中文；拿不准就保留并报告。
3. **命令与键名零改动。** `\label`、`\ref`、`\eqref`、`\cite`、`\begin`、`\end`、`\section`、`\subsection`、`\emph`、`\textit`、`\textbf`、`\footnote`、`\item`、`\input`、`\institution`、`\authors`、`\date`、`\title` 等保持原样、原位置、原顺序、原次数。不要新增 LaTeX 命令，不改注释（`%` 后内容），不删已有 `%`。
4. **只译自然语言。** 正文、题名页、摘要、节/小节标题、表题、表头文字、脚注、列表、致谢、附录中的自然语言全译。作者姓名、邮箱、arXiv/文献引用键、`\bibitem` 条目不译。单位地址行可译成中文（保留 SISSA 等缩写）。`\date{October, 2011}` → `\date{2011 年 10 月}`。
5. **参考文献严格原样。** `\begin{thebibliography}...\end{thebibliography}` 内所有字符（包括换行与空行）不要改动；它落在 part05 后半，那里仍需逐行保留。
6. **中文风格。** 简洁准确的物理/数学学术中文，用“我们”译 we；全角标点（，。；：！？“”（）——），中文与拉丁术语/公式之间可留一个半角空格。保留 may、should、can、conjecture、roughly speaking 等语气；不添原文没有的解释或评价。原文笔误照实译并可回报，不静默改公式。
7. `\section*{Aknowledgments}` 原文拼写错误，标题照常译为 `\section*{致谢}`（保留星号、命令、拼写修正不算逻辑改动）。

## 冻结术语

| English | 中文 |
|---|---|
| N=2 superconformal gauge theory | N=2 超共形规范理论 |
| quasi-homogeneous / bimodal / unimodal singularity | 拟齐次 / 双模态 / 单模态奇点 |
| exceptional unimodal singularities | 例外单模态奇点 |
| simple singularity / direct sum of minimal ones | 简单奇点 / 极小奇点的直和 |
| Arnold's list / Arnold's strange duality list | Arnold 列表 / Arnold 奇异对偶表 |
| modality / completeness / non-completeness | 模态（modality）/ 完备性 / 非完备性 |
| Coxeter–Dynkin diagram / Milnor number | Coxeter–Dynkin 图 / Milnor 数 |
| deformation / discriminant | 形变 / 判别式 |
| chiral primary / conformal dimension | 手征主（算符）/ 共形维数 |
| thermodynamic Bethe ansatz (TBA) | 热力学 Bethe 拟设（TBA） |
| Y-system / Q-system / periodic Y-system | Y 系统 / Q 系统 / 周期 Y 系统 |
| TBA equations / functional relations | TBA 方程 / 函数关系 |
| BPS spectrum / BPS chamber / finite BPS chamber | BPS 谱 / BPS 室 / 有限 BPS 室 |
| strong coupling / weak coupling | 强耦合 / 弱耦合 |
| wall-crossing / 2d wall-crossing group | 穿墙 / 二维穿墙群 |
| quantum cluster algebra / cluster transformation | 量子丛代数 / 丛变换 |
| quantum mutation / mutation sequence | 量子变异 / 变异序列 |
| quantum monodromy | 量子单值变换 |
| BPS quiver / quiver with potential | BPS 箭图 / 带势箭图 |
| superpotential / F-term | 超势 / F 项 |
| stability condition / moduli space | 稳定性条件 / 模空间 |
| renormalization group (RG) flow | 重整化群（RG）流 |
| flavor charge / flavor symmetry | 味荷 / 味对称性 |
| gauge coupling / gauge group / global symmetry | 规范耦合 / 规范群 / 整体对称性 |
| vector multiplet / (half-)hypermultiplet | 矢量多重态 /（半）超多重态 |
| dimension vector | 维数向量 |
| sink / source / sink-sequence | 汇点 / 源点 / 汇点序列 |
| Coxeter element / Weyl group | Coxeter 元 / Weyl 群 |
| central charge / chiral ring / vanishing cycle | 中心荷 / 手征环 / 消失圈 |
| Seiberg–Witten curve / special Kähler geometry | Seiberg–Witten 曲线 / 特殊 Kähler 几何 |
| Picard–Lefschetz / Grothendieck residue | Picard–Lefschetz / Grothendieck 留数 |
| Seiberg duality / Argyres–Douglas | Seiberg 对偶 / Argyres–Douglas |
| hyperelliptic / elliptic / rational curve | 超椭圆 / 椭圆 / 有理曲线 |
| complete BPS spectrum / BPS index | 完备 BPS 谱 / BPS 指标 |
| protected / semiclassical / strongly coupled | 受保护的 / 半经典的 / 强耦合的 |
| matrix model / spectral curve | 矩阵模型 / 谱曲线 |

未列术语按通行中文学术译法；首次出现且可能不熟的专名可写“中文（English）”，此后统一。人名/理论名保留拉丁字母（Arnold、Coxeter、Dynkin、Milnor、Bethe、Weyl、Seiberg、Witten、Kähler、Picard、Lefschetz、Grothendieck、Argyres、Douglas、Gabrielov、Ebeling、Ginzburg、Landau、Ginzburg–Landau 等）。箭图上“mutation”统一“变异”（不要写“突变”）。

## 自检与回报

完成后在 PowerShell 运行（把 `partNN` 换成自己的编号）：

```powershell
$env:PYTHONIOENCODING='utf-8'
& 'C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe' 'C:\Users\admin\Downloads\_series_work\tools\validate_parts.py' 1110.3826 partNN
```

目标输出 `PASS`（退出码 0）。它会检查行数、环境、标签/引用/命令次数、公式骨架、括号配平，以及每条含英文散文的源行是否已有汉字。若报错，只改自己的 `work/zh/partNN.tex` 直到通过。最后回报：文件路径、校验结果行、汉字数、术语疑点或原文笔误。正文不要粘贴进回报。

# SY22-02 分块翻译规则（每个译手开译前必读）

工程根：`D:\数译发布\gitee_shuyi\08_source_code\SY22-02_Darboux坐标YangYang泛函与规范场论`
底本：N. Nekrasov, A. Rosly, S. Shatashvili, *Darboux coordinates, Yang-Yang functional, and gauge theory*,
arXiv:1103.3919v2，26 页（原书页 = PDF 页）。

## 0. 你要动的东西（只有这一个文件）

- 原文块：`工程文件/work/src_chunks/chNN_src.tex`
- 你的产出：`源码/chunks/chNN.tex`（UTF-8，无 BOM，换行 LF）
- 参考：`工程文件/work/contracts/chNN.md`（本块接口，已审）、`工程文件/work/glossary.tsv`（术语冻结表）、
  `工程文件/work/definitions.tsv`、`工程文件/work/通读笔记.md`
- **不要改** `源码/main.tex`、`源码/refs.tex`、`源码/figures/`、`工程文件/work/` 下的任何文件
  （包括 glossary.tsv、contracts、chunks.json、通读笔记）。**不要运行任何 git 命令。**

## 1. 数学零改动（最高优先级，违反即返工）

下面这些东西**一个字符都不许改、不许移动、不许合并、不许拆分**：

1. 所有 `$...$`、`$$...$$`、`\[...\]` 行内/行间公式的内容；
2. 所有 `\begin{equation}`、`equation`、`multline`、`multline*`、`split`、`matrix`、`array`、`align`、
   `eqnarray`、`figure` 等环境的**内容、顺序、嵌套**；
3. 所有 `\label{...}`、`\ref{...}`、`\eqref{...}`、`\cite{...}`、`\bibitem`（正文里没有 bibitem）；
4. 所有 `\includegraphics[...]{...}` 的文件名与选项；图内的英文（图是 PDF 位图）不用管、也改不了；
5. 一切自定义宏：`{\CalN}`、`{\CalM}`、`{\p}`、`{\al}`、`{\be}`、`{\gm}`、`{\n}`、`{\m}`、`{\ve}`、`{\bR}`、
   `{\bf g}`、`{\sl L}`、`\CalV`、`\CalH`、`\CalY`、`\CalZ`、`\CalW`、`\CalS`、`\CalO`、`\CalC`、`\CalU` 等。

**唯一允许动手的地方**：英文的人话（正文句子、节标题文字、`\caption{}` 里的文字、
`\emph{}`/`\it`/`\sl`/`\em`/`\bf` 包着的人话、`\noindent` 后面的句子）。

- 节标题：`\section{Introduction}` → `\section{引言}`（保留命令，只换花括号里的字）。
  标题里的 `$...$` 原样保留，例：`\subsection{The $\Omega$-background}` → `\subsection{$\Omega$-背景}`。
- `\caption{The genus $0$ edges}` → `\caption{亏格 $0$ 的边}`。
- `\emph{...}`、`{\em ...}`、`{\it ...}`、`{\sl ...}` 里若是人话（如 `{\sl or}`、`{\it holomorphic part}`）：
  人话部分译成中文，**但保留命令本身**。`{\sl or}` 这种缩写按块契约的规定处理（见 ch08 契约）。
- 汉字之间**不得**出现半角 `, ; : ! ?`，一律用全角 `，；：！？`。中文与 `$...$`、英文字母之间不加空格
  （术语如 `Hitchin 系统`、`Yang–Yang 泛函`、`$\Omega$-形变` 的人名/字母与汉字之间保留一个半角空格，
  与 glossary.tsv 写法一致）。
- 引号：中文里用全角 `“”`、`‘’`；不要用 `"`。

## 2. 译注（每块 2–3 条，不多不少）

- 用 `\zhnote{...}`，紧贴它所解释的那个词/句之后（不要在段首、不要在公式内部）。
- 每条必须带来源标记：
  - 有出处：`[来源：原文 §1.4 p4；…]`（可以引原文节号页码，也可以引原文所引文献 `\cite{...}`）；
  - 只是译者的提示：`[译者按：…]`。
- 只写三类内容：易错预警（符号/指标/约定）、"显然"处被跳过的论证、一两句背景直觉。
  禁止"这很重要""值得注意"这类空话。每条 1–3 句，短。
- 译注里可以用 `$...$`，但花括号必须配对；能不写公式就不写。
- 全文不得出现 `TODO`、`FIXME`、`待补`、`待核`、`XXX`、`???` 这些字样。

## 3. 术语（照 glossary.tsv 用，不得另造）

必须用的译法（摘要）：

| 英文 | 中文 |
|---|---|
| Darboux coordinates | Darboux 坐标 |
| Yang-Yang functional/function | Yang–Yang 泛函 |
| Bethe ansatz | Bethe 拟设 |
| quasimomentum | 准动量 |
| gauge theory | 规范理论 |
| twisted superpotential | 扭转超势 |
| effective twisted superpotential | 有效扭转超势 |
| Ω-deformation / Ω-background | $\Omega$-形变 / $\Omega$-背景 |
| flat connection | 平坦联络 |
| local system | 局部系统 |
| moduli space | 模空间 |
| puncture | 穿刺点（n-punctured = 带 $n$ 个穿刺点的） |
| conjugacy class | 共轭类 |
| monodromy | 单值 |
| holonomy | 和乐 |
| pant decomposition | 裤子分解 |
| trivalent graph | 三价图 |
| internal edge / tail | 内边 / 尾 |
| genus 0 edge / genus 1 edge | 亏格 0 边 / 亏格 1 边 |
| generating function | 生成函数 |
| canonical transformation | 典范变换 |
| Hamiltonian flow | 哈密顿流 |
| bending | 弯折 |
| symplectic form | 辛形式 |
| Poisson bracket | 泊松括号 |
| Lagrangian submanifold | 拉格朗日子流形 |
| coisotropic | 余迷向 |
| brane / D-brane / cc-brane | 膜 / D-膜 / cc-膜 |
| oper / variety of opers / brane of opers | oper / oper 簇 / oper 膜 |
| accessory parameters | 附加参数 |
| projective connection | 射影联络 |
| regular singularity | 正则奇点 |
| hypergeometric oper | 超几何 oper |
| Beltrami differential | Beltrami 微分 |
| transition matrix | 转移矩阵 |
| double point / pinched handle | 二重点 / 捏缩把手 |
| Schläfli formula | Schläfli 公式 |
| dilogarithm | 二对数 |
| tetrahedron / dihedral angle | 四面体 / 二面角 |
| Gram matrix | Gram 矩阵 |
| coorientation | 余定向 |
| affine Weyl group | 仿射 Weyl 群 |
| conformal block | 共形块 |
| space of states | 状态空间 |
| separation of variables | 变量分离 |
| twisted mass | 扭转质量 |
| supersymmetric vacuum | 超对称真空 |
| topological twist | 拓扑扭转 |
| hyperkähler | 超凯勒 |
| partition function | 配分函数 |
| instanton | 瞬子 |
| spectrum | 谱 |
| eigenstate | 本征态 |
| quasiclassical | 半经典 |
| deformation quantization | 形变量子化 |

人名（Nekrasov、Rosly、Shatashvili、Hitchin、Gaiotto、Seiberg、Witten、Goldman、Fenchel–Nielsen、
Sklyanin、Gaudin、Liouville、Toda、Beilinson–Drinfeld、Fock–Goncharov、Ruijsenaars–Schneider 等）
**保留原文**，不加音译。

## 4. 文风

- 中文书面语，一句一个逻辑重心；禁止"被……所……""进行……的讨论""对于……而言""使得……得以……"。
- 一句不超过 60–70 汉字（公式列举句可放宽）。连续三个"的"要拆。
- 主动句为主；不要逐词硬译，要读得懂。原文的"我们""本文"照译。
- 原文的错误拼写（如 `abandonded`、`disctinct`、`variery`、`Univeristy`）按其本意译，不另加注；
  人名拼写 `Rujsenaars` 只在 ch04 按契约加一条译注。

## 5. 自检（必须跑到 PASS 才交）

在仓库根 `D:\数译发布\gitee_shuyi` 下运行（注意 PYTHONIOENCODING）：

```
cd "D:/数译发布/gitee_shuyi/08_source_code/SY22-02_Darboux坐标YangYang泛函与规范场论"
PYTHONIOENCODING=utf-8 python 工程文件/work/tools_checkchunks.py chNN
```

它会逐项比对：环境数、`\label` 序列、`\ref/\eqref/\cite` 多重集、行间公式条数、
**行内 `$...$` 片段多重集是否与原文一一对应**、章节命令数、数学环境里有没有汉字、
汉字间半角标点、`\zhnote` 条数与来源标记、残留标记。

**反复改到你这一块显示 `PASS` 为止**。若某项报"行内数学片段多重集不一致"，
说明你改动/合并/遗漏了某个 `$...$`，回到原文逐个核对，不要靠加空公式凑数。

## 6. 交活时报告（简短）

1. 汉字数与译注条数（checker 会打印）；
2. checker 的最后一行；
3. 你在本块遇到的、需要 Lead 知道的术语/记号判断（最多 3 条）；
4. 确认：只改了 `源码/chunks/chNN.tex`，没跑 git，没碰其它文件。

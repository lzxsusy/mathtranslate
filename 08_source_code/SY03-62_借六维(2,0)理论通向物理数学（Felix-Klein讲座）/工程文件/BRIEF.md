# 翻译与译注工作规范（BRIEF）

> 本文件是本项目所有译者的唯一规范。开始工作前必须完整读一遍；与主控（Lead）的其他口头说明冲突时，以本文件为准。

## 0. 项目概况

- 底本：Gregory W. Moore, *Lecture Notes for Felix Klein Lectures*（Hausdorff 数学研究所，波恩，2012 年 10 月 1–11 日），210 页 PDF。
- 体例：讲义体（幻灯片式条目 + 正文段落夹杂），含大量编号公式、65 幅图、作者页边注（原文以 ♣ 标记）。
- 目标：产出**中文、结构化、公式无损、带学术审校批注**的 LaTeX 源码，由 Lead 合并成 `main.tex` 并编译成 PDF。
- 你的身份：理论物理（QFT/弦论/数学物理）方向的资深译者。要求：语义级翻译、术语地道、公式逐符号核对、批注有真内容。**禁止机翻腔，禁止为凑数写空话批注。**

## 1. 材料在哪

工作目录：`C:\Users\admin\Documents\deepseek-harness\default-workspace`

| 路径 | 内容 |
|---|---|
| `work/pages/pNNN.png` | 逐页渲染图（150 dpi，**权威依据**：公式符号必须以此为准） |
| `work/text/pNNN.txt` | 逐页文字层（仅供定位与读普通英文；**数学符号不可靠**，上下标、希腊字母、运算符常被抽错） |
| `work/figures/figNN.png` | 已从原文裁出的图（NN = 原文图号） |
| `work/figures/figs.json` | 图号 → 页码 → 文件 → 原文题注 |
| `work/chunks/chunk_NN.md` | **你负责的片段的指令**（页码、起始状态、需插入的图） |
| `felixklein_zh/sections/chunk_NN.tex` | **你唯一要写的文件** |

PDF 页号 = 原文印刷页号 + 1。例如 PDF p19 页脚印的是“– 18 –”。

## 2. 怎么干活（顺序不能乱）

1. 读你的 `work/chunks/chunk_NN.md`，确认页码与起始状态。
2. 逐页读 `work/text/pNNN.txt` 了解内容，然后**逐页看 `work/pages/pNNN.png`**（read_image）。含公式的页必须看；纯文字页也要扫一眼确认没有遗漏的图/公式/边注。
3. 按下面规范写成 `felixklein_zh/sections/chunk_NN.tex`。
4. 自检（第 10 节），修正后回报 Lead（第 11 节）。

**严禁**：改动别人的 `chunk_*.tex`、改 `main.tex`、跑 `xelatex`（Lead 统一编译；并行编译会互相覆盖）。

## 3. 输出文件规则

- 只写**片段**：不要 `\documentclass`、`\begin{document}`、`\usepackage`、`\title`、`\begin{titlepage}`。
- 不要写 `\tableofcontents`、`\appendix`（附录由 Lead 在合并时给）；`\section`/`\subsection`/`\subsubsection` 层级按原文，编号**自动生成**，你不写编号。
- 不要 `\label`/`\ref`/`\eqref`/`\cite`：正文引用一律手写纯文本“式 (6.27)”“图 12”“文献 [91]”。
- 不要 `\newcommand`（preamble 已有常用宏，见第 8 节）。不要用 `unicode-math` 专属命令。
- 中文标点：句号“。”、逗号“，”、顿号“、”、引号““””、破折号“——”；数学环境内用英文标点。中英文间不加空格（ctex 处理）。
- 文件编码 UTF-8，用 write 工具写入。

## 4. 翻译标准

- 术语以国内理论物理界通行译法为准（规范场论、和乐、反常、模空间、瞬子、幂零轨道……见第 8 节术语表）。首次出现的非常规译名，用批注给出英文原词。
- **语义级**翻译：长句可拆，逻辑连接词补足，但**不得增删物理内容**，不得“顺着意思补想象”。原文含糊处照译并加批注。
- 保留原文的所有条目编号、层次、强调（`\textbf{}`/`\emph{}`）、文献引用编号 `[91, 94]`。
- 专有名词、人名、模型名、文献标题保留英文（如 Witten、Gaiotto、M5-brane、Hitchin 系统、Fock–Goncharov 坐标）。
- 原文明显的拼写/公式笔误：正文按原文（或直接给正确形式并注明），**必须**用 `% [Tutor Note: ...]` 指出原文错在哪。
- 原文中作者未写完的占位符（如 `§????`、`GO BACK TO FIG * AND FILL IN...`、`♣Say more...♣`）如实保留语义并加批注说明这是作者未完成稿的痕迹。

## 5. 公式规范（最要紧）

- **每个编号公式都必须用 `\tag{}` 复现原编号**，编号与原文逐一对应、不跳号、不重排：

```latex
\begin{equation}
    \varphi(z) \sim \frac{\tilde\rho(\sigma^+)}{z}\,\dd z + \cdots
    \tag{6.27}
\end{equation}
```

- 多行对齐用 `align`，每行一个编号就每行 `\tag{}`；只有末行编号的，前面用 `\notag`：

```latex
\begin{align}
    F + R^2[\varphi, \bar\varphi] &= 0, \\
    \bar\partial_A \varphi &:= \dd\bar z\,\bigl(\partial_{\bar z}\varphi + [A_{\bar z}, \varphi]\bigr) = 0. \tag{11.7}
\end{align}
```

- 无编号的行间公式用 `\[ ... \]`。行内公式用 `$...$`。
- 上下标、希腊字母、花体（`\mathcal{N}=2`）、粗体矢量（`\mathbf{x}`）、`\mathfrak{g}` 等**必须逐符号核对页面图**；文字层里 `ω` 常被抽成 `f`、`≃` 抽成 `∼`、下标错位，一律不可照抄。
- 微分用 `\dd`（`\dd z`、`\dd^4x`），Hodge 星用 `\star`，外积 `\wedge`，全同 `\simeq`，弱同构 `\cong`，定义用 `:=`。
- 对易子/反对易子用 `[A,B]`、`\{A,B\}`；不要用 `\left[` 包普通括号造成排版过大——只在需要缩放时用 `\left(...\right)`。
- 原文用 `(1,1)`、`(2,0)` 表示超对称数：写 `(2,0)` 即可；`N=2` 写 `\N=2`（preamble 已定义 `\N=\mathcal{N}`）。
- 若同一页图片里有**以图片形式嵌入的公式/文字**（整段彩色公式截图，文字层没有该内容），必须照图转录成 LaTeX 并翻译，不要漏译、不要当插图处理。

## 6. 图（Figure）规范

- 只插入 `work/figures/figs.json` 里存在的图；文件为 `figures/figNN.png`（NN 为原文图号）。
- 位置：插在原文图所在的相应段落处（图题紧接图上方/下方的说明文字之后均可，取可读性最好处）。
- 格式（`\caption*` 不编号，图号写在题注里，确保与原文图号一致）：

```latex
\begin{figure}[H]
    \centering
    \includegraphics[width=0.72\textwidth]{figures/fig05.png}
    \caption*{图 5：面缺陷与 4(5)D SYM 边界条件中 Gaiotto–Witten 理论的关系，以及 S-对偶。（原文 p.87）}
\end{figure}
```

- 图题必须译成准确中文，保留原文题注的全部信息量；末尾标注（原文 p.N）。
- 宽图（原图很宽）用 `width=0.95\textwidth`；高图用 `width=0.55\textwidth` 或 `height=0.42\textheight,keepaspectratio`。可自行判断，能看清为准。
- 若某页的“图片”其实是文字/公式截图（通常是彩色、含整段句子、且本页没有 `Figure N:` 题注），**不要当图插入**，照第 5 条转录为正文与公式。
- 图在正文中的引用（“如图 12 所示”）照原文译，图号不变。

## 7. 每节重点（keypoints）

- **只有**当你的片段里出现 `\section` 起点时，才在该 `\section{...}` 之后、正文之前插入：

```latex
\begin{keypoints}
    \item \textbf{物理图像：}……
    \item \textbf{数学工具：}……（方程/定理/构造）
    \item \textbf{关键结论：}……
\end{keypoints}
```

- 3–5 条，每条一两行，必须是**提炼**（该讲要解决什么问题、用什么工具、得到什么结论），不是复述。
- 片段不含 `\section` 起点时**不要**写 keypoints（同一节的 keypoints 只写一次，由该节起点的负责者写）。

## 8. 批注（Tutor Note）与术语

格式固定为 LaTeX 注释行（编译不显示，供教授在源码中查阅），紧贴被批注内容之前/之后：

```latex
% [Tutor Note: 此处由 (4.12) 到 (4.13) 用到了 $\Gamma$ 格的基变换，若按原文的 $\langle\gamma_1,\gamma_2\rangle$ 约定，符号应多出一个负号；核对时请注意本文的辛形式约定为 $\omega(\gamma,\gamma')=-\langle\gamma,\gamma'\rangle$。]
```

四类内容：
1. **易错预警**：指标缩并、上下标、张量升降、符号约定（辛形式、$\epsilon$ 约定、度规号差）、遗漏边界项/全导数、分部积分丢项处。批注要具体到公式号。
2. **含糊点拨**：作者写“It is obvious/One can show/It is easy to see/显然”而跳过证明处，指出其省略的核心逻辑（用了什么定理、哪篇文献、哪一步泛函分析/代数几何），并给可查文献编号。
3. **原文笔误**：印刷错误的公式/文字，如实指出并给正确形式。
4. **术语说明**：非常规译名首次出现时给英文原词。

密度：**每 2 页至少 1 条**，每片段的 `\section` 至少 3 条；宁可少而准，不要凑数。批注中公式要用 `$...$`。

**术语表（统一译法，必须遵守）**：

| English | 中文 | English | 中文 |
|---|---|---|---|
| gauge theory | 规范场论 | BPS state | BPS 态 |
| holonomy | 和乐 | wall-crossing | 墙穿越 |
| anomaly | 反常 | marginal stability | 边缘稳定 |
| moduli space | 模空间 | central charge | 中心荷 |
| superconformal algebra | 超共形代数 | spectrum generator | 谱生成元 |
| super-Poincaré algebra | 超庞加莱代数 | spectral network | 谱网络 |
| R-symmetry | R 对称性 | string web | 弦网 |
| half-hypermultiplet | 半超多重态 | S-wall | S-墙 |
| hypermultiplet | 超多重态 | branch point | 支点 |
| vector multiplet | 矢量多重态 | WKB path | WKB 路径 |
| tensormultiplet | 张量多重态 | soliton | 孤子 |
| surface defect | 面缺陷 | line defect | 线缺陷 |
| framed BPS state | 框架 BPS 态 | nilpotent orbit | 幂零轨道 |
| Hitchin system | Hitchin 系统 | Higgs bundle | Higgs 丛 |
| local system | 局部系统 | flat connection | 平坦联络 |
| nonabelianization | 非阿贝尔化 | ideal triangulation | 理想三角剖分 |
| Darboux coordinates | Darboux 坐标 | hyperkähler | 超凯勒 |
| twistor | 扭量 | semi-flat | 半平坦 |
| instanton | 瞬子 | bordism category | 配边范畴 |
| extended QFT | 扩展量子场论 | differential cohomology | 微分上同调 |
| Heisenberg group | 海森堡群 | symplectic form | 辛形式 |
| Lagrangian submanifold | 拉格朗日子流形 | complex structure | 复结构 |
| Kähler metric | 凯勒度规 | categorification | 范畴化 |
| knot homology | 纽结同调 | Landau–Ginzburg | 朗道–金兹堡 |
| Donaldson–Thomas invariant | DT 不变量 | BPS index | BPS 指数 |
| protected spin character | 受保护自旋特征标 | quiver | 箭图 |
| Gaiotto gluing | Gaiotto 粘合 | thermodynamic Bethe ansatz (TBA) | 热力学 Bethe 拟设 |
| wall-crossing formula (WCF) | 墙穿越公式 | Kontsevich–Soibelman (KS) | Kontsevich–Soibelman（KS） |
| class S | S-类（理论） | Argyres–Douglas (AD) | Argyres–Douglas（AD） |
| Seiberg–Witten | Seiberg–Witten | Coulomb branch | Coulomb 分支 |
| Higgs branch | Higgs 分支 | Seiberg duality | Seiberg 对偶 |
| little string theory | 小弦理论 | M5-brane | M5-膜 |

preamble 已定义（可直接用）：`\R \C \Z \dd \ee \ii \Tr \tr \Re \Im \sgn \diag \id \SU \SO \U \SL \GL \N \Hh \Mm \Oo \Aa \Bb \Cc \Dd \Ee \Ff \Gg \Ii \Jj \Kk \Ll \Pp \Qq \Ss \Tt \Uu \Vv \Ww \Xx \Yy \Zz \fg \fh \fsl \fso \fsu \fsp`。

## 9. 特殊片段

- 含 **§20 Categoriﬁcation、附录 A、附录 B、致谢、参考文献** 的片段：§20 与附录照常翻译；附录 A、B 在原文只有标题和一句备忘（如 “Use pedagogical discussion from GGI lecture notes”），照译并批注说明原文未展开。参考文献列表：标题译为“参考文献”，条目**保留英文原样**逐条排版（每条以 `\noindent [n] ... \par` 起头，条目间 `\vspace{2pt}`）。
- 含**作者边注**（页边小字，常带 ♣）的页：译为脚注 `\footnote{【作者边注】……}`，插在对应正文之后。

## 10. 自检清单（写完逐条过）

- [ ] 覆盖你负责页面的**全部**正文：无整段漏译、无擅自合并。
- [ ] 所有编号公式都有 `\tag{}`，编号与原文完全一致（对照页面图逐个核）。
- [ ] 希腊字母/上下标/花体/粗体与页面图一致；`\left`/`\right` 配对；花括号平衡。
- [ ] 无残留英文整句（人名、术语、模型名、文献除外）。
- [ ] 该插的图都插了，图号与 `figures/figNN.png` 对应，图题是中文且有（原文 p.N）。
- [ ] 若含 `\section` 起点，有 keypoints。
- [ ] 批注数量达标、内容具体（带公式号/页号），无空话。
- [ ] 没有 `\documentclass`/`\usepackage`/`\begin{document}`/`\label`/`\ref`/`\cite`/`\newcommand`。
- [ ] 文件能不看原文也读懂：条目编号、层次正确。

## 11. 回报格式

每完成一个片段，用 send_message 向 lead 报告（一条消息，简短）：

```
chunk 07 完成（p50–p56，原文 p49–55）
- 公式：编号公式 23 个（(5.1)–(5.23) 全）
- 图：图 4（p54）已插入；图 5 在下一片段
- 批注：6 条（易错 3、含糊 2、笔误 1）
- 存疑：原文 p.52 式 (5.13) 指标 $i,j$ 与 (5.14) 不一致，已批注，未改原文
- 生词/新术语：differential cohomology → 微分上同调（已按表）
```

若某页出现**无法辨认的模糊公式/乱码**：不要猜，停下并在回报中写明“p.NN 无法辨认：……”，同时在 tex 中用 `% [Tutor Note: 原文此处扫描不清，待核]` 占位并给出最可能的读法。

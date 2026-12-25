# SY22-116 文体与体例（STYLE_GUIDE）

> 继承 `04_playbook/01_数学文献翻译纪律.md`、`17_仓库理念与上传规范.md` 与《P2022 自动推进任务书》；本篇差异以本文件为准。
> 底本：Cumrun Vafa, Edward Witten, *A Strong Coupling Test of S-Duality*, arXiv:hep-th/9408074v2，1994-09-01 修订，100 页（PDF 物理页 1–100；印刷页码 p1 无号，正文 p2 起印刷页从 1 起，即印刷页 = PDF 页 − 1；参考文献在 PDF p98–100）。

## 一、唯一底本与源

- `source/main.pdf`（100 页）与 `arxiv_src/Vafa-Witten_9408074.tex`（原稿 4,813 行，旧式 harvmac）为 L4，不入库。
- **译手只以 `工程文件/work/src_chunks/chNN_src.tex` 为原文底本**。这是 `tools_split.py` 对原稿的显示层／引用层等价规范化：`\eqn\label{...}`→`equation`+`\label`；`\eqalign/\pmatrix/\matrix`→`aligned/pmatrix/matrix`；`\foot{...}`→`\footnote{...}`；`\newsec/\subsec`→`\section/\subsection`；`\nref/\ref` 文献与 `\refs{...}`→`\cite{...}`；裸公式标签→`\eqref`；重复键按出现次序加后缀（`defk/defk2`、`hphi/hphi2`、`longo/longo2`、`zeq/zeq2`、`switten/switten2`），裸用法按“此前最近定义”解析。**数学 token 未改**。
- 核对公式/文字有疑问时看 `工程文件/work/pages/pNNN.txt`（pdftotext -layout）或 `pages_png/p-NNN.png`（150 dpi 原页图）；文本层公式不可靠，以页图与源为准。页码一律写 **PDF 物理页**。

## 二、标题冻结（必须按此译，不得改写层级）

`\section`／`\subsection` 的数量、层级、位置照 `src_chunks`；标题文字按下表（保留 LaTeX 数学）：

| 原题 | 冻结中译 |
|---|---|
| 1 Introduction | `\section{引言}` |
| 2 Twistings of Supersymmetric Yang-Mills Theory | `\section{超对称 Yang–Mills 理论的扭曲}` |
| 2.1 The Euler Class | `\subsection{Euler 类}` |
| 2.2 Counting Solutions Of An Equation | `\subsection{计数方程的解}` |
| 2.3 Gauge Invariance | `\subsection{规范不变性}` |
| 2.4 Gauge Theories In Four Dimensions | `\subsection{四维规范理论}` |
| 2.5 Singularities Of Instanton Moduli Space | `\subsection{瞬子模空间的奇点}` |
| 2.6 Self-Conjugacy | `\subsection{自共轭}` |
| 3 Predictions of Strong-Weak duality | `\section{强弱对偶的预言}` |
| 3.1 Fractional Instanton Numbers | `\subsection{分数瞬子数}` |
| 3.2 The Group And The Dual Group | `\subsection{群与对偶群}` |
| 3.3 Sharpening the $S$-duality Conjecture | `\subsection{精确化 S-对偶猜想}` |
| 4 Testing the Predictions of $S$-duality | `\section{检验 S-对偶的预言}` |
| 4.1 $N=4$ Yang-Mills on $K3$ | `\subsection{$N=4$ Yang–Mills 理论在 $K3$ 上}` |
| 4.2 ${\bf CP}^2$ | `\subsection{${\bf CP}^2$}` |
| 4.3 Blow Ups | `\subsection{爆破}` |
| 4.4 ALE Spaces | `\subsection{ALE 空间}` |
| 5 Computation By Physical Methods | `\section{用物理方法计算}` |
| 5.1 Reduction To $N=1$ | `\subsection{化约到 $N=1$}` |
| 5.2 Partition Functions Of Some Simple Theories | `\subsection{若干简单理论的配分函数}` |
| 5.3 Partition Function On A Hyper-K\"ahler Manifold | `\subsection{超凯勒流形上的配分函数}` |
| 5.4 Effects Of Twisting | `\subsection{扭曲的效果}` |
| 5.5 The Formula | `\subsection{公式}` |
| 6 Connections with RCFTs and Strings | `\section{与有理共形场论及弦论的联系}` |

原稿中作为小标题的独立 `{\it ...}` 行保持 `{\it ...}` 形式（或 `\textit{...}`），译法建议：Relation To String Theory=与弦论的关系；Testing $S$-duality For Strong Coupling=强耦合下的 S-对偶检验；Generalization To $N=4$=推广到 $N=4$；The General Story=一般情形；Euler Characteristic Of Moduli Space=模空间的欧拉示性数；The Vanishing Theorem=消失定理；Comparison To $N=4$=与 $N=4$ 的比较；Vanishing Theorems On K\"ahler Manifolds=Kähler 流形上的消失定理；More General K\"ahler Manifolds=更一般的 Kähler 流形；Generalization To $SU(N)$=推广到 $SU(N)$；The Third Cusp=第三尖点；An Interesting Self-Dual Group=一个有趣的自对偶群；Analogy With Rational Conformal Field Theory=与有理共形场论的类比；Verification Of Modular Behavior=模性质的验证；$SO(3)$ Bundles On $K3$=$K3$ 上的 $SO(3)$ 丛；Euler Characteristic Of A Symmetric Product=对称积的欧拉示性数；Instantons On $K3$=$K3$ 上的瞬子；Holomorphic Anomaly?=全纯反常？；Quantum Vacua=量子真空；The Trivial Embedding=平凡嵌入；The Non-trivial Embeddings=非平凡嵌入；The General Structure=一般结构；Disconnected Canonical Divisor=不连通的典范除子；Stringy Spectrum?=弦论谱？；Acknowledgments=致谢。普通斜体强调词（如 field theoretic、single、all、without signs）按句意正常译。

## 三、数学与结构硬规则（机检按 token 比对）

1. **数学零改动**：所有 `$...$`、`equation` 环境体、`$$...$$`、`\begin{aligned}/pmatrix` 体，逐 token 照 `src_chunks`。上下标、`\over`、`\left/\right`、`\Tr`、`\mit`（规范源已作 `\mathit{eff}`）、`{\bf Z}`、`{\rm ...}`、`\widehat/\widetilde/\bar` 等一律照抄，**包括数学环境里的英文词**（如 `{\rm const.}`、`{\rm mod}`、`\text{...}`、`{\rm trivial\ type}`）也不译。可重新换行/缩进、把连续空格并一，不得改 token、不得把行内改行间或反之。
2. **环境、标签、引用原样**：`\label{...}`、`\eqref{...}`、`\cite{...}` 的键与数量照 `src_chunks`（重复键已加后缀，照抄即可）；`\begin{equation}`/`\end{equation}`、`\begin{aligned}` 等计数一致。`\cite` 的逗号顺序也不改。
3. **脚注**：原文每条 `\footnote{...}` 必须译成中文并留在原位置（`\footnote{译文}`）；脚注内的数学、`\cite`、`\label`/`\eqref` 照源。**不得新增脚注**。
4. **不新增蓝色译注**：本阶段译手不写 `\zhnote`（Lead 若需会统一在验收时加）。有疑问写进 handoff，不写进正文、不写 TODO/待核/???。
5. **不改结构**：`\section/\subsection` 条数和层级照源；不增删段落；不合并段落；不自行增小节标题或定理环境。原文段落间空行保留（公式环境内不能有空行）。原稿的 `--` 在中文里按语义作破折号「——」或省略，英文引号改中文全角引号。
6. 正常 LaTeX 可用：保留 `{\bf ...}`、`{\rm ...}`、`{\it ...}`、`\over` 等旧写法照源（不要批量改为 `\textbf`/`\frac`）；`\cal` 已在规范源转 `\mathcal`；`\Tr` 由主前导定义，可照抄。

## 四、语言与术语

1. 现代汉语数学物理书面语，准确、简洁、逻辑词按义：Thus/Hence/Therefore/In particular/Conversely/Similarly/Indeed/Note that/However/Actually 各用相应中文，不一律「因此」。一句尽量 ≤60–70 汉字（公式列举可略宽）。
2. 原稿是 1994 年高能物理论文：`conjecture`=猜想；`expect`=预期；`suggest`=提示；`we will argue`=我们将论证；`it is believed`=人们相信；`plausibly`/`plausibility argument`=似然论证／合理；`may`/`might`=可能；`we suspect`=我们猜测；`seems`=似乎；`apparently`=看来。**不把启发式论证／猜测升格为证明**，不补证，不删作者保留语气的词。
3. 英文人名、软件名、`K3`、`CP^2`、`SU(N)`、`SO(3)` 等保留拉丁；术语与汉字间留一个半角空格（`Euler 类`、`Hilbert 概形`、`Euler 示性数`）；中文全角标点。`S-对偶`、`T-对偶`、`Yang–Mills`、`Kähler`、`Kac–Moody`、`Eisenstein`、`Hilbert`、`Hurwitz`、`Dedekind`。
4. 术语以 `工程文件/work/glossary.tsv` 为准（236 条，含 SY22-12 继承的冻结口径）；表外词先按学科通行中文，首次可括注原文，并写入 handoff 的「新术语」；拿不准就保留英文，不造词。易错：Euler class=Euler 类；Euler characteristic=欧拉示性数；blowup=爆破（TERMS T0184）；instanton=瞬子；topological twist=拓扑扭曲；equivariant cohomology=等变上同调；ghost=鬼场；ghost number=鬼数；partition function=配分函数；modular form=模形式；Eisenstein series=Eisenstein 级数；theta function=theta 函数；ALE space=ALE 空间；symmetric product=对称积；rational conformal field theory=有理共形场论；conformal block=共形块；hyper-Kähler manifold=超凯勒流形；Kähler=Kähler；soliton=孤子；mass gap=质量隙；moduli space=模空间。
5. 希腊字母在正文必须放数学模式；不要裸写 Unicode 希腊字母。原稿 `\S2` 等保持 `\S2`（或 `\S 2` 视排版），不改成「第 2 节」以外的删节；建议保留 `\S2` 形式。

## 五、逐块交付与自检

每译手**只许写**：
- `源码/chunks/chNN.tex`（整块中文译文，只含正文，不含导言）
- `工程文件/work/handoff/chNN.md`（约 150–250 字：完成情况、假定、存疑/新术语、供 Lead 复核点）
- `工程文件/work/reports/chNN.md`（≥5 行：块号、完成、公式/引用保留、自检结果、术语新见与存疑）

**不得改**：其他块、`main.tex`、`refs.tex`、`frontmatter.tex`、`glossary.tsv`、`definitions.tsv`、`疑点清单.tsv`、`contracts/`、`src_chunks/`、`tools_*.py`、施工表、任何仓级文件；不做 git；不跑 xelatex（Lead 统一装配）；不删文件。

写完后在工程根运行自检（必须 `PASS chNN`、失败 0）：
```
C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe 工程文件\work\tools_checkchunks.py chNN -v
C:\Users\admin\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe 工程文件\work\tools_matheq.py chNN -v
```
（tools_matheq.py 接受块号参数：只看该块。）若 FAIL，按提示改**自己的 chunk**，不要改检查器或源块。完成后只回一句话摘要（不贴全文）。

## 六、Lead 后续验收

Lead 逐块读源＋译文，核对漏译/误译/术语/公式/脚注/引用，跑全部机器门与独立只读审校，再决定 S2/S3/S4。译手自述不算证据。

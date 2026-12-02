# 块报告 · 04-01

- 块：04-01（第 4 章章首 + 4.1 节首）
- 底本：`chunks_v2/04-01.txt`（380 行，20491 字节）
- 原书页：p.275–p.281（PDF p.277–p.283），共 7 页
- 输出：`源码/chapters/04-01.tex`
- 块首：`CHAPTER 4 / Global Theory: Chiral Homology` → `\chapter{整体理论：手征同调}`；节 `4.1. The cookware` → `\section{炊具}`
- 块尾：`…i.e., for different F̃ the corresponding objects are canonically identified.`（p.281 末）

## 一、硬指标自检

| 项目 | 结果 |
|---|---|
| `grep -c '\\srcnum'` | **5**（4.1.1–4.1.5，与源文一一对应） |
| 页标记 `^% \[p\.` | **7**（p.275–p.281，每页一次，无重无漏） |
| Markdown 围栏 `` ``` `` | 0 |
| 花括号平衡 | 平衡（净差 0，无负深度） |
| `\begin`/`\end` 配对 | 配平（quote×1，equation*×8） |
| `$` 配对 | 780 个，偶数 |
| 双反斜杠 | 无（换行改用空行分段） |
| 中文字数 | 3466（按 Unicode CJK 统一表意文字计数；文件 22653 字节） |
| 跳过内容 | 无 |
| 试编译 | 用 `preamble.tex` 单独包一个 `\input` 测试文档，xelatex 编译通过（exit 0，6 页，无 `!` 错误、无 Overfull box、无 Missing character） |

任务书说“编号段落 5 个”，与源文实际一致：本块三节（实为一节 4.1 的导语）中编号段落正是 4.1.1、4.1.2、4.1.3、4.1.4、4.1.5，未见把行首交叉引用或节标题误计为编号段落的折行问题。

## 二、编号段落清单

| 编号 | 页 | 一句内容 |
|---|---|---|
| 4.1.1. | 276–277 | 同伦正向极限：单纯集上的同调型系数系统、分类单纯集 $B\mathcal{P}$、Dold–Puppe 规范化 $\operatorname{Norm}$、$\operatorname{tot}$ 与 $C(\mathcal{P},F)$，附注与练习（$G$ 的同调、$A_G$ 的拟同构） |
| 4.1.2. | 277–278 | 运算：伪张量范畴中 $\operatorname{Norm}$ 非张量函子但带典范态射 $c$，由 $c$ 定义单纯伪张量范畴的规范化；$C_s(\mathcal{A})$、$C(\mathcal{A})$ 上的伪张量结构与 (4.1.2.2)(4.1.2.3) |
| 4.1.3. | 278–280 | Dolbeault 代数：定义 (a)(b)(c)、Dolbeault $\mathcal{D}_X$-代数、存在性引理（Thom–Sullivan 构造与 Jouanolou 构造）、以及“到群胚的函子平凡”的引理 |
| 4.1.4. | 280 | Dolbeault 消解：$\alpha_M:M\to M\otimes Q$、典范拟同构 (4.1.4.1)、三条注、曲线上的消没引理、Dolbeault 型代数与经典 Dolbeault 代数 |
| 4.1.5. | 280–281 | 半自由对象与余切复形：半自由模、半自由代数、闭模型范畴、余切复形 ${}^L\Omega_F$ 的定义与无关性 |

无编号文字（均已译）：章题词、4.1 导语及 (i)–(vii) 七项清单、4.1.3 的 Definition/Lemma/Proof、4.1.4 的 Remarks (i)–(iii)/Lemma/Proof、4.1.5 的正文段。

## 三、公式与页面图核对

按任务书要求，逐条核对了以下 8 个带编号公式（页面图 p277–p283.png）：

- (4.1.1.1) $C_s:\mathcal{C}(B,\mathcal{A})\to C_s(\mathcal{A})$，$C_s(F)_n=\bigoplus_{b\in B_n}F_b$ —— 核对 p.276 图。
- (4.1.1.2) $\mathcal{F}un(\mathcal{P},\mathcal{A})\hookrightarrow\mathcal{C}(B\mathcal{P},\mathcal{A})$，$F_{(p_0\to\cdots\to p_n)}=F_{p_0}$ —— 核对 p.277 图。
- (4.1.1.3) $\operatorname{Norm}:C_s(\mathcal{A})\hookrightarrow C(\mathcal{A})$ —— 核对 p.277 图。
- (4.1.1.4) $\operatorname{Norm}:=\operatorname{tot}\operatorname{Norm}:C_s(\mathcal{A})\to\mathcal{A}$，及 $\operatorname{tot}C=\oplus C^n[-n]$ —— 核对 p.277 图。
- (4.1.2.1) $c=c\{N_i\}:\otimes\operatorname{Norm}(N_i)\to\operatorname{Norm}(\otimes N_i)$ —— 核对 p.277 图（跨页）。
- (4.1.2.2) $\operatorname{Norm}:\operatorname{Norm}C_s(\mathcal{A})\to C(\mathcal{A})$ —— 核对 p.278 图。
- (4.1.2.3) $\operatorname{Norm}:=\operatorname{tot}\operatorname{Norm}:C_s(\mathcal{A})\to\mathcal{A}$ —— 核对 p.278 图。
- (4.1.4.1) $\Gamma(X,M\otimes Q)\xrightarrow{\sim}R\Gamma(X,M)$，$\Gamma_{DR}(X,M\otimes Q)\xrightarrow{\sim}R\Gamma_{DR}(X,M)$ —— 核对 p.280 图（原书两个同构并排一行）。

存疑处（均已用页面图判定，无遗留）：

1. **p.279 纤维积条件**：$Q\subset\prod_I j_{I*}\mathcal{O}_{U_I}\otimes\Omega_I$ 的“像重合”条件涉及两条方向相反的箭头
   $j_{I'*}\mathcal{O}_{U_{I'}}\otimes\Omega_{I'}\to j_{I*}\mathcal{O}_{U_I}\otimes\Omega_{I'}\leftarrow j_{I*}\mathcal{O}_{U_I}\otimes\Omega_I$，
   文本层箭头丢失，已按 p281.png 复原为“中间项中像重合”。
2. **p.279 注 6**：$\mathcal{J}Q=DR(\mathcal{J}Q^0/\mathcal{O}_X)$ 中 $\mathcal{J}$ 与 $DR$ 的相对次序，文本层作 `DR(JQ0/OX)`，页面图同，照录。
3. **p.280 态射链**：$Q_0\xleftarrow{\chi_1}Q'_1\xrightarrow{\psi_1}Q_1\xleftarrow{\chi_2}\cdots\xleftarrow{\chi_n}Q'_n\xrightarrow{\psi_n}Q_n$，文本层散成十余行，按 p282.png 复原。
4. **p.277 练习**：$P^{\underline a}_{\underline b}:=P_I(\{F_{i\underline a}\},G_{\underline b})$ 的下标双重指标，文本层作 `P a b`，按 p279.png 复原为 $\underline a,\underline b$。

## 四、图表处理

本块无交换图、无图版，仅有三处行内箭头链（p.279 纤维积、p.280 态射链、p.280 $\bar\partial$-消解），均用 `\to`/`\leftarrow`/`\xleftarrow`/`\xrightarrow` 直接排版，未使用 `tikzcd`，无 `DIAGRAM-MISSING`。

## 五、与源文不一致处（均已记录，未擅改文意）

1. p.277 练习：原书作 “the group $G:=\operatorname{Aut}P$”，但同一句后文为 “$A$ equipped with an $\operatorname{Aut}S$-action”，且 $G$ 自由作用于 $\Hom(S,T)$，显系 $\operatorname{Aut}S$ 之误。译文照录 $\Aut P$ 并加译注说明（`\zhnote`，标注“译者按（无外部依据）”）。
2. p.278 4.1.2(ii)：源文 “pseudo-tensor catregory” 拼写有误，按 category 译“范畴”。
3. p.280 4.1.4 Remarks (ii)：源文 “The for $Q,M$ as above” 中 “The” 系 “Then” 之误，按“则”译。
4. 文本层把俄文题词转写成拉丁字母（`Qinovnik umiraet…`），已按 p277.png 恢复西里尔原文 “Чиновник умирает, и ордена его остаются на лице земли.”；署名行 “Козьма Прутков, «Мысли и Афоризмы», 1860” 按 STYLE_GUIDE §3.1 保留原文，题词正文译中文，原书脚注的英译以脚注保留。**注意**：正文西文字体（Latin Modern）不含西里尔字形，直接排会出 Missing character；故署名行用 `{\fontspec{Times New Roman}…}` 局部换字体（已试编译验证：0 个 Missing character）。若 Lead 认为不宜在章节文件里写字体命令，可改为拉丁转写 “Koz'ma Prutkov, «Mysli i Aforizmy», 1860”，语义等价。
5. 文本层的连字（`ﬁ`/`ﬀ`）、上下标掉行、分式散开（如 `⊕ b∈Bn Fb`、`lim −→F`）一律按数学含义重建，未照抄乱序。

## 六、术语

按 `术语表.tsv` 使用者（首现“中文（English）”，其余用中文）：手征同调、手征代数、手征包络、手征链复形、伪张量范畴、复合张量范畴、D-模、D-代数、$\mathcal{D}_X$-代数、Lie*-代数胚、Lie $R$-代数胚、Coisson 代数、BV 代数、Chevalley 复形、de Rham 复形、余切复形、滤过、分次的、拟同构、导出范畴、闭模型范畴（新）、完美复形（新）、群胚（新）等。

**新术语（表中无，建议 Lead 合并）**：

| english | 建议中译 | 依据 |
|---|---|---|
| semi-free (module / algebra / resolution) | 半自由（模/代数/消解） | [H] 通行译法；与“自由”“投射”相对 |
| semi-free generators | 半自由生成元 | 同上 |
| homotopy direct limit / homotopy direct P-limit | 同伦正向极限 / 同伦正向 $\mathcal{P}$-极限 | direct limit 统一作“正向极限” |
| coefficient system (of homology type) | （同调型）系数系统 | 单纯集系数系统 |
| normalization (of a simplicial category) | 规范化 | Dold–Puppe 规范化函子 |
| simplicial set / simplicial object | 单纯集 / 单纯对象 | 通行 |
| cosimplicial-simplicial set | 余单纯–单纯集 | 通行 |
| total simplicial set $\Tot P$ | 全单纯集 | [BK] 用语 |
| groupoid | 群胚 | 通行 |
| Dolbeault-style algebra | Dolbeault 型代数 | 与 Dolbeault 代数相区别 |
| protoexample | 原型 | 字面译，标“待核” |
| closed model category | 闭模型范畴 | Quillen 模型范畴通行译法 |
| cofibrant / fibration / weak equivalence | 余纤维化 / 纤维化 / 弱等价 | 通行 |
| perfect complex / perfect algebra | 完美复形 / 完美代数 | 术语表 perfect=完美的 |
| homotopy unital | 同伦含幺 | 与“严格含幺”相对 |
| Jouanolou map | Jouanolou 映射 | 人名保留 |
| jet algebra | jet 代数 | 术语表 jet 保留 |
| torsor | 主齐性空间（首现括注 torsor） | 术语表 |
| homotopically quasi-induced | 同伦拟诱导 | 术语表 quasi-induced=拟诱导 |
| Ran space | Ran 空间 | 术语表 |
| cookware / inventory / employment mode | 炊具 / 清单 / 使用方式 | 节标题由任务书定“炊具” |

## 七、交付说明

- 纯 LaTeX 片段：无 `\documentclass`、无 `\begin{document}`、无 `\usepackage`、无 `\newcommand`、无 `\label`/`\ref`/`\cite`、无 Markdown 围栏。
- 章首按 STYLE_GUIDE §3.1：`\chapter` → 题词（`quote`+`\itshape`，署名保留原文）→ `\section` → `% [p.275]`。
- 页标记 7 个，均置于对应页起始内容处；跨页断句处（如 p.276 起于 “define it”、p.280 起于 “does not depend”）按最近的分句边界放置，注释行不进入正文。
- 未创建子代理、未改动任何共享文件（`STYLE_GUIDE.md`、`术语表.tsv`、`main.tex`、`preamble.tex` 均只读）。

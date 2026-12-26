# SY02-141 引言 ch01–ch02 独立语义 QA

审校对象：`工程文件/work/src_chunks/ch01.src.tex` ↔ `源码/chunks/ch01.tex`，`工程文件/work/src_chunks/ch02.src.tex` ↔ `源码/chunks/ch02.tex`。参照 `工程文件/work/术语冻结.md` 与 `工程文件/work/glossary.tsv`。逐段全文对照（非抽样）：源 241+212 行、译 141+144 行全部通读两遍，另做全量机械对账（label/ref/cite/环境/页锚/数学段）。只读审校，未改译文或别的文件，未运行 git，只新建本报告。

## 统计

**S = 0；G = 0；A = 11**（另列存疑 2 项，不计入）。

## S 类（数学错误／漏假设量词／改公式／改定理）

无。

## G 类（误译／漏译／术语违反冻结）

无。

## A 类（可选润色，不影响数学）

### A1　引号只括「巡游」二字

- 位置：译文 `ch01.tex` 第 28 行 ／ 源文 `ch01.src.tex` 第 56 行 ／ 原文 PDF p2。
- 源文：« On construira les opérateurs suivants, dits ``d'excursion''. »
- 译文：「我们将构造下述所谓“巡游”算子。」
- 问题：冻结术语是「巡游算子」，现引号只括住「巡游」，像在引一个普通词。
- 建议：「所谓“巡游算子”」或直接去掉引号。可选。

### A2　「交换子代数」可被切分成「交换子〔commutator〕代数」

- 位置：译文 `ch01.tex` 第 29 行 ／ 源文 `ch01.src.tex` 第 62 行 ／ 原文 PDF p2。
- 源文：« … engendrent une sous-algèbre commutative $\mc B$. »
- 译文：「……生成一个交换子代数 $\mc B$。」
- 问题：中文文献里「交换子代数」其实常见，但字面上也可读作交换子（commutator）的代数，稍绕。
- 建议：改「一个交换的子代数 $\mc B$」。可选。

### A3　「（或“espace caractéristique”）」只给法文，没给中文对应

- 位置：译文 `ch01.tex` 第 35 行 ／ 源文 `ch01.src.tex` 第 70 行 ／ 原文 PDF p2。
- 源文：« l'espace propre généralisé (ou ``espace caractéristique'') associé à ν »
- 译文：「与 $\nu$ 相伴的广义特征空间（或“espace caractéristique”）」
- 问题：冻结译名「广义特征空间」已用在前面，括注法文原词本身符合「首现可括注原文」，不算错；但「或」之后只见法文，读者易以为这是另一个未译术语。
- 建议：可改「广义特征空间（法文 espace caractéristique）」，或把原文括注直接去掉。可选。

### A4　「关于 $N$ 的极限」略悬空

- 位置：译文 `ch01.tex` 第 49 行 ／ 源文 `ch01.src.tex` 第 93 行 ／ 原文 PDF p3。
- 源文：« Elle est aussi compatible avec la limite sur $N$. »
- 译文：「它也与关于 $N$ 的极限相容。」
- 问题：中文「关于 $N$ 的极限」不常这样说，可读性略差；意思（对 level $N$ 的极限）不错。
- 建议：「它也与对 $N$ 的极限相容」或「与沿 $N$ 的极限相容」。可选。

### A5　「除代数」建议作「可除代数」

- 位置：译文 `ch01.tex` 第 76 行 ／ 源文 `ch01.src.tex` 第 138 行 ／ 原文 PDF p4。
- 源文：« le cas des algèbres à division »
- 译文：「除代数情形」
- 问题：`algèbre à division` 的中文标准词是「可除代数」；「除代数」可懂但不规范（亦非 glossary 冻结条目，不算术语违规）。
- 建议：「可除代数情形」。可选。

### A6　一处 `$$…$$` 独立公式改成了行内 `$…$`

- 位置：译文 `ch01.tex` 第 130 行 ／ 源文 `ch01.src.tex` 第 225–226 行 ／ 原文 PDF p5。
- 源文：« Pour toute partie $J\subset I$ on note $$\Frob_{J}:(X\sm N)^{I}\to (X\sm N)^{I}$$ le morphisme qui à … »
- 译文：「对任意子集 $J\subset I$，记 $\Frob_{J}:(X\sm N)^{I}\to (X\sm N)^{I}$ 为把 … 映到 … 的态射」
- 问题：源为独立 display，译文并入行内。符号、上标、方向逐字无异，仅定界符不同（源 8 个 `$$` 段、译 7 个，差的就是这一处）。
- 建议：若要严格版式对齐，可恢复 `$$…$$`。语义无差，可不改。

### A7　「一个 $\Fq$ 上概形 $S$」语序不合中文

- 位置：译文 `ch02.tex` 第 8 行 ／ 源文 `ch02.src.tex` 第 18 行 ／ 原文 PDF p6。
- 源文：« … dont les points sur un schéma $S$ sur $\Fq$ classifient les données »
- 译文：「……其在一个 $\Fq$ 上概形 $S$ 上的点分类如下数据」
- 问题：「一个 Fq 上概形 S」是法文语序，中文应说「Fq 上的一个概形 S」。
- 建议：「其在 $\Fq$ 上的概形 $S$ 上的点分类如下数据」。可选。

### A8　「被……所界」拗口

- 位置：译文 `ch02.tex` 第 21 行、第 46 行 ／ 源文 `ch02.src.tex` 第 33 行、第 66 行 ／ 原文 PDF p6、p7。
- 源文：« la position relative … soit bornée par le copoids dominant … »
- 译文：「……相对位置被 …… 支配余权所界」
- 问题：「所界」不成词（应作「所界定」），中文更常说「以……为界」；第 89 行等处用的是「所界定」。
- 建议：「……相对位置以 …… 支配余权为界」或「被 …… 支配余权界定」。可选。

### A9　「与 $E(\frac{i}{2})$ 张量」动宾不搭

- 位置：译文 `ch02.tex` 第 140 行 ／ 源文 `ch02.src.tex` 第 196 行 ／ 原文 PDF p10。
- 源文：« … tensoriser par $E(\frac{i}{2})$ la partie de degré cohomologique $i$ … »
- 译文：「……把上同调次数为 $i$ 的部分与 $E(\frac{i}{2})$ 张量。」
- 问题：「与 … 张量」读起来别扭（「张量」作动词的中文搭配通常是「作张量」「用…张量」）。
- 建议：「把上同调次数为 $i$ 的部分与 $E(\frac{i}{2})$ 作张量」或「用 $E(\frac{i}{2})$ 张量 …」。可选。

### A10　「这一构造细化为一个函子的典范构造」重复「构造」

- 位置：译文 `ch02.tex` 第 119 行 ／ 源文 `ch02.src.tex` 第 166 行 ／ 原文 PDF p9。
- 源文：« On va raffiner cette construction en celle canonique d'un foncteur $E$-linéaire »
- 译文：「现在我们把这一构造细化为一个函子的典范构造，该函子是 $E$-线性的：」
- 问题：一句里「构造」两次、定语又拆到冒号后，略绕口。
- 建议：「现在把这一构造细化为 $E$-线性函子的典范构造：」（保留 emph 可写 `\emph{函子}` / `\emph{典范}`）。可选。

### A11　「这将在第 … 章看到」主语悬空

- 位置：译文 `ch01.tex` 第 124 行 ／ 源文 `ch01.src.tex` 第 215 行 ／ 原文 PDF p5。
- 源文：« … comme on le verra dans le chapitre \ref{para-non-deploye} »
- 译文：「这将在第 \ref{para-non-deploye} 章看到」
- 问题：中文以「这」直接接「将在…章看到」略生硬（原文的 on le verra）。
- 建议：「这一点将在第 \ref{para-non-deploye} 章看到」。可选。

## 存疑（不计入 S/G/A；纯术语裁定，不影响数学）

- `épinglage` → 「钉扎」（`ch02.tex` 第 140 行 ／ 源 196 行 ／ p10；原词 « muni d'un épinglage canonique »）。不在 glossary，handoff 已自记。译法可留，建议 Lead 在 glossary 登记后统一。
- 代数的 `réduite` → 「既约」（`ch01.tex` 第 31 行 ／ 源 64 行 ／ p2；« si $\mc B$ est réduite »）。这里是代数意义（无幂零元）；中文代数常说「约化」，但项目既已把 `réduit`（schéma/champ）冻结为「既约」，此处照冻结一致处理不算错。提请 Lead 知悉即可。

## 已核通过项

- **全量机械核对**（去注释；对 `$…$`、`$$…$$`、gather 逐段抽取；空白归一化后比较，不抽样）：
  - `\label`：ch01 11/11、ch02 12/12，多重集与出现次序完全一致。
  - 引用键：ch01 23 个（`\ref` 14、`\eqref` 3、`\thmref` 3、`\conjref` 1、`\defiref` 2）、ch02 23 个（`\eqref` 19、`\propref` 2、`\defiref` 2），命令种类＋键＋次序全同；`\cite`：ch01 17/17、ch02 11/11 全同。
  - 环境：`\begin`/`\end` ch01 16/16、ch02 17/17，环境名序列（gather、itemize、thm、defi、rem 等）完全一致；`\item` 数 ch01 10/10、ch02 8/8。
  - 数学段：ch01 250 段（行内 235、gather 7、`$$` 8）、ch02 219 段（行内 200、gather 11、`$$` 8）；源/译去空白后内容作为多重集逐一相等，符号、上下标、编号无缺无误。差异只有三处且已在上文交代：ch01 一处 `$$` 改行内（A6）、ch02 两个 gather 的 `\text{ qui envoie … sur }` 按句译为「把 … 映为」（散文，非数学）；其余仅为中文语序导致的同类行内式先后重排，无增删。
  - 页锚：ch01 `\ysrc{1}`–`\ysrc{6}` 6/6，ch02 `\ysrc{7}`–`\ysrc{10}` 4/4；位置与源文 `% ===== PDF PAGE` 换页点一致（源注释的页码标记当作页锚，未误译为正文）。p6 的锚由 ch01 末尾承担，ch02 不重复。
  - 其他：源 `{\it …}` 的斜体强调译文以 `\emph` 承接：ch01 4→4（其中源 `{\it un copoids minuscule}` 的斜体范围缩到「minuscule」，纯排印）；ch02 10→8，差的两处是 `{\it resp.}`，意义已用「相应地／分别」译出，不影响语义；引号均为中文全角引号；中文正文无半角标点混入；无 TODO/待译残留。
- **ch01 逐句语义**：主定理 `intro-thm-ppal`（源 74–94 → 译 37–50）的假设与量词逐项无损：σ 定义在 Ql 的有限扩张上、连续、半单、N 外非分歧、取 Ĝ(Qlbar)-共轭类；右端直和以这些参数为指标；`\eqref{relation-fonda}` 的 `ν(S_{I,f,(γ_i)}) = f((σ(γ_i)))` 与「特征标 ν → 唯一参数 σ → 广义特征空间 H_σ」的对应原样；Satake 相容式 `T(h_{V,v})` 在 `H_σ` 上乘标量 `χ_V(σ(Frob_v))`、Frobenius 提升「任意」以及关于 N 的极限均保留。`intro1-nu-dec-canonique`、`intro1-dec-canonique` 两式与文字指标准确。
- **ch01 其余**：非分裂情形（`ker^1(F,G)` 指标的直和、内形式、`L`-群）、两个猜想（Arthur 椭圆参数来自性、分解定义在 \overline{\mathbb Q} 上且与 ℓ 无关）均保留为猜想措辞，未写成定理；「On ne sait pas si B est réduite」等不确定语气在；Cht_{N,I,W} 的定义（约化、相对位置由支配余权界定、Zariski 闭包、level 结构）、IC 层、H^{≤μ,E} 定义、`I-vide-intro` 与 `rem-cht-W1`、部分 Frobenius `F_{i}` 与 `T(f)` 的 κ、P 等条件均与源一致；未增补原文没有的数学断言。
- **ch02 逐句语义**：`defi-Cht-I1-Ik` 的 tuple 链、`(G_k,ψ_k)=(τG_0,τψ_0)`、各 φ_j 的支撑与位置条件、level 相容式 `ψ_j∘φ_j|_{N×S}=ψ_{j−1}` 原样；Beilinson–Drinfeld Grassmann 形闭分层、Beauville–Laszlo 描述、`G_{Σ∞x_i}` 与 `G_{Σ n_i x_i}` 的作用分解、`lisse-chtouca-grass-intro` 的 λ/θ 延拓说明、小态射 `oubli-Cht` 及「对任意划分」的 `R^0 p_!` 公式、部分 Frobenius 的定义式与「完全根性局部同胚 → 紧合基变换」论证、`W↦H^{0,≤μ,E}_{N,I,W}` 的函子性、`W^ζ`、`Δ_ζ`、coalescence 同构的典范性、W 可约时的并、几何 Satake 等价的全部设定（符号规则、Tate 扭转、钉扎、形式圆盘）、性质 d) 与「W 等于全上同调」等，逐段核对与源一致；未把任何陈述改成断言。
- **术语**：chtoucas（未出现 shtuka）；巡游算子；腿；合并／融合不混（含「合并同构」）；修正；相交层；可构造层；既约；特征标；粗商；G-主丛；格；位；Harder–Narasimhan 多边形；Beilinson–Drinfeld 仿射 Grassmann 形等，均照 glossary／术语冻结；未发现把 `espace caractéristique` 误作孤立的「特征空间」、把 `niveau` 误作「水平」等禁译。`espace caractéristique` 处保留原词括注（见 A3），前文「广义特征空间」已用冻结译名。
- **结构**：源文的小标题、环境起止、`\noindent{\bf Notation/例}`、`\begin{thm}` 内的 `(\thmref{...})` 括号等均按源保留；公式编号 \label 与引用对（如 `relation-fonda`、`intro-donnee-chtouca`、`formule-rem-grassm-intro-loc`）未错位；ch01 的 `\ysrc` 在段中换页处（Varshavsky 在／\cite{var} 之间等）也放在原文换页的位置，未插入数学模式。

（本报告为唯一写入文件；未改任何 chunk、handoff、STATUS、glossary 等。）

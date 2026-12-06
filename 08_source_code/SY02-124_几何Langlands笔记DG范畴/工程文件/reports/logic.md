# 逻辑与事实核验报告：SY02-124《几何 Langlands 笔记：DG 范畴通论》

核验对象：`源码/chunks/s01.tex`–`s06.tex`（52 条编号条目、109 处行间公式、29 条译注）。核验方式：按底本页图逐节复读论证结构，检查（一）节内与跨节依赖是否闭合、（二）引用编号是否指向真实条目、（三）术语在同一对象上是否前后一致、（四）译注所引事实是否有出处、译文有无添加底本之外的事实。

## 一、全篇论证结构

底本是一份「工具笔记」，不是一篇单线论文，六节构成一条依赖链：

1. **§1 DG 范畴**：定义 $\DGCat$（全体函子）与 $\DGCatcont$（连续函子）两个 2-范畴，证明后者对余极限封闭（引理 1.1.1）、其极限与余极限可逐对象计算（1.2–1.3），并给出张量积的泛性质（引理 1.4.1）。§1.5 把「全忠实」问题化为两个子问题（问题 1.5.1），为后文「何时 $\mathbf{C}\to\mathbf{C}^{\vee\vee}$ 是全忠实」埋伏笔。
2. **§2 可对偶化范畴**：先给对偶数据 $(\mathbf{C},\mathbf{C}^\vee,\mathrm{ev},\mathrm{coev})$（2.1），证明对偶把极限送到余极限（引理 2.1.6），再把对偶函子 $F\mapsto F^\vee$ 做成 2-范畴里的反变自函子（2.2，引理 2.2.2），最后给出本笔记最重要的判据：**紧生成 ⇒ 可对偶化**（命题 2.3.1，对偶为 $\Ind((\mathbf{C}^c)^{\mathrm{op}})$），并刻画紧对象与对偶的关系（引理 2.3.3）。
3. **§3 Barr-Beck-Lurie**：陈述 $\infty$-范畴版单子性定理（命题 3.1.1：$G$ 保守 + 分裂单纯对象判据 ⇒ $A\text{-mod}_{\mathbf C}\simeq\mathbf D$），并给出「简易情形」（3.1.2）与「单子保持张量积」（命题 3.2.1）。§3 是 §4 全部「模范畴即单子模范畴」论证的引擎。
4. **§4 模范畴**：定义 $\mathbf O$-模范畴（4.1），给出对偶性（4.2–4.3），把 $A$-模识别为某个单子的模（4.4–4.5，引理 4.5.1 用命题 3.2.1），证明 $A\text{-mod}_{\mathbf O}$ 可对偶化当 $\mathbf O$ 可对偶化且 $A$ 在 $\mathbf O$ 中可对偶化（命题 4.6.1，用 3.1.2），并给出张量积的紧生成性（命题 4.9.1、推论 4.9.2）。§4 是 §6 的直接前提。
5. **§5 幺半范畴中的可对偶性**：内 Hom 函子（5.1）与「$\mathbf O$ 作为自身的模可对偶化 ⇔ $\mathbf O$ 的幺半结构有连续右伴随」等价链（5.2，引理 5.2.1、命题 5.2.3）；这是把 §2 的范畴层面对偶性下移到对象层面的关键。
6. **§6 刚性幺半范畴**：刚性定义与性质（6.1–6.2，引理 6.2.1、命题 6.2.3：刚性 $\mathbf O$ 上左模的 $\mathrm{act}^\diamond_{\mathbf O,\mathbf C}$ 有连续右伴随），Hochschild 同调/上同调（6.3，$\mathrm{HH}_{\mathbf O}$、$\mathrm{CH}_{\mathbf O}$），以及刚性情形下 $\mathrm{HH}\simeq\mathrm{HC}$（命题 6.3.2）与若干推论（6.3.3、6.4.x、6.5.1）。

**结构判断**：依赖链闭合——§2 用 §1 的极限/余极限结论，§4 用 §2 的对偶判据与 §3 的单子性定理，§5–§6 用 §2、§4 的模范畴对偶。没有任何一节引用尚未建立的结果；无循环依赖。

## 二、引用与编号核验

- 全书 52 条编号条目与 `工程文件/work/sections.json` 的 `seq` 完全一致（`check_sections.py` 逐节比对通过），环境类型（thm/prop/lem/cor/nitem/quest）亦一致。
- 正文交叉引用共 20 处（命题 1.1.1、1.3.3、1.3.4、2.2.2、3.1.2、3.2.1、4.5.1、4.9.1、4.9.2、5.2.3、6.2.3、6.3.3 等），逐条回查均指向真实存在的条目，无悬空引用。
- 底本自身对 Lurie《Higher Algebra》的引用（[Lu2, Sect. 6.3.2]、[Lu2, Prop. 6.3.1.16]、[Lu2, Prop. 6.3.2.18/6.3.2.7]）照录，未改写编号。
- 底本编号自身有一处孤立：p5 的「I.e., we have to show…」是引理 1.3.6 证明的收尾，句中「(4)」指向同页公式 (4)，译文沿底本保留。

## 三、术语一致性

- 同一对象全篇用同一译名：$\DGCat$/$\DGCatcont$ 一律作「DG 范畴 / 连续 DG 范畴」（范畴记号本身不译）；$\mathbf C^\vee$ 一律「对偶范畴」；$\mathrm{ev}$/$\mathrm{coev}$ 一律「求值/余求值」；$\mathrm{act}^\diamond$、$\Hom_{\mathbf O\text{-}\mathrm{mod}}$、$A\text{-}\mathrm{mod}_{\mathbf O}$、$A\text{-}\mathrm{bimod}_{\mathbf O}$ 保留数学记号不译。
- 易混词前后一致：morphism→态射（与 isomorphism→同构 严格区分，§3 的「自然映射是同构」一句曾因两词同根而需特别核），exact 在「proper set-theoretic context」等非正合语境不译「正合」；「lax」在 $\mathrm{lax.}\lim$ 中保留符号。
- 103 条术语与 v2 术语表逐条比对 0 冲突（`term_alignment.tsv`）；`check_terms.py` 0 缺失、0 黑名单命中（3 条语境豁免见 `terminology.tsv` 末栏）。

## 四、前提条件核验（定理的假设在引用处是否满足）

- 命题 3.1.1 要求 $\mathbf C,\mathbf D$ 允许极限与余极限、$F\dashv G$；§4 各处引用时都先声明「$\mathbf O$ 为幺半 DG 范畴、$\mathbf C$ 为 $\mathbf O$-模范畴」，满足前提。
- 命题 4.6.1 的证明用 3.1.2（简易 Barr-Beck），前提是「$\mathbf O$ 可对偶化、$A\in\mathbf O$ 可对偶化、遗忘函子保守」；译文把「$A$ 在 $\mathbf O$ 中可对偶化」写进假设、把保守性在证明中显式论证，未跳步。
- 命题 6.2.3 的证明「通过在 $\mathbf O$ 上张量提升，只需考虑万有形」——这是把一般 $\mathbf C$ 化归到 $\mathbf C=\mathbf O$ 的论证，译文保留了「对 $\mathbf O$ 上的右模有类似的陈述」的对称说明，逻辑完整。
- 命题 6.3.2 的前提「$\mathbf O$ 刚性」与引理 1.3.3、命题 6.2.3 的结论串联，译文在第 (1)(2)(3) 条间保留了原文的「由…得…」衔接，无遗漏条件。

## 五、事实核验（底本之外有无添加）

1. **参考文献**：[De] Deligne, *Catégories tannakiennes*，Grothendieck Festschrift Vol. II, 111–195, Progr. Math. 87, Birkhäuser 1990；[Dr] Drinfeld, *DG Quotients of DG Categories*, arXiv:math/0210114；[FG] Frenkel–Gaitsgory, *D-modules on the affine flag variety…*, arXiv:0712.0788；[Lu1] Lurie, *Higher Topos Theory*；[Lu2] Lurie, *Higher Algebra*；[Lu3] Lurie, *$(\infty,2)$-categories and the Goodwillie calculus I*——六条均按底本照录，未增补书目、未补 DOI。
2. **译注中的外部事实**：「Barr-Beck-Lurie 定理」的名称来源（经典 Beck 单子性、Lurie《Higher Algebra》4.7 节）有出处；「Hochschild」「Grothendieck 六函子」等背景说明均为通行事实，未涉及具体未经证实的断言。
3. **译文未添加底本没有的数学断言**：全部译注以「原文笔误/原文省略/术语背景/存疑」四类标注，只解释或指出底本问题，不替作者补证明、不改结论。
4. **底本年代**：扉页署 2012-12-30，与 `_meta/文献补遗.tsv` 记 LL-C22（2012，17 页）一致；`RELEASE_REGISTER.csv` 的 SY02-104 行亦记同一底本，说明这是作者网页发布的讲义而非期刊论文。

## 六、遗留疑点（5 条，均已在正文出译注，译文照底本）

| # | 位置 | 疑点 | 处理 |
|---|---|---|---|
| 1 | §1.3 引理 1.3.6 证明（p4） | 余极限下标作 $j\in I,G$，而 1.3.3–1.3.4 同类下标作 $j\in I,F$ | 疑底本笔误，译文照页图作 $G$ |
| 2 | §2.2（p7） | 对偶函子在对象上的取值写法把 $i\mapsto\mathbf C_i$ 与 $i\mapsto F_{\mathbf C_i}$ 混排 | 照底本，脚注点明 |
| 3 | §5.1 | 「相对 $\mathbf O$ 的内 Hom」与「绝对内 Hom」的记号在同一段复用 | 照底本，脚注说明 |
| 4 | §5.2 | $\Hom$ 的下标时有时无 | 照底本，脚注说明 |
| 5 | §6.3 | $\mathbf K\leftleftarrows\mathbf O\otimes\mathbf K$ 与 $\mathbf K\rightrightarrows\mathbf O^\vee\otimes\mathbf K$ 箭头方向相反 | 疑排版笔误，译文两处均照底本 |

另：§6.3 标题底本拼作「Hohschild」、§6.1.2「ind-exetension」、§4.9 首句「Assume now that $\mathbf O$ and that…」残缺、命题 6.3.2 的 $\mathrm{HC}_{\mathbf O}$ 应为 $\mathrm{CH}_{\mathbf O}$、$A_i\in\mathbf O_1$ 应为 $\mathbf O_i$——均已按底本照录并出译注（共 13 条「原文笔误」）。

## 七、结论

- 论证链完整、引用闭合、前提在引用处均满足；**未发现逻辑断链或前后矛盾**。
- 译文未添加底本之外的数学事实；外部事实（文献、名称来源）均有出处。
- 风险集中在「底本自身的不严谨」：5 条存疑 + 13 条笔误 + 1 处残缺句，均已显式标注，读者可据译注回查页图。交付层因此标「成品不公开」，见 `RELEASE_REGISTER.csv`。

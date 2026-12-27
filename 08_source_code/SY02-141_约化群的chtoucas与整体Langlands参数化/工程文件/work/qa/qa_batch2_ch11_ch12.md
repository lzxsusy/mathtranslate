# SY02-141 第二班独立语义 QA：ch11–ch12

审读对象：`工程文件/work/src_chunks/ch11.src.tex`、`ch12.src.tex`（法文底本）对 `源码/chunks/ch11.tex`、`ch12.tex`（译文）；并读 `work/contracts/ch11.md`、`ch12.md`，`work/术语冻结.md`、`work/glossary.tsv`，两份 `work/handoff/ch11.md`、`ch12.md`。未参与翻译；只读核对，除本报告外未新建或改动任何文件，未动 git。全文逐段对读，非抽样。

位置记法：`译 chXX.tex:Lx` 指 `源码/chunks/chXX.tex` 的行号；`底本 N` 指 `工程文件/work/source_fr.tex` 的行号，括号内 `chXX.src:N` 是 source chunk 的行号。**审读快照说明**：审读期间 ch11.tex 于 12:17:07 被外部改动一处（L53「典范的」→「万有的」），`术语冻结.md` 与 `glossary.tsv` 也在 12:17 新增第二班补充冻结。本报告按改动后的当前文件复核（机械比对已重跑），并按更新后的术语表判定 G-01、G-02；ch11 该处现已与 glossary L123「torseur tautologique → 万有主丛」相符，不再计为问题。

**结论：S=0，G=2，A=4；无阻断项。**

| 块 | S | G | A |
|---|---:|---:|---:|
| ch11（p47–p48） | 0 | 1 | 2 |
| ch12（p48–p52） | 0 | 1 | 2 |
| 合计 | 0 | 2 | 4 |

口径：S＝严重数学／逻辑错误（漏条件、量词或结论层级改变、公式错）；G＝明显误译、术语错（含未按冻结词形）或重要遗漏；A＝可选润色，不改数学。下列 G 两条只是更新后的术语冻结之词形一致性，均不改数学。

## S（严重数学／逻辑错误，0 条）

无。

## G（明显误译／术语错，2 条）

**G-01**｜译文 `ch11.tex:87`｜底本 2479（ch11.src:102）｜原文「la modification de la contrainte de commutativité」｜现译「对交换性约束的修正」｜问题：更新后的 `术语冻结.md` E 节及 `glossary.tsv` L103 已把 `contrainte de commutativité` 的冻结词形定为「交换约束」；此处作「交换性约束」，而同批 `ch12.tex` 的 4 处均作「交换约束」，属未照冻结词形（词义可通，非数学错误）｜建议：改为「对交换约束的修正」｜证据：`work/glossary.tsv` L103；`work/术语冻结.md` L62；`源码/chunks/ch12.tex` L19、L39、L46、L73 均用「交换约束」。

**G-02**｜译文 `ch12.tex:11`｜底本 2511（ch12.src:28）｜原文「avec la normalisation perverse relative à $X^{I}$」｜现译「采用相对于 $X^{I}$ 的反常规范化」｜问题：更新后的 `术语冻结.md` E 节与 `glossary.tsv` L108 的新冻结词形为「反常归一化」，此处仍用旧词形「反常规范化」；属未照冻结词形，非数学错误｜建议：改为「采用相对于 $X^{I}$ 的反常归一化」；同章 L46、L71、L73 的动词「规范化」若按词根统一可一并作「归一化」（此点仅属可选）｜证据：`work/glossary.tsv` L108（normalisation perverse → 反常归一化）；`work/术语冻结.md` L65。

## A（可选润色，4 条）

**A-01**｜译文 `ch11.tex:87`｜底本 2479（ch11.src:102）｜原文「lorsque le but est muni du produit de convolution, ou de fusion」｜现译「当目标范畴赋予卷积积或融合积时」｜问题：「赋予」前缺「给／被」的搭配标记，字面略有「范畴赋予……」的语病，句意仍可懂｜建议：改作「当目标范畴带有卷积积或融合积时」，或「当给目标范畴赋予……时」｜证据：仅语法搭配；同句括号内 `(avec la modification …)` 的限定在译文中保留，公式不受影响。

**A-02**｜译文 `ch11.tex:74–75`｜底本 2459（ch11.src:82）｜原文「essentiellement une version tordue en famille, paramétrée par …, de morphismes similaires à $\kappa_{…}$」｜现译「该态射本质上是与态射 $\kappa_{…}$ 类似的诸态射的一族扭曲版本，以 $\mr{Gr}_{…}$ 为参数」｜问题：法语是单数 `une version … de morphismes`；现译「该态射是……诸态射的一族扭曲版本」单复数与定语顺序略拗口，语义可通｜建议：可改作「该态射本质上是以 $\mr{Gr}_{…}$ 为参数、由与 $\kappa_{…}$ 类似的诸态射扭曲得到的族版本」｜证据：仅语序／可读性；同一句的态射与下标均未动。

**A-03**｜译文 `ch12.tex:46`｜底本 2550–2551（ch12.src:68–69）｜原文「d'où une équivalence avec la catégorie tensorielle $\on{Rep}(\wh G)$ …」｜现译「由此得到它与 $\wh G$ 在有限型 $\mc A$-模上的表示的张量范畴 $\on{Rep}(\wh G)$ 之间的等价」｜问题：「它」的先行词可指前面的纤维函子，也可指前面的（源）张量范畴，略含混（后文语境可帮忙消歧）｜建议：改作「由此得到该张量范畴与……之间的等价」，或「故有该范畴与 $\on{Rep}(\wh G)$ 的（张量）等价」｜证据：源文 `une équivalence avec la catégorie tensorielle` 明确是范畴之间的等价；纯指代清晰化。

**A-04**｜译文 `ch12.tex:60`｜底本 2579（ch12.src:98）｜原文「$\boxtimes_{i\in I}\mc R$ considéré comme ind-objet de … est égale à l'induite de …」｜现译「通过 $\wh G^{I}$ 对自身的左乘作用而视为 $\on{Rep}(\wh G^{I})$ 的 ind-对象的 $\boxtimes_{i\in I}\mc R$，等于由态射……从……诱导得到的对象」｜问题：主语 $\boxtimes_{i\in I}\mc R$ 之前有很长的「通过……而视为……的 ind-对象的」定语，须读到句末才能抓到主语；句意正确｜建议：拆句作「把 $\boxtimes_{i\in I}\mc R$ 通过……左乘作用视为……的 ind-对象；它等于由态射……从 $\boxtimes_{i\in J}\mc R$ 诱导得到的对象」｜证据：仅长定语拆句；`ind-objet`、`induite`、箭头方向及全部公式不变。

## 存疑（不阻断）

无译文层面的不确定项。另有两条**源文照录**线索（不是译文改动、不计 S/G/A，仅供 Lead 备查）：ch12 c) 处的 $\wt\kappa_{I,W}^{(I_{1},...,I_{k})}$ 与 ch11 定义处的 $\wt\kappa_{I,(\omega_{i})_{i\in I}}^{(I_{1},...,I_{k})}$ 下标写法不同；ch11 首句的 $\beta_{I,\on{\lesssim}\underline{\omega},\underline n}^{(...)}$ 与随后各处的 $\beta_{I,\underline{\omega},\underline n}^{(...)}$ 有无 `\on{\lesssim}` 的差别。译文均逐字照源，未擅改。

## 已核通过项

- **逐句语义（ch11，底本 2386–2489，译 L1–92）**：β 的逆像定义与「par l'isomorphisme」方向、逆同构把 $(y,(\mc G,\kappa))$ 送到以 $\mc G_k=\mc G$ 收尾的修正链、对角作用取商、`Hecke-Grass-lissite` 的「β 第一分量」、遗忘态射「射影的、满的、小态射」、κ／κ̃ 的乘积与「$m_i$ 相对于 $n_i,\omega_i$ 充分大」的分解条件、按 $k$ 归纳的光滑性证明（含「en famille」扭曲版本）、$W$ 的不可约直和分解与除有限项外为零、$\mr{Gr}_{I,W}$ 为所有非零分次子概形之并、几何 Satake 函子的方向（从 $\wh G$ 的有限维表示范畴到仿射 Grassmann 形上的 $G(\mc O_x)$-等变反常层范畴）、张量函子与卷积／融合积、`à décalage près` 的约定与 $\mc O_E$ 系数只用于 `\ref{mod-ell}` 的说明，均逐句有对应。未发现漏句、增句、漏条件或结论加强。
- **逐句语义（ch12，底本 2491–2608，译 L1–74）**：定理预设 $\mc A=E$ 或 $\mc O_E$ 与「典范函子」的方向；$\mc A=E$ 的支撑、平移由「在 $\mr{Gr}_{I,W}$ 上的拉回相对于 $X^I$ 反常」确定，$\mc A=\mc O_E$ 时「充分大的有限型闭子概形，依 $W$ 而定、方式不详」两句均保留（未被合并或抹去 $\mc O_E$）。
  - **a)** 仅在 $\mc A=E$ 且 $W=\boxtimes_{i\in I}V_{\omega_i}$ 不可约时，$\mc S$ 为 $\mr{Gr}_{I,\underline{\omega}}$ 的相交层，并带「相对于 $X^I$ 的反常规范化」与天然的 $G_{\sum n_ix_i}$-等变结构。
  - **b)** 公式是 $(\pi^{(I_1,\ldots,I_k)}_{(I'_1,\ldots,I'_{k'})})_!$ 的前推（不是上标 $*$），左右两端下标与源逐字一致。
  - **c)** 条件为 $W=\boxtimes_{j\in\{1,\ldots,k\}}W_j$，$W_j$ 是 $(\wh G)^{I_j}$ 在有限型自由 $\mc A$-模上的表示；同构为 $(\wt\kappa_{I,W}^{(...)})^*$ 的拉回；并保留「修正交换约束」的引用。
  - **d)** 对有限集 $I,J$ 与**任意**映射 $\zeta:I\to J$；$W^\zeta$ 经对角线 $\wh G^J\to\wh G^I$ 复合；分拆为 $I_j=\zeta^{-1}(J_j)$；$\Delta_\zeta^*$ 合并同构、$G_{\sum n_ix_i}$ 取商、$\Delta_\zeta$ 是包含映射、关于 $W$ 函子式并与 $\zeta$ 的复合相容均保留。「$\zeta$ 满射」只出现在下一条注的 « le cas intéressant »，**没有**被误写为 d) 的假设。
  - 四条注／证明：a)、b) 可用更一般分拆陈述的让步；修正交换约束的来源与符号（偶／奇分支、Koszul 符号、全上同调、$G(\mc O)$、$\on{Rep}(\wh G)$、纤维函子自同构群）；对 $I$ 为单元的推论；$\mc R$ 作为 ind-对象、取 $\wh G^I$ 对角不变量、右乘作用；$d)$ 中非满射时 $\wh G^J\to\wh G^I$ 不单射、先在核上取不变量；最后 $(-1)^{\s{2\rho,\omega}}$ 的符号、维数 $\s{2\rho,\omega}$、偶数上同调归一化与不改变 Tate 扭转、`prop-coal-frob-cas-part` 的等式无符号，均与源一致。
- **量词／否定／层级抽查全过**：`tout/toute/toutes`（如 `pour tout point géométrique`、`pour toute place`、`pour toute application`）均译「任一／所有」；`assez grands en fonction des n_i et des ω_i`、`presque tous nuls`、`seulement`、`n'est pas injectif`、`si … n'est pas surjective`、`il suffit de`、`au lieu de`、`au prix de`、`plus fort / plus faible` 等条件与让步未被删弱或加强。没有把 $\mc A=E$ 与 $\mc A=\mc O_E$ 的情形混同，也没有把定理的一个方向扩成整个几何 Langlands 对应。
- **公式／符号**：遮罩文字、去空白后逐 token 比对，行间公式顺序也相同。ch11：6 个 `gather`、2 个 `$$…$$`、50 个 `$…$` 单元；ch12：1 个 `gather`、7 个 `$$…$$`、147 个 `$…$` 单元（147+7＝154，与交接卡「154 个公式」口径相符，另 1 个带 `\label` 的 gather 也一致）。`\nonumber` ch11 1/1、ch12 0/0；两边都无 `\text{…}`。上下标、$\wt$、$\wh$、$\s{2\rho,\omega}$、箭头方向、`\boxtimes`、`\sum` 上下限、`\restr` 等均未改。`$` 数 ch11 108、ch12 322，均偶。行内 $…$ 原子的出现次序只因中文语序前后调换（如 $E$ 与 $(\wh G)^I$ 换位），多重集均 50/50、147/147 全同，无缺项。
- **结构／引用／编号**：ch11 的 8 个 `\label`（`defi-beta-avant-Grass-lissite`、`Hecke-Grass-lissite`、`morph-delta-defi-Grass`、`lemme-oubli`、`def-kappa-eps-J`、`kappa-tilde-I1-Ik`、`kapp-eps-J-lemme-smooth`、`defi-W-Elin`）与 ch12 的 4 个（`thm-geom-satake`、`coalescence-Gr-section1-thm`、`contrainte-commutativite`、`rem-Satake-Gad-texte`）名称、次序全同。引用命令按出现顺序全同：ch11 `\ref` 2、`\eqref` 0、`\cite` 5、`\remref` 2；ch12 `\ref` 0、`\eqref` 2、`\cite` 15、`\remref` 2、`\propref` 1。环境 `\begin`/`\end` 序列全同（ch11 10 对、ch12 8 对），无增删环境、无改 label／cite 键。数字引用 3.1、A.12、6.3、3.9、9.9、3.6、2.6（两见）全部保留。无 TODO／待译／残留法文成句。
- **术语（按 12:17 新 glossary 复核）**：与冻结表一致的已核项包括 `petit→小态射`、`modification→修正`、`faisceau pervers→反常层`、`faisceau d'intersection→相交层`、`équivariant→等变`、`ind-objet→ind-对象`、`structure de niveau→level 结构`、`coracine→余根`、`place→位`、`caractère→特征标`、`poids→权`、`décalage→平移`、`torsion à la Tate→Tate 扭转`、`foncteur tensoriel→张量函子`、`catégorie tensorielle→张量范畴`、`foncteur fibre→纤维函子`、`fonction sphérique→球函数`、`strate fermée→闭分层`、`universellement localement acyclique→普遍局部无环`、`produit de fusion→融合积`、`produit de convolution→卷积积`，以及改后的 `torseur tautologique→万有主丛`。`交换性约束`、`反常规范化` 两处未合冻结，已列 G-01、G-02；本章未出现「共轭」等要查词。
- **交接卡自检**：逐项复算与交接卡一致——ch11 `\label` 8/8、`ref/eqref/cite/remref`＝2/0/5/2、环境序列 20/20、`\ysrc` 47、48、`$` 108（偶）、无 TODO；ch12 `\label` 4/4、`ref` 0、`eqref` 2/2、`cite` 15/15、`remref` 2/2、`propref` 1/1、`\begin`/`\end` 各 8 对、`\ysrc` 49–52、`$` 322（偶）、154 个公式多重集一致。汉字数去注释后 ch11 564（含首行注释恰 567；`mech_report.tsv` 的 564 与去注释口径同）、ch12 1622，与「约 567」「约 1622」相符（仅计数口径差 3 个注释字，不是译误）。`verify_chunk.py` 未重跑（会写 `源码/main_verify_*.tex`，违反只读约束）；已查看既有 `源码/main_verify_ch11.log`、`ch12.log`，error／overfull／underfull／missing 均为 0，与交接声明一致。本地 `mathlocal.cmd lint` 只报跨块未定义引用（`rem-grassm`、`mod-ell`、`defi-W-Elin`），是逐块单跑／后续章尚未入译所致，不是本文错误；`rem-grassm` 见 ch10，`defi-W-Elin` 见 ch11，`mod-ell` 与 `prop-coal-frob-cas-part` 在 `source_fr.tex` 分别位于 L8338、L3836（后批未译）。
- **页锚真实**：`page_anchors.tsv` 的 47→2386、48→2448、49→2497、50→2535、51→2567、52→2607 与源 chunk 页注／译中锚一致。ch11：`\ysrc{47}` 在译 L2（本块首），`\ysrc{48}` 在译 L61（`kapp-eps-J-lemme-smooth` 前）；ch12：`\ysrc{49}` 在译 L6（「此外」前）、`\ysrc{50}` 在译 L34（第一条 rem 内、「性质 a) 与 b)…」前）、`\ysrc{51}` 在译 L54 句内紧接 `$\mc R$` 前、`\ysrc{52}` 在译 L72（「这一选择…」前），与源 chunk 的 L7/L70/L13/L52/L85/L126 及 handoff 的说明一一相符。未把锚当正文加字。

## 范围与整体评价

覆盖 ch11（底本 2386–2489，p47–p48，译 L1–92）与 ch12（底本 2491–2608，p48–52，译 L1–74）的全部正文、公式、环境、注、证明和页锚；逐段读完，未抽样。除上述 2 条冻结词形层面的 G（只要改两个词，不动任何公式）外，译文语义高度忠实：数学命题方向、a)–d) 条件、$\mc A=E$／$\mc O_E$ 区分、正逆同构、量词与否定、引文和所有上下标均与底本相合，未发现 S、重要遗漏或结论层级改变。4 条 A 为可选措辞/指代清晰化，采纳与否不影响数学与交付；无阻断项。

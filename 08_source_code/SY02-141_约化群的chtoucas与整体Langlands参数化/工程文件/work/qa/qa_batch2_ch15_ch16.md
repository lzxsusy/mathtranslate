# SY02-141 第二班独立语义 QA：ch15–ch16

审读对象：`工程文件/work/src_chunks/ch15.src.tex`、`ch16.src.tex` ↔ `源码/chunks/ch15.tex`、`ch16.tex`；并核读 `work/contracts/ch15.md`、`ch16.md`、`work/术语冻结.md`、`work/glossary.tsv`，以及 `work/handoff/ch15.md`、`ch16.md`。未参与翻译；全程只读，未改任何译文、契约、handoff、词表或其它工程文件，未动 git；唯一新建文件是本报告。全文逐段对读（非抽样），并做了全量机械对账。

审读期间 Lead 于 12:17 更新了 `glossary.tsv` / `术语冻结.md` 的「第二班续译补充冻结」；本报告以更新后的 124 行词表与 E 节为准。行号记法：未另注时 `chXX.tex:L` 是译文 chunk 行，`chXX.src:L` 是源 chunk 行；括注的 `source_fr L` 是 `work/source_fr.tex` 底本行。

## 结论表

| 块 | S | G | A |
|---|---:|---:|---:|
| ch15（p58–p62，源行 2924–3137） | 0 | 1 | 4 |
| ch16（p62–p64，源行 3138–3242） | 0 | 0 | 0 |
| **合计** | **0** | **1** | **4** |

**阻断项摘要：无数学阻断。唯一须回改的是 G1：`ch15.tex:143` 的「级结构」未按 12:17 新增冻结词条写成「level 结构」（一处的术语合规，改一词即可）。** 未发现 S 级数学错误。

## S（数学错误）— 无

无。

## G（明显误译／术语错／重要遗漏）— 1 条

**G1**｜译文 `源码/chunks/ch15.tex:143`｜底本 `ch15.src.tex:174`（source_fr 3088）｜原文短引「…qui envoie la structure de niveau $\psi$ sur $g^{-1}\circ \psi$.」｜现译短引「…它把级结构 $\psi$ 送到 $g^{-1}\circ \psi$。」｜问题：`structure de niveau` 的现行冻结译名是「level 结构」（`术语冻结.md` E 节 L58；`glossary.tsv:93`，注「第二班新增；与既有 niveau→level（级）配套」），译文此处作「级结构」，未逐字照用冻结名；`level 结构` 在同书 ch09.tex:56、ch11.tex:23 已用，ch15 仅此一处不一致（ch02.tex:22 也有旧译「级结构」）。数学含义不变。｜建议：把「级结构」改为「level 结构」。｜证据：底本均为 `structure de niveau`；`术语冻结.md:58` 把 `structure de niveau` 列为「level 结构」，`glossary.tsv:93` 同；`ch15.tex:143` 是 ch15–16 中唯一此词形。

## A（可选润色，不影响数学）— 4 条

**A1**｜译文 `源码/chunks/ch15.tex:41`｜底本 `ch15.src.tex:57`（source_fr 2973）｜原文短引「…normalisé relativement à $(X\sm N)^{I}$, et à coefficients dans $E$.」｜现译短引「…它相对于 $(X\sm N)^{I}$ 归一化，系数在 $E$ 中。」｜问题：同一底本短语在 ch01.tex:105／ch01.src.tex:190 作「标准化」，两词同义但跨章不一致；新词表有「normalisation perverse → 反常归一化」（glossary.tsv:108），以「归一化」为词根更贴现词表。｜建议：ch15 保留「归一化」，把 ch01 的「标准化」一并统一为「归一化」（或全项目另定一律）。｜证据：ch01.src.tex:190 的短语与 ch15.src.tex:57 完全相同；本项纯术语一致性，非数学错。

**A2**｜译文 `源码/chunks/ch15.tex:52`｜底本 `ch15.src.tex:74`（source_fr 2990）｜原文短引「…ne se factorise pas par le quotient par $\Xi$…」｜现译短引「…不经过模 $\Xi$ 的商分解…」｜问题：「经过……的商分解」略拗口，但数学方向（不 factoriser／factoriser）正确；此系 ch03.tex:46 的同一句同一译法，前次 QA（`qa_ch03_ch04.md` A-05）已列而尚未改。｜建议：可一并改作「不能经由模 $\Xi$ 的商因子化……但其与遗忘态射的复合却可以」。｜证据：ch03.tex:46 与 ch15.tex:52 措辞相同；源文方向逐字未改。

**A3**｜译文 `源码/chunks/ch15.tex:127`｜底本 `ch15.src.tex:155`｜原文短引「…sa composante en la place $v$…」｜现译短引「…以 $K_{N,v}$ 记它在位 $v$ 处的分量…」｜问题：「在位 $v$ 处」叠用「位」「处」，稍拗口。｜建议：「以 $K_{N,v}$ 记它在 $v$ 处的分量」。｜证据：句义、量词与记号均无误，仅汉语搭配。

**A4**｜译文 `源码/chunks/ch15.tex:61`｜底本 `ch15.src.tex:85`（source_fr 3000）｜原文短引「…avec le morphisme étale d'oubli du niveau…」｜现译短引「将其与遗忘级的平展态射…」｜问题：「遗忘级」三字连读易被当作名词；按新词表 `structure de niveau → level 结构`，"level" 保留在中文里更清楚（同章 G1 也涉及该词表）。｜建议：「将其与遗忘 level 的平展态射…」或「将其与遗忘 level 结构的平展态射…」。｜证据：此处源文只是 `oubli du niveau`（不是 `structure de niveau`），原文没有「结构」，写成「遗忘 level 的」已足；仅可读性。

## 存疑（不计，不阻断）

- `complètement radiciel / totalement radiciel` 的「完全根性的」在 `术语冻结.md:70` 明注「暂统一……译名待专家复核」，故照现约定使用不算错；留待专家裁定（glossary.tsv:120 同）。
- p64 的 `\ysrc{64}` 放在证明之前而非物理页首的 itemize 续尾；这与 `contracts/ch16.md` 明定的「p64（3229，`\noindent{\bf Démonstration.}` 前）」一致，页码内容均真（见下），不另计问题。

## 交接卡自检、页锚与机械核验

- **交集范围**：`ch15.src.tex` 224 行 ↔ `ch15.tex` 176 行；`ch16.src.tex` 113 行 ↔ `ch16.tex` 104 行，均逐段读完。删注释后，源 chunk 与 `source_fr.tex` 的 2924–3137、3138–3242 两区间逐行一致（含末尾空行，去注释后 215/106 项）。CJK 汉字实算 ch15=1125（handoff 写「约 1128」，差 3，属约数；`mech_report.tsv`、`build_report_batch2.md` 亦记 1125）、ch16=559（与 handoff 一致）。
- **结构/引用**：ch15 `\label` 13/13 且同序；引用类命令共 11 条（`\ref`2、`\eqref`2、`\thmref`2、`\propref`2、`\remref`1、`\corref`1、`\constructionref`1），键名、种类、次序与源全同；`\cite` 7/7；begin/end 19/19 同序，`\item` 2/2。ch16 `\label` 8/8 同序；引用 10 条（`\ref`1、`\eqref`1、`\propref`5、`\remref`1、`\corref`2）全同；`\cite` 3/3；begin/end 14/14 同序，`\item` 3/3。ch16 handoff 所列 label/ref/eqref/cite/propref/remref/corref 计数经实测全部相符；ch15 handoff 只列了字面 `\ref`/`\eqref`/`\cite`，未列 `\thmref` 等 5 类，实测这些也全部同源。无 TODO／待译；去掉数学段与注释后只剩人名与惯用专名（Drinfeld、Frobenius、Tate、Weyl、Mirkovic–Vilonen、Harder–Narasimhan 等），无成句法文残留。
- **数学段**：ch15 抽到 169 段（行内 149、`$$…$$` 13、gather 7），ch16 41 段（行内 32、`$$…$$` 2、gather 6、gather* 1）；源／译去空白后**多重集逐字相等**（ch15 169=169、ch16 41=41）。ch15 只有 10 处左右相邻行内式的短移位（随中文语序，如「Z(F)\Z(A) 在 Cht 上有显然作用」「G 的一族支配余权」），逐处核过指认对象未变；ch16 只有把 $q^{-d/2}$ 随「把标量……并入」前置、以及 `\text{ si / et / sinon. }` → `\text{ 若 / ； / 否则. }` 这一处语法词汉化。CD 块 1/1、`pmatrix` 2/2、`xymatrix` 1/1 去空白后与源逐字相同（ch16 CD 的右上 `(I_{2},...,I_{1})`、右列两 ε 上标、右列分母 $x'_i$ 均照源；ch15 Hecke 图的上行 `\big((K_N\cap gK_Ng^{-1})/K_{N'}\big)`、下行 `\big((K_N\cap g^{-1}K_Ng)/K_{N'}\big)`、`@>g>\sim>`、`pr_1/pr_2` 均照源）；gather/gather* 除 ch16 已披露的 `\text` 外与源一致，源 `{\it égale}`/`{\it incorpore}` 译为 `\emph{等于}`/`\emph{并入}`（2/2）。
- **页锚真实**：用 pypdf 抽取底本 PDF 页首与 `page_anchors.tsv` 互证：p59→source line 2938（`sur lequel det…`），p60→2999（`En le composant`），p61→3060（`…\phi_1,\sigma\big)$$ tels que…`），p62→3110（`tel que la ligne inférieure`），p63→3171（`Remarque 3.2`），p64→3229（`Démonstration.`）。译文 `\ysrc`：ch15 在 L15/60/119/161 各一次（59–62），ch16 L34/56 各一次（63–64）；均位于对应源行内容的最近合法边界（多处在句中断点，未插入数学模式）。ch15 无重复 p58 锚，ch14 的 `\ysrc{58}` 在 ch14.tex:122，衔接连续。p64 的物理页首实际是 itemize 续尾（`— F…`），\ysrc{64} 按契约放在证明前，页码与内容归属仍正确（见「存疑」）。
- **编译自检**：实读 `源码/main_verify_ch15.log`、`main_verify_ch16.log`：error=0、Overfull=0、Underfull=0、Missing character=0，与 handoff 相符。两份 standalone log 另有 undefined 17/8 条（单块编译时指向未纳入的其他块标签，属正常，handoff 也未声称 undefined=0；全阶段 build 报告同样是 63 条未定义引用，待 §4 以后）。另跑只读 `mathlocal.cmd lint`：ch16 通过；ch15 仅 2 条「本段未定义引用」`lissite-Cht-Grass`、`rem-Jkl`（跨块引用，非结构错），环境、花括号、`\left/\right`、重复 label 无确定性错误。
- **交接卡其它数**：ch15 `\ysrc` 4 条（59–62）对；`$` 350/350 对；ch16 `$` 72/72、`$$` 2/2、`\ysrc` 63/64 各 1 对。除上面「约1128 vs 1125」外无数字出入。

## 指定重点的逐项复核（全部通过）

- `variante-lem-var-etale`：定义式 `h_1(w)=\Frob_Z(f(w))`、`U'` 的 `φ∘h1`/`φ∘f`、`det(∂k_i/∂y_j)` 可逆条件、`g_i=x_i-f_i^q`、pmatrix 两行与 `\Id_m` 的等式、`h_2:U→T` 平展结论，逐一与 `ch15.src.tex:7–34` 一致；无漏假设、向量词未改。
- `defi-F-NIomega`（`ch15.tex:40–42` / src 56–58）：`normalisé relativement à (X\sm N)^I` 与「系数在 $E$ 中」两句均在；「相对于…归一化」的换词问题见 A1，数学未改。
- 三个 IC 推论及 remark：`cor-IC-produit` 的 `λ_{N,I}^{(I_1,...,I_k)}` 与 `\epsilon_{N,(I),…}^{…}`、`cor-IC-produit-gen` 的 `λ_{N,(I_1,...,I_k)}^{(I_1,...,I_k)}` 与内层 `S_{I_j,\boxtimes_{i∈I_j}V_{ω_i},E}^{(I_j)}`、`isom-gamma2-bis` 的 `λ^{(J_{j,l})}`/`ε^{(J_{j,l}),Ξ}`/`S^{(J_{j,l})}`、`cor-strates` 的 `π_{(I'_1,…,I'_{k'})}^{(I_1,…,I_k)}` 与 `R(π)_!` 公式，全部下标、上标、方向、括号与源一致；`cor-IC-produit` 左右两项的 `N,I` 与 `(I)` 差异照源未混。
- Hecke 对应（`ch15.tex:126–175` / src 154–221）：`K_N`, `K_{N,v}`, `\mf T`, `g∈G(A)`, `g_v∈K_{N,v}` ∀v∉T，`\Gamma_N(g)` 的「可表、有限、平展」、只依赖双陪集、`N'` 条件与 `|N'|=|N|∪\mf T`、上方箭头 `g` 及右作用送 `ψ→g^{-1}∘ψ`、`κ` 及 `μ+κ` 上界、`t∈T` 的 `λ_t` 余权与 `G(O_t)\backslash G(F_t)/G(O_t)` 的对应、`κ_0` 与 `ψ_0` 的相容、`\Gamma_N-pr1/2` 上下行标签，全部保留；CD 与 xymatrix 的箭向、上下标、`\kappa_i`、`\ta\kappa_0` 逐格一致。
- ch16 `incl-Frob-p1/p2`：p1 是 `(\Fr)^{-1}(Cht^{rotated,≤μ}) ⊂ Cht^{original,≤μ+\sum_{i∈I_1}\omega_i}`（逆像、方向与上界均对，`\Fr` 有 `^{-1}`）；p2 是 `\Fr(Cht^{original,≤μ}) ⊂ Cht^{rotated,≤μ-w_0(\sum_{i∈I_1}\omega_i)}`（正向、负号、`w_0` 全对）；`w_0` 为 Weyl 群最长元一句在。文字「不保持截断而作用于归纳系统」未反译。
- ch16 `action-frob-partiels-IC`：拉回方向为 `(\Fr_{I_1,N,I}^{…})^{*}\big(\mc F^{(I_2,…,I_k,I_1)}\big) ≃ \mc F^{(I_1,…,I_k)}`（源指标在拉回层上，目标指标在右边），与源一致；`q^{-d/2}` 的并入约定、`d=\dim\Gr_{I_1,\omega_1}^{(I_1)}`、修正交换约束句均保留。
- ch16 `prop-IC-produit-Fr-partiels`：CD 上行为 `Cht^{(I_1,…,I_k)}/Ξ → Cht^{(I_2,…,I_1)}/Ξ`（源文此处的省略上标照录），左右 ε 分别为 `(I_1,…,I_k)` 与 `(I_2,…,I_1)`，下行为 `∏_{j=1}^k \Gr_{I_j,(\omega_i)}^{(I_j)}/G^{ad}_{\sum_{i∈I_j}n_i x_i} → ∏_{j=1}^k …/G^{ad}_{\sum_{i∈I_j}n_i x'_i}`，箭头标 `\Frob_1\times\Id`；上行、右列、右下列 `x'_i` 及 `\Frob_1\times\Id` 均对。`\boxtimes_j \mc S_{…}^{(I_j)}`、`F_1` 的 `\Frob_1^{*}` 方向、`F_1\times\Id`、两条 `λ` 及比较同构相容的列表、证明中「上行/下行、`q^{-d/2}` 来自 F_1、不改腿序故无符号问题」、末注「相差完全根性局部同胚意义下笛卡尔」（`G^{ad}_{\sum_{i∈I_1}n_i x_i}` 的 Frobenius）全部一致。
- ch16 §3 其余：`\Fr` 循环公式的两行 tuple 链、`x'_i` 的定义（`i∈I_1` 取 `\Frob(x_i)` 否则 `x_i`）、`composee-frob-partiels` 的六个箭头及省略上标 `(I_2,…,I_1)`、`(I_k,…,I_{k-1})`、交相关层的证明与 `(I_2,…,I_k,I_1)` 的对称性均照源，未改顺序。

## 范围与整体评价

范围：ch15、ch16 全文（含全部环境、公式、CD/pmatrix/xymatrix 图、证明、remark、页锚与交接卡自检），逐段、逐句、逐公式对照，无抽样；并核了 `source_fr.tex` 对应区间与底本 PDF 页界。全部术语按审读时最新词表核过，未发现其他违冻结项。译文对底本的数学内容、量词、条件、方向、上下标、循环顺序与引用均忠实；唯一 G1 是审读期间新冻结所称「level 结构」的一处词形（语义无差，改一词即可），4 条 A 均为可选措辞或跨章词形统一。整体评价：**忠实、可直接放行**；无 S 级数学错误，无数学阻断项。

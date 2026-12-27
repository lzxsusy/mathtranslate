# SY02-141 第二班独立语义 QA：ch13–ch14

**S=0；G=0；A=5；阻断项 0。**

- 审读对象：源文 `工程文件/work/src_chunks/ch13.src.tex`、`ch14.src.tex`；译文 `源码/chunks/ch13.tex`、`ch14.tex`；`工程文件/work/contracts/ch13.md`、`ch14.md`；`工程文件/work/术语冻结.md`、`work/glossary.tsv`；`工程文件/work/handoff/ch13.md`、`ch14.md`。
- 记法：**译 L**＝`源码/chunks/chXX.tex` 行号；**底本行**＝`工程文件/work/source_fr.tex` 行号；**源 chunk L**＝`工程文件/work/src_chunks/chXX.src.tex` 行号。
- 读法：全文逐段、逐句对照（不抽样）；公式、符号、环境、label、引用、`\text`、页锚与交接卡自检均另做全量机械复核。除新建本报告外未改任何文件、未动 git。
- 审读期间（12:17–12:18）Lead 已把 ch13/ch14 的 `étale` 统一为「平展」并更新 `术语冻结.md` 第 71 行与 `glossary.tsv` 第 122 行；本报告以改后译文为准并重跑了全部比对。改后行号未变。

## 结论表

| 块 | S | G | A |
|---|---:|---:|---:|
| ch13 | 0 | 0 | 2 |
| ch14 | 0 | 0 | 3 |
| **合计** | **0** | **0** | **5** |

S（数学错误）无；G（明显误译／术语错／重要遗漏）无；**阻断项：无**。5 条 A 均为可选措辞或排版，不改变数学内容、量词或条件。A-01 跨两章，按首发位置计入 ch13，合计不重复计。

## S（0 条）

无。

## G（0 条）

无。

## A（可选，5 条）

### A-01　「平展Galois」中间缺空格（ch13 L80，并见 ch14 L113）
- 编号：A-01
- 译文行：ch13 L80；并见 ch14 L113
- 底本行：2700；2889
- 原文短引：`revêtement fini étale et galoisien`／`un revêtement étale galoisien`
- 现译短引：「……的有限平展Galois 覆盖」「……的一个平展Galois 覆盖」
- 问题：Lead 把 `étale` 统一为「平展」后，原 `étale Galois` 的空格随之消失；全篇其余中西文间均留半角空格（如「Galois 群」「平展拓扑」），此处两例不一致。纯排版。
- 建议：改为「有限平展 Galois 覆盖」「一个平展 Galois 覆盖」。
- 证据：改后全文检索「平展」：ch13 共 1 处、ch14 共 12 处；只有这两处紧贴 Galois，无其他 `平展Galois` 或残留 `étale`。

### A-02　定义句「如下数据……与……分类相同的数据……再加上……」略绕（ch13 L14–17）
- 编号：A-02
- 译文行：ch13 L14–17
- 底本行：2623–2627
- 原文短引：`qui classifie les mêmes données i)--iii) (de la \defiref{defi-Hecke}) que … plus un isomorphisme σ …`
- 现译短引：「为 $(X\sm N)^{I}$ 上分类如下数据的 ind-叠……：与 [Hecke …] 分类相同的数据 i)--iii)（见 …），再加上一个同构 …」
- 问题：`les mêmes données … que … plus un isomorphisme` 的一套并列宾语被「如下数据的 ind-叠：」与「再加上」拆开，初读要把「如下数据」接回上一句；意思无误。
- 建议：「……的 ind-叠（相应地，叠），它分类的数据为：与 [Hecke …] 相同的数据 i)--iii)（见 …），外加一个同构 σ……」。其余不动。
- 证据：源 chunk L20–26；全量数学片段比对相同，无增删条件。

### A-03　ch14 的「开集」宜作「开子叠」（与 ch13 用语一致）
- 编号：A-03
- 译文行：ch14 L113
- 底本行：2886
- 原文短引：`on va démontrer la proposition pour l’ouvert $\Cht_{N,I,\underline{\omega}}^{(I_{1},...,I_{k}), \leq \mu}$`
- 现译短引：「固定 μ，我们将对开集 $\Cht_{…}^{…,\leq\mu}$ 证明该命题。」
- 问题：该对象是 $\Cht$ 的开子叠，不是概形开集；ch13 L48、L64 均作「开子叠」。此处译「开集」只是用语放宽，不影响所指。
- 建议：改「开集」为「开子叠」。
- 证据：ch13 同词 `l’ouvert` 的译文作「开子叠」；源 2886 只称 `l’ouvert`，未断言是概形。

### A-04　κ 条件句被长公式隔断，宜补「其」（ch14 L114–119）
- 编号：A-04
- 译文行：ch14 L114–119
- 底本行：2890–2896
- 原文短引：`où κ est tel que pour tout point … tous les G-torseurs G_j appartiennent à Bun_{G,N}^{≤ μ+κ}`
- 现译短引：「其中 κ 使得：对 $\Hecke_{…}^{…\leq\mu}$ 中的任意点 [公式] 的所有 $G$-主丛 $\mc G_j$ 都属于 $\Bun_{…}^{…}$」
- 问题：「对……任意点 [公式] 的所有……」把限定语挂在「点」后，隔着一整段行间公式，读者要回看才知是所有 $\mc G_j$ 属于该空间；补一个「其」即可。
- 建议：「……中的任意点 [公式]，其所有 $G$-主丛 $\mc G_j$ 都属于 $\Bun_{G,N}^{\leq\mu+\kappa}$。」
- 证据：源 2890–2896 的 `pour tout point … tous les …`；数学片段与 $\kappa$ 的依赖关系未变。

### A-05　「提高级」「对概形叙述的」可改得更顺（ch14 L119）
- 编号：A-05
- 译文行：ch14 L119
- 底本行：2896
- 原文短引：`La raison pour laquelle on augmente ainsi le niveau est que le \lemref{variante-lem-var-etale} ci-dessous est énoncé avec des schémas.`
- 现译短引：「之所以这样提高级，是因为下面的 \lemref{…} 是对概形叙述的。」
- 问题：「提高级」易读成「提高等级」；「对概形叙述的」为 `énoncé avec des schémas` 的直译，稍不顺（术语表规定 niveau 作 level（级））。
- 建议：「之所以这样增大 level（级），是因为下面的 \lemref{…} 是以概形来陈述的。」或「……这个引理是用概形来表述的。」可选。
- 证据：源 2896 同句；对比 glossary「level（级）」条；语义未变。

## 存疑（不计入 S/G/A）

无。此前 ch03–ch04 QA 所记 `étale`／「平展」跨章不一致，已由 Lead 在本次审读期间统一为「平展」并更新术语表，改后复检通过，不再列存疑。

## 已核通过项（全量）

### 机械一致性（改后重跑，均去空白归一化逐项比对）
- **label**：ch13 10/10、ch14 10/10，名称与出现次序均与底本完全相同。
- **交叉引用**：ch13 `\ref` 3、`\eqref` 4、`\cite` 7、`\propref` 2、`\remref` 1、`\defiref` 1；ch14 `\ref` 4、`\eqref` 10、`\cite` 5、`\propref` 1、`\lemref` 2、`\remref` 3。命令、键与次序全部同源。
- **环境**：ch13 begin/end 各 10（defi 2、rem 2、gather 3、notation 1、prop 1、construction 1）；ch14 各 13（prop 3、gather 6、itemize 2、rem 2）；嵌套配对，名称序列与底本一致；ch14 `\item` 5/5。
- **数学**：ch13 行内 119、`$$` 7、gather 3，全部逐字相等；ch14 行内 116、`$$` 22、gather 6，除下面一处 `\text` 外逐字相等。上下标、括号、`\isom`、`\restr`、`\wt`、`\ta`、`\wc` 等宏均未动。
- **`\text` 与强调**：ch13 两处 `\text{({\it resp.} }` 原样保留；ch14 唯一 `\text{ \ et \ }` 按句改「与」（源 2920／译 L138），是唯一数学段内的文字改动，语法词功能不变。ch13 的 `{\em admissible}` 改 `\emph{可容许}`；其余 `{\it resp.}` 以「相应地／分别」译出，均为原文显式 `resp.` 的等义表达。
- **数字**：源文引用的 2.3、3.2、2.16、2.20、定理 2、第 4 节等及条件中的数字逐项相同；除新增页锚值外无数字差异。源文排印笔误 `mais mais`（源 chunk L108）、`etaient`（L75）、`préccédente`（L42）未照搬，按文意正确译出。
- **编译日志（只读复算）**：`源码/main_verify_ch13.log`、`main_verify_ch14.log` 均 error=0、Overfull=0、Underfull=0、Missing character=0，与交接卡一致。
- **页锚**：ch13 `\ysrc{53}` 在 `rem-chtoucas` 前、`\ysrc{54}` 在证明段前；ch14 `\ysrc{55}` 在「（其中回顾…」前、`\ysrc{56}` 在「由于…」前、`\ysrc{57}` 在 $\mc U$ 公式后「为由…」前、`\ysrc{58}` 在 $\mc W$ 公式后「为由…」前。用 PDF 逐页抽文核对：p53 起于 `Remarque 2.2`；p54 起于该证明段的 `il se réduit…`；p55 起于 `(où l’on rappelle…`；p56 起于 `Comme…`；p57、p58 起于 `obtenu…`。p54 的换页点在段中，锚取「所在或最近的段首」即证明段首，符合约定与 contract；无重复 p54，p52 锚在 ch12 末尾，无缺锚。
- **交接卡自检**：ch13 的 label、引用、环境、`\ysrc`、`$` 266、`$$` 14、行间式 10（7 个 `$$` + 3 个 gather）、行内式 119 等计数复算全部属实；ch14 的 label 10、ref 4、eqref 10、cite 5、propref 1、lemref 2、remref 3、prop 3／gather 6／itemize 2／rem 2、`\ysrc` 55–58、`$` 320 偶数均属实。交接卡所记源行 2700（b) 处 `\Cht_I` 无 N 下标）、2660（`\mr{Hecke}`）与 108／75／42 三处笔误亦逐条查实，译文均照录或按义译，没有擅改数学。
- **改稿后的交接卡同步事项（不计 S/G/A）**：handoff 仍写「étale Galois 覆盖」及改前汉字数「约 722／约 1005」（现正文汉字 724／1027），Lead 可顺带更新。ch14 handoff 的「唯一 \text 内 et」等其余自检仍未受影响。

### 逐段语义核对（通过）
- **ch13**：题首的「除命题 \ref{lissite-Cht-Grass}、\ref{lissite-Cht-Grass-gen} 外取自 \cite{var}」；defi-chtoucas 的 $I$ 有限、$k$、划分、$N$ 有限子概形、ind-叠／叠、「同样的数据 i)–iii) 再加保持 level 结构的 σ」；纤维积描述；i)–iii) 的支撑与 $\psi_j\circ\phi_j|_{N\times S}=\psi_{j-1}$；闭子叠与 $G_0\in\Bun_G^{\le\mu}$ 的开子叠；rem a) 的 $G(\mathcal O_N)$ 作用、b) 的 $GL_r$ 例子；notation 的腿、特征态射及两种限制；defi-adm 的 $[\sum\omega_i]=0$；rem-adm 的支配余权—支配权—不可约表示双射与 $Z_{\wh G}$ 平凡作用；prop a)–e) 的 Deligne–Mumford 叠、局部有限型、拟射影概形对有限群的商、$N$ 空时改限 $U^I$、$b)$ 的「有限平展 Galois 覆盖＋Galois 群 $G(\mathcal O_N)$」以及 c)–e) 各自前提；证明中 c) 显然、d) 归约至 $I=\emptyset$ 与 $\Cht_{N,\emptyset,0}^{(\emptyset)}$；construction-oubli-cht 的相邻块合并、$I'_{j'}$ 公式与保持对象；最后的 $\epsilon$ 定义式、$G_{\sum n_ix_i}$-主丛与点的描述及三条 ref——均逐句对应，未见漏译、增译或量词／条件改变。
- **ch14**：`lissite-Cht-Grass` 的光滑性及维数式；证明中目标上的光滑局部性、对任意 $S$、$z$ 的等化子 $Cht-prod-S$、$b_1$ 与 $b_2=(Frob\times Id)\circ(a_z,Id)$、$a_z$ 的修改定义、$\wt\psi$ 细化 $\psi$、扩张 $\check{\mc G}_i$、三条 $b_1/b_2$ 性质及 Frob 导数；从 $\gamma$ 到 $\prod_j\Hecke$ 的态射与 $\epsilon^{(I_1,\ldots,I_k)}$ 的复合定义；`lissite-Cht-Grass-gen` 及用 $\wt\kappa$ 的证明；`rem-Jkl` 的划分与一般 $\epsilon$；Drinfeld 证明的推广与闭分层评注；`thm-locisom` 的平展局部同构与相容性、$\alpha_j\times(x_i)$、$\theta_j$、$\mc U$、$\beta$、`alpha-x_i`／`élément-Cht-proof-locisom`／`fam-G-psi`；无 label 的推广 rem；证明中固定 $\mu$、对 $N'\supset N$ 的平展 Galois 覆盖、充分大 $N$、$\kappa$ 与 $\Bun_{G,N}^{\le\mu+\kappa}$、$\mc W$、$p_0,p_k$、$(p_k,\beta)$ 的平展、$\mc U$ 的等式及最后引理 $W=\mc W,Z=…,T=…,h=(p_k,\beta),f=p_0$——均逐句对应，无漏句、无附加数学断言。

## 范围与整体评价

范围：ch13（底本 2611–2747，PDF p52–54，锚 53–54）与 ch14（底本 2748–2923，PDF p54–58，锚 55–58）全文，含全部段落、公式、环境、引用与页锚。逐段读完后未发现 S 级数学错误或 G 级误译／术语错／重要遗漏；公式、量词、条件、label 与引用与底本完全同构，页锚真实，交接卡自检（除 Lead 刚改稿带来的汉字约数与术语词已过期外）可复核且属实。整体为忠实、可直接放行的全译；只余 5 条不阻断的可选措辞／空格建议。

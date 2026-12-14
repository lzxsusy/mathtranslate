# S3 验收报告（a）· SY02-150 ch01–ch09（§1–§5）

> 验收手：v150a（判断档，最高强度）｜日期：2026-12-13｜范围：`源码/chunks/ch01.tex`–`ch09.tex`（§1–§5；§6 起属 ch10–ch13，另一位验收手）
> 底本：Genestier–Lafforgue, *Chtoucas restreints…*（arXiv:1709.00978，法文）；`工程文件/work/source_fr.tex` + `pages/p001–p047.txt`
> 依据文件：`通读笔记.md`、`chunks.json`、`glossary.tsv`、`definitions.tsv`、`updates/ch0*.{di,defs}.tsv`、`contracts/*.md`
> 姊妹件：`工程文件/work/勘误表_a.tsv`（13 条）

---

## 一、方法（可复核）

1. **术语**：对 ch01–ch09 逐条 grep 正/误形（`邻近链`/`邻近闭链`、`一致化元`/`一致化子`、`分划`/`划分`、`分拆`、`coalescence`/`fusion`、`合并`/`融合`、`torseur`/`torsor`、`shtuka`、`γ-因子`、`主丛` 等），并回查 `glossary.tsv` 与 `contracts/*.after.md` 的定名依据。
2. **结构**：用脚本逐块对齐 `工程文件/work/src_chunks/chNN.src.tex`（法文）与译本，比较 ① `\section/\subsection` 序列；② 定理类环境**类型序列**（thm/prop/lem/rem/defi/notation/construction/rappel）；③ `\xymatrix`/`CD` 计数；④ `\label`/`\eqref`/`\ref`；⑤ gather/align 等显示公式体，做**成对逐字符比对**（去空白、`\text{}`、`\dots` 等排版归一后）。
3. **\ysrc**：抽 ch05（p17–21）、ch08（p28–32）各 5 段，逐段回查 `pages/pNNN.txt` 首句。
4. **编译**：`python 工程文件/work/verify_chunk.py chNN`（改块后重跑）；另检 `源码/main.log`（全稿 42 页，2026-12-13 14:45 版）。

---

## 二、术语 grep 结论（本范围）

| 要求 | 实测 | 判定 |
|---|---|---|
| `chtouca` 保留 | `shtuka` **0**；`chtouca` 21 处（ch02 3、ch03 1、ch04 6、ch05 6、ch06 5） | ✅ |
| `邻近闭链`（禁「邻近链」） | 「邻近链」**0**；「邻近闭链」11 处（ch02 1、ch04 1、ch05 1、ch06 4、ch07 2、ch08 2）；ch05 L167 译注已与术语表对齐 | ✅ |
| `一致化子`（禁「一致化元」） | 「一致化元」**0**；「一致化子」2 处（ch02 L9、ch06 L61） | ✅ |
| `划分`（禁「分划」） | 「分划」**0**；「划分」4 处（ch06 3、ch07 1）；**另检出 ch03「有序分拆」2 处** | ⚠️ 已改（勘误 A-01） |
| `合并`(coalescence)／`融合`(fusion) 不混 | 本范围两者**皆 0 次**；`coalescence` 全底本 0 次，`fusion` 仅 ch11「isomorphismes de fusion」＝「融合同构」（另 1 处为「confusions」子串） | ✅（无混用；术语表该条存疑，见 A-13） |
| `巡游算子` | 4 处（ch01 3、ch02 1）；无「游走算子」 | ✅ |
| `受限 chtoucas` | 「受限 chtoucas（叠）」10 处 + 单数「受限 chtouca」2 处，单/复数与原文 `chtouca restreint`／`chtoucas restreints` 对应 | ✅ |
| `上同调对应` | 12 处（ch06 1、ch08 1、ch09 10） | ✅ |
| `γ-因子` | 本范围 **0** 次（§7 属 ch11，越界）；无「gamma 因子/γ 因子」变体 | ✅（不适用） |
| `非分裂群` | 本范围 **0** 次（§9 属 ch13）；ch05 L139「非分裂情形」指本文假设，非误用 | ✅（不适用） |
| `幂幺根` | 全底本 `unipotent` **0** 次，术语表为预置条 | ✅（不适用） |
| `主丛`（禁 torseur 直留） | `torseur`/`torsor` **0**；「主丛」27 处（ch02 1、ch03 14、ch04 10、ch05 2） | ✅ |
| 人名原样 | Drinfeld、Bernstein、Langlands、Deligne、Gabber、Laumon、Orgogozo、Beilinson、Beauville–Laszlo、Eisenstein、Verdier、Harder–Narasimhan、Hensel、Satake、Weil、Frobenius、Richardson、Cong Xue、Li–Huerta、Fargues–Scholze、Zariski、Noether、Levi、Mumford 均未音译；未检出「朗兰兹/伯恩斯坦/亨泽尔/拉福格/德林费尔德/贝林松/阿贝尔化」等形 | ✅ |

**附带发现（不在清单内、但属同性质）**：`propre` 译名在本卷分裂——ch09「正常基变换」4+「正常的」2、ch08「正常满射」1，而 ch06/ch07/ch11 作「紧合」（勘误 A-03，待裁）；另 `level/niveau` 有 4 种写法（A-09）。

---

## 三、结构结论

1. **标题/小节**：§1–§5 标题 5/5 与原文对应（陈述／受限 chtoucas／使用邻近闭链在一般基上的构造／Drinfeld 引理的局部变体／上同调对应的图表）；原文 §1–§5 **无 subsection**，译本亦无。§2 的 `\label{para-cht-res}`、ch01 的 `\label{para-enonce}`（原文 §1 无 label，属补充、未被引用，无害）均在位。
2. **定理类环境**：共 **44** 个，逐块类型序列与原文**完全一致**（ch01 3、ch02 5、ch03 8、ch04 5、ch05 4、ch06 1、ch07 5、ch08 8、ch09 5）；`main.tex` 用 `\newtheorem{…}[thm]` + `[section]` 共享计数器，故装配后编号与原文逐一对上：
   - §1：定理 1.1／注 1.2／命题 1.3／引理 1.4／注 1.5–1.6；
   - §2：注 2.1／记号 2.2／引理 2.3／定义 2.4／记号 2.5／注 2.6–2.7／引理 2.8／构造 2.9／记号 2.10／定义 2.11／注 2.12–2.14／定义 2.15／命题 2.16／引理 2.17／注 2.18–2.19／引理 2.20；
   - §3：记号 3.1／命题 3.2／注 3.3／引理 3.4–3.9／注 3.10–3.12；§4：引理 4.1–4.3；§5：回顾 5.1／定义 5.2／引理 5.3。
   以上编号均经 `pages/pNNN.txt` 原文标号逐条核对，**不升不降**；`\eqref` 指向的编号抽查亦对得上（如 (3.15)=`K1k-s-spec-Frob`、(3.16)=`eta-s-spec-Frob`、(3.17)=`spec-eta-K1..k`、(2.27)/(2.28)=`corresp-coho-frob-partiels`/`oubli-cycles-proches`、(2.14)=`morp-glob-restr`）。
3. **xymatrix/CD**：`\xymatrix` **11** 个（ch02 2、ch05 1、ch06 2、ch07 1、ch08 1、ch09 4），逐块与原文数一致；`CD` 环境两侧均 0（原文用 `xymatrix`，非 amscd）。节点/箭头/标签抽查 ch05 p21、ch07 p24、ch08 p30、ch09 p35/p36，逐项一致（含 ch09 p36 的 `\wt A/\wt B/X_2/Y_2` 四行图与 (5.1)(5.2) 两式）。
4. **\ysrc 抽查**：ch05 的 17/18/19/20/21 与 ch08 的 28/29/30/31/32 共 10 段，逐段以 `pages/pNNN.txt` 首句核对，**全部命中**（如 ch05 p17 = 记号 L + 命题 2.16 + 证明起句；ch08 p31 = (3.19)(3.20)+注 3.10–3.12；p32 = §4 标题 + 引理 4.1）。两块 `\ysrc` 数分别为 19、25（含行内与独立行）。
5. **\zhnote 来源标记**：**27** 条（ch01 3、ch02 4、ch03 4、ch04 2、ch05 3、ch06 3、ch07 3、ch08 3、ch09 2），**全部**含「[来源：原文 §X，pN。…]」，无缺来源者。
6. **\eqref / 待装配**：范围内 `\eqref` **82** 处、`\ref` **46** 处，目标**全部**能在 ch01–ch13 找到定义；全稿编译（`源码/main.log`）仅 **1** 处 undefined＝`thm-intro`（引言定理 0.1，`源码/front/引言.tex` 目前 22 字节占位）→ 记**待装配核**（A-05），非 ch01 缺陷。除此之外无 `??`。
7. **ch03 重复 label（原文自带）**：`formule-rem-grassm-intro-loc` 在 ch03 L38/L74 各一次，**底本同样重复**（`source_fr.tex` L754、L828）；ch01–ch13 无 `\eqref` 指向它，故全稿仅 1 条 `multiply defined` 警告、编号仍为 (2.2)(2.3)。**判定：作者笔误，非译者错误，保留不改**（A-04）。
8. **显示公式保真**：逐块成对逐字符比对，除①ch01 去掉原文多余右括号（DI-03 已记录）、②`\text{}` 汉化、③`...`→`\dots`、④ch05 有 10 处 `$$` 被改写为 `\[`/`gather*`/`align*`/`aligned`（A-06，数学内容逐 token 一致：`\sum` 71/71、`\tuv` 19/19）、⑤ch06 `\on{Fr\mcR}`→`\on{Fr}\mcR`（A-10，排印无差）外，**全部逐字符一致**。
9. **编译**：ch03、ch05 经就地改后重跑 `verify_chunk`，均 **PASS**（error=0 / overfull=0 / underfull=0 / missing=0）。全稿 42 页：error=0、Overfull=0、missing char=0、Underfull=2（均在 ch04，A-11，非判据项）。

---

## 四、抽样对照（6 段；只记「原文—译本—差异」）

1. **ch01 定理 1.1**（底本 p5；`source_fr.tex` 21857 起）—「On possède … un élément z ∈ Ẑ_{O_E} … qui vérifie les propriétés suivantes」→「对以下数据：… 存在一个元素 z … 它满足以下性质」。**差异 1**：「On possède」译「存在」，而同一句式在样本 5 译「我们有一个」（A-07）；(i)–(vi) 逐项一致，(iii) 无交并、(iv) 连续性、(v) 右乘作用、(vi) Levi 商标量等式均无出入，`thm-mfz`/`mor-excursion-f` 保留。
2. **ch02 注 2.1／记号 2.2 附近**（底本 p10）—**先更正样本名**：底本 §2 无「定义 2.1」，首个编号对象是 `Remarque 2.1`。「une localisation hensélienne de X au voisinage de v」→「X 在 v 附近的一个 Hensel 局部化」；「G-torseur」→「G-主丛」；「par un exposant τ, resp. σ à gauche」→「在其左上方加指数 τ（相应地，σ）」。**差异 0**。
3. **ch04 定义 2.11**（底本 p14）—「le champ d'Artin sur Y^I dont les points sur un schéma S sur k classifient les données ((y_i), G, z, θ)」→「Y^I 上的 Artin 叠，其在 k 上的概形 S 上的点分类如下数据 ((y_i),G,z,θ)」；四项（y_i、G 的 G_{…}-主丛、z 的 S-点、θ 的同构）与原文一一对应，「réserve」首现译注「储备」。**差异 0**。
4. **ch05 命题 2.16**（底本 p17）—「Le morphisme de restriction (2.14) est lisse de dimension q^{r deg(v)}(Σ n_i) dim G sur Y^I.」→「限制态射 (2.14) 在 Y^I 上光滑，维数为 q^{r deg(v)}(Σ n_i) dim G。」（(2.14)→ch04 L78 `morp-glob-restr`）。**差异 0**。
5. **ch07 命题 3.2**（底本 p24）—「Pour tout δ … on possède un morphisme T_δ … ne dépendant que des données locales …」→「对任意 δ … 我们有一个态射 T_δ … 它只依赖于局部数据 …」。**差异 0**（但与样本 1 构成「On possède」两种译法，A-07）；三行交换图表节点/箭头与 p24 一致。
6. **ch09 上同调对应图**（底本 p35 定义 5.2、p36 引理 5.3 证明）—「Un diagramme de correspondances est un diagramme commutatif … Il est dit cartésien si le carré de droite ABY_2X_2 est cartésien.」→「一个对应图表是指一个交换图表 … 若右方块 ABY_2X_2 是笛卡尔方块，则称该图表为笛卡尔的。」；xymatrix 三行三列节点 A/X1/B/X2/Y1/Y2 与箭头 a_1,a_2,f,f_1,f_2,b_1,b_2 全同；p36 的 (5.1)(5.2)（`isom1`/`isom2`）逐字符一致。**差异 1（术语）**：「changement de base propre」作「正常基变换」，与 ch06/ch07/ch11「紧合」不一致（A-03），语义无误。

**抽样小结**：6 段中 **2 段**有差异（样本 1 = 表述一致性、样本 6 = 术语统一），**4 段零差异**；**无一处语义/数学错误**。

---

## 五、疑点逐条判定（本范围「待查/待裁/待核/待复核」）

| 原 id | 原状态 | S3 判定 | 依据 |
|---|---|---|---|
| ch01 DI-01 | 待查 | **已解** | `源码/prefix.tex` L34/36/42 已定义中文宏（定理/引理/注），ch01 仅调用宏、未手写编号，编译渲染中文 |
| ch01 DI-04 | 待查 | **待装配核** | 全稿仅 `thm-intro` undefined（main.log ×3）；`源码/front/引言.tex` 22 字节占位；底本 p2 为 Théorème 0.1 |
| ch02 DI-ch02-04 | 待裁 | **已解（保留直译）** | 底本未定义「entier générique」，后文只用其「在 M(F_X)、Ξ 上平凡」；作「generic 整特征」+译注（ch02 L59），不引申 |
| ch03 DI-ch03-01 | 待裁 | **已解（保留）** | 原文自携重复 label（source_fr.tex L754/L828）；无 `\eqref` 指向；改则须同步下游（实测无），收益为零、风险在别块 |
| ch04 DI-01 | 待查 | **已解** | 变体 1) 原文亦无 Γ（p014.txt；source_fr.tex 对应行），变体 2) 有 Γ；译文照原文不补 |
| ch04 DI-02 | 待查 | **已解（本块）** | « réserve » 首现括注「储备」+译注（ch04 L3）；建议入库（A-13） |
| ch05 DI-ch05-01 | 待裁 | **已解** | 同上（prefix.tex 中文化）；ch05 另改用「命题~\ref」直写，双重保障 |
| ch05 DI-ch05-02 | 待裁 | **已解** | 术语表现行「cycles proches＝邻近闭链」；ch05 全块「邻近链」0 处，L167 译注与表一致 |
| ch05 DI-ch05-05 | 待裁 | **仍待裁（体例）** | 见 A-09（level/级 四种写法） |
| ch06-02 | 待裁 | **已解** | ch06 L61 现作「一致化子」，与 glossary「不写「一致化元」」一致；contracts/ch06.after.md 旧注已过时 |
| ch06-04 | 待裁 | **已解** | 原文 §3 标题无 label，译本亦无；范围内无 `\secref` 指向 §3 |
| ch06-05 | 待核 | **已解** | `U_m` 定义在 ch01 L89–91（`defi-U-m`） |
| ch06-07 | 待裁 | **已解（译法）** | ch06 作「完美化」+首现括注原文；建议入库 |
| ch06-08 | 待裁 | **已解** | ch06 作「上同调层」；建议入库 |
| ch06-09 | 待裁 | **本范围已解** | ch06 3 处、ch07 1 处均「划分」；ch03「分拆」已改（A-01）；ch10「分划」越界上报（A-12） |
| ch06-10 | 待裁 | **已解** | 逐块 `\Chr`/`\Cht` 计数与原文完全相同（ch05 15/2、ch06 4/0、ch07 4/10） |
| ch07 Q07-1、Q07-2 | 已解 | **维持** | 「渐近点」「代数几何点」三处（ch05/ch07/ch10）已统一 |
| ch08-08 | 待复核 | **已解** | 全稿编译中 ch08 无 Underfull；现存 2 处 Underfull 均在 ch04（A-11） |

---

## 六、勘误统计（详见 `勘误表_a.tsv`）

- 共 **13 条**：severity 中 **2**、低 **10**、极低 **1**。
- 状态：已改 **2**（A-01 分拆→划分、A-02 消失链→消失闭链，均重跑 `verify_chunk` PASS）；已核 **1**（A-04 原文重复 label）；待裁 **4**（A-03 propre、A-07「On possède」、A-08 公式内法文、A-09 level 写法）；待装配核 **1**（A-05 `thm-intro`）；记录 **3**（A-06 显示环境、A-10 宏分组、A-11 Underfull）；越界/术语表上报 **2**（A-12 ch10「分划」、A-13 glossary 维护）。
- 本范围**未做**：重译整块、改 `main.tex`/`prefix.tex`/`refs.tex`、动 ch10–ch13。

---

## 七、未解项（需 Lead 或他人动作）

1. **A-03** `propre` 统一（正常 vs 紧合）：涉 ch08/ch09（本范围）与 **ch13**（越界），须一次定；本报告建议从「紧合」（数语规范 T1527/T1666，ch06/ch07/ch11 已用）。
2. **A-05** `thm-intro`：待 `源码/front/引言.tex` 译出并补 `\label{thm-intro}`，否则装配后 ch01 L21/L83、ch12 处仍显示 `??`。
3. **A-07 / A-08 / A-09** 三项体例（表述一致性、公式内连接词是否中文化、level/级 写法）需 Lead 一票。
4. **A-12** ch10「分划」1 处（属 ch10–ch13 验收手）。
5. **A-13** 术语表维护：`coalescence` 条「底本 p.19 定义」与底本不符（全底本 0 次）、`幂幺根` 在本底本 0 次；`réserve/perfectisé/faisceaux de cohomologie/partition` 建议入库。

---

## 八、总评

**结论：有条件通过（A 档）。**

ch01–ch09（§1–§5）在**术语、结构、抽样、疑点**四项上均达标：

- 术语 13 项检查 **12 项全通过**，1 项（partition）经就地修正后通过；唯一遗留是跨块术语 `propre`（非本清单项，已列待裁）。
- 结构 **9/9 子项通过**：标题 5/5、定理环境 44/44 类型序列一致且编号与原文逐条对上、xymatrix 11/11、`\ysrc` 10/10 命中、`\zhnote` 27/27 带来源、`\eqref` 82 处仅 1 处待装配（front 缺口）、ch03 重复 label 判为作者笔误、显示公式逐字符保真、编译 0 error/0 Overfull。
- 抽样 6 段：**0 语义错误**，2 段仅表述/术语层差异。
- 本范围**无阻塞级缺陷**；遗留 5 项均属「Lead 裁决/装配/术语表维护/越界」性质，不影响 §1–§5 正文可用性。

建议放行 ch01–ch09 进入装配，并在装配时一并处理 A-05（`thm-intro`）与 A-03（`propre`，含 ch13）。

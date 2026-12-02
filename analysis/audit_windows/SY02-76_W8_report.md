# SY02-76（GLC II）W8 语义审校报告 · ch26–ch30

日期：2026-12-02　审校：w8-glc2　范围：ch26、ch27、ch28、ch29、ch30（5 节）
产出：`analysis/audit_windows/SY02-76_W8.tsv`（7 条，已按审校意见落实到 `.tex`，status=`fixed`）
约束：未改任何 `.tex`，未改术语表，未 git commit。

## 0. 结论

- 逐段对照 5 节、**1015 个对齐段**：**A = 0，B = 1，C = 6，hold = 0**。
- 7 条已落到 `源码/chunks/ch27.tex`（4 处）、`ch28.tex`（2 条 item）、`ch30.tex`（2 处）；重编 `main.tex` 3 遍通过，**0 error，513 页**（2026-12-02）。
- 译文总体质量高：公式、编号、`\ref`/`\eqref`、文献表与源文一致；未发现漏译整句、反译、否定/量词辖域翻转、指代错人这类硬伤。
- 唯一 B 在 ch27 的一句解释性追加（把“函子由限制给出”说成“本质像由拉回生成”）；其余 6 条均为语序/重复/空指类 C。
- ch26、ch29 未发现需报问题（ch29 只有译者注，见 §6）。
- 原文笔误 3 处已在报告中列明，均未擅改，`source_errata` 已记。

## 1. 审读范围与方法

工程：`08_source_code/SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE`
源节：`工程文件/work/source_sections/ch26.tex … ch30.tex`
译节：`源码/chunks/ch26.tex … ch30.tex`

方法：

1. 用既有对齐结果 `.tmp_w8/pairs_chNN.txt`（S = 源文行、T = 译文行，逐块配对）逐段读；每段同时看英文原句与中文，遇公式回源文核对上下标、箭头方向、`\overset` 目标。
2. 重点按任务要求：漏译、反译、量词/否定辖域、指代、公式与文字不匹配、术语不一致。
3. 术语对照本库术语表与本篇已冻结译名（见 §4）；同一术语跨节抽查一致性。
4. 引用抽核 5 条（§5）；文献表条目本身不译，只比对条目集合。
5. 只报能指到原文对应句的问题；纯风格偏好、对齐分块造成的块位移不报（§7）。

## 2. 段数与计数

| 节 | 标题（译） | 对齐段数 | A | B | C |
|---|---|---|---|---|---|
| ch26 | 仿射 D-概形的水平截面 | 173 | 0 | 0 | 0 |
| ch27 | 从 QCoh(LS^mer_G) 到 Rep(G) 上的因子化模范畴 | 188 | 0 | 1 | 3 |
| ch28 | 有单位的局部到整体函子与幺半作用 | 352 | 0 | 0 | 1 |
| ch29 | 非有单位情形下的积分函子 | 71 | 0 | 0 | 0 |
| ch30 | 余作用的同伦装置 | 231 | 0 | 0 | 2 |
| **合计** | | **1015** | **0** | **1** | **6** |

说明：ch30 的 231 对中含 `thebibliography` 的 62 个 `\bibitem` 条目块（逐条与源对照，条目相同，不译），正文约 169 对。5 节均非“全注释节”，无需写“跳过”。

## 3. 最严重 3 条

### 3.1 ch27:148（B）——把“函子由限制给出”读成“本质像由拉回生成”

- 原文（ch27.tex:151-158）：*It follows that the 2-category … is generated under colimits by the essential image of (e:restr from qcoh on reg opers compl), **given by restriction along** LS^reg_{H,x}→(LS^mer_{H,x})^∧_reg.*
- 译文（ch27.tex:148）："…在余极限下由 (eq) 的本质像生成。**更确切地说，此本质像由下列态射的拉回生成**：LS^reg_{H,x}→(LS^mer_{H,x})^∧_reg."
- 问题：`given by restriction along f` 修饰的是前一句里的**函子**——该函子由沿 f 的限制给出；译文另起一句，把“本质像”说成由“拉回”**生成**，凭空多出“生成”这层意思，读者会以为生成元是拉回函子，而不是“(eq) 的像”。句子读起来通，数学对象却换了位置。
- 建议：改为“由此推出：2-范畴 … 在余极限下由 (eq) 的本质像生成；该本质像即沿 LS^reg_{H,x}→(LS^mer_{H,x})^∧_reg 作限制所得之像。”
- 定级说明：主句仍正确，错误限于追加的解释句，故记 B；若按字面严格读，它确实改写了“本质像是什么”，**接近 A**，建议协调者复核时定夺。

### 3.2 ch30:474-477（C）——“把 ↝ 式映到相应对象”，对应关系讲了两遍且空指

- 原文（ch30.tex:464-472）：*… acts as identity on objects, and **sends** (Φ:A1→A2, φ(C1)→C2) ↝ (Φ^R:A2→A1, ψ:C1→Φ^R(C2)), where ψ is obtained from φ by adjunction.*
- 译文（ch30.tex:474-477）："它在对象上作为恒等作用，并把 (Φ:…) ↝ (Φ^R:…) **映到相应对象**，其中 ψ 由 φ 经伴随得到。"
- 问题：公式里的 `↝` 已经承担“送到”的意思，译文又说“把整个 ↝ 式映到相应对象”，一次对应变成两次映射；“相应对象”没有先行词，读者无法确定送到什么。
- 建议：改为“它在对象上是恒等的，并把 (Φ:A1→A2, φ(C1)→C2) 送到 (Φ^R:A2→A1, ψ:C1→Φ^R(C2))，其中 ψ 由 φ 经伴随得到。”

### 3.3 ch28:789-793（C）——“表示函子 X 它由 Y 诱导”，后置定语被长公式隔断

- 原文（ch28.tex:806-809）：*\item mult denotes the functor Γ^lax(…⊗…)→Γ^lax(…) **induced by** the monoidal operation …;*
- 译文（ch28.tex:789-793）："\item mult 表示函子 Γ^lax(…⊗…)→Γ^lax(…) **它由**幺半运算 …; **诱导**"
- 问题：定语被两行长公式隔开且另起一句，“表示函子 X 它由 Y 诱导”不成句；分号后孤零零一个“诱导”，结构断裂。
- 建议：改为“\item mult 表示由幺半运算 …→… 诱导的函子 Γ^lax(…⊗…)→Γ^lax(…)；”。

（第 4 位：ch27:584，“如下两个对象之间某函子”语序拗口，且公式内 `\text{ and }` 未译；已入 TSV。）

## 4. 术语核对

| 原文 | 译文 | 结论 |
|---|---|---|
| lax unital | 松弛有单位 | 全 5 节一致；未出现 W1 报过的“松弛幺半”误译（ch28:760 起的“右/左松弛幺半结构”对应 right/left lax **monoidal** structure，是另一概念，未混） |
| left-lax / lax / colax | 左松弛 / 松弛 / 余松弛 | 一致（ch29 定义段） |
| proper / pseudo-proper | 紧合 / 伪紧合 | 一致 |
| independent category | 「独立」范畴 | 加引号 + zhnote 说明为自造名，处理得当 |
| modification | 修改 | 加 zhnote 与“修正”区分，一致 |
| holonomic | 完整 D-模 | 按术语表冻结；译文自加 zhnote 提示易与“完备”混。建议台账记一笔，但不算错，未入 TSV |
| tautological | 标准/自然 | 未再误译为“恒等”；ch28:1233、1245 的“恒等映射”确是 identity map，不误 |
| factorization with poles | 带极点的因子化 / 允许极点 | 同族两处措辞不同（ch26 标题与正文），不影响理解，未报；建议协调者顺手统一 |
| vacuum / puncture / twisted arrows / essential image | 真空 / 穿孔 / 扭箭头范畴 / 本质像 | 一致 |
| Rep、Whit、KL、IndCoh、QCoh、Dmod | 保留记号 | 未出现“归纳凝聚/拟凝聚/D-模”与记号混写导致歧义处 |

## 5. 引用抽核（5 条）

| # | 位置 | 原文语义 | 译文 | 判定 |
|---|---|---|---|---|
| 1 | ch26:82 `\cite[Sect. 3.4.11]{BD2}` | see [BD2, Sect. 3.4.11] | “（见 [BD2, Sect. 3.4.11]）” | 保持“见”，未改成“证明了” |
| 2 | ch26:373 `\cite[Definition A.2.1]{Bogd}` | as in [Bogd, Def. A.2.1] | “如同 [Bogd, Definition A.2.1]” | 定义引用未升级为定理 |
| 3 | ch27:95 `\cite[Chapter 3, Proposition 3.5.3]{GaRo3}` | this follows from … | “这由 [GaRo3, …] 推出” | 保持“由…推出” |
| 4 | ch27:111 `\cite[Theorem 9.13.1]{Ra4}` | This theorem is **proved in** [Ra4] | “该定理的**证明见** [Ra4, …]。为完整起见，我们补出一个证明。” | 未改成“该定理见 [Ra4]”，语义正确 |
| 5 | ch30:14 `\cite[Sect. 2.2.4]{Lu2}` | see [Lu2, Sect. 2.2.4] | “（见 [Lu2, Sect. 2.2.4]）” | 保持“见” |

另抽查：ch27:64 `\cite{CFGY}`（“该构造也可视为 [CFGY] 中一个构造的类比”）、ch27:119 `\cite[Sect. 1.4]{AGKRRV}`（“见”）、ch27:128 `\cite{CFGY}`（“证明相应断言的论证的简化版本”）——均无“文献[N]证明了…”式改写。

体例观察：`\cite` 可选参数（Sect./Chapter/Theorem）保留英文，与全书“公式与文献不动、只译自然语言”的体例一致；若要中文化，应全书统一，不在本窗口报。

## 6. 原文笔误（`source_errata`，均未擅改）

1. **ch26.tex:269**：`$$\Spec(R')\simeq \fL^+_\nabla(\CY')\hookrightarrow \fL_\nabla(\CY')\simeq \fL_\nabla(\CY').$$` 末项第二个 `\CY'` 疑当作 `\CY`（整条链应回到 `\fL_\nabla(\CY)`）；译文照录。
2. **ch28.tex:1199**：`$$\bA^{\sotimes}_{S^{\subseteq,\on{untl}}} \overset{\sft^!}\to \bA^{\sotimes}_{S^{\subseteq,\on{untl}}},$$` 第二个下标与源相同，疑当作 `S^{\subseteq}`；译文照录。
3. **ch30.tex:441**：`Suppose, moreover, that $\CR$ acts on $\one_\bA$ …` 与上下文（ch30 定义段用 `\one_\bC`，末尾“$(\bC,\one_\bC)$ as a module over $(\bA,\CR)$”）不一致，疑当作 `\one_\bC`；译文照录。
4. **ch29.tex:3-7**：`left-lax (a.k.a. left-lax)` 括注重复，第二个疑为 `colax`；译文已加 zhnote 说明并标“[译者按（无外部依据）]”。
5. **ch29.tex:109**：`Bech--Chevalley` 拼写（通作 Beilinson–Chevalley? 或 Bech–Chevalley 为作者原文写法）；译文加 zhnote 保留原拼写。同类小笔误 `categocial`（:213）、`2-opo`（:224）、`structre`（:362）、`the any morphism`（:584）译文均已正确化。
6. **ch30.tex:429**：`Let $\bA$ a monoidal unital lax factorization category $\bA$` 缺 be、重复 `\bA`；已入 TSV 第 7 行 `source_errata`。

## 7. 未报但记录在案

- **对齐块位移**（内容顺序与源一致，只是 pairs 的分块边界）：ch26 P020/P021、P031/P032、P036/P037、P103/P104、P108/P109、P120/P121、P125/P126；ch27 P152/P153、P160/P161；ch30 P030/P031、P060/P061、P152/P153。不报。
- **`\text{ and }` 残留**：ch26 P152、P159 与 ch27 P155 的公式内保留英文 `and`；已在 TSV 第 3 行列 ch27 一例，其余同类按“同一问题只报一次”不再重复。
- **ch26 P103** 的 `\ssec{带极点的因子化}` 被排在公式同一行末尾；LaTeX 合法，编译不受影响，不报。
- **ch29** 全节无译文缺陷，仅有译者注（left-lax/colax、Bech--Chevalley），注均标“[译者按（无外部依据）]”，符合体例。
- **ch30 文献表** 62 条与源逐条相同（AF, AG, AGKRRV, AMR, BD1, BD2, Be1, Be2, Bei, Bh, Bogd, CR, Ch1, Ch2, CF, CFGY, Dh, Dr, DG1, DrGa2, FR, FraG, FF, FG1–FG6, FGV, FLMM1/2, Ga1–Ga7, GaLu, GLys, GaRo1–4, GLC1, GLC4, HR, Lin, Lu1–3, Ra1–6, Ro1/2）；不译、未动。

## 8. 分级口径说明

- ch27:148 记 B 而非 A：主命题（由本质像生成）未被推翻，错在追加解释句；但字面上它把“函子”置换成了“拉回”，故标“接近 A”，请协调者复核。
- ch30:474-477 记 C 而非 B：`↝` 仍在公式中，数学对应可读出；文字只是空指，未改变内容。
- ch28:789-793、ch27:584、ch27:718-719、ch27:55-57、ch30:434 均为语句层问题，不影响数学，记 C。

## 9. 建议与下一步

1. TSV 7 条 `fix` 已全部落到 `源码/chunks/ch27.tex`（4 处）、`ch28.tex`（2 条 item）、`ch30.tex`（2 处）；`main.log` 无 `^!` 错误，输出 513 页。`ch28` 的 `mult^R` 条与 `mult` 同构，一并理顺。
2. 原文笔误 3 处（ch26:269、ch28:1199、ch30:441）建议反馈作者/上游；译文暂照录，待上游确认后再改。
3. `holonomic → 完整 D-模` 与 `带极点的因子化 / 允许极点` 两处术语观察，建议进 `_meta/译文审校台账.tsv` 备查，不必改正文。
4. 本窗口未做 PDF 页定位（未构建带 SyncTeX 的 PDF，避免额外编译）；如需页码，可在统一编译后按 `\label` 回填 location。

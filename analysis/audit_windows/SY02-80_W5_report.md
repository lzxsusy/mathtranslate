# SY02-80 W5 语义审校报告（Færgeman–Raskin, arXiv:2207.02955v3）

- **工程**：`08_source_code\SY02-80_Whittaker系数非消没_Faergeman-Raskin`
- **范围**：ch01–ch12 全 12 节，源文 `工程文件\work\source_sections\ch01.tex … ch12.tex` ↔ 译文 `源码\chunks\ch01.tex … ch12.tex`
- **审校人**：W5　**日期**：2026-12-02　**状态**：全部 open（见台账）
- **台账**：`analysis\audit_windows\SY02-80_W5.tsv`（6 行，UTF-8，Tab 分隔，12 列，表头同 README §3）

## 0. 结论摘要

| 等级 | 条数 | 内容 |
| --- | --- | --- |
| A（数学/逻辑） | **0** | 未发现数学内容错误、定理强度改变、公式上下标错、整句漏译 |
| B（术语/指代/句法） | **2** | character→「特征」（全篇 16 处）；ch02「两族 Borel 子群」 |
| C（文字/标点/可读性） | **2** | normalize 归一化/规范化混用；cohomological degree「阶/次数」混用 |
| hold（待裁决） | **2** | Euler 特征↔欧拉示性数；Hitchin 基↔Hitchin 底空间（均涉及跨书术语统一） |

- 12 节 **914 个段落块全部逐块对照**，无跳读。
- 定理编号、环境序列、`\label`、`\ref`、67 个 `\cite` 键全部一致；**0 未定义、0 漏引、0 多引、0 错号**。
- 所有行间/行内公式逐字照抄；**无漏译、无擅自增译**（比值异常块均为公式块或 `\zhnote` 译者注）。
- 建议：2 条 B 优先改；2 条 C 可随批统一；2 条 hold 交协调者按跨书口径裁决（不影响本书内部正确性）。

## 1. 对齐方法与机械预检

### 1.1 段落对齐
按空行切块，跟踪 `\[`/`\begin{…}` 深度（保证行间公式、多行环境不被切碎）。源文与译文的块数**逐节完全相等**，故按序号 1:1 配对，每块同时对人名、公式、脚注、标题。

| 节 | 内容 | 源/译块数 |
| --- | --- | ---: |
| ch01 | Introduction | 179 |
| ch02 | Notation | 113 |
| ch03 | Irregular singular support in finite dimensions | 80 |
| ch04 | Irregular singular support on Bun_G | 54 |
| ch05 | Background on coefficient functors | 62 |
| ch06 | The index formula | 42 |
| ch07 | Exactness of tempered Hecke functors | 61 |
| ch08 | Whittaker coefficients of nilpotent sheaves | 59 |
| ch09 | Regular nilpotent singular support and Hecke functors | 46 |
| ch10 | Conservativeness of Whittaker coefficients | 64 |
| ch11 | The structure of Hecke eigensheaves | 91 |
| ch12 | Existence of Hecke eigensheaves via localization（附录 A） | 63 |
| **合计** | | **914** |

### 1.2 机械预检（工具：`tools/gl_audit.py` + 临时脚本）
1. **环境与编号**：12/12 节的 thm / prop / lem / cor / defn / rem / example / conjecture / question 序列与 `\label` 完全相同（含先后顺序）；正文 `\ref` 集合一致。仅 3 处**译者注内**多出 `\ref`（`源码/chunks/ch04.tex:78` 的 `l:baby`、`ch08.tex:3` 的 `t:coeff-exact`、`ch10.tex:76` 的 `t:at`），正文引用无变化，不影响编号。
2. **引用**：67 个 cite 键，0 未定义、0 原文有译文漏、0 译文多。ch05、ch07 各有一处 cite 计数顺序与源文不同，回原文逐个核对，是块切分时脚注/正文交错造成的计数次序，句子语义与引用对象未变。
3. **公式**：所有 `\[…\]`、`equation`、`align`、交换图（`tikzcd`/`matrix`）节点逐字比对，无增删改；公式内中文仅出现在译者注中。
4. **漏译/增译**：413 个 ≥15 英文词的块，中文字数/英文词数中位比 1.294。比值最低 12 块全部是公式密集块（如 ch10 末尾不等式、ch07 交换图、ch12 的 `eq:coeff-opers`），逐块人工核对无漏句；比值最高 8 块全部含 `\zhnote` 译者注。结论：无漏句、无增句。
5. **表格**：ch08 交换图、ch12 交换图、ch05 的 `\begin{array}` 与原文节点/箭头一一对应。

## 2. 逐节统计与最严重问题

| 节 | A | B | C | hold | 最严重问题（≤3） |
| --- | ---: | ---: | ---: | ---: | --- |
| ch01 | 0 | 1 | 1 | 2 | ①「标准特征」应为「标准特征标」（B，全篇 16 处）；②上同调 degree 的「阶/次数」混用（C）；③Euler 特征 vs 欧拉示性数、Hitchin 基 vs Hitchin 底空间（均 hold，跨书口径） |
| ch02 | 0 | 1 | 1 | 0 | ①「相对的两族 Borel 子群」应为「两个」（B）；②「规范化/归一化」与 ch01 定义句不一致（C） |
| ch03 | 0 | 0 | 0 | 0 | 无。已核：Losev 定理陈述/证明、Skryabin 定理、Beilinson–Bernstein 命题、约化链、中心特征标所指对象（术语问题记入 ch01 行） |
| ch04 | 0 | 0 | 0 | 0 | 无。已核：Theorem `t:at` 及 baby Whittaker→parahoric→`G^{irreg}` 归约链、同余子群、导子、幂幺根；`\sK_1^-` 源文疑笔误，译文照录 |
| ch05 | 0 | 0 | 0 | 0 | 无。已核：Casselman–Shalika 定理、Poincaré 层、Verdier 对偶、长证明中的积分变换 |
| ch06 | 0 | 0 | 0 | 0 | 无。已核：指标公式（好滤过→特征圈重数→Euler 特征）、Koszul 对偶、分类叠、相配分次 |
| ch07 | 0 | 0 | 0 | 0 | 无。已核：Theorem `t:hecke-exact` 及局部版本、结合性与交换图、amplitude 论证、与 Gaitsgory 工作的比较 |
| ch08 | 0 | 0 | 0 | 0 | 无。已核：Theorem `t:lin`、miraculous 对偶推论链、`coeff` 与 `\Eis_{!*}` 的平移 |
| ch09 | 0 | 0 | 0 | 0 | 无。已核：Theorem `t:hecke-to-kostant`/`t:isolated-ss`、仿射 Springer 纤维、Hecke 对应 `(α,β)`、差异除子 |
| ch10 | 0 | 0 | 0 | 0 | 无。已核：`c:main-nilp`、`t:temp-cons`、增强系数函子的构造与保守性证明 |
| ch11 | 0 | 0 | 0 | 0 | 无。已核：`t:eigensheaf`、`t:aut-exists`、长度不等式、非常不可约与 oper 情形（Whittaker 规范化术语见 W5-03） |
| ch12 | 0 | 0 | 0 | 0 | 无。已核：附录 A 局部化构造、Weyl 模/Kac–Moody、oper 整体化、`eq:coeff-opers`；源文两处笔误（重复 induced、`\Ran` 应为 `\Rep`）译者均已加注 |
| **合计** | **0** | **2** | **2** | **2** | |

> 说明：ch03–ch12 的 B/C 为 0，但 ch11 中「Whittaker 规范化」与 ch01/ch12 的「归一化」不一致已并入 W5-03 一行（同一个问题只报一次）。

## 3. 问题明细（台账 6 行）

### W5-01　[B]　ch01：character 全部译作「特征」
- **定位**：`源码/chunks/ch01.tex:82`（首见；全篇 16 处）
- **原文**：`and $\psi$ is the standard character of $\bA_{\bQ} = N(\bA)$ vanishing on $\bQ$ and $\widehat{\bZ}$.`
- **现译**：`$\psi$ 是 $\bA_{\bQ} = N(\bA)$ 的标准特征，在 $\bQ$ 与 $\widehat{\bZ}$ 上消失。`
- **问题**：表示论的 character 是「特征标」。全篇 16 处均作「特征」：ch01:82/145/230/594/690、ch02:385/393/399、ch03:55/56/147、ch04:63/84、ch05:24/62、ch07:236。中文「特征」默认指 characteristic，且本书同时使用「特征零」「特征层」「特征圈」「特征值」，同形异义，读者可能把「标准特征」理解为 G 的某个本征对象。ch12:318 已作「标准**特征标**」，同一原文两译，可证不统一。
- **建议**：`$\psi$ 是 $\bA_{\bQ} = N(\bA)$ 的标准特征标，在 $\bQ$ 与 $\widehat{\bZ}$ 上消失。`（其余 15 处同改；「特征层」「特征圈」「特征零」「特征值」不动）

### W5-02　[B]　ch02：「两族 Borel 子群」
- **定位**：`源码/chunks/ch02.tex:55`
- **原文**：`We choose opposing Borel subgroups $B,B^- \subset G$ with $B \cap B^- = T$ a fixed Cartan.`
- **现译**：`我们选取相对的两族 Borel 子群 $B,B^- \subset G$，使得 $B \cap B^- = T$ 是固定的 Cartan。`
- **问题**：「族」= family，原文只取互为相反的两支 Borel 子群，全篇亦只用 $B$ 与 $B^-$；「两族」凭空引入集合族含义。
- **建议**：`我们选取相对的两个 Borel 子群 $B,B^- \subset G$，使得 $B \cap B^- = T$ 是固定的 Cartan。`

### W5-03　[C]　ch02：normalize/normalization 归一化、规范化混用
- **定位**：`源码/chunks/ch02.tex:385`（标题；全篇 7 处「规范化」）
- **原文**：`\subsection{Normalizations regarding exponential sheaves and characters}`
- **现译**：`\subsection{关于指数层与特征的规范化}`
- **问题**：Whittaker normalization 的定义句在 `ch01.tex:216` 作「Whittaker **归一化**」，ch01:892/894/905、ch12:4/356 同；而 ch02:385/389、ch11:118/124/162/393 作「规范化」。ch11:118 同为该专名的定义句（「常被称为 Hecke 特征层的\emph{Whittaker 规范化}」），与 ch01:216 不一致。ch02:389 的「规范化为位于上同调次数 −1」、ch09:230 的 Hecke 对应也宜一并统一。
- **建议**：`\subsection{关于指数层与特征的归一化}`（「特征」随 W5-01 另行统一为「特征标」，本行不重复计）

### W5-04　[C]　ch01：cohomological degree「阶/次数」混用
- **定位**：`源码/chunks/ch01.tex:809`
- **原文**：`concentrated in cohomological degree $-\infty$ (i.e., in degrees $\leq -n$ for all $n$).`
- **现译**：`集中在上同调阶 $-\infty$ 的对象（即对所有 $n$ 都位于阶 $\leq -n$）。`
- **问题**：全篇 7 处，5 处作「上同调次数」（ch02:389、ch07:288、ch10:36、ch10:49、ch11:82），仅 ch01:809 与 ch01:993 作「上同调阶」；而「阶」在本篇又固定用于 order（特征圈在 $\Nilp^{\Kos}$ 处的阶，ch01:618），两概念同形。
- **建议**：`集中在上同调次数 $-\infty$ 的对象（即对所有 $n$ 都有次数 $\leq -n$）。`

### W5-05　[hold]　ch01：Euler characteristic 译「Euler 特征」
- **定位**：`源码/chunks/ch01.tex:618`（全篇 8 处：ch01:618/646/995、ch06:27/29/185、ch08:114、ch10:37）
- **原文**：`the Euler characteristic of $\coeff[\dim \Bun_G](\sF)$ equals the order of the characteristic cycle at $\Nilp^{\Kos}$`
- **现译**：`$\coeff[\dim \Bun_G](\sF)$ 的 Euler 特征等于特征圈在 $\Nilp^{\Kos}$ 处的阶。`
- **问题**：术语库候选为「欧拉示性数」（`termbase.jsonl`，SY05-30），语料中「Euler 特征」与「Euler 示性数」并存；本书全用「Euler 特征」。「特征」又与 W5-01 的 character 误译同形，建议统一为「欧拉示性数」，但涉及全书与语料口径，需裁决。
- **建议**：`$\coeff[\dim \Bun_G](\sF)$ 的欧拉示性数等于特征圈在 $\Nilp^{\Kos}$ 处的阶。`

### W5-06　[hold]　ch01：Hitchin base 译「Hitchin 基」
- **定位**：`源码/chunks/ch01.tex:569`
- **原文**：`The role of $\fg//G$ is played by the Hitchin base, while $\chi$ is replaced by the Hitchin fibration.`
- **现译**：`$\fg//G$ 的角色由 Hitchin 基扮演，而 $\chi$ 被 Hitchin 纤维化取代。`
- **问题**：「基」易读作 basis（Hitchin 基 = Hitchin basis），而原意是 Hitchin 纤维化的底空间。术语库候选为「Hitchin 底空间」（SY05-30）；库内 SY02-01、SY05-11 正文用「Hitchin 基」，跨书统一需裁决。本书仅此 1 处。
- **建议**：`$\fg//G$ 的角色由 Hitchin 底空间扮演，而 $\chi$ 被 Hitchin 纤维化取代。`

## 4. 专项核查结论

### 4.1 non-vanishing / 非消没
标题（`源码/main.tex`「约化群的几何 Whittaker 系数的非消没」）与摘要统一用「非消没」，正文未出现该词（原文亦然）。`vanishing cycles` 用库内冻结术语「消没轮」（ch01:642 等），与「消没」同根，语境不冲突。

### 4.2 Whittaker category / coefficient
- `Whittaker category` → 「Whittaker 范畴」（ch05 起），`Whittaker coefficient` → 「Whittaker 系数」，`degenerate Whittaker` → 「退化 Whittaker」，`baby Whittaker` → 「baby Whittaker」（保留英文，与原文及语料一致），`Whittaker model` → 「Whittaker 模型」。均准确。
- 结构常数 `c_{V,λ̌}`、`coeff`/`coeff^{enh}`、`Eis`、`IC` 与原文一致；`l:nilp-kernel`、`c:coeff-duality` 等引理编号无错。

### 4.3 rigid / reductive / semisimple / unipotent / parabolic
- 源文无 "rigid"，无对应译文，不算漏。
- reductive→约化、semisimple→半单、unipotent→幂幺（无「单幂」）、parabolic→抛物、Borel→Borel、Cartan→Cartan、Levi→Levi，全篇一致。
- 「幂零」「幂幺」区分正确：nilpotent→幂零（元素/锥），unipotent→幂幺（群/根）。

### 4.4 引用语义（67 个 cite）
逐类抽查：`by [N]`→「根据/由 [N]」、`see [N]`→「见 [N]」、`in [N]`→「在 [N] 中」、`Following [N]`→「沿用 [N]」、`as in [N]`→「如 [N] 中」、`loc. cit.`→「同上文献」。**未发现**把「by [N]」译成「根据 [N] 的证明」或把「see [N]」译成「参见 [N] 的证明」这类把引用误当证明来源的情况。引文所在脚注（如 ch02 的 `\cite{...}` 说明）也保持原引用对象。

### 4.5 定理编号
12 节环境序列与 `\label` 一一对应，正文所有「定理 X」「命题 X」「推论 X」「引理 X」由 `\ref` 生成，无手工硬编号；`\ref` 指向的对象全部存在。故编号错号 = 0。`t:at`（ch04）、`t:lin`（ch08）、`t:hecke-exact`（ch07）、`t:hecke-to-kostant`（ch09）、`t:eigensheaf`/`t:aut-exists`（ch11）、`t:index`/`t:cs`（ch06/ch05）等跨节引用均指向正确陈述。

## 5. 系统性术语观察（未单独入台账）

| 原文 | 现译 | 出现 | 评估 |
| --- | --- | --- | --- |
| character（表示论） | 特征 | 16 处 | **B，已报 W5-01**；应作「特征标」 |
| normalization（Whittaker 等） | 归一化 / 规范化 | 14 / 7 处 | **C，已报 W5-03**；建议统一「归一化」 |
| cohomological degree | 上同调次数 / 阶 | 5 / 2 处 | **C，已报 W5-04**；建议统一「次数」 |
| Euler characteristic | Euler 特征 | 8 处 | hold，已报 W5-05；候选「欧拉示性数」 |
| Hitchin base | Hitchin 基 | 1 处 | hold，已报 W5-06；候选「Hitchin 底空间」 |
| smooth locus | 光滑轨迹 | ch01:580、632 | 可读性：建议「光滑点集/光滑部分」；未入台账（纯风格） |
| experimentally | 从实验上看 | ch01:805 | 语境为「从实例看」，未入台账（纯风格） |
| vanishing cycles | 消没轮 | 多处 | 与冻结术语一致，合规 |
| holonomic D-module | 完整 D-模 | 多处 | 与术语表一致，合规 |
| perverse sheaf | 反常层 | 多处 | 与语料一致，合规 |
| discrepancy divisor | 差异除子 | ch02/ch09 | 一致，合规 |

## 6. 未改动声明

- 本工程（SY02-80）内未修改任何 `.tex`：源文 12 节、译文 12 节、`main.tex` 均未动（`git status` 中本工程下只有本台账与报告的改动）。
- 未修改术语表、术语冻结表、资料卡；未执行 `git add` / `git commit`。
- 中间脚本仅落在 `%TEMP%\w5_align.py`、`w5_mech.py`、`w5_ratio.py`、`w5_write_tsv.py` 与 `%TEMP%\w5_dumps\`，均在仓库之外。
- 本次任务直接写入：`analysis\audit_windows\SY02-80_W5.tsv` 与本报告。
- 附注（派生副作用）：收尾时运行仓库自带 `tools/audit_import.py --check` 校验台账格式，该脚本在 `--check` 下仍会重生成 `analysis/audit_windows/汇总.tsv`、`汇总.md`（不写 `_meta` 台账）；两者是派生件，内容为当前 5 个窗口台账的合并结果，可随时重跑覆盖。

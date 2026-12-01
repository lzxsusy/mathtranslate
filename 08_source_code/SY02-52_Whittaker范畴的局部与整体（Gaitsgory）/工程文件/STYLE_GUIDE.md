# STYLE GUIDE — SY02-52

本册遵循《数学文献翻译纪律》v2.1（`04_playbook/01_数学文献翻译纪律.md`），下面只记本工程的具体决定。与 BRIEF 冲突时以 BRIEF 为准。

## 一、目标读者与语气

- 读者：做几何表示论 / 几何朗兰兹的研究生与研究者，熟悉 D-模、叠、DG 范畴、ind-概形，但不必读过 Raskin 的原文。
- 语气：学术书面语，克制、精确、不口语化；不模仿 Gaitsgory 原文的「we will」「let us」口气，也不把它译成讲义腔。
- 原文第一人称复数（we）一般省去；「We will show that」→「下面证明」「我们将证明」；「Let us」→「我们」或直接祈使。
- 不写「笔者」「译者以为」。译者的话只进 `annote`。

## 二、术语处理

- 只译概念，不译记号。术语一律「中文（English）」首现括注，之后只用中文。
- 已冻结的译法见 `术语表.tsv`；表里没有的先按本指南暂定并进疑点表。
- **保留英文原样**（不译、不加引号）：
  - 人名与以人名命名的专名：Whittaker、Ran、Drinfeld、Gaitsgory、Raskin、Beraldo、Borel、Hecke、Artin–Schreier、Euler、Grassmann、Satake、Tate、Serre、Grothendieck、Verdier、Poincaré、Beilinson、Kazhdan、Lusztig。
  - 算子名与叠名：`Bun`、`Hom`、`Spec`、`Whit`、`Shv`、`D-mod`、`QCoh`、`IndCoh`、`Gr`、`Ran`、`Ps-Id`、`CT`、`Eis`、`Av`。
  - 记法本身：`$G$`、`$\fL(G)$`、`$K_n$`、`$\chi$`、`$\infty$`、`$\on{co}$` 等一律不动。
- 复合词顺序：`local Whittaker category` → 「局部 Whittaker 范畴」；`global Whittaker category` → 「整体 Whittaker 范畴」（**不用**「全局」）。
- 固定译法（易错，必须遵守）：

| 英文 | 译 | 不要译成 |
|---|---|---|
| local / global | 局部 / 整体 | 全局、总体 |
| stratum / stratification / strata-wise | 层片 / 分层 / 逐层片 | 层、分层结构、按层 |
| subquotient | 子商 | 子商对象（累赘） |
| averaging functor | 平均函子 | 取平均函子 |
| (co)invariants | （余）不变 | 不变量 |
| compactly generated | 紧生成 | 紧致生成 |
| adapted object | 适配对象 | 适应对象 |
| cleanness / clean | 干净性 / 干净的 | 清洁性 |
| placid (ind-)scheme | 平缓（ind-）概形 | 温和概形 |
| pseudo-identity functor | 伪恒等函子 | 拟恒等函子 |
| level structure | 级别结构 | 层次结构、水平结构 |
| n-th congruence subgroup | 第 n 级同余子群 | n 次同余子群 |
| loop group / loop space / arc space | 圈群 / 圈空间 / 弧空间 | 环路群 |
| groupoid | 群胚 | 群射、广群 |
| ind-proper | ind-紧合 | ind-真、ind-固有 |
| pro-unipotent | 投射幂幺 | 投射单幂 |
| unipotent radical | 幂幺根 | 单幂根 |
| fully faithful | 全忠实 | 完全忠实 |
| essential image | 本质像 | 基本像 |
| dualizable | 可对偶化 | 可对偶 |
| contractible / contractibility | 可缩 / 可缩性 | 可收缩 |
| unital structure | 单位结构 | 幺结构 |
| factorizable | 因子化 | 可因子化 |
| degeneration | 退化 | 蜕变 |
| reduction (B-reduction) | 约化（B-约化） | 归约 |
| pseudo-… | 伪… | 拟…（「拟」留给 quasi-） |
| quasi-… | 拟… | 准… |

- `quasi-` 一律「拟」（拟定理 quasi-theorem、拟引理 quasi-lemma），不用「准」。

## 三、句法与标点

- 一句 ≤ 60–70 汉字；原文的长从句拆成两到三句，逻辑连接词（因此、于是、而、但）可以补。
- 全角标点：，。；：？！「」——；括号用（）；`\begin{annote}` 内同。
- 汉字与英文术语、数字之间加半角空格：「DG 范畴」「82 页」「$G$-丛」「§2.4」。
- 数学公式与汉字之间不额外加空格（LaTeX 自己处理）；句末标点放在公式**之后**：`……同构 $A\simeq B$。`
- 破折号用「——」，不用 `--`；范围用「–」或「至」，数字范围写「第 2–4 节」。
- 引号：中文内容用「」，引文内的引文用『』；英文临时说法保留原文并加「」。
- 列表：原文的 `\noindent--` 短横列表译为「——」开头的行，保留 `\smallskip`。

## 四、数学排版

- 一切公式、环境、label、ref、cite 原样（BRIEF §3）。译文只改「文字」。
- 行间公式后若原文有句号，保留 `,`/`.` 在公式内。
- `\CD`、`\xy` 环境内的标签是英文缩写（如 `\on{act}`），**不译**；图下的图注文字才译。
- `\begin{proof}` 的结束符号自动，不要手写 `\qed`。
- 定理头由环境自动生成「定理 2.4.2.」——**不要**在正文里手写编号或「定理」二字再加环境。
- 交叉引用统一用 `\thmref`、`\propref`、`\lemref`、`\corref`、`\remref`、`\secref`、`\eqref`；原文的 `Theorem~\ref{t:main}` 译作 `\thmref{t:main}`（输出「定理 5.5.2」）。

## 五、译注（annote）

- 三类：**易错预警**（读者容易把 A 读成 B）、**含糊点拨**（原文一句话有歧义，给出我们的读法）、**背景直觉**（一句话点出为什么这样定义）。
- 每条 1–3 句，末尾 `{\raggedleft 【来源：原书 p.23（A）】}`；B/I 级来源写清出处。
- 全块 ≤ 4 条；能用正文一个从句说清的，不加注。
- 禁止：复述原文、评价原文好坏、补充原文没有的定理。

## 六、版式

- `\section{中文}  \label{...}` 后紧跟 `\markboth{中文}{中文}`（块首文件才写）。
- `\ssec{中文}  \label{...}`、`\sssec{中文}` 单行；`\sssec{}` 空标题保留。
- 原文的 `\medskip`/`\smallskip` 保留；不要额外加 `\par`、`\noindent`。
- 不在译文里加 `\newpage`、`\clearpage`（分页由 Lead 统一处理）。

## 七、常见直译腔对照

| 原文 | 不要 | 要 |
|---|---|---|
| It is easy to see that | 很容易看出 | 易见 |
| We claim that | 我们宣称 | 我们断言 |
| By virtue of | 凭借 | 由 |
| In the course of the proof | 在证明的过程中 | 证明中 |
| It is not difficult to show | 不难显示出 | 不难证明 |
| with respect to | 关于……而言 | 对 |
| the above functor | 以上的函子 | 上述函子 |
| namely | 即就是 | 即 |
| due to the fact that | 由于……的事实 | 因为 |
| in the case when | 在……的情况下 | 当……时 |
| Let us emphasize | 让我们强调 | 需要强调 |
| This is where … comes in | 这就是……进来的地方 | 这里用到…… |

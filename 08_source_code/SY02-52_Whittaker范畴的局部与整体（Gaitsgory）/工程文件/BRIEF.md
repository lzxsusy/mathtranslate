# BRIEF — SY02-52《Whittaker 范畴的局部与整体版本》

> 底本：D. Gaitsgory, *The local and global versions of the Whittaker category*,
> arXiv:1811.02468v6 [math.AG]，2021-10-30，82 页（amsart 9pt）。
> 工程根：`C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-52_Whittaker范畴的局部与整体（Gaitsgory）\`

## 0. 两组与关卡（硬规则，不可绕过）

- **第一组（翻译组）**：每人一个分块，只写自己的 `源码/chapters/*.tex`、`工程文件/work/notes/*`、`工程文件/work/cards/*`。**不改** `main.tex`、`macros.tex`、别人的章节文件、术语表。
- **第二组（资料卡组）**：**必须等 Lead 明确宣布「第一组审核通过」后才能启动**。在此之前任何人不许建卡、不许写 `datasets/whittaker/`。
- 关卡由 Lead 执行：全稿 xelatex 编译 0 error → 403 个编号 1:1 对齐 → 抽查数学与术语 → 签发放行。
- 本工程唯一真源是 TeX 源 `工程文件/work/src/NN.tex`（已剥离注释）。PDF 只用于核对版式和页图，**不要**从 PDF 复制公式。

## 1. 分块表

页 = 印刷页 = PDF 页（已核）。行范围指 `工程文件/work/src/` 下的源文件行号。
条目数 = 该块必须产出的编号条目数（`notes/NN_items.tsv` 是清单，逐行核对，一条都不能少）。

| 块 | 节 | 页 | 源文件:行 | 行数 | 条目 | 译文章节文件 | 备注 |
|---|---|---|---|---|---|---|---|
| 00a | 引言 §0.1 | 2–4 | `00_intro.tex:3-126` | 124 | 5 | `00a_intro.tex` | Lead 亲译，作全篇文风样板 |
| 00b | 引言 §0.2–0.6 | 4–11 | `00_intro.tex:127-682` | 556 | 34 | `00b_intro.tex` | 含 0.5 约定（术语密集） |
| 01 | §1 预备 | 11–17 | `01_prelim.tex:1-619` | 619 | 39 | `01_prelim.tex` | 无限型/ind-概形/扭化 |
| 02 | §2 局部 Whittaker 范畴 | 18–25 | `02_local.tex:1-605` | 605 | 38 | `02_local.tex` | 核心定义 + 适配对象 + 紧生成 |
| 03 | §3 对偶定义 | 26–30 | `03_dual.tex:1-465` | 465 | 30 | `03_dual.tex` | 余不变、伪恒等函子 |
| 04a | §4.1–4.4 | 31–35 | `04_global.tex:1-350` | 350 | 22 | `04a_global.tex` | Drinfeld 紧化、分层、级别结构 |
| 04b | §4.5–4.8 | 35–40 | `04_global.tex:351-842` | 492 | 28 | `04b_global.tex` | 整体范畴的定义/性质/对偶 |
| 05 | §5 局部 vs 整体 | 41–46 | `05_compare.tex:1-542` | 542 | 33 | `05_compare.tex` | 主定理 5.5.2 在此陈述 |
| 06 | §6 Ran 版本与主定理证明 | 47–55 | `06_ran.tex:1-673` | 673 | 44 | `06_ran.tex` | 全篇技术核心，最重 |
| 07 | §7 推广 | 56–60 | `07_general.tex:1-388` | 388 | 25 | `07_general.tex` | 满级别/多点/抽象版本 |
| 08 | 附录 A | 61–65 | `08_appA.tex:1-367` | 367 | 22 | `08_appA.tex` | 证定理 2.5.5；**文件首行是 `\appendix`** |
| 09 | 附录 B | 66–70 | `09_appB.tex:1-402` | 402 | 30 | `09_appB.tex` | 群作用不变 vs 余不变 |
| 10 | 附录 C | 71–74 | `10_appC.tex:1-248` | 248 | 23 | `10_appC.tex` | placid 概形与无限型层论 |
| 11 | 附录 D | 75–81 | `11_appD.tex:1-582` | 582 | 30 | `11_appD.tex` | 圈群作用；重技术 |
| 12 | 参考文献 | 82 | `12_refs.tex:1-55` | 55 | 0 | `12_refs.tex` | Lead 处理，格式见 §5.6 |

## 2. 每个译者的四件交付物

1. **`源码/chapters/<块>.tex`** —— 译文正文（唯一正式产物）。
2. **`工程文件/work/notes/<块>.md`** —— 通读笔记：三句话主旨 / 本块论证地图（编号条目之间的依赖）/ 体裁清单（哪些是定义、定理、证明、例子、注）/ 阅读顺序建议 / 术语与译法决定 / 本块与前后块的接口（引用了哪些外部编号、哪些结论留给后面）。
3. **`工程文件/work/cards/<块>_cards.tsv`** —— 资料卡候选清单（格式见 §6），这是第二组的输入。
4. **`工程文件/work/notes/<块>_疑点.tsv`** —— 疑点清单（格式见 §7）。

四件齐了才算交付。缺一件视为未完成。

## 3. 翻译硬规则（违反即退回）

1. **数学原样**：所有行内/行间公式、`\begin{equation}`、`\begin{CD}`、`\begin{xy}` 环境逐字保留；`\label{}`、`\ref{}`、`\eqref{}`、`\cite{}`、`\cite[Sect. 2.12]{Ras}` 原样保留；**不得**重新编号、不得改写公式、不得把 `\CD`/`\xy` 换成别的画法。
2. **编号结构原样**：
   - `\ssec{英文标题}` → `\ssec{中文标题}`，`\label{}` 保留在同一行宏后面（如 `\ssec{局部 Whittaker 范畴的定义}  \label{ss:inv}`）。
   - `\sssec{英文标题}` → `\sssec{中文标题}`；源文件里**空标题的** `\sssec{}` 必须原样保留为 `\sssec{}`——它们占编号，少一个后面全错。
   - `\begin{thm}` 等定理环境原样保留（环境名不译，名字已由 `main.tex` 中文化），`\begin{proof}` 保留；`\begin{proof}[Proof of ...]` 的可选标题译成中文。
   - **不得**新增或删除任何 `\section`、`\ssec`、`\sssec`、定理环境。
3. **节标题只由该块第一人写**：块首文件以 `\section{中文标题}  \label{原label}` 开头，紧跟一行 `\markboth{中文标题}{中文标题}`；`00a_intro.tex` 用 `\section*{引言}\addcontentsline{toc}{section}{引言}\markboth{引言}{引言}`；`08_appA.tex` 首行 `\appendix`，再 `\section{...}`。非块首文件**不许**出现 `\section`。
4. **首现给英文**：本块内首次出现的术语写「中文（English）」，如「适配对象（adapted object）」。全篇只在第一次出现处给英文；Lead 合并后统一去重，你只需保证本块内合理。
5. **术语服从 `工程文件/术语表.tsv`**。表里没有的新术语：先按 STYLE_GUIDE 的构词法暂定，同时记进疑点表，**不要**同一概念用两种译法。
6. **译注**克制：只在「易错」「含糊」「需要背景」三处加 `\begin{annote}...\end{annote}`，每条末尾必须 `{\raggedleft 【来源：原书 p.N（A）】}` 或 `【来源：…（B/I）】`。全块不超过 4 条；能在正文一句话说清的不加注。
7. **不写「笔者」「译者认为」**；不添加原文没有的数学内容；不删原文的「We will see that」这类过渡句（可压缩，不可删论证）。
8. **段落与 `\medskip`**：原文用 `\medskip`/`\smallskip` 分段的地方保留（版式节奏），不要合并成一大段。
9. **引号**：原文 ``xxx'' → 中文「xxx」；原文 "xxx"（表示临时说法）→ 「xxx」。数学中的 `'` 不动。
10. **参考文献**：`12_refs` 由 Lead 统一处理；其他块遇到 `\cite{Key}` 原样保留，不要展开成作者年份。

## 4. 文风（详见 `STYLE_GUIDE.md`）

- 一句 60–70 汉字为上限；长句按逻辑切，不靠逗号硬撑。
- 全角标点；汉字与英文术语/数字之间加半角空格（「DG 范畴」「82 页」「$G$-丛」）。
- 直译腔清洗：「It is easy to see that」→「易见」；「we claim that」→「我们断言」；「by virtue of」→「由」；禁止「被……所……」「进行……的」「对于……而言」。
- 保留英文不译：Whittaker、Ran、Drinfeld、Gaitsgory、Raskin、Beraldo、Borel、Hecke、Artin-Schreier、Euler、Grassmann、Satake、Tate、Serre、Grothendieck、Verdier、Poincaré；算子名 `Bun/Hom/Spec/Whit/Shv/D-mod/QCoh/IndCoh/Gr/Ran/Ps-Id/CT/Eis` 一律不译。
- 保留原文的花体/哥特体/无衬线字体选择：`\CY`、`\fL`、`\fN`、`\fG`、`\bC` 等宏不动。

## 5. 编译自检（交付前必须做）

不能编译整本（会与别人冲突），但要做：

1. 大括号/环境配对：`python -c` 或编辑器检查 `\begin{...}`/`\end{...}` 数量相等；`\label` 数量与源文件一致（用 diff 数）。
2. 编号条目数 = `notes/<块>_items.tsv` 行数；`\sssec` 数与源文件一致（grep -c）。
3. `\label` 集合：译文中的 label 集合必须与源文件完全相同（`grep -o '\\label{[^}]*}' | sort` 比对）。**label 名字不许改**，否则交叉引用全断。
4. `\cite` 的 key 集合不变。
5. 禁止出现：`TODO`、`待译`、`???`、`\textenglish`、中英混排未译的整句。

## 6. 资料卡标记（本工程的关键创新，第二组靠它定位）

### 6.1 行内标记

在每个「值得做一张卡」的条目**正上方**加一行注释（不影响编译）：

```
% @card: <slug> | <type> | <编号> | p.<页> | §<节> | <中文题> | <一句话价值>
```

- `slug`：小写 ASCII、连字符分隔，全篇唯一，如 `adapted-object`、`local-whittaker-category`、`ps-id-equivalence`。
- `type`：七选一 `concept | statement | derivation | remark | example | correction | conjecture`。
- `编号`：该条目的原书编号（`2.4.2`、`A.3.3`）；若标记的是定义性段落且无编号，写最近的编号段，如 `2.1.1`。
- `页`：`notes/<块>_items.tsv` 里的 page 列，不要自己估。
- `§节`：如 `§2.4`。
- 例：

```
% @card: adapted-object | concept | 2.4.2 | p.23 | §2.4 | 适配对象 | 让 !-平均函子有定义且性质良好的对象类
\begin{thm}  \label{t:enough}
```

### 6.2 卡片清单 `<块>_cards.tsv`

表头固定，制表符分隔：

```
slug	type	num	page	section	title_zh	value	anchor
adapted-object	concept	2.4.2	23	§2.4	适配对象	让 !-平均函子有定义且性质良好的对象类	源码/chapters/02_local.tex:214
```

- `anchor` 必须是你译文文件里的**真实行号**（`grep -n '@card' 你的文件` 取行号 +1，或直接写 `% @card` 那一行的下一行），格式 `源码/chapters/<文件>:<行>`。
- 数量：每块 6–15 条。宁少勿滥：只标「自足、可独立讲清、对理解全文有杠杆」的单元。
- 优先级：主定义 → 主定理/主命题 → 关键构造（范畴/函子/分层）→ 关键技术引理（干净性、适配性、紧生成、对偶）→ 重要注记与反例 → 推广。
- 每块**必须**覆盖：本块的 1 个主定义（若有）、1 个主定理（若有）、该块特有的 1 个关键构造或技术。

### 6.3 重要内容就地标注（第二组定位用）

除 `@card` 外，遇到「跨块的接口」在行内留一条短注释：

```
% @xlink: 依赖 2.5.5；被 5.5.2 使用
```

这不是给读者的，是给第二组和 Lead 做交叉引用核对用的。

## 7. 疑点表 `<块>_疑点.tsv`

表头固定：

```
位置	原文表述	类型	初步猜测	查证动作	结论	依据	状态
p.23 §2.4	adapted object	概念	「适配对象」，与 Raskin 的 recipe 相关	对读 §2.5 与引文 [Ras]	暂定「适配对象（adapted object）」	原书 p.23（A）	待核
```

- 类型六类：`概念 / 术语 / 记号 / 跳步 / 笔误 / 歧义`。
- 状态：`未解 / 已解 / 待核`。**未解条目必须在交付说明里点名**，不许藏在表里。
- 原文有明显笔误（如 B.4 标题 "the category category"）记一条，译文按正确意思译，不另出注。

## 8. 交付时在回复里报什么

一条消息说清：块号 → 文件 → 条目数（应等于清单行数）→ 卡片数 → 未解疑点数 → 你做过的最没把握的一处（一句话）。不要贴译文全文。

## 9. 绝对禁止

- 改 `main.tex` / `macros.tex` / 别人的文件 / `术语表.tsv` / `items.tsv`。
- 从 PDF 文本层复制公式（会丢上下标层级）；一律用 `work/src`。
- 跳过空标题 `\sssec{}`；改 `\label` 名；给公式重新编号。
- 提前做资料卡（第二组的活）。
- 在译文里留 `TODO` / 「此处待补」/ 半句英文。

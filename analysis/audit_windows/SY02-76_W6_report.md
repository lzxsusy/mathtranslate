# SY02-76（GLC II）W6 语义审校报告

- 审校人：w6-glc2；日期：2026-12-02
- 范围：ch11–ch18，共 8 节；未修改任何 `.tex`，未 git commit
- 结论：**A = 0，B = 4，C = 1**；8 节均逐段读到末段，无跳过节。上述 5 条已于 2026-12-02 全部落地（见 §8），TSV 的 status 已回填为 fixed。
- 交付：`analysis/audit_windows/SY02-76_W6.tsv`（12 列，5 条，status 全为 open）

## 1. 方法与覆盖

- **对齐**：按空行切段，以 LaTeX 命令/`\ref`/数字/数学标识符做结构指纹，DP 对齐源文与译文；8 节共 **2311 源段 / 2312 译段**。
- **逐段对读**：把显示公式折叠为 `[EQ]` 生成双语对读稿（`chNN.prose.txt`），每节从首段读到末段；公式本身另做逐字比对。
- **机器预检**（109 条候选逐条看过）：显示公式逐字 diff（差异仅为 `and`→`与`、句点、空白）；`\label`/`\ref`/`\eqref`/`\cite` 多重集比对（8 章 0 差异）；数字与否定词计数；≥5 连续英文残留。
- **未做 PDF 页级定位**：`pdftotext` 抽 `main.pdf` 时缺 Adobe-GB1 字体映射，中文抽不出；`main.synctex.gz` 的 Input 路径是 GBK 乱码，synctex 无法匹配。故 TSV 的 location 只到 `chNN.tex:行号`（任务允许“能定位则加”）。

## 2. 分节统计

| 节 | 源段/译段 | A | B | C | 说明 |
|---|---|---|---|---|---|
| ch11 | 220 / 221 | 0 | 0 | 0 | 2 处「分解单位」并入 ch14 术语条 |
| ch12 | 280 / 277 | 0 | 0 | 0 | 机器候选均为对齐噪声 |
| ch13 | 447 / 451 | 0 | 2 | 0 | correlator 句 + tautological 术语条（首见 817） |
| ch14 | 402 / 400 | 0 | 1 | 0 | factorization 整章译「分解」（28 处） |
| ch15 | 240 / 238 | 0 | 1 | 0 | unital 三处译「幺正」 |
| ch16 | 67 / 68 | 0 | 0 | 0 | 未发现问题 |
| ch17 | 465 / 466 | 0 | 0 | 0 | 未发现问题 |
| ch18 | 190 / 191 | 0 | 0 | 1 | 译者注与节标题错位 |
| **合计** | **2311 / 2312** | **0** | **4** | **1** | |

> 注：README 规定“同一个问题只报一次，跨节术语问题在 report 汇总”。tautological 一条横跨 ch13–ch18，TSV 记在首次出现处（ch13.tex:817）；ch14 的 B 条同时覆盖 ch11.tex:511、575 的两处「分解单位」。

## 3. 最严重 3 条

### 3.1 ch13.tex:678-690（B）——同构所等同的对象被说错

> 源（ch13.tex:686-699）：*"We claim that in this case the map (e:correlator F Z) is an isomorphism. Indeed, in this case, the isomorphism (e:unitality transform original) identifies (e:ins of unital) and the map (e:correlator F) is the map (e:ins of unital receives)."*

> 译（ch13.tex:679-684）：「事实上，此时\emph{同构} (e:unitality transform original) 把 [式 e:ins of unital] **等同于 (e:correlator F) 中的映射**，而映射 (e:correlator F) 就是映射 [式 e:ins of unital receives]。」

原文是两个并列分句：同构把 `e:ins of unital` 的两端等同；而 correlator 映射就是 `e:ins of unital receives`。译文把 `identifies X, and the map … is …` 读成「把 X 等同于 correlator 中的映射」，于是同构被说成“把一条等式等同于一个映射”——所等同的对象错了，且与后半句（correlator 就是 receives）自相矛盾。定理陈述本身未受影响，定 B（指代/句法导致误解）；建议改：

> 「事实上，此时\emph{同构} (e:unitality transform original) 把 (e:ins of unital) 的两端等同；而映射 (e:correlator F) 就是映射 (e:ins of unital receives)。」

源句 `identifies` 后疑脱 `the two sides of`（`and` 前也应为分号），已记入 `source_errata`。

### 3.2 ch14.tex:73 起（B）——factorization 整章译成「分解」，28 处

> 源（73）：*"As unital factorization categories, KL(G)_κ and Rep(L^+(G)) …"*
> 译（73）：「作为有单位的**分解**范畴，…」

统计：ch14 源文 `factoriz*` 28 处，译文「分解」28 处、「因子化」0 处；而 ch13、ch15、ch17、ch18 的主流译法都是「因子化」（24/6/11/10 处），ch11 也有 2 处「分解单位」。「分解范畴/分解代数/分解同调」会与 decomposition 混淆，且同一概念跨章换名。建议本章 28 处按「分解→因子化」统一（范畴/代数/函子/同调/特征/结构），ch11.tex:511、575 同改。

### 3.3 ch15.tex:768、973、1049（B）——unital 译成「幺正」

> 源（768）：*"a unital structure on Hecke^{loc,∧}_{G,Ran} gives a map …"*
> 译（768）：「Hecke^{loc,∧}_{G,Ran} 上的**幺正**结构给出映射…」

「幺正」是 unitary 的常译，读者会以为这里指厄米/酉结构，而不是“带单位元”的结构。全书其余均作「有单位」（ch13 71 处、ch14 19 处、ch17 14 处、ch18 9 处），W1 也已把 ch06 的「松弛幺半」改为「松弛有单位」。建议 768 行改「有单位结构」，973、1049 行改「有单位因子化代数」。

> 第 4 条 B（tautological 四种译法）见 §4；C 条（ch18 注错位）见 TSV 第 5 行。

## 4. 术语问题

| 术语 | 现状 | 建议统一 | 证据 |
|---|---|---|---|
| tautological | 不言而喻 / 典范 / 显然 / 重言 | 标准的（或「按定义给出的」） | ch13.tex:817、934、1189、1390；ch14.tex:603；ch15.tex:60、68、89、114；ch18.tex:119、271、581、630 |
| factorization | ch14 全章「分解」28 处；ch11「分解单位」2 处；其余「因子化」 | 因子化 | ch14.tex:73 起 28 处；ch11.tex:511、575；ch13 24 处、ch15 6 处、ch17 11 处、ch18 10 处用「因子化」 |
| unital | ch15 三处「幺正」；其余「有单位」 | 有单位 | ch15.tex:768、973、1049 vs ch13 71 处、ch14 19 处、ch17 14 处、ch18 9 处 |
| acting agents | 「作用方」 | 作用主体 | ch18.tex:127 标题；解释性 `\zhnote` 错放在 129-130 正文之后 |

说明：`工程文件/work/glossary.tsv` 未收 `factorization`、`unital` 条；建议补入，以免后续章节继续漂移。W1 的 9 条已修问题未在 W6 重复报告；tautological 属 W1 修复未覆盖到的 ch13–ch18 遗留。

## 5. 引用抽核

逐章比对源译的 `\label` / `\ref`+`\eqref` / `\cite` 多重集，**8 章全部一致（0 差异）**；未发现孤立引用或编号错位。

| 节 | \label | \ref/\eqref | \cite |
|---|---|---|---|
| ch11 | 37 | 23 | 2 |
| ch12 | 55 | 31 | 2 |
| ch13 | 101 | 101 | 0 |
| ch14 | 83 | 86 | 2 |
| ch15 | 53 | 67 | 0 |
| ch16 | 28 | 21 | 0 |
| ch17 | 83 | 88 | 3 |
| ch18 | 35 | 45 | 0 |
| 合计 | 475 | 462 | 9 |

人工抽查：ch13 的 `e:correlator F`、ch14 的 `e:Loc untl`、ch17 的 `t:Hecke crit Loc`、ch18 的 `e:ins vac reg mf IndCoh` 在译文章节内均有定义、指向与源文一致。外部文献内容未逐条核对（见 `analysis/citation_audit_2026-12-02.md`）。

## 6. 已排除项与说明

- **109 条机器候选**逐条核过：绝大多数是源译分段不同导致的对齐错位，或 `and`→`与`、句点、空白差异；未发现整段漏译。按英文词数/中文字数比的省略检查也未发现实质缺失。
- **译者注**（ch11 Whattaker、ch12 Hecke glob/loc、ch13 `pr_diag` 与 intl/untl、ch14 forgeftul 与 `L_{fg,CP_G}`、ch17 identity、ch18 `x'`/`x''` 等）均照录原文并以「译者按」说明，属合规处理，不计错译。
- **ch11、ch12、ch16、ch17** 未发现 A/B/C；ch11 的两处「分解单位」并入 ch14 术语条统计。
- **无跳过节**：8 节源文均有正文，没有全注释或全空白的节。
- 纯风格问题（如 ch16「典范地同一化于」、ch17「整合的」）未单列，避免噪声。

## 7. 修改顺序（已执行）

1. ch13.tex:678-684 语义句（唯一影响论证可读性的错译）；
2. ch14 全章 28 处「分解」→「因子化」，并改 ch11 两处「分解单位」；
3. ch15 三处「幺正」→「有单位」；
4. ch13–ch18 的 tautological 统一为「标准的/按定义」；
5. ch18 译者注移到节标题之后。

改后已重跑完整编译，确认 0 error。

## 8. 修复执行记录（2026-12-02）

按 W6 清单落地，共改 4 个 chunk（`源码/chunks/ch11–ch15`、`ch18`）：

| 文件 | 改动 |
|---|---|
| ch13.tex | 678-684 行「等同于 e:correlator F 中的映射」→「的两端等同；而映射…」；817「不言而喻」→「按定义」；934「（不言而喻的）同构」→「（按定义给出的）同构」；1189「典范映射」→「标准映射」；1390「典范遗忘函子」→「标准遗忘函子」 |
| ch14.tex | 全章 28 处「分解」→「因子化」（含范畴/代数/函子/同调/特征/结构）；603「显然交换」→「按定义交换」 |
| ch15.tex | 768「幺正结构」→「有单位结构」；973、1049「幺正因子化代数」→「有单位因子化代数」；60、89、114「重言遗忘函子」→「标准遗忘函子」；68「重言映射」→「标准映射」 |
| ch18.tex | 129-130 的 `\zhnote` 移到 127 行 `\ssec{作用方}` 之后；119、630「重言函子」→「标准函子」；581「重言遗忘函子」→「标准遗忘函子」；271「重言地成立」→「按定义成立」 |
| ch11.tex | 511、575「分解单位」→「因子化单位」（与 ch14 同一条术语修复） |

未改标题「作用方」（属措辞偏好，非无歧义修改），C 条仅移动了注的位置。TSV 五条 status 均已回填为 `fixed`。编译结果见回话记录。

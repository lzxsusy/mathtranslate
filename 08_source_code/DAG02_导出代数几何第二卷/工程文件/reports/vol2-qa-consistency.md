# 第二卷跨章一致性审计（只读）

- **审计者**：c09（vol2-ch09 译手，受 lead 指派）
- **快照时间**：2026-11-27 23:15–23:29（期间有并发写入，见 §0.3）
- **范围**：`src/vol2/` 已交付部分 —— preface、introduction、part1-intro、part2-intro、ch01–ch06、ch09（**跳过 ch07/ch08 目录：正在写**）
- **规模**：64 个 `.tex` 文件（其中 63 个参与规范检查；`preamble.tex` 计入但不查 `% source:`）；566 条 `\providecommand`/`\DeclareMathOperator`/`\renewcommand` 定义，267 个不同宏名，11 个同名多展开；290 个 `\tag`、372 个带编号定理环境、839 个 `\pnum`、232 个 `\subrun`
- **未改动任何译稿**。所有结论只基于读文件与编译无关的静态扫描；报告本身是本审计唯一的产物。
- **复现**：`build/qa/audit.py`（宏/编号/术语 → `build/qa/macros.txt`、`numbers.txt`、`terms.txt`）、`build/qa/hygiene.py`（→ `hygiene.txt`）、`build/qa/refs.py`（粗查 1610 条 → `refs.txt`）、`build/qa/refs2.py`（精查，索引 vol1 全 12 章 + vol2 ch1–6,9 → `refs2.txt`）

---

## 0. 摘要

### 0.1 A/B/C 计数

| 级别 | 含义 | 条数 |
|---|---|---|
| **A** | 会导致渲染错误或引用错误 | **4** |
| **B** | 术语或规范问题（不改也能编译，但语义/可移植性受损） | **3** |
| **C** | 存疑/仅间距差异/可豁免 | **7** |

### 0.2 最严重的 5 条

1. **A-1 `\SchaFT` 跨章撞名**：ch03 先定义 `\Sch^{\mathrm{aff}}_{\mathrm{aft}}`，ch05 想要的 `{}^{<\infty}\Sch^{\mathrm{aff}}_{\mathrm{ft}}` 被 `\providecommand` 静默吞掉 → ch05 **42 处使用全部渲染成 $\Sch^{\mathrm{aff}}_{\mathrm{aft}}$**（丢了 ${}^{<\infty}$ 前缀，且 aft≠ft）。见 §2.1。
2. **A-2 交叉引用悬空**：`src/vol2/ch01/sec-01-07.tex:277`「按第一卷，第 3 章，§4 定义的 Artin 叠」——第一卷 ch03 只有 §1–§3。见 §3.2。
3. **A-3 交叉引用悬空**：`src/vol2/ch06/sec-06-01.tex:36`「第一卷，第 11 章，命题 6.3.7」——第一卷 ch11 只有 §1–§5 与附录 A/B。见 §3.2。
4. **A-4 交叉引用悬空**：`src/vol2/part2-intro.tex:397`「见第 6 章引理 2.5.5(a)」——第二卷 ch06 §2.5 只有 `remark[2.5.3]`，全章无 2.5.5。见 §3.2。
5. **B-1 `\Chevenh`/`\coChevenh` 撞名**：ch06 先定义 `\Chev^{\mathrm{enh}}`，ch09 的 `\mathrm{Chevenh}` 失效 → ch09 §5.5 的 8 处 `\Chevenh` 渲染成 $\mathrm{Chev}^{\mathrm{enh}}$，与原文印作单词 $\mathrm{Chevenh}$ 不符（数学同义）。见 §2.2。

> A-2/A-3/A-4 三处**原书即如此**（已核 `original/vol2.pdf` p90、p255 与 Introduction 同位置），译文属忠实照抄；但成品书里读者点不到目标，仍应按 A 处置（加译者注或按建议改正）。

### 0.3 并发修改警告（务必先读）

审计进行中有另一个 agent 在同一批文件上作业（`src/vol2/ch03/**` 与 `preamble.tex` 于 23:04、`sec-02-intro.tex` 23:06、`src/vol2/ch09/sec-09-A.tex` 23:08、`src/vol2/ch07/sec-07-03.tex` 23:10 都变了）。我的两轮扫描因此不完全可比：

- 第一轮（23:05 前）：`过滤` 5 处（ch03 3 + ch05 2）、`操作子` 2 处 → 第二轮（23:15）均为 **0**，说明已被外部全局替换为 `滤过`/`算畴`。
- 本报告所有计数以 **23:15 快照**为准；`\tag`/`\pnum`/宏定义表则以 23:15 重跑结果为准。
- §2.1 的 `\SchaFT` 判定不受影响（ch03:2 与 ch05:2 两处定义在 23:15 快照下仍冲突）。

---

## 1. 宏冲突总览（11 个同名多展开）

载入顺序（`main-vol2.tex`）：`preamble`(6) → `preface`(28) → `introduction`(29) → `part1-intro`(35) → `ch01`(36) … `ch06`(44) → `ch07`(45) → `ch08`(46) → `ch09`(47) → `backmatter`(50)。

LaTeX 语义：`\providecommand` 只在宏未定义时生效，**先定义者胜**；preamble 里的 `\DeclareMathOperator` 同理先占位。下表「实际渲染」= 先定义者的展开。

| # | 宏 | 先定义（胜） | 失效的意图 | 渲染差异 | 级 |
|---|---|---|---|---|---|
| 1 | `\SchaFT` | `ch03/sec-03-01.tex:2` `\Sch^{aff}_{aft}` | `ch05/sec-05-01.tex:2`、`sec-05-02.tex:2` `{}^{<\infty}\Sch^{aff}_{ft}` | 丢 `${}^{<\infty}$` 且 `aft`≠`ft` | **A** |
| 2 | `\Chevenh` | `ch06/sec-06-04.tex:4` `\Chev^{enh}` | `ch09/sec-09-05.tex:12` `\mathrm{Chevenh}` | 上标 enh vs 单词 Chevenh | **B** |
| 3 | `\coChevenh` | `ch06/sec-06-04.tex:5` `\coChev^{enh}` | `ch09/sec-09-05.tex:13` `\mathrm{coChevenh}` | 同上 | **B** |
| 4 | `\coBarenh` | `ch06/sec-06-02.tex:5`、`sec-06-03.tex:8` `\mathrm{coB}^{enh}` | `ch06/sec-06-05.tex:9` `\mathrm{co}B^{enh}` | B 由斜体变正体 | **B** |
| 5 | `\LKE` | `ch02/sec-02-01.tex:9` `\mathrm{LKE}` | ch03（3 文件）、ch05 `\operatorname{LKE}` | 仅算子间距 | C |
| 6 | `\PreStk` | `preamble.tex:260` `\DeclareMathOperator` | `ch09/sec-09-A.tex:2` `\mathrm{PreStk}` | 仅间距 | C |
| 7 | `\Pro` | `preamble.tex:249` `\DeclareMathOperator` | `ch09/sec-09-A.tex:10` `\mathrm{Pro}` | 仅间距 | C |
| 8 | `\Vect` | `preamble.tex:264` `\DeclareMathOperator` | `ch09/sec-09-05.tex:9`、`sec-09-07.tex:9` `\mathrm{Vect}` | 仅间距 | C |
| 9 | `\PreStklft` | `ch01/sec-01-08.tex:2` 等 3 文件 | `ch02/sec-02-01.tex:5` 等 3 文件 | 字形相同（`\mathop` 上下标位置一致） | C |
| 10 | `\PreStklaftdef` | `preamble.tex:288` `laft\text{-}def` | `ch01/sec-01-07.tex:3` `laft,def` | 逗号→连字符，肉眼几乎相同 | C |
| 11 | `\headrulewidth` | `preamble.tex:69` `0.4pt` | `preamble.tex:73` `0pt` | fancyhdr 两处设置，正常 | — |

> 说明：#5–#10 都是 `\mathrm` 与 `\operatorname`/`\mathop` 的差别，正体字形一致，只在公式前后多/少一个 thin space；不影响数学含义，可留待统一整理。

### 2.1 A-1 `\SchaFT` 细节

- 双方定义：
  - `src/vol2/ch03/sec-03-01.tex:2`：`\providecommand{\SchaFT}{\Sch^{\mathrm{aff}}_{\mathrm{aft}}}`（ch03 共 7 个文件重复定义，展开一致）
  - `src/vol2/ch05/sec-05-01.tex:2`、`src/vol2/ch05/sec-05-02.tex:2`：`\providecommand{\SchaFT}{{}^{<\infty}\Sch^{\mathrm{aff}}_{\mathrm{ft}}}`
- 影响：ch05 内 `\SchaFT` 共 44 个 token（2 条定义 + **42 处使用**，例 `src/vol2/ch05/sec-05-01.tex:48`、`:57`、`:64`、`:66`、`:68`、`:70`、`:79`、`:83`、`:88`、`:91`、`:190`）。这些地方谈的是「有界 $\Sch^{\mathrm{aff}}_{\mathrm{ft}}$ 上的形式模问题」，渲染成 $\Sch^{\mathrm{aff}}_{\mathrm{aft}}$ 后，紧致性条件被换成了几乎有限型，且 ${}^{<\infty}$ 的有界性要求整个消失。
- 建议（二选一，改后全书重编译）：
  1. 把 ch05 的宏改名，例如 `\SchaFTfin`（改 2 处定义 + 42 处使用，机械替换，零风险）；
  2. 或把 `\SchaFT` 的 ch05 版提到 `preamble.tex` 并给 ch03 起别名——**不推荐**，会动别人正在改的 ch03。
- 备注：两章用同一名字表示不同对象本身就是隐患；ch03 的 `aft`（almost finite type）与 ch05 的 `ft`（finite type）字面只差一个字母，肉眼极难在校样里发现。

### 2.2 B-1/B-2 `\Chevenh` 与 `\coChevenh`

- 先定义：`src/vol2/ch06/sec-06-04.tex:4-5` → `\Chev^{\mathrm{enh}}`、`\coChev^{\mathrm{enh}}`（`\Chev`=`\mathrm{Chev}`，故 ch06 内部 `sec-06-05/06/07` 的 `\mathrm{Chev}^{\mathrm{enh}}` 与之一致，ch06 自身无渲染问题）。
- 失效：`src/vol2/ch09/sec-09-05.tex:12-13` → `\mathrm{Chevenh}`、`\mathrm{coChevenh}`。
- 影响：ch09 §5.5 共 8 个 token（2 定义 + 6 使用）。原书第 9 章印作单词 $\mathrm{Chevenh}$（p439 起），译文会渲染成 $\mathrm{Chev}^{\mathrm{enh}}$——与原文版式不符；数学上是同一个函子（Chevalley 函子），不影响正确性。
- 建议：ch09 改名（如 `\ChevenhW`）或直接内联 `\mathrm{Chevenh}`；若不改，建议在 term-proposals 里登记「ch06 与 ch09 对同一函子用两种写法，译文跟随各章原文」。

### 2.3 B-3 `\coBarenh`

- 先定义：`src/vol2/ch06/sec-06-02.tex:5`、`sec-06-03.tex:8` → `\mathrm{coB}^{\mathrm{enh}}`（B 正体）。
- 失效：`src/vol2/ch06/sec-06-05.tex:9` → `\mathrm{co}B^{\mathrm{enh}}`（B 斜体）。
- 影响：仅 `sec-06-05.tex` 内 1 处使用渲染成正体 B；原文该处若为斜体 B，则版式有出入。
- 建议：确认原文（ch06 p.2xx）该处 B 的正斜体；若为斜体，把 `sec-06-05.tex:9` 定义改成 `\mathrm{co}\cB^{\mathrm{enh}}` 之类的独立宏名。

---

## 2. 交叉引用（②）

### 3.1 精查统计（`build/qa/refs2.py`，索引 vol1 全 12 章 + vol2 ch1–6,9）

| 结果 | 条数 |
|---|---|
| ok（同卷，目标存在） | 181 |
| ok-chapter（只引章号，章存在） | 136 |
| 未交付/未索引（都指向 ch07/ch08，合法） | 30 |
| **MISS-stmt（定理/命题号不存在）** | **2** |
| **MISS-sec（节号不存在）** | **1** |

跨卷引用全部落在 vol1 的 12 章内、同卷引用全部 ≤ ch09，**无章号越界**。

### 3.2 三处悬空引用（原书即错，译文照抄）

1. `src/vol2/ch01/sec-01-07.tex:277`
   > 在本小节中我们证明：按第一卷，第 3 章，§4 定义的 Artin 叠容许形变理论。
   - 证据：`src/vol1/ch03/` 只有 `sec-03-01`…`sec-03-03`（§1–§3），无 §4；核对 `original/vol2.pdf` p90 原文即 "Volume I, Chapter 3, Sect. 4"。
   - 实际位置：Artin 叠（可表示性/Artin 叠的定义）在 vol1 第 2 章 §4。
   - 建议：改「第 2 章，§4」，或保留原文并加 `\footnote{译者注：原书作第 3 章 §4，按第一卷结构应为第 2 章 §4。}`

2. `src/vol2/ch06/sec-06-01.tex:36`
   > 由 $(\infty,2)$-范畴的 Yoneda 引理（第一卷，第 11 章，命题 6.3.7）可得……
   - 证据：`src/vol1/ch11/` 只有 §1–§5 与附录 A、B，**没有 §6**；原书 p255 同样写 Chapter 11, Proposition 6.3.7。
   - 建议：核对 vol1 ch11 内与「$(\infty,2)$-范畴 Yoneda 引理」对应的条目（疑为 §3 或 §5 的某条），据实修正；暂时无法自动定位，需人工读 vol1 ch11。

3. `src/vol2/part2-intro.tex:397`
   > 见第 6 章引理 2.5.5(a)。
   - 证据：`src/vol2/ch06/` 的 §2.5 只有 `\begin{remark}[2.5.3]`（`src/vol2/ch06/sec-06-02.tex` 内），全章 63 个带编号环境中无 2.5.5；原书 ch6 p271 同样只有 Remark 2.5.3。
   - 语境：该处陈述 $C^{\mathrm{Fil},\ge 0}\simeq(C\otimes\QCoh(\bA^1))^{\ALAX}$ 的等价，疑应指 **ch09 §1.2.3 / §1.5.2**（本卷第九章正是这条等价的出处）。
   - 建议：改为「第 9 章 §1.2.3」（或 §1.5.2），并加译者注说明原书误引第 6 章。

### 3.3 抽查 15 处（人工核对目标确实存在）

| # | 引用位置 | 被引目标 | 结果 |
|---|---|---|---|
| 1 | `preface.tex:349` | vol1 ch05 命题 2.1.4（`src/vol1/ch05/sec-05-02.tex:69`，实为 `theorem[2.1.4]`） | ok（题号类型不同，编号存在） |
| 2 | `part1-intro.tex:220` | vol1 ch01 命题 2.5.7（`src/vol1/ch01/sec-01-02.tex:373`） | ok |
| 3 | `ch01/sec-01-02.tex:27` | vol1 ch01 §3.3（`src/vol1/ch01/sec-01-03.tex:164`） | ok |
| 4 | `ch01/sec-01-03.tex:213` | vol1 ch02 命题 1.7.6（`src/vol1/ch02/sec-02-01.tex:412`） | ok |
| 5 | `ch01/sec-01-04.tex:237` | vol1 ch05 §3.4 | ok |
| 6 | `ch01/sec-01-07.tex:277` | vol1 ch03 §4 | **MISS**（见 §3.2-1） |
| 7 | `ch02/sec-02-02.tex:637` | vol2 ch01 定理 9.1.2（`src/vol2/ch01/sec-01-09.tex:13`） | ok |
| 8 | `ch02/sec-02-04.tex:171` | vol2 ch01 定理 9.1.4 | ok |
| 9 | `ch03/sec-03-05.tex:17` | vol1 ch08 定理 1.1.9（`src/vol1/ch08/sec-08-01.tex:158`） | ok |
| 10 | `ch03/sec-03-06.tex:42` | vol1 ch09 命题 3.1.2（`src/vol1/ch09/sec-09-03.tex:51`，「对称幺半结构唯一延拓」） | ok（语义相符） |
| 11 | `ch04/sec-04-04.tex:313` | vol1 ch06 §3.3.4（`src/vol1/ch06/sec-06-03.tex:138`「延拓到预叠」） | ok（语义相符） |
| 12 | `ch05/sec-05-01.tex:144` | vol1 ch01 命题 2.5.7 | ok |
| 13 | `ch06/sec-06-01.tex:36` | vol1 ch11 命题 6.3.7 | **MISS**（见 §3.2-2） |
| 14 | `ch06/sec-06-07.tex:531` | vol1 ch01 §3.6（`src/vol1/ch01/sec-01-03.tex:402`） | ok |
| 15 | `ch09/sec-09-01.tex:48`、`ch09/sec-09-06.tex:83` | vol1 ch10 §1.3（`sec-10-01.tex:82`）、vol1 ch01 §8.4（`sec-01-08.tex:200`） | ok |

另：`preface.tex` 内「第二卷第七章/第八章」与「第 7 章/第 8 章」两种写法混用（各若干处），指代一致，属文风不统一（C，见 §5.4）。

---

## 3. 术语漂移（③）—— 23:15 快照

| 词对 | 计数 | 判定 |
|---|---|---|
| 过滤 / **滤过** | 0 / 223 | ✅ 已统一（审计期间被并发修复，原 ch03 3 处 + ch05 2 处） |
| 幂零嵌入 / **幂零浸入** | 0 / 81 | ✅ 已统一 |
| 同义反复 / 平凡 | 10 / — | ✅ 均为 "tautological" 的正当译法（例 `sec-01-02.tex:30`「下述断言几乎是同义反复」），非「trivial」误译；不建议改 |
| 操作子 / **算畴** | 0 / 110 | ✅ 已统一 |
| 方案 / **概形** | 0 / — | ✅ |
| 预层（presheaf）/ 预叠（prestack） | 27 / 254 | ✅ 两个不同概念，用词正确 |
| 层（sheaf）/ 叠（stack） | 120 / — | ✅ 逐条抽查 37 个文件，全部是「拟凝聚层/凝聚层/Ind-凝聚层」等 sheaf 义；stack 一律作「叠」（分类叠、Artin 叠、预叠），无残留 |

结论：**术语层面无需处置**。仅「同义反复」10 处（ch01 7、ch02 3）留作风格问题：若 lead 希望统一为「平凡/显然」，需逐句判断语义，不可机械替换。

---

## 4. 编号体系（④）

| 章 | 文件数 | `\tag` | 编号环境 | `\pnum` | `\subrun` | tag 前缀范围 | 判定 |
|---|---|---|---|---|---|---|---|
| preface | 1 | 11 | 0 | 8 | 16 | 1.x–2.x（前言不分节，按惯例用 1.x/2.x） | ok |
| introduction | 1 | 6 | 0 | 11 | 0 | 0.x | ok |
| part1-intro | 1 | 8 | 0 | 16 | 0 | 1.x | ok |
| part2-intro | 1 | 12 | 0 | 24 | 0 | 0.x–2.x | ok |
| ch01 | 12 | 48 | 101 | 169 | 47 | 0.x–10.x | ok |
| ch02 | 6 | 15 | 54 | 110 | 25 | 0.x–4.x | ok |
| ch03 | 8 | 22 | 54 | 88 | 27 | 1.x–6.x | ok |
| ch04 | 6 | 25 | 43 | 76 | 19 | 0.x–4.x | ok |
| ch05 | 4 | 10 | 22 | 48 | 14 | 1.x–2.x | ok |
| ch06 | 12 | 93 | 63 | 182 | 43 | 1.x–7.x + A.x/B.x/C.x | ok |
| ch09 | 10 | 40 | 35 | 131 | 41 | 0.x–7.x + A.x | ok |

- 每个 `\tag` 的顶层号都落在本章 `\subrun` 的节号集合内，**无越界号**（如 ch02 有 §3.1–§3.3 但该节无编号公式，故确实没有 `\tag{3.x}`，属正常）。
- 372 个带编号定理环境的前缀（a.b）全部命中本章 `\subrun` 的 a.b，**无孤儿编号**。
- 章内**无重复** `\tag`、无重复环境号。
- 跨章重号（ch01 与 ch09 都有 `\tag{1.1}` 等）属正常——各章独立编号。
- 唯一「越界」是 ch06 导言的 `\begin{equation}\tag{0.1}`、`\tag{0.2}`（`src/vol2/ch06/sec-06-intro.tex:27`、`:98`）：导言用 0.x 是本书惯例（ch01/ch02/ch04 导言同样如此），**非错误**。
- ch09 附录的 `(A.1)`–`(A.7)` 与原书 p425 的 (A.1)–(A.7) 逐条对上。

---

## 5. 文件规范（⑤）

`build/qa/hygiene.py` 扫 63 个文件（不含 `preamble.tex`），原始 15 条命中，人工过滤后：

### 5.1 B：本机绝对路径（1 条，真问题）

- `src/vol2/preface.tex:8`
  ```latex
  \newfontfamily\cyrillicfont{NotoSerifSC-VF.ttf}[Path=C:/Windows/Fonts/]
  ```
  证据：`C:/Windows/Fonts/` 是本机路径；换机器（或 CI）若字体不在该目录，西里尔字母那段引文会掉字或报错。
  建议：去掉 `[Path=...]` 只留字体名（XeTeX 走系统字体查找），或包在 `\IfFontExistsTF{NotoSerifSC-VF.ttf}{...}{\relax}` 里；注意该宏属前言，改动需重编译核对西里尔引文那一段。

### 5.2 C：可豁免（3 类）

- 7 个 wrapper（`ch01/ch01.tex` … `ch09/ch09.tex`）首行是 `% chNN wrapper —— 由 tools/gen_wrappers2.py 生成`，不是 `% source:`。属生成文件，豁免。
- `hygiene.py` 的「URL 误报」若干（`p://\allowbreak`、`https://` 等被当作盘符），非问题。
- `\begin`/`\end` 配平、`\[`/`\]` 配对、禁用命令（`\usepackage`、`\documentclass`、`\input` 在章节文件内）、`TODO`/`???`/`XXX`：**全部 0 命中**（71 个非 wrapper 文件首行均为 `% source: vol2 p.X-Y`）。

### 5.3 C：文风不统一

- `preface.tex` 内「第二卷第七章」与「第 7 章」混用；同类还有「第二卷第五章」vs「第 5 章」。指代无误，仅文体不齐。建议全书统一为「第 X 章」（跨卷写「第一卷 第 X 章」）。

---

## 6. 建议处置顺序

1. **先修 A-1 `\SchaFT`**（ch05 改名，机械替换，收益 42 处符号正确）——这是唯一「已经在成品 PDF 里渲染错数学」的条目。
2. **A-2/A-3/A-4 三处悬空引用**：A-2、A-4 已有明确正确答案，可直接改 + 加译者注；A-3 需有人读 vol1 ch11 找到真正对应「$(\infty,2)$-范畴 Yoneda 引理」的条目。
3. **B-1/B-2/B-3 宏撞名**：ch09 与 ch06 各改一处宏名即可，属版式对齐。
4. **B-4 `preface.tex:8` 字体路径**：合并前务必处理，影响可移植性。
5. C 类可留待全书统稿时一次性处理（`\mathrm`→`\operatorname` 统一、文风统一）。

> 再次强调：本报告未改动任何文件；`src/vol2/ch03/**`、`preamble.tex`、`sec-02-intro.tex`、`sec-09-A.tex`、`ch07/**` 在审计期间有他人写入，处置前请以最新内容复核行号。

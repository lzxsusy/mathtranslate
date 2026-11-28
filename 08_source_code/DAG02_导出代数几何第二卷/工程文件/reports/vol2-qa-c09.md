# 第 9 章独立审计（只读）——vol2 / ch09

- 审计对象：`src/vol2/ch09/sec-09-{intro,01,02,03,04,05,06,07,A}.tex`（原书 vol2 p412–458；p459 空白、p460–465 为总参考文献，不属正文）
- 对照件：`reports/vol2-c09-report.md`、`reports/errata-c09.tsv`、`reports/term-proposals-c09.md`、`TERMINOLOGY.md`
- 方式：原文文字层统计 + 原书渲图逐符号核对 + 编译 PDF 文本抽取 + 术语/引用脚本比对
- 约束：只读，未改动任何正文、未改 `TERMINOLOGY.md`；本章 errata 与术语提案的修订建议留给 lead

## 0. 结论

**通过。** 未发现 A 级（阻断/数学错误）缺陷；2 条 B 级（B1 术语表冲突需 lead 裁定；B2 可见排版瑕疵需修）；5 条 C 级（标题、元数据、记号排版、报告口径、改写合规提示），均不影响数学内容。

| 项 | 结果 |
| --- | --- |
| 编号段落覆盖 | **132 / 132**（131 个 `\pnum` + 1 个以 `example` 环境呈现的 2.4.3） |
| 小节标题覆盖 | **41 / 41**（38 个数字小节 + A.1–A.3） |
| 定理类编号陈述 | **35 / 35**（类型、编号逐一对应，0 错型） |
| 独立公式编号 | **40 / 40**（0.1–0.5、1.1–1.3、2.1–2.5、3.1–3.3、4.1–4.4、5.1–5.3、6.1–6.4、7.1–7.6、A.1–A.7） |
| 交叉引用 | 79 处 `§x.y` 同章 0 悬空；行内 `(x.y)` 0 悬空 |
| 公式抽样（渲图逐符号） | 9 条（每节 1 条），9 条一致 |
| 术语 | 6 项与冻结表一致；1 项冲突（B1） |
| 编译 | 0 error，43 页（复编 44 页），0 Overfull，2–3 Underfull，0 缺字，0 `??` |

## 1. 覆盖率（逐单元）

原文编号段落用「行首 `x.y.z.`」统计（`build/txt/c09-all.txt`，先修 `ﬁ/ﬂ` 连字），译文用 `\pnum{}` 统计。

| 单元 | 文件 | 原书页 | 原文编号段 | 译文 `\pnum` | 差 |
| --- | --- | --- | --- | --- | --- |
| INTRO | `sec-09-intro.tex` | 412–417 | 15 | 15 | 0 |
| S01 | `sec-09-01.tex` | 418–424 | 21 | 21 | 0 |
| S02 | `sec-09-02.tex` | 424–431 | 15 | 14 | 1（2.4.3） |
| S03 | `sec-09-03.tex` | 431–434 | 11 | 11 | 0 |
| S04 | `sec-09-04.tex` | 435–438 | 10 | 10 | 0 |
| S05 | `sec-09-05.tex` | 438–445 | 16 | 16 | 0 |
| S06 | `sec-09-06.tex` | 445–449 | 16 | 16 | 0 |
| S07 | `sec-09-07.tex` | 449–456 | 20 | 20 | 0 |
| A | `sec-09-A.tex` | 456–458 | 8 | 8 | 0 |
| 合计 | | | **132** | **131** | 1 |

- 唯一差额 **2.4.3**：原书该处印作「2.4.3. Example.」（编号在句首、Example 在后），译文写成 `\begin{example}[2.4.3]`（`src/vol2/ch09/sec-09-02.tex:324`）。**不是遗漏**，编号也在。除此之外两边集合完全相同（脚本比对：`orig − trans = {2.4.3}`，`trans − orig = ∅`）。
- 重点核对项：**§5 Infinitesimal neighborhoods 16/16**（5.1.1、5.1.2、5.1.4、5.1.5、5.2.1、5.2.4、5.3.1、5.3.3、5.4.1、5.4.2、5.5.1、5.5.2、5.5.3、5.5.5、5.6.1、5.6.2）；**§7 20/20**；**附录 A 8/8**（A.1.1、A.1.2、A.2.1、A.2.2、A.2.3、A.3.1、A.3.2、A.3.3）。这三处无一段漏译、无一段重复。
- 小节标题：41 个 `\subrun` 与原文 38 个数字小节 + A.1–A.3 一一对应，标题语义亦对得上（如 5.3「Hodge 滤过（又称 de Rham 解消）」↔ "The Hodge filtration (a.k.a. the de Rham resolution)"；4.2「一段离题：范畴对象与群对象」↔ "A digression: category objects and group objects"）。

## 2. 编号与交叉引用

1. **定理类**：原文 35 个编号陈述——定理 5（4.1.3、5.1.3、6.1.2、6.5.3、7.2.2）、命题 8（2.3.6、3.2.6、5.2.2、5.5.4、7.1.5、7.3.4、7.5.4 及 4.2.3）、引理 7、推论 6、注 7、命题-构造 2（1.3.3、5.3.2）。译文 `theorem` 5 + `proposition` 8 + `lemma` 7 + `corollary` 6 + `remark` 7 + `\propconstr` 2 = **35**，编号与类型逐一对应，0 缺 0 多 0 错型。
2. **公式**：译文 `\tag` 40 个，与原文 40 个独立公式双向差集为空。
3. **交叉引用**：79 处「§x.y」中，跨章引用（第 1/6/7/8/10 章、第一卷）按原文保留；同章引用对 `\subrun ∪ \pnum` 全部命中，**0 悬空**。行内「(x.y)」引用对 `tag ∪ 定理环境 ∪ \pnum ∪ \subrun` 全部命中，**0 悬空**。编译 PDF 无一处 `??`。
4. **`\propconstr` 的复核（重要）**：早期编译版本曾在 `sec-09-05.tex` 出现 `\begin{propconstr}[5.3.2]`，因 `\propconstr` 是单参数命令而非环境，渲染成「命题-构造[.」+「5.3.2]」。**当前源码已修正**：`src/vol2/ch09/sec-09-05.tex:210` 为 `\propconstr{5.3.2}`，`src/vol2/ch09/sec-09-01.tex:202` 为 `\propconstr{1.3.3}`，全章无 `\begin{propconstr}` / `\end{propconstr}` 残留；本次编译 PDF 第 27 页文本为「命题-构造5.3.2.」，第 9 页为「命题-构造1.3.3.」，方括号未外露。若 lead 手上的 PDF 仍是旧版，请以 `--tag qac09b`（44 页，最新源码）或 `--tag qac09`（43 页，审计开始时源码）为准，两者都无此问题。

## 3. 公式抽样（≥1/节，共 9 条，原书渲图逐符号核对）

| 公式 | 原书页 | 译文位置 | 核对结果 |
| --- | --- | --- | --- |
| (0.1) | 413 | `sec-09-intro.tex:48–51` | 一致：$U(\mathfrak L)^{\mathrm{Fil}}\in\AssocAlg((\Funct_{\mathrm{cont}}(\IndCoh(\cX),\IndCoh(\cX))\otimes\QCoh(\bA^1))^{\bA^1_{\mathrm{left-lax}}})$ |
| (1.1) | 421 | `sec-09-01.tex:204–207` | 一致：$\bC^{\mathrm{Fil}}\simeq(\bC\otimes\QCoh(\bA^1))^{\bG_m}$ |
| (2.3) | 428 | `sec-09-02.tex:206–210` | 一致：$\cR^n_{\mathrm{scaled}}\to$ 下花括号的 $n$ 重 $\cR_{\mathrm{scaled}}\times_{\cX\times\bA^1}\cdots\times_{\cX\times\bA^1}\cR_{\mathrm{scaled}}$（含 underbrace 的「n 次」） |
| (3.1) | 432 | `sec-09-03.tex:100–103` | 一致：$(\IndCoh(\cX)^{\mathrm{Fil},\ge0})_{/T(\cX)}$ |
| (4.2) | 436 | `sec-09-04.tex:78–81` | 一致：$\oblv_{\Lie}((\Lie_\cX(\cH))^{\mathrm{Fil}})\simeq(\mathrm{gr}\to\mathrm{Fil})\circ(\deg=1)\circ\oblv_{\Lie}(\Lie_\cX(\cH))$（(4.1) 同页，亦一致） |
| (5.1) | 442 | `sec-09-05.tex:237–243` | 一致：$\coFib((f_{n-1})^{\IndCoh}_*(\omega_{X^{(n-1)}})\to(f_n)^{\IndCoh}_*(\omega_{X^{(n)}}))\simeq\simeq f^{\IndCoh}_*(\Sym^n(\oblv_{\LieAlgbroid}(L)[1]))$，两行断行处「≃≃」也照原文 |
| (6.1) | 447 | `sec-09-06.tex:136–139` | 一致：$(\Sch^{\mathrm{aff}})^{\op}\to\CatOne,\ S\mapsto\QCoh(S)\text{-}\mathrm{mod}$ |
| (7.4) | 453 | `sec-09-07.tex:267–270` | 一致：$(f^{\IndCoh,*}\circ f^{\IndCoh}_*(\cF))^{\mathrm{Fil}}\in(\Funct_{\mathrm{cont}}(\IndCoh(\cX),\IndCoh(\cX)))^{\mathrm{Fil}}$ |
| (A.5) | 458 | `sec-09-A.tex:119–127` | 一致（2×2 交换图，箭头 $\oblv_\cP$、$f_*$、$\Weil^{\cZ_1}_{\cZ_2}$）；左上角按 (A.6) 更正为 $\cZ_1$ 并加译者注（见 C5） |

另顺带核对 (4.1) 与 (A.6)、(A.7)（p436、p458）：结构、下标、$f^!$/$f^{\IndCoh,*}$ 的方向均与原文一致。

## 4. 术语

| 原文 | 冻结表 | ch09 实际 | 判定 |
| --- | --- | --- | --- |
| filtration / filtered | 滤过（`TERMINOLOGY.md:67,279,280`） | 「滤过」77 处，0 处「过滤」 | ✔ |
| regular embedding | 正则浸入（:180） | 「正则浸入」11 处，0 处「正则嵌入」 | ✔ |
| formal completion | 形式完备化（:224） | 「形式完备化」2 处 | ✔ |
| Lie algebroid | 李代数胚（:302） | 「李代数胚」28 处 | ✔ |
| n-th infinitesimal neighborhood | 第 n 无穷小邻域（:223） | 「无穷小邻域」19 处，含「第 $n$ 无穷小邻域」 | ✔ |
| Weil restriction | 「Weil 限制｜英」（:252） | 标题与正文保留 `Weil restriction` 13 处，首现括注「（标量限制）」 | ✔（符合「｜英」） |
| deformation to the normal bundle / normal bundle | **「形变到正规丛」（:225）** | **「法丛」13 处、§2 标题「形变到法丛」** | ✘ 见 B1 |

## 5. 编译

```
python tools/check_chapter2.py ch09 --tag qac09 --units INTRO,01,02,03,04,05,06,07,A --offset 0
[pass 1] exit=0   [pass 2] exit=0
页数=43  错误=0  警告=0  缺字=0
```

- log 复核：Overfull 0、Underfull 3、Missing character 0；PDF 文本无 `??`（无未定义引用）。
- 目录：9 个 `\section` + 附录 A 齐全；章标题取 `ch09.tex` 的 `\chapter{无穷小微分几何}`（检查脚本自身把章题写成占位「编译检查」，属脚本 wrapper，不是本章正文）。
- 与 `reports/vol2-c09-report.md:5` 的自述完全一致（0 error / 43 页 / 0 Overfull / 3 Underfull / 0 缺字）。
- **复审（00:58，因 `sec-09-07.tex` 在审计期间被并行修改）**：`--tag qac09b` 复编 → `[pass 1] exit=0 [pass 2] exit=0`，**44 页**，错误 0 / 警告 0 / 缺字 0；log Overfull 0、Underfull 2、Missing 0；PDF 仍 0 个 `??`。B2 的方括号外露仍在第 42 页（已复现）；`\begin{propconstr}` 仍为 0 处。下文 §1/§2 的计数（131 `\pnum`+1 `example`、41 `\subrun`、40 `\tag`）在 00:58 复算后不变。

## 6. 发现清单

### A 级（错误 / 阻断）：0 条

> 说明：`\propconstr` 环境误用曾存在，现已修复（见 §2.4），当前源码与 PDF 均无此问题，故不计入。

### B 级（需 lead 裁定 / 需修，非数学错误）

**B2. `\pnum{A.1.2}[假定]` 把方括号漏进正文（可见排版瑕疵）**
- 位置：`src/vol2/ch09/sec-09-A.tex:40`。
- 原因：`\pnum` 在 `src/vol2/preamble.tex:139` 定义为 `\newcommand{\pnum}[1]{\par\noindent\textbf{#1.}\quad...}`，**没有可选参数**；因此 `[假定]` 不被吞掉，编译 PDF 第 42 页出现「A.1.2.」换行后再一行「[假定] 从现在起我们假定态射 $f$ 是仿射的……」，方括号外露。
- 原文：p456「A.1.2. **Assumption.** From now on we will assume…」，应排成「A.1.2. 假定. 从现在起……」。
- 建议（不改 preamble 的最省事写法）：`\pnum{A.1.2}\textbf{假定.}\ `；若 lead 愿意动 preamble，可把 `\pnum` 改成 `\newcommand{\pnum}[2][]{...\textbf{#1.}\ifx\relax#2\relax\else\ \textbf{#2.}\fi}`，则全仓同类写法一并生效。
- **附带（超出本章范围，供 lead 参考）**：同一写法在 **ch08** 有约 20 处（`src/vol2/ch08/sec-08-06.tex:229,247,261,272,307,324,361`、`sec-08-08.tex:127,154,174,202`、`sec-08-09.tex:141,144,164,383,388,395,404`、`sec-08-A.tex:47` 等），其编译产物 `build/checks2/qac08/_check2_qac08.pdf` 第 26、27、28、34、43、44 页确可见 `[Step 1]`、`[例子]`、`[化归 …` 外露。建议按同一方案全仓扫一遍（`grep -rn '\\pnum{[^}]*}\['`）。

**B1. 术语基准冲突：「法丛」vs 冻结表「正规丛」**
- 位置（审计时快照，脚本 `grep -o 法丛 | wc -l` = 13）：`sec-09-intro.tex:53,62,103,224`（4）、`sec-09-02.tex:15,17,25,297,322`（5）、`sec-09-03.tex:17,19`（2）、`sec-09-05.tex:28`（1）、`sec-09-07.tex:19`（1）。
- 对照：`TERMINOLOGY.md:225`「deformation to the normal bundle — 形变到正规丛」；但 `reports/term-proposals-c09.md:7–9` 明确提案「法丛」并给出理由（本章 $N(\cX/\cY)=T(\cX/\cY)[1]$ 是向量丛不是锥，须与 normal cone「正规锥」区分；`reports/term-proposals-front.md:10` 亦已按「法丛」处理第二卷导言 §1.5）。
- 问题：**同一项目内两种译名并存**，且章内 13 处与冻结表字面冲突；这不是 ch09 擅自改动，而是冻结表未随卷首提案更新。
- 建议（二选一，需 lead 决定）：
  1. 采纳提案：把 `TERMINOLOGY.md:225` 改为「deformation to the normal bundle — 形变到法丛」，并加一行「normal bundle — 法丛」；ch09 不动。
  2. 维持冻结表：ch09 把 13 处改回「正规丛」，同时说明 normal cone 仍作「正规锥」（两者同形，可读性差）。
- 缓解措施（已存在）：`sec-09-intro.tex:53` 首现处写成「形变到正规锥的想法（在当前背景下毋宁说是形变到法丛，deformation to the normal bundle）」，读者不会误解；因此本条按 B 级（需裁定）而非 A 级处理。

### C 级（表述/元数据/排版，不影响正确性）

**C1. 附录 A 标题漏译 "of scalars"**
- 位置：`src/vol2/ch09/sec-09-A.tex:15`（`\section*{附录 A：Weil restriction}`）。
- 原文 p456：「A. Weil restriction of scalars」；同一文件的 A.1 小节标题已作「标量限制的 Weil restriction 运算」。
- 建议：改为「附录 A：标量限制的 Weil restriction」或「附录 A：Weil restriction（标量限制）」。

**C2. 双切片记号的分母不在下标内**
- 位置：`sec-09-05.tex:49,53,114,118`、`sec-09-06.tex:71,274`、`sec-09-intro.tex:58`、`sec-09-02.tex:311`，形如 `\FormMod_{X\times\bA^1/}/Y\times\bA^1`。
- 原书把 $X\times\bA^1/\,/Y\times\bA^1$ 整体排为下标（已渲图确认：p430 §2.4.3 作 $\mathrm{FormMod}_{\cX\times\bA^1//\cY\times\bA^1}$，两段斜杠与 $\cY\times\bA^1$ 都在下标内、字号相同）；现写法把第二个斜杠与 $Y\times\bA^1$ 提到正常字号，语义不变、观感与原书不同。
- 建议（如要统一）：改写为 `\FormMod_{X\times\bA^1/\,/Y\times\bA^1}`（或 `\FormMod_{X\times\bA^1//Y\times\bA^1}`），全章 8 处一起改。

**C3. nLab 卡 `used_in` 元数据用「过滤」**
- 位置：`无穷范畴参考资料/cards/lie-algebroid.json`（「§3（李代数胚上的典范过滤）」「§6（泛包络代数上的过滤）」）、`cards/hodge-theory.json`（「§5.3（Hodge 过滤…）」「§5.5–§5.6」）。
- 只是卡片元数据，不进正文；但与表定「滤过」不一致，检索时会漏配。
- 建议：把这两张卡的 `used_in` 里「过滤」改为「滤过」（改卡不改正文，属资料库维护）。

**C4. 报告口径可写得更明确（非缺陷）**
- `reports/vol2-c09-report.md:35` 说「41 个 `\subrun` 与原文小节一一对应」，实际是 38 个数字小节 + A.1–A.3 共 41，建议注明；`:35` 的「无遗漏」建议补一句「原文编号段 132，其中 2.4.3 以 `example` 环境呈现」。
- 该行不影响结论，本次审计已独立复算并确认数字成立。

**C5. 两处正文按上下文改写（有脚注 + errata，非静默）**
- `sec-09-06.tex:186`：原文「apply the setting of Sect. 6.4」改为「把 §6.3 的设定付诸实施」；
- `sec-09-A.tex:119–124`：(A.5) 左上角 $\QCoh(\cZ_2)$ 改为 $\QCoh(\cZ_1)$。
- 两处都有 `\footnote{译者注：…}` 并已进 `errata-c09.tsv`，读者可复原；但严格按 brief §5「照原文译、加注、登记」的字面要求，正文应保留原文错误。建议：维持现状（可读性更好、且已披露），或在 lead 统一口径时再回改。此为合规提示，不计缺陷。

## 7. 对 c09 自述与 errata 的复核

- **errata 4 条全部成立**（我逐条回原书渲图核对）：
  - `errata-c09.tsv:2`（p458 (A.5) 左上角 $\cZ_2$ 应为 $\cZ_1$）：p458 渲图确认，且 (A.6) 同位置为 $\cZ_1$，成立；
  - `:3`（p447 §6.4 段首「Sect. 6.4」应为 6.3）：p447 渲图确认原文自引本节，所指是 §6.3 的设定，成立；
  - `:4`（p438 §5 首段「the defining $X$ in $Y$」应为 defining ideal）：p438 渲图与文字层均确认，成立；
  - `:5`（p433/434 §3.3.1 多套一层 $\IndCoh(\cdot)$）：p434 渲图确认原文印作 $\IndCoh(\cX\times\bA^1)_{/\IndCoh(\cX\times\bA^1)_{/T(\cX)|_{\cX\times\bA^1}}}$，上下文应为 $\IndCoh(\cX\times\bA^1)_{/T(\cX)|_{\cX\times\bA^1}}$，成立（页码建议由 433 改 434，问题实际出现在 p434 顶）。
- **自述数字复核**：9 单元、43 页、0 error、3 Underfull、40 个 `\tag`、41 个 `\subrun`、nLab 卡 3 张（`lie-algebroid`、`formal-moduli-problems-and-dg-lie-algebras`、`hodge-theory`，均 `status=checked`；全库 `check --strict` 81 张、0 error、0 todo）、缺口 2 条（`无穷范畴参考资料/gaps.tsv:39–40` 的 G-031、G-032，`status=todo`）——**均与实测一致**。
- 术语提案 9 条内容具体、有依据，未发现与冻结表冲突之处（除 B1 已在提案中说明）。

## 8. 审计局限

- 未逐句通读全部 47 页：正文按「每节抽样 + §5/§7/附录 A 定义与构造逐句对照」执行。其中 **附录 A.1 全节逐句核对**（p456 渲图，A.1.1 的 Weil restriction 定义、$\Maps_{/\cZ_2}(S_2,\cX_2):=\Maps_{/\cZ_1}(S_1,\cX_1)$、A.1.2 的 Assumption 均逐字对应，无增删）；§5.1、§7.1、§6.4 按定义/构造关键段落对照（含 (5.1)、(7.4) 与 §6.4 的 (gr→Fil)∘(deg=0) 计算），未发现漏句或改写。
- p460–465 为总参考文献，不在本章正文范围，未审计。
- 未改任何文件；B1 的表更新、C1–C3 的修订均需 lead 授权后由 c09 或维护者执行。
- **快照与并发**：本报告的行号/计数为 2026-11-28 00:58 的快照。审计期间 `src/vol2/ch09/sec-09-07.tex` 于 00:57 被并行修改（`:252` 的「法丛」已改为「正规锥」，编译页数由 43 变为 44），故 B1 的 13 处清单按修改后状态重算；若 lead 之后继续改本章，行号需重新核对。

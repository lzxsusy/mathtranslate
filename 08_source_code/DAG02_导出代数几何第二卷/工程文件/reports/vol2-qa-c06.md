# 第 6 章译稿独立审计报告（只读 QA）

- 审计对象：`src/vol2/ch06/sec-06-intro.tex`、`sec-06-01.tex` … `sec-06-07.tex`、`sec-06-A.tex`、`sec-06-B.tex`、`sec-06-C.tex`（11 文件，3840 行）
- 原文范围：`original/vol2.pdf` **PDF 第 252–315 页＝书页 219–282**（第 6 章 Lie algebras and co-commutative co-algebras + 附录 A/B/C）
- 审计人：vol2-ch01（独立于 c06）；审计日期 2026-11-27
- **只读约束**：全程未修改 `src/vol2/ch06/` 下任何文件；未改 `PROGRESS.md`、`main-vol2.tex`、`preamble.tex`
- 方法：① 结构计数（`\pnum`/`\subrun`/环境/`\tag`/数字交叉引用/文献 key/脚注）与原文逐节比对；② 10 个片段逐段人工对照（原文文字层 + 必要时渲原图）；③ 13 个关键公式渲原图逐符号比对；④ 冻结术语 12 词 + 6 个禁用词扫描；⑤ 机械格式检查；⑥ 自行编译 55 页并目检 4 页

---

## 0. 结论摘要

**总体判断：可接受。** 覆盖完整（无整段漏译、无自撰段落）、公式忠实、术语合规、编译通过（两遍 pass，错误 0、缺字 0）。**唯一 A 类问题是记号级的**：算畴 `Assoc^aug` 在 §5–§7 与附录 B 中被写成了范畴名 `AssocAlg^aug`（28 处），可用定点替换修好，不涉及译文语义。

| 级别 | 条数 | 摘要 |
| --- | --- | --- |
| A（漏译/自撰/公式错/记号错） | **1** | A-1 算畴 `Assoc^aug` 误记为 `AssocAlg^aug`，28 处（§5、§7、附录 B） |
| B（术语/格式） | **3** | B-1 `0.1`/`0.2` 黑体小标题误用 `\pnum`；B-2 两个 Proposition-Construction 用了 `proposition` 环境；B-3 `N^Q∗A` 的 Q 上下标位置与原书不符 |
| C（存疑 / 原书笔误 errata 候选） | **7** | 原书 4 条笔误（重复词 ×2、拼写 ×2 组）、1 条下标疑似笔误、1 条原书用词不严谨、1 条 `% source` 页界 ±1 |

**覆盖率（结构层面 100%）**

| 项目 | 原文 | 译文 | 结论 |
| --- | --- | --- | --- |
| 编号段落 `x.y.z` | 181（正文 152 + 附录 29） | 182 个 `\pnum`＝181 + 0.1/0.2 两条标题 | 100%，无缺无多 |
| 黑体小标题 `x.y` | 45 | 43 个 `\subrun` + 2 个被误作 `\pnum` | 100%（见 B-1） |
| 带编号定理环境 | 63 | 63 | id 集合完全一致（见 B-2 类型偏差） |
| 带编号公式 | 93 | 93 个 `\tag` | 编号逐一对齐，无重号无跳号 |
| 数字交叉引用 `x.y.z` | 358 | 358 | 双向差集均为空（无自撰引用、无丢引用） |
| 文献 key | `FraG` 12 / `Lu2` 10 / `Ga3` 1 | 同 | 完全一致 |
| 脚注 | 6 | 6 个 `\footnote` | 一致 |
| 人工逐段对照 | — | 10 段（≈5.5% 段落） | 未发现漏译或自撰（§3、§6 未逐段人工对照，见 §6 局限） |
| 公式逐符号比对 | — | 13/93（≈14%） | 未发现符号错误 |

---

## 1. 覆盖度核验

### 1.1 逐单元结构计数

| 单元 | 文件 | `% source` 声明页(PDF) | 原文段数 | 译文 `\pnum` | 原文 `x.y` | 译文 `\subrun` | 环境 | 公式 | 行数 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 导言 | `sec-06-intro.tex` | 252–255 | 10 | 12（含 0.1/0.2 误用） | 2 | 0 | 0 | 2 | 151 |
| §1 算畴上的代数 | `sec-06-01.tex` | 255–268 | 29 | 29 | 8 | 8 | 11 | 18 | 746 |
| §2 Koszul 对偶 | `sec-06-02.tex` | 268–277 | 37 | 37 | 11 | 11 | 18 | 17 | 645 |
| §3 结合代数 | `sec-06-03.tex` | 278–283 | 20 | 19 | 3 | 3 | 1 | 5 | 293 |
| §4 Chevalley 函子 | `sec-06-04.tex` | 283–289 | 15 | 15 | 4 | 4 | 7 | 5 | 389 |
| §5 泛包络代数 | `sec-06-05.tex` | 289–293 | 11 | 11 | 3 | 3 | 5 | 6 | 271 |
| §6 主定理 | `sec-06-06.tex` | 294–297 | 9 | 9 | 3 | 3 | 8 | 10 | 243 |
| §7 形变理论 | `sec-06-07.tex` | 297–305 | 21 | 21 | 4 | 4 | 5 | 16 | 533 |
| 附录 A | `sec-06-A.tex` | 306–309 | 15 | 15 | 3 | 3 | 6 | 6 | 296 |
| 附录 B | `sec-06-B.tex` | 310–311 | 6 | 6 | 2 | 2 | 1 | 1 | 113 |
| 附录 C | `sec-06-C.tex` | 312–315 | 8 | 8 | 2 | 2 | 1 | 7 | 158 |
| **合计** | | 252–315 | **181** | **182** | **45** | **43** | **63** | **93** | **3840** |

（实测章节起止：§1 起 255、§2 起 268、§3 起 279、§4 起 284、§5 起 290、§6 起 294、§7 起 297、A 起 306、B 起 310、C 起 312。`% source` 与实测在 5 个文件上差 1 页，属页面边界归属，见 C-7。）

§3 的 19 vs 20：原文 §3 中额外那条是**对第一卷的交叉引用**（原文书页 246／PDF 279「see Volume I, Chapter 1, Sect. 3.3.5」，原文排版把 `Sect.` 与 `3.3.5.` 分置两行，故曾被误计为段落），不是本章段落，译文处理正确，不算漏译。

### 1.2 编号环境 id 逐一比对

原文 63 个：Remark 17、Corollary 12、Lemma 10、Proposition 10、Theorem 8、Conjecture 4、Proposition-Construction 2。
译文 63 个：remark 17、proposition 12（= 10 命题 + 2 命题-构造）、corollary 12、lemma 10、theorem 8、conjecture 4。
**id 集合双向差集均为空**，类型逐一一致，唯一偏差见 B-2。

### 1.3 10 个片段逐段对照（原文 ⇄ 译文）

| # | 原文页(PDF/书页) | 位置 | 对照方式 | 结论 |
| --- | --- | --- | --- | --- |
| 1 | 252–253 / 219–220 | 导言 0.1–0.2 | 原文渲图 + 译文 L18–L110 | 一致；仅 0.1/0.2 版式偏差（B-1） |
| 2 | 255–256 / 222–223 | §1.1 算畴的定义 | 文字层逐句 | 一致，无增删 |
| 3 | 269–270 / 236–237 | §2.3 Koszul 对偶、2.3.1 的括注 | 文字层逐句 | 一致（原文括注用词不严谨，见 C-6） |
| 4 | 275–276 / 242–243 | §2.8–2.9 「假」余自由余代数、定理 2.9.4 | 文字层逐句 | 一致；`fake` 用「假」加引号，忠于原文 |
| 5 | 283–285 / 250–252 | §4.1–4.2 Chevalley 函子 (4.1)–(4.3) | 文字层 + 渲图 | 一致 |
| 6 | 291–292 / 258–259 | §5.2 PBW 定理 (5.4)(5.5)、命题 5.2.4 | 文字层 + 渲图 | 一致（见 A-1 该页的算畴记号） |
| 7 | 298–299 / 265–266 | §7.2 命题-构造 7.2.2 | 文字层逐句 | 内容一致；环境类型偏差见 B-2 |
| 8 | 306–307 / 273–274 | 附录 A.1–A.2 Bar 构造 | 文字层 + 渲图 | 一致（见 B-3 上下标偏差） |
| 9 | 310–311 / 277–278 | 附录 B.1 PBW 的算畴层面版本 | 文字层 + 编译页目检 | 一致（见 A-1） |
| 10 | 312–313 / 279–280 | 附录 C.1 命题-构造 C.1.3 | 文字层逐句 | 内容一致；环境类型偏差见 B-2 |

> 说明：任务书提到的「§1.9 算畴」在本章不存在（§1 只到 1.8），已用 §1.1 代替；其余抽样点按任务书指定的 §2/§4/§5/附录 A/B/C 执行。

---

## 2. 公式逐符号比对（13 个，全部渲原图核对）

| # | 公式/编号 | 原文页(书页) | 核对要点 | 结论 |
| --- | --- | --- | --- | --- |
| 1 | (0.1) Chevalley 伴随 | 219 | `Chev^enh: LieAlg(O) ⇄ CocomCoalg^aug(O): coChev^enh`，箭头方向 | ✓ |
| 2 | (1.11) 3×2 交换图 | 230 | 顶行 `Id → CocomCoalg(O)`、左列 `(deg=1)` 与 `O^{gr,≥0}`、`ass-gr`、`Φ|_{O^{gr,≥0}}` | ✓ |
| 3 | (1.12) `B_P ⊣ Ω_P` 两图 | 231 | 竖直箭头 `[-1]`、`[1]` 位置，`B_P` 与 `Ω_P` 的左右伴随方向 | ✓ |
| 4 | (2.15)(2.16) | 243 | `res_{⋆→∗}` 上下标，`cofree/cofree^fake` 区分 | ✓ |
| 5 | 引理 A.1.2 | 273 | `coFib(M_{n-1}→M_n) ≃ ι_n(P^∨(n)) ⋆ P`，⋆ 用 `\star` | ✓ |
| 6 | 推论 A.1.4 | 273 | `ι_n(V) ⋆ P` 的 ⋆ | ✓ |
| 7 | 命题 A.2.3 | 274 | `Fib(N_n→N_{n-1}) ≃ ι_n(Q^∨(n)) ⋆ Q`，`n>1` 条件 | ✓ |
| 8 | 引理 A.2.5 | 274 | 同上，`lim_{n≥1} N_n` | ✓ |
| 9 | (5.4)(5.5) PBW 自然变换 | 258 | `U ∘ triv_Lie → res_{Com^aug→AssocAlg^aug} ∘ free_{Com^aug}` 与 `triv_Lie → res_{AssocAlg^aug→Lie} ∘ res_{Com^aug→AssocAlg^aug} ∘ free` | 符号位置 ✓（`AssocAlg^aug` 应为 `Assoc^aug`，见 A-1） |
| 10 | 推论 5.2.6 | 259 | `oblv_Lie: O^{deg=1}→O^{gr}` 与复合顺序 | ✓ |
| 11 | (7.3)(7.4) | 266 | `CocomHopf` 与 `AssocAlg^aug(oblv)` 的构造 | ✓ |
| 12 | (C.1)(C.2) + 命题-构造 C.1.3 的三行图 | 279–280 | 三行交换图的箭头方向与 `CocomCoalg` 参数 | ✓ |
| 13 | (B.1) | 278 | `Assoc^aug ⋆_{Lie} 1_{Vect^Σ} → Com^aug` | 内容 ✓，`AssocAlg^aug` 见 A-1 |

⋆ 与 ∗ 的区分在正文（§1.1「⋆ 为 Day 卷积/⊕、∗ 为复合积/Π」、§2.7.1）使用正确，未见混用；附录 A 的混用是原书自身的（见 B-3、C-5）。

---

## 3. 术语核对（冻结表 12 词 + 禁用词扫描）

| 英文 | 冻结译名 | 译文用法 | 结论 |
| --- | --- | --- | --- |
| operad | 算畴 | 93 处 | ✓ |
| co-operad | 余算畴 | 一致 | ✓ |
| co-algebra over a co-operad | 余算畴上的余代数 | 一致 | ✓ |
| co-commutative | 余交换 | 一致 | ✓ |
| cocommutative bialgebra | 余交换双代数 | 12 处「双代数」 | ✓ |
| cocommutative Hopf algebra | 余交换 Hopf 代数 | `\CocomHopf` 一致 | ✓ |
| universal enveloping algebra | 泛包络代数 | 17 处；另有 10 处上下文省略为「包络代数」 | ✓ |
| Lie algebra | 李代数 | 一致 | ✓ |
| Koszul duality | Koszul 对偶 | 一致（人名保留） | ✓ |
| right-lax | 右松弛 | 一致 | ✓ |
| Cartesian / coCartesian symmetric monoidal | 笛卡尔 / 余笛卡尔对称幺半 | 一致 | ✓ |
| ind-nilpotent | ind-幂零 | 一致（`ind-nilpotent` 用 `\indnilp`） | ✓ |
| （补充）primitive | 本原元 | 9 处，无「原始元」 | ✓ |
| （补充）augmented | 增广的 | 一致 | ✓ |
| （补充）Bar construction | Bar 构造（保留英文） | 与第 7 章一致 | ✓ |

禁用词扫描：`操作子` 0、`方案` 0、`归纳概形` 0、`同义反复` 0、`算子` 0、stack 语境的`层` 0（本章无 stack 内容，`叠` 0 属正常）。
「tautologically」的译法抽查：译作「按定义平凡地交换」「典范地」「平凡同构」，符合 lead 口径，无「同义反复」。

---

## 4. 机械格式检查

| 检查项 | 结果 |
| --- | --- |
| 每文件首行 `% source:` | 11/11 ✓（intro 252-255、01 255-268、02 268-277、03 278-283、04 283-289、05 289-293、06 294-297、07 297-305、A 306-309、B 310-311、C 312-315；与实测章节起止在 5 个文件上差 1 页，见 C-7） |
| 禁用命令 `\chapter`/`\label`/`\index`/`\usepackage`/`\tableofcontents`/`\input` | 0 ✓ |
| 占位符 `TODO`/`待补`/`XXX`/`???` | 0 ✓ |
| `\[ \]` 与 `begin/end` 配平 | 全部配平 ✓ |
| 「（略）/此处略/略去/从略」 | 0 ✓ |
| tikzcd 标签含逗号未二次包裹 | 0 ✓ |
| 编译 | `check_chapter2.py ch06 --units INTRO,…,C`：两遍 pass exit=0，错误 0、缺字 0，输出 `build/checks2/qa06/_check2_qa06.pdf`（55 页） |
| 目检编译页 | p1（导言）、p20（§2.8 猜想 2.8.4/2.8.9）、p35（§5.2 PBW）、p52（附录 B.1）：版式、编号、脚注、图均正常 |

---

## 5. 问题清单

### A 类

**A-1（必须修）算畴 `Assoc^aug` 被写成范畴名 `AssocAlg^aug`，28 处，集中在 §5、§7、附录 B。**
原书用两个不同记号：算畴 `Assoc^aug`（p257、p258、p278 等）与范畴 `AssocAlg^aug(O) := Assoc^aug-Alg(O)`。译文自身在 `src/vol2/ch06/sec-06-01.tex:80` 就写下定义
`\mathrm{Assoc}^{\mathrm{aug}}\text{-}\Alg(\bO)=:\mathrm{AssocAlg}^{\mathrm{aug}}(\bO)`，
并且在 §1–§3 正确使用 `\mathrm{Assoc}^{\mathrm{aug}}` **14 处**（01:80、02、03），却在 §5 起改用 `\AssocAlg^{\mathrm{aug}}` 作算畴名，自相矛盾。

证据（源码行）：`src/vol2/ch06/sec-06-05.tex:29` 映射 (5.1)
`\varphi:\mathrm{Lie}\to\AssocAlg^{\mathrm{aug}}`（原书 p257 作 `Lie → Assoc^aug`）；
`:34`、`:40`、`:43`、`:136` 的 `\res_{\AssocAlg^{\mathrm{aug}}\to\mathrm{Lie}}`；
`:67` `\triv_{\AssocAlg^{\mathrm{aug}}}`；`:76`、`:113`、`:120`（2 处）、`:181` 的 `\res_{\mathrm{Com}^{\mathrm{aug}}\to\AssocAlg^{\mathrm{aug}}}`；`:130` 链 `\mathrm{Lie}\to\AssocAlg^{\mathrm{aug}}\to\mathrm{Com}^{\mathrm{aug}}`；
`src/vol2/ch06/sec-06-07.tex:40`、`:531`（「沿算畴映射 $\mathrm{Lie}\to\AssocAlg^{\mathrm{aug}}$」）；
`src/vol2/ch06/sec-06-B.tex:24`、`:26`、`:37`、`:41`、`:49`、`:60`、`:68`、`:87`、`:91`、`:95`、`:97`、`:103`、`:107`。
渲染后果（编译页 p35、p52 目检）：出现「Lie → AssocAlg^aug」「AssocAlg^aug ⋆_Lie h」「AssocAlg^aug ⋆_Lie 1_{Vect^Σ} → Com^aug」这类**语法上不成立的对象**（把范畴当算畴、把范畴当作 ⋆ 的因子）。

修法（定点替换，勿全局替换）：仅对上述 28 处（即后面**不接** `(`、`\bigl(`、`\big(` 的出现）把 `\AssocAlg^{\mathrm{aug}}` 改为 `\mathrm{Assoc}^{\mathrm{aug}}`；范畴用法（`\AssocAlg^{\mathrm{aug}}(\bO)`、`:97`/`:101`/`:121`/`:125` 的 `\bigl(` 形式）保持不动。§6 的 7 处经复核全是范畴用法，不需改。

### B 类

**B-1（格式）`0.1`、`0.2` 是黑体小标题，却用了 `\pnum`。**
`src/vol2/ch06/sec-06-intro.tex:18` `\pnum{0.1}`、`:69` `\pnum{0.2}`。原书 p219／p220 为「**0.1. Why does this chapter exist?**」「**0.2. What else is done in this chapter?**」带标题的黑体小标题（已渲原图 p219 确认），全书体例（如第一卷 ch01 同位置、第二卷 ch01）用 `\subrun{0.1}{本章为何存在？}`。影响：小标题与正文不再分层、`\pnum` 计数 182 而非 181。修法：改 `\subrun`，标题作第二参数（`本章为何存在？`、`本章还做了什么？`）。

**B-2（格式）两个 Proposition-Construction 用了 `proposition` 环境。**
`src/vol2/ch06/sec-06-07.tex:125`（7.2.2）、`src/vol2/ch06/sec-06-C.tex:50`（C.1.3）；原书 p266、p280 均作「Proposition-Construction」。项目惯例是 `\providecommand{\propconstr}[1]{\par\addvspace{0.55em}\noindent\textbf{命题-构造 #1.}\quad\ignorespaces}`（先例：`src/vol1/ch09/sec-09-04.tex:18`、`src/vol2/ch08/sec-08-07.tex:23`、`src/vol2/ch09/sec-09-01.tex:10`）。影响：读者看到的类型名与原文不符。修法：改用该宏（放在本文件首部 `\providecommand`，避免依赖）。

**B-3（格式）`N^Q∗A` 中 Q 的上下标位置与原书不一致。**
`src/vol2/ch06/sec-06-A.tex:87` 作 `\cN*_{\mathcal{Q}}A`（Q 在下标），`:175` 作 `\cN\star^{\mathcal{Q}}A`（Q 在上标）；原书 p274（A.2.1）、p275（A.3.2）两处 Q **均为上标**（`N^Q∗A`、`N^Q⋆A`）。影响：同一构造两种排版，且与原书不符。修法：A.2 处改为 `\cN{}^{*}_{\mathcal{Q}}`→`\cN^{\mathcal{Q}}\!*A` 一类写法，与 A.3 统一（∗ 与 ⋆ 本身不同，是原书的两种积，不必统一）。

### C 类（存疑 / 原书笔误 errata 候选，均未改动 ch06）

| # | 原书页 | 位置 | 内容 | 建议 |
| --- | --- | --- | --- | --- |
| C-1 | p232（PDF 265） | §2.6 附近 | 「We claim **that that** there exists a canonical isomorphism…」重复词 | 记入 errata（笔误），译文已正确处理 |
| C-2 | p236（PDF 269） | 2.3.1 | 「but **not not** necessarily all colimits」重复词 | 同上 |
| C-3 | p236（PDF 269） | 2.3.1 括注 | 「**associatove**/co-associative」拼写 | 同上 |
| C-4 | p221（PDF 254）/ p261（PDF 294） | 0.2.x / 备注 6.1.4 | 「Hence, **is is** enough to show」重复词；「to **estabish** the **isomorphims**」两处拼写 | 同上 |
| C-5 | p275（PDF 308） | A.3.2 | 同段先说 `coBar^●_⋆(N,Q,A)`，紧接着写 `coBar^n_∗(N,Q,A) := (N⋆Q⋆…⋆Q) ⋆ A`，下标 ∗ 与名字 ⋆ 冲突（A.2.1 的对应式用 ∗ 且乘积也用 ∗，疑为改写时漏改下标） | 存疑；建议加译者注说明沿用原文下标，并记 errata |
| C-6 | p236（PDF 269） | 2.3.1 括注 | 原文「the **AssocAlg^aug**-operad」（严格说 `AssocAlg^aug` 是范畴，算畴应为 `Assoc^aug`）——**很可能就是 A-1 的诱因** | 建议在此处加译者注：原文作 `AssocAlg^aug`-operad，按上下文应为 `Assoc^aug`-算畴；并与 A-1 一并统一 |
| C-7 | — | 11 个文件的 `% source` | 与实测章节起止比对：02（268-277，实测到 278）、03（278-283，实测起 279）、04（283-289，实测起 284）、05（289-293，实测起 290）、06（294-297，实测到 296）共 5 个文件差 1 页 | 属页面边界归属（相邻单元共用边界页，与第 1 章 `p.51-56`/`56-63` 的写法同惯例），不必修改；若要严格，可按实测起止改 |

---

## 6. 抽样与局限（如实说明）

- **结构覆盖为全量**：181 段、45 小标题、63 环境、93 公式、358 数字引用、23 文献 key、6 脚注均全量比对，不是抽样。
- **逐段人工对照为抽样**：10 段 / 181 段 ≈ 5.5%，覆盖 §0、§1、§2、§4、§5、§7、附录 A/B/C；**§3 与 §6 未逐段人工对照**（只做了结构、公式、术语层面核验）。若需 100% 语义审校，需另排一轮通读。
- **公式为抽样**：13/93 ≈ 14% 逐符号核对，其余靠 `\tag` 编号一一对齐 + 编译目检兜底。
- **术语为抽样**：12 个冻结词 + 6 个禁用词 + 4 个补充词，非全表。
- **目检为抽样**：编译产物 55 页中看 4 页（p1、p20、p35、p52），原书渲图看过 p219（导言首页）、p258/p261（PBW 与主定理）、p274–275（附录 A）、p278（附录 B）。
- 本报告只做静态审读与结构核验，**不保证数学正确性**；A-1 之外的语义问题可能仍存在。

---

## 7. 给 c06 的修复清单（按优先级）

1. A-1：28 处算畴记号替换（§5 13 处、§7 2 处、附录 B 13 处），不要动范畴用法；改完全章重编一遍。
2. B-1：`sec-06-intro.tex:18`、`:69` 改 `\subrun`。
3. B-2：`sec-06-07.tex:125`、`sec-06-C.tex:50` 改 `\propconstr`（先 `\providecommand`）。
4. B-3：`sec-06-A.tex:87` 的 `\cN*_{\mathcal{Q}}A` 改上标，与 `:175` 统一。
5. C-1…C-6：写入 `reports/errata-c06.tsv`（前 4 条为原书笔误，可顺手在正文加译者注；C-5/C-6 建议加译注）；C-7 只是提示，无需改动。

---

## 8. 修复记录（2026-11-27 23:47–00:05，c06 据本报告执行）

改动仅限 `src/vol2/ch06/`；未动 `PROGRESS.md`、`main-vol2.tex`、`preamble.tex`、其它章目录。

| 条目 | 改动 | 位置 | 处数 |
|---|---|---|---|
| A-1 | 算畴 `\AssocAlg^{\mathrm{aug}}` → `\Assoc^{\mathrm{aug}}`（仅替换后面不接 `(`/`\big` 的算畴用法；范畴用法 `\AssocAlg^{\mathrm{aug}}(\bO)`、`\bigl(` 一律保留） | `sec-06-05.tex` 13 处、`sec-06-07.tex` 2 处、`sec-06-B.tex` 13 处 | **28** |
| A-1 附带 | 三文件宏区各补 `\providecommand{\Assoc}{\mathrm{Assoc}}`；另发现 `sec-06-C.tex` 也用了 13 处 `\Assoc` 而无定义，一并补上（否则单文件编译缺宏） | `sec-06-05.tex:3`、`sec-06-07.tex:3`、`sec-06-B.tex:6`、`sec-06-C.tex:7` | 4 |
| C-6 | §2.3.1 括注处加译者注：原文作「the AssocAlg^aug-operad」，严格说 AssocAlg^aug 是范畴、算畴应为 Assoc^aug，本章其余各处统一用 Assoc^aug | `sec-06-02.tex:89` | 1 |
| B-1 | `\pnum{0.1}`→`\subrun{0.1}{本章为何存在？}`、`\pnum{0.2}`→`\subrun{0.2}{本章还做了哪些事情？}`（标题从正文首句/独立行移入第二参数） | `sec-06-intro.tex:18,69` | 2 |
| B-2 | 两个 Proposition-Construction 弃用 `proposition` 环境，改用 `\propconstr`（先 `\providecommand`，写法同 `src/vol2/ch08/sec-08-07.tex:23` 先例） | `sec-06-07.tex`（7.2.2）、`sec-06-C.tex`（C.1.3） | 2 |
| B-3 | `\cN*_{\mathcal{Q}}A`（A.2.1）→ `\cN\,{*}^{\mathcal{Q}}\,A`，与原书 p274 上标写法及 A.3.2 的 `\cN\star^{\mathcal{Q}}A` 统一；经渲图 p307（`build/png/c06-p307crop.png`）确认原书 Q 在算子之上 | `sec-06-A.tex:87` | 1 |
| C-1…C-4 | 原书 4 条笔误（that that / not not / associatove / estabish+isomorphims / is is）**未改原文、未加脚注**（中文译文无处体现重复词与拼写，加注徒增噪声），只登记 `reports/errata-c06fix.tsv`（type=typo） | — | 5 行 |
| C-5 | A.2.1/A.3.2 的 `coBar^{●}_{⋆}` 与 `coBar^{n}_{∗}` 下标冲突：保留原文下标，仅登记存疑 | `sec-06-A.tex:171,175` | 0（不改） |

- 未采纳：C-7（`% source` 页界差 1 页）按报告判断属相邻单元共用边界页，不改。
- 验证：`tools/check_chapter2.py ch06 --tag c06fix --units INTRO,01,02,03,04,05,06,07,A,B,C --offset 0` → pass1 exit=0、pass2 exit=0，**0 error 0 warning 0 缺字**，`build/checks2/c06fix/_check2_c06fix.pdf`（55 页）。
- 目检：`build/png/c06fix-p1.png`（0.1/0.2 已成黑体小标题）、`c06fix-p33.png`（5.1 映射 (5.1) 作 `Lie → Assoc^aug`，与 `AssocAlg^aug(O)` 范畴用法区分）、`c06fix-p41.png`（命题-构造 7.2.2）、`c06fix-p54.png`（命题-构造 C.1.3 及其图表）。
- errata：12 行（5 条 typo、2 条存疑、1 条体例、4 条本轮修正）写入 `reports/errata-c06fix.tsv`。

# 第 7 章 QA 报告（ch07：形式群与李代数）

审计对象：`src/vol2/ch07/sec-07-intro.tex`、`sec-07-01.tex` … `sec-07-06.tex`（7 个文件、2524 行）
原文范围：`original/vol2.pdf` p316–357（书页 283–324）
审计方式：**只读**。原文抽取 `build/tmp/ch07.txt`；编译 `--tag qac07`；原书渲图 `build/tmp/c07-p323/338/346/353.png`；编译页目检 `build/tmp/qac07-p21/26/31.png`。
审计时间：2026-11-28

---

## 0. 结论摘要

| 项目 | 结果 |
| --- | --- |
| 编号段落 `\pnum` | 原文 105，译文 **104**（缺 **0.5.2**） |
| 小标题 `\subrun` | 28 / 28 ✓ |
| 定理类环境 | 59 / 59 ✓（id 全同；**类型 1 处偏差**：Proposition-Construction 5.1.2） |
| 公式编号 `\tag` | 37 / 37 ✓（id 集合完全相同） |
| 数字交叉引用 | 译文 295 / 原文 297（差 2 = 0.5.2 的段号及其被引）；125 处「定理/命题/引理/推论/§ x.y.z」按全项目 id 校验 **无悬空** |
| 文献 key | `[Lu6]` 1 ↔ 1（backmatter 有） |
| 脚注 | 原文 1 / 译文 1（另有 4 条译者注） |
| 编译 | `qac07` 两遍 pass exit=0，**错误=0 缺字=0**，输出 37 页 |

**问题分级：A 1 条 / B 4 条 / C 3 条。**

- **A-1** 导言段 **0.5.2 整段未译**（原书 p321／书页 288）：局部化函子 `Loc`、映射 `π^!(h)→T(Y/X)`、`h` 自由时作用空间与映射空间的同构，三句话全缺。
- **B-1** 「同义反复」5 处（tautological 应按冻结约定作「平凡（按定义即得）」）。
- **B-2** 晶体首次出现缺英文括注 `(crystal)`。
- **B-3** 原文 **Proposition-Construction 5.1.2** 译作 `proposition`，应为 `\propconstr`（含 2 处正文引用）。
- **B-4** 正文 4 条译者注与 `reports/errata-c07.tsv` 6 条不对齐：3.5.1 的 `Cocom^{aug}` 条未登记。
- **C-1** 两处 `\footnote` 写在行间公式 `\[…\]` 内，脚注标记落在数学模式。
- **C-2** 3.3.10 末句句读断裂（「即若…是同构。则由…」）。
- **C-3** 各文件 `% source` 页界：intro 标 316-320（补 0.5.2 后应为 316-321）；其余边界页共用属惯例。

---

## 1. 结构 100% 核对

### 1.1 逐单元计数

| 文件 | `% source`（PDF 页） | `\pnum` 译/原 | `\subrun` 译/原 | 环境 译/原 | `\tag` 译/原 | 行数 |
| --- | --- | --- | --- | --- | --- | --- |
| `sec-07-intro.tex` | 316-320 | **18 / 19** | 5 / 5 | 0 / 0 | 4 / 4 | 287 |
| `sec-07-01.tex` | 321-330 | 20 / 20 | 4 / 4 | 11 / 11 | 5 / 5 | 540 |
| `sec-07-02.tex` | 330-334 | 6 / 6 | 3 / 3 | 9 / 9 | 3 / 3 | 212 |
| `sec-07-03.tex` | 334-345 | 25 / 25 | 7 / 7 | 31 / 31 | 15 / 15 | 707 |
| `sec-07-04.tex` | 345-349 | 12 / 12 | 3 / 3 | 2 / 2 | 3 / 3 | 246 |
| `sec-07-05.tex` | 349-353 | 11 / 11 | 3 / 3 | 4 / 4 | 4 / 4 | 291 |
| `sec-07-06.tex` | 353-357 | 12 / 12 | 3 / 3 | 2 / 2 | 3 / 3 | 241 |
| **合计** | 316-357 | **104 / 105** | 28 / 28 | 59 / 59 | 37 / 37 | 2524 |

原文段落按节：§0 19、§1 20、§2 6、§3 25、§4 12、§5 11、§6 12。
译文段落无重复编号、无多余编号（「译文有而原文无」= 空集）；**唯一差是 0.5.2**。

原文小标题按节：§0 五（0.1–0.5）、§1 四（1.1–1.4）、§2 三、§3 七、§4 三、§5 三、§6 三 = 28 ✓。
（注意两处正则易漏：0.1 与 0.5 的标题带问号；1.4 标题「An example: vector prestacks.」跨行。均已人工确认在原文存在且译文有对应 `\subrun`。）

### 1.2 环境类型

原文 59 个唯一 id（60 个标题，其中 1 个 id 有重复标题）：Corollary 24、Remark 13、Lemma 10、Proposition 7、Theorem 3、Definition 1、Conjecture 1、Proposition-Construction 1。
译文：corollary 24 ✓、remark 12（原文 13 中的重复标题未重录，合理）、lemma 10 ✓、theorem 3 ✓、definition 1 ✓、conjecture 1 ✓、proposition **8**（= 7 + 1 个 Proposition-Construction，见 B-3）、`propconstr` 0。

### 1.3 引用与文献

- 译文 125 处「定理/命题/引理/推论/定义/注记/猜想/§ + x.y.z」，逐条在**全项目** `src/vol*/*/sec-*.tex` 的 id 集合（环境 + `\pnum`）中查得，**无悬空**。跨章引用抽样核对：`第 1 章 7.1.6`（相对情形）✓、`第 5 章命题 1.2.2(b)`、`第 6 章猜想 2.8.9(a)(b)`、`第 6 章命题 1.7.2`、`第 5 章定理 2.3.2`、`第 5 章引理 1.6.2`、`第 4 章 3.3.2`、`第一卷，第 4 章推论 6.1.5` 均在对应章存在。
- 文献 key：正文仅 `[Lu6]` 1 处，`backmatter` 有该条 ✓。
- 脚注：原文仅 1 个（「Note, however, that it does commute with filtered colimits, by Chapter 1.」，p353 前），译文 `src/vol2/ch07/sec-07-05.tex:213`「不过注意：由第 1 章，它确实与滤余极限交换。」✓。另有 4 条译者注（见 §6）。

---

## 2. 覆盖度：15 段逐段对照

每段都取原文（`build/tmp/ch07.txt`，按 PDF 页定位）与译文源码全文比对，逐句核内容、公式与图。

| # | 单元 | 段落 | PDF 页／书页 | 结论 |
| --- | --- | --- | --- | --- |
| 1 | §0 | 0.2.3（`B_Lie∘Grp(coChev^enh)∘…`、`Distr^{Cocom}`、式 (0.3)） | 318／285 | 一致 |
| 2 | §0 | 0.4.4（`Ω_X∘RealSplitSqZ`、`Coh(X)^{≤0})^{op}↪IndCoh(X)`） | 320／287 | 一致 |
| 3 | §0 | 0.5.1（Bar 复形、`H-mod:=Tot(IndCoh^!(B^•(H)))`） | 320／287 | 一致 |
| 4 | §0 | **0.5.2** | **321／288** | **缺（A-1）** |
| 5 | §1 | 1.1.5 图 (1.2)（`𝔻^{Serre}_X`、`Distr^{Cocom^aug}`、`triv^{Cocom^aug}`） | 323／290 | 一致（渲图核对） |
| 6 | §1 | 1.1.6–1.1.8（左 Kan 扩张、`res^{⋆→∗}`、`aug,ind-nilp` 细化） | 323–324／290–291 | 一致 |
| 7 | §1 | 1.2.4（`Grp(Distr^{Cocom^aug})`、经 `CocomHopf` 分解） | 325／292 | 一致 |
| 8 | §2 | 2.1.3 + 命题 2.1.4（inf-仿射判别、`Serre` 对偶改写） | 331／298 | 一致 |
| 9 | §3 | 3.1.3 + 定理 3.1.4（`exp_X` 是等价） | 335／302 | 一致 |
| 10 | §3 | 3.3.8–3.3.10（`B^Lie_X`、推论 3.3.9、式 (3.6)(3.7) 与两个猜想 2.8.9 的推论） | 338／305 | 一致（渲图核对） |
| 11 | §3 | 3.5.1–3.5.7（`f^!` 的方块、式 (3.10)、注 3.5.2、引理 3.5.4、推论 3.5.5/3.5.7） | 339–341／306–308 | 一致 |
| 12 | §3 | 3.6.4 + 推论 3.6.5（`Chev^enh ≃ Distr^{Cocom^aug}∘B^Lie_X`） | 341／308 | 一致 |
| 13 | §4 | 4.2.1–4.2.4（`T(ℋ/X)\|_X`、图 (4.2)、引理 4.2.3、`i^!` 保守性） | 346–347／313–314 | 一致（渲图核对） |
| 14 | §5 | 5.2.2（`π^{IndCoh}_*` ↔ `coinv(h,−)`、`Distr^{Cocom}(Y)-comod`、`coinv^enh`） | 351／318 | 一致 |
| 15 | §6 | 6.1.1–6.1.5（`π^!(oblv_Lie(h))→T(Y/X)`、式 (6.1)(6.2)、定理 6.1.5） | 353／320 | 一致（渲图核对） |
| 16 | §6 | 6.2.2（`Aut^inf(Y/X)` 的 `Maps` 公式与纤维积） | 354／321 | 一致 |
| 17 | §6 | 6.3.1–6.3.5（`Y/_{X_dR}`、`Loc_{h,Y/X}=g_*^{IndCoh}∘(f/H)^!`、两个方块图） | 355–356／322–323 | 一致 |

抽样覆盖 7 个单元中的 7 个（§0–§6），§3 抽 5 段（含长节 3.1/3.3/3.5/3.6），§4 抽 1 段（即定理 3.1.4 证明的第二步）。
对照中**未发现自撰、未发现除 0.5.2 之外的整段漏译**。

---

## 3. 公式逐符号核对（10 项，其中 4 项渲原书页核对）

| # | 公式 | 原文页 | 核对内容 | 结论 |
| --- | --- | --- | --- | --- |
| 1 | (0.3) `coChev^enh∘Distr^{Cocom^aug}` | 318 | 上下标、∘ 顺序 | ✓ |
| 2 | (1.2) 方块 | 323（渲图） | 四角、`𝔻^{Serre}_X` 位置、上排 `(Coh^{≤0})^{op}`、下排 `triv^{Cocom^aug}` | ✓ |
| 3 | 引理 1.1.7 四个函子（`Distr`、`Distr^{Cocom}`、`Distr^{aug}→IndCoh(X)_{ω_X/}`） | 323（渲图） | `IndCoh(X)_{ω_X/}` 下标、左 Kan 扩张措辞 | ✓ |
| 4 | 注 1.1.8 `res^{⋆→∗}`、`Cocom^aug-Coalg^{ind-nilp}` | 323（渲图） | ⋆ 与 ∗ 的区别（原书确实用 ⋆→∗） | ✓ |
| 5 | 推论 3.3.9 `h=Lie_X∘Ω_X(𝒴)`、`h→coChev^enh∘Chev^enh(h)` | 338（渲图） | 谁作用谁、伴随单位方向 | ✓ |
| 6 | (3.6)(3.7) `Distr^{Cocom^aug}(Spec^inf(A))→A`、`Chev^enh∘coChev^enh(A)→A` | 338（渲图） | 复合顺序（Chev 在前） | ✓ |
| 7 | (4.2) `f^!∘Prim^{Cocom^aug}→Prim^{Cocom^aug}∘f^!` | 346（渲图） | 箭头方向、`f^!` 与 `(f_*^{IndCoh},f^!)` 伴随 | ✓ |
| 8 | 4.2.4 方块（`i^!(T(𝒴/𝒳)\|_X)` 等） | 346–347（渲图） | `𝒴':=𝒳'×_𝒳𝒴`、下行右端 `Prim∘Distr(𝒴')` | ✓ |
| 9 | (6.1)(6.2) `π^!(oblv_Lie(h))→T(𝒴/𝒳)`、`π^!(F)→T(𝒴/𝒳)` | 353（渲图） | `π^!` 的 ! 位置、`act^!` 复合链 | ✓ |
| 10 | (3.11)(3.12) `Vect_X(F)=oblv_Grp∘exp_X∘triv_Lie(F)`、`B^Lie_X=…` | 342 | 与 errata 第 4 条对应（原文多一个 `exp_X`），译文照录并加译注 | ✓（已登记 errata） |

补充：37 个 `\tag` 的 id 与原文**逐个相同**（无错号、无跳号）；图 (4.2) 右侧原文作 `Cocom^{aug}(IndCoh(X'))`（原文自身少写 Coalg），译文**照录**该笔误，处理方式与 errata 体例一致。

---

## 4. 术语核对（对照 `TERMINOLOGY.md`）

| 英文 | 冻结译名 | 译文用法 | 结论 |
| --- | --- | --- | --- |
| formal group | 形式群 | 17 处「形式群」；`FormMod` 作「形式模问题」14 处 | ✓ |
| Lie algebra | 李代数 | 41 处 | ✓ |
| Chevalley complex | Chevalley 复形 | **全章无「Chevalley」字样**：原文本身只用符号 `Chev^{enh}`、`coChev^{enh}`（p338 等），译文沿用 `\Chev`、`\coChev` 符号 | ✓（无需中文译名，建议术语表补「Chev^{enh} 保留符号」） |
| Hopf algebra | Hopf 代数 | 24 处 `Hopf`（`CocomHopf`、`CocomBialg` 等） | ✓ |
| crystal | 晶体 | 正文「晶体」1 处（= 原文 "crystals" 1 处，p355），符号 `\Crys` 5 处 | ✓（缺首次括注，见 B-2） |

其它抽查：`inf-affine` = inf-仿射 ✓（多处）；`proper` = 紧合 ✓（`sec-07-04.tex:114`）；`nil-isom to X` 保留英文下标（与 ch01/ch06 一致）✓；`Proposition-Construction` 未用「命题-构造」（B-3）。

禁用词扫描（全 7 文件、2524 行）：`操作子` 0、`方案` 0、`归纳概形` 0、`栈` 0、`算子` 2（均为「微分算子」，正确用法）、`略` 2（「略微滥用记号」「粗略地类似」，非省略）、TODO/待补 0。

---

## 5. 机械格式

| 检查 | 结果 |
| --- | --- |
| 每文件首行 `% source: vol2 p.X-Y` | 7/7 ✓ |
| 禁用命令（`\chapter`/`\label`/`\index`/`\usepackage`/`\tableofcontents`/`\input`） | 0 |
| 占位符（TODO/待补/XXX/???）、「（略）/略去」 | 0 |
| `\[` / `\]` 配平 | 7/7 文件相等（73/19/75/28/36/30/35） |
| 定理环境 `\begin`/`\end` 配平 | 59/59 |
| 节标题 `\section` | 6 个，编号 1–6 与原文 §1–§6 对应 ✓ |
| 小标题 `\subrun{x.y}` | 28 个，编号与原文逐一同 ✓ |
| tikzcd 标签含逗号是否二次套花括号 | 抽查 `\arrow[r,"(f/\cH)"]` 等 6 处，均无裸逗号问题 |

---

## 6. 问题清单

### A 级（漏译／自撰／公式错）

**A-1｜导言 0.5.2 整段未译**　原文 p321（书页 288）
- 位置：`src/vol2/ch07/sec-07-intro.tex:273` 以 `\pnum{0.5.1}` 结尾；`src/vol2/ch07/sec-07-01.tex:30` 直接 `\section{形式模问题与余代数}`。两者之间原文还有 0.5.2。
- 原文（三句 + 两个行间公式）：
  > 0.5.2. In Sect. 6 we study the (naturally defined) notion of action of H ∈ Grp(FormMod_{/X}) on (Y →^π X) ∈ (PreStk_laft)_{/X}. Given an action of H on Y, we construct the localization functor Loc_{h,Y/X}: h-mod(IndCoh(X)) →_{/X} Crys(Y). Moreover, we show that given an action of H on Y, we obtain a map in IndCoh(Y) π^!(h) → T(Y/X), h = Lie_X(H). We also show that if h is free, i.e., h = free_Lie(F) with F ∈ IndCoh(X), then the map from the space of actions of H on Y to the space of maps π^!(F) → T(Y/X) is an isomorphism.
- 影响：这一段的三个对象（`Loc_{h,Y/X}`、`π^!(h)→T(Y/X)`、自由 h 时的同构）正是 §6 的主定理（6.1.5）与 6.3 的 `Loc` 构造；缺它使导言对 §6 的预告中断，且 `\pnum{0.5.2}` 编号（原文有 105 个段号，译文 104）与两处数字交叉引用一并缺失。
- 建议修法：在 `sec-07-intro.tex` 的 0.5.1 之后补下面一段（术语与符号已与本译稿一致），并把该文件首行改为 `% source: vol2 p.316-321`：

```latex
\pnum{0.5.2}
在 §6 中我们研究 $\Grp(\FormMod_{/\cX})$ 的对象 $\cH$ 在
$(\cY\xrightarrow{\pi}\cX)\in(\PreStklaft)_{/\cX}$ 上的作用（这是自然定义的概念）。
给定 $\cH$ 在 $\cY$ 上的一个作用，我们构造局部化函子
\[
\Loc_{\fh,\cY/\cX}:\fh\text{-}\mathrm{mod}(\IndCoh(\cX))\to{}^{/\cX}\Crys(\cY).
\]
此外我们证明：给定 $\cH$ 在 $\cY$ 上的一个作用，我们得到 $\IndCoh(\cY)$ 中的一个映射
\[
\pi^{!}(\fh)\to T(\cY/\cX),\qquad \fh=\Lie_\cX(\cH).
\]
我们还证明：若 $\fh$ 是自由的，即 $\fh=\free_{\Lie}(\cF)$ 且 $\cF\in\IndCoh(\cX)$，
则从 $\cH$ 在 $\cY$ 上的作用构成的空间到映射 $\pi^{!}(\cF)\to T(\cY/\cX)$ 构成的空间的映射是同构。
```

### B 级（术语／格式）

**B-1｜「同义反复」5 处**（tautological 应按全书约定作「平凡（按定义即得）」类表述）
- `src/vol2/ch07/sec-07-01.tex:455`「这一陈述将是同义反复」（原文 p326：would be tautological）
- `src/vol2/ch07/sec-07-02.tex:138`「但并非完全同义反复」（原文 p332：but not entirely tautological）
- `src/vol2/ch07/sec-07-02.tex:183`「由 inf-仿射性的定义是同义反复」（原文 p333：is tautological by definition）
- `src/vol2/ch07/sec-07-03.tex:154`「同义反复的同构」（原文 p335：the tautological isomorphism）
- `src/vol2/ch07/sec-07-05.tex:209`「这一点并非同义反复」（原文 p353：This is not tautological）
- 建议：改为「按定义即得」「这个同构是平凡的（按定义即得）」等，末一处宜作「这一点并非按定义即得」。

**B-2｜「晶体」首次出现缺英文括注**
- `src/vol2/ch07/sec-07-06.tex:154`「…构造给定预叠上的晶体。」原文 p355："construct crystals on a given prestack…"。
- 体例要求术语每章首次出现加英文括注一次；该处为全章唯一正文用法。建议作「晶体（crystal）」。

**B-3｜Proposition-Construction 5.1.2 类型错**
- `src/vol2/ch07/sec-07-05.tex:48` 用 `\begin{proposition}[5.1.2]`；原文 p349 是 **Proposition-Construction 5.1.2**（证明与陈述同体）。
- 项目惯例用 `\propconstr{5.1.2}`（先例：`src/vol1/ch09/sec-09-04.tex:18`、`src/vol2/ch08/sec-08-07.tex:23`、`src/vol2/ch09/sec-09-01.tex:10`）。
- 正文 3 处引用须同步作「命题-构造 5.1.2」：`src/vol2/ch07/sec-07-05.tex:57`（本小节余下部分用于证明…）、`:152`（借助…的等价）、`:261`（由…只需证明下述函子是等价）。
- 这正是 §1.2 环境类型计数「proposition 8 vs 原文 7+1」的唯一来源。

**B-4｜errata 与译者注不对齐**
- 正文 4 条译者注：`sec-07-03.tex:362`（`Cocom^{aug}` 应为 `CocomCoalg^{aug}`）、`sec-07-03.tex:519`（`B^Lie_X=B_X∘exp_X` 多一个 `exp_X`）、`sec-07-05.tex:62`（`CococomCoalg`）、`sec-07-05.tex:135`（「左竖直箭头」应为「右」）。
- `reports/errata-c07.tsv` 6 行：4.2.3 `isomomorphism`、5.1.3 `CococomCoalg`、5.1.6 left/right、3.6 (3.11) 的 `exp_X`、4.2.4 多右括号、6.2.4 多右括号。
- 互为对应的只有 3 条；**3.5.1 的 `Cocom^{aug}→CocomCoalg^{aug}`（p339，原文式 `f^!:CocomCoalg^{aug}(IndCoh(X))→Cocom^{aug}(IndCoh(X'))` 及其下方方块，两处均少 `Coalg`）未登记**。建议补 errata 一行：`vol2 3.5.1 339 3.5.1 公式与图 笔误 Cocom^aug CocomCoalg^aug`。
- 已核对：existing 6 行**全部属实**（原文 p346「is an isomomorphism」、p347「T(Y/X)∣X)」、p355「T(Y/X)))」、p351「CococomCoalg」、p351 left vertical arrow、p342 (3.11) 多 `exp_X`，均在文字层复核）。

### C 级（存疑／风格）

**C-1｜脚注写在行间公式内**
- `src/vol2/ch07/sec-07-03.tex:362`、`src/vol2/ch07/sec-07-05.tex:62` 的 `\footnote{译者注…}` 落在 `\[ … \]` 里；编译页 21（`build/tmp/qac07-p21.png`）可见脚注标记 ¹ 作为上标贴在公式右端，与正文脚注样式不一致。
- 建议把脚注移到紧随其后的正文句子，或改为括注「（原文如此，应为 …；见 errata-c07.tsv）」。

**C-2｜3.3.10 末句句读断裂**
- `src/vol2/ch07/sec-07-03.tex` 3.3.10 第二段：「…即若映射 (3.7) 对落在函子 … 的本质像中的 $A$ 是同构。则由推论 3.3.9，任何 … 都是 inf-仿射的。」
- 原文是一句 "i.e., if the map … is an isomorphism for A lying in the essential image of …, then by Corollary 3.3.9 any 𝒴 … is inf-affine."，中间是逗号+then。译文把逗号断成句号，「即若…」悬空。建议改成「…是同构，则由推论 3.3.9，…」。

**C-3｜`% source` 页界**
- `sec-07-intro.tex` 标 316-320：现内容止于 p320 ✓，但补 0.5.2（p321）后须改 316-321。
- `sec-07-02.tex` 止 334 与 `sec-07-03.tex` 起 334、`sec-07-04.tex` 起 345 与 `03` 止 345、`05` 止 353 与 `06` 起 353 均为边界页共用，属全书惯例（ch01/ch06 同），**不必改**。

---

## 7. 抽样与局限

- 结构：**100%**（105 段号、28 小标题、59 环境 id、37 公式号、文献 key、脚注，逐一同位比对）。
- 逐段人工对照：**17 段**（表 §2），覆盖全部 7 个单元；§3 抽 5 段。人工覆盖率 ≈ 17/105 ≈ **16%**（按段计），按篇幅估计约 25%。
- 公式：**10 项**逐符号核对（其中 4 项为原书渲图 p323/338/346/353 对照），占 37 个编号公式的 27%，另加 20 余个未编号行间公式的抽样目检。
- 目检：编译页 21（§3.5 与脚注）、26（§4 起步与 (4.1)）、31（§5.1.6）三页；原书页 323/338/346/353 四页。
- 局限：§2、§5 的证明细节、§6.2 的 `(6.3)` 之后段落只做了结构核对与抽样，未逐句通读；§0 的 0.1.2–0.2.2、§1 的 1.3–1.4 未入抽样清单。
- 只读约束：本次审计**未修改** `src/vol2/ch07/` 任何文件，也未改 `reports/errata-c07.tsv`；修复由 c07 执行。

---

## 8. 给 c07 的修复清单（按优先级）

1. **补 0.5.2**（§6 A-1，含建议 LaTeX，可直接粘贴），并把 `sec-07-intro.tex` 首行改为 `% source: vol2 p.316-321`；随后重编，段号计数应为 105、引用数应为 297。
2. **5.1.2 改 `\propconstr`**（B-3），并把 3 处正文「命题 5.1.2」（`:57`/`:152`/`:261`）改为「命题-构造 5.1.2」。
3. **「同义反复」5 处**改写（B-1）。
4. **「晶体（crystal）」** 加括注（B-2）。
5. **errata 补 1 行**（3.5.1，B-4）。
6. 两处行间公式内的脚注移到正文（C-1）；3.3.10 末句合并（C-2）。
7. 重编命令：`"$PY" tools/check_chapter2.py ch07 --tag qac07 --units INTRO,01,02,03,04,05,06 --offset 0`，期望「错误=0 缺字=0」。

---

## 9. 修复记录（c07fix，2026-11-28）

审计后由 c07 返修，编译 tag `c07fix`。改动仅限 `src/vol2/ch07/` 与 `reports/errata-c07fix.tsv`，未动 TERMINOLOGY.md / preamble / main-vol2.tex / PROGRESS.md。

| 项 | 位置 | 处理 |
| --- | --- | --- |
| A-1 补 0.5.2 | `src/vol2/ch07/sec-07-intro.tex:291` 起 | 按 §6 片段补入 `\pnum{0.5.2}` 全段（原书 p321／书页 288）：作用（action）概念、局部化函子 `\Loc_{\fh,\cY/\cX}:\fh\text{-}\mathrm{mod}(\IndCoh(\cX))\to{}^{/\cX}\Crys(\cY)`、`\pi^{!}(\fh)\to T(\cY/\cX)` 且 `\fh=\Lie_\cX(\cH)`、`\fh` 自由时作用空间到映射空间的同构；同时新增 `\providecommand{\Loc}`、`{\fh}`、`{\free}`（原仅 `sec-07-06.tex:15` 局部定义 `\Loc`，`\fh`/`\free` 未定义）；首行改 `% source: vol2 p.316-321` |
| B-3 命题-构造 | `sec-07-05.tex:49` | `\begin{proposition}[5.1.2]` → `\propconstr{5.1.2}`（单参数、无 `\end`）；`:57`／`:152`／`:261` 三处引用改「命题-构造 5.1.2」 |
| B-1 同义反复 | `sec-07-01:455`、`sec-07-02:138`／`:183`、`sec-07-03:154`、`sec-07-05:209` | 5 处改「平凡（按定义即得）」，与 ch06 统一 |
| B-2 晶体 | `sec-07-06:154` | 首次出现改「晶体（crystal）」 |
| C-1 公式内脚注 | `sec-07-03:364`、`sec-07-05:64` | 脚注移出 `\[…\]`，置于公式后的句子里（PDF 注 1、注 3） |
| C-2 句读 | `sec-07-03.tex` §3.3.10 末（`:294`–`:302`） | 「…是同构。则由…」改为「…成立，即若…中的 $A$ 是同构，则映射 (3.6)…」，去掉断裂句号 |
| B-4 errata | `sec-07-03.tex:360`–`:370` | `reports/errata-c07fix.tsv` 新增 1 行（type=reference）：原文 `f^{!}:\CocomCoalg^{\mathrm{aug}}\to\Cocom^{\mathrm{aug}}` 与其下交换图右下角写作 `\Cocom^{\mathrm{aug}}(\IndCoh(\cX'))`，与自身左端不一致；按「保持原文 + 译注」处理（译注已在） |

**结构与编译复核**（`ch07` 全单元）：
- `\pnum` **105**（intro 19，+1）；`\subrun` 28；环境 59 = proposition **7** + `propconstr` **1**（与原文 Proposition 7 + Proposition-Construction 1 对齐）；`\tag` 37；「同义反复」0 处，「按定义即得」5 处。
- `"$PY" tools/check_chapter2.py ch07 --tag c07fix --units INTRO,01,02,03,04,05,06 --offset 0`：2 遍编译 **exit 0**，`_check2_c07fix.log` 中 `^!` = 0、`LaTeX Warning` = 0、`Missing character` = 0、无 undefined；**37 页**。Overfull 2 处（5.24pt、2.52pt，长公式/长标题所致，可接受）。
- 目检（`build/checks2/c07fix/_check2_c07fix.pdf`）：**p5** 0.5.2 全段（「在 §6 中我们研究…」至「…是同构。」）；**p21** 译者注 1（Cocom^aug → CocomCoalg^aug）；**p30** 命题-构造 5.1.2 与译者注 3；**p36** 「晶体（crystal）」。排版正常、编号连续、脚注落位正确。
- 编号引用按 §1.3 口径复核 128 处（含 3 处「命题-构造 5.1.2」），逐条可在 `\pnum`/环境 id 中查得，无悬空。

**遗留**：无阻塞项；`errata-c07fix.tsv` 仅 1 行增量，待 `tools/merge_errata2.py` 全量合并时并入 `errata-merged.tsv`。

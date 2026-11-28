# 第二卷 ch08 独立审计报告

日期：2026-11-27。范围：原书 p358–411（含附录 A）。性质：只读审计，未改动任何译稿；行号指当前 `src/vol2/ch08/` 文件。编译产物在 `build/checks2/qac08/`。

## 1. 覆盖率

- 编号段：原文去重 166 个 `x.y.z`/`A.x.y` 段号，译文 `\pnum` 162 个，缺 4 个（1.2.6、1.3.1、1.3.2、1.3.3），覆盖率 162/166 ≈ 97.6%。
- 小节：原文 37 个（另有 1 个行首折行的「Sect. 10.1」误匹配，非小节），译文 `\subrun` 36 个，缺 §1.3；覆盖率 36/37 ≈ 97.3%。
- 定理类环境：原文实际陈述 43 个（`Theorem/Proposition/Lemma/Corollary/Remark` 去重后 51 个，其中 8 个为行首折行的互引：2.2、2.2.4、3.3.7、3.6.2、3.7、5.3、6.1、9.1），译文 43 个，43/43。
- 内容抽检：p358–359、p365、p366、p372、p373、p376、p386、p393、p399、p401–402、p404、p407、p409，共 13 页 / 54 页 ≈ 24%；§0 导言、§9、附录 A 的证明均在抽检范围内。

## 2. A 级（必须修）

**A1. p365 顶部整块漏译：1.2.6 与整个 §1.3（Inertia Lie algebras）**

- `src/vol2/ch08/sec-08-01.tex:163` 在公式 `\Inertinf_X=\Omfake((X\times X)^\wedge)` 处戛然而止；文件首行 `% source: vol2 p.362-364` 也只报到 p364。
- 原书 p365 顶部（见 `build/tmp/c08-p365.png`）依次是：
  - `1.2.6.`：tautological map `R → (X×X)^∧`、`Inert^inf_X → Inert^inf(R)`，以及纤维序列 `(1.1) Ω^fake(R) → Inert^inf_X → Inert^inf(R)`；
  - `1.3. Inertia Lie algebras.` 及 `1.3.1`–`1.3.3`：`inert_X := Lie_X(Inert^inf_X)`、`inert(R) := Lie(Inert^inf(R))`、纤维序列 `(1.2) Lie(Ω^fake(R)) → inert_X → inert(R)`、以及 `R = X ×_Y X` 时 `inert(R) ≃ inert_Y|_X` 与正合三角 `T(X/Y) → T(X) → T(Y)|_X`。
- 连带后果：`src/vol2/ch08/sec-08-02.tex:116` 的「按 §1.3.2 的记号」、`:138` 的「纤维序列 (1.2)」均指向不存在的对象；`sec-08-02.tex:118` 的 `\keranch(\cL)=\inert(R)` 也没有定义来源。
- 建议：在 `sec-08-01.tex` 末尾（现第 163 行后）补译 p365 的 1.2.6 与 §1.3，含编号 (1.1)、(1.2) 与 `\subrun{1.3}{惯性李代数}`；同时把该文件首行来源改为 `p.362-365`。

## 3. B 级（应修）

**B1. §0 导言把「经典概形 X」误写成「李代数胚 X」**

- `src/vol2/ch08/sec-08-intro.tex:25`（原书 p358）：「在经典代数几何中，（经典概形上的）李代数胚 $X$ 是一个拟凝聚层 $\cL$……」。原文是「a Lie algebroid (over a classical scheme) X is a quasi-coherent sheaf L」，`X` 是底概形，不是代数胚。
- 建议改为：「在经典代数几何中，（经典概形 $X$ 上的）李代数胚是一个拟凝聚层 $\cL$，配有到切层的 $O_X$-线性映射以及满足若干自然公理的李括号运算（见 §9.1）。」

## 4. C 级（可选）

**C1. 共享宏把 `laft`/`laft-def` 排成上标，原书为下标**

- `src/vol2/preamble.tex:287` 定义 `\PreStklaft=\PreStk^{\mathrm{laft}}`、`:288` 定义 `\PreStklaftdef=\PreStk^{\mathrm{laft}\text{-}\mathrm{def}}`；但原书 p365/p373 等处均为下标 `PreStk_{laft}`、`PreStk_{laft-def}`。ch08 中 `sec-08-01.tex:109` 等大量使用该宏。
- 这是全局样式问题，不属于 ch08 单独可控范围；建议由 lead 确认是否统一改为下标（或在 ch08 局部重定义），本次未改。

## 5. 公式抽样（10 个，逐符号对照渲染页）

| 公式 | 原书页 | 译文位置 | 结果 |
|---|---|---|---|
| `Ω^fake(R) → Inert_X → Inert(R)` | 359 | `sec-08-01.tex:90` | 一致 |
| (2.1) `oblv(L) --anch--> T(X)` | 366 | `sec-08-02.tex:56` | 一致 |
| (3.1) `inert_Perf → res^{Assoc→Lie}(Υ_Perf(End(E_univ)))` | 372 | `sec-08-03.tex:215` | 一致 |
| §4 `IndCoh(Y) ≃ L-mod(IndCoh(X))` | 373 | `sec-08-04.tex:39` | 一致 |
| (5.1) `(X→Y) ↦ (T(X/Y)→T(X))` | 376 | `sec-08-05.tex:53` | 一致 |
| (6.1) `oblv_{inert_X} ∘ can = Id` | 386 | `sec-08-06.tex:80` | 一致 |
| (7.1) `p_X^! : LieAlg(Vect)_{/VF(X)} → LieAlgbroid(X)` | 393 | `sec-08-07.tex:152` | 一致 |
| (8.3) `diag^{enh} ⊣ Inert^{inf,enh}` | 399 | `sec-08-08.tex:250` | 一致 |
| (9.1) `τ^{≥0}_{QCoh} ∘ (oblv∘free)-mod(...)` | 404 | `sec-08-09.tex:246` | 一致 |
| (A.3) `IndCoh(X'_2) → IndCoh(X'_1) ×_{IndCoh(X_1)} IndCoh(X_2)` | 407 | `sec-08-A.tex:51` | 一致 |

另核对 (A.5)、(1.2) 的引用关系；其中 (1.2) 因 A1 完全缺失，无法在译文中核对。

## 6. 术语与格式

- 冻结词：李代数胚（100 处）、平方零扩张（31 处）、幂零浸入（2 处）、闭浸入（2 处）均与 `TERMINOLOGY.md` 一致；`IndCoh`/`QCoh` 保持英文；`ind-`/`inf-` 前缀保留。
- 禁用写法：未发现「操作子」「方案」「预栈」「归纳概形」；未发现以「层」代「叠」。
- 格式：11 个单元文件首行均为 `% source: vol2 p.X-Y`；无 `\chapter`/`\usepackage`/`\label`/`\index`、无 TODO/「略」；`\[`/`\]`、`\begin`/`\end` 配平。

## 7. 编译

`python tools/check_chapter2.py ch08 --tag qac08 --units INTRO,01,02,03,04,05,06,07,08,09,A --offset 0`：两遍 exit 0，0 error，0 missing character，46 页；日志中 0 Overfull/Underfull。

## 8. 结论

结构完整度高（段号 97.6%、小节 97.3%、定理环境 43/43），但 p365 顶部 1.2.6 与整个 §1.3 未译，属必须修的 A 级漏译，并造成 §2.2 的三处悬空引用；B 级仅 §0 一处主语误置；另有共享宏上下标的 C 级样式问题。公式抽样 10 个均逐符号一致。本次未改动译稿。

## 9. 修复记录（2026-11-27，vol2-ch08）

A1（已修）：`src/vol2/ch08/sec-08-01.tex` 末尾补译 p365 顶部 1.2.6 与整个 §1.3「惯性李代数」：

- 新增 `\pnum{1.2.6}`：`R→(X×X)^∧`、`Ω^fake(R)→Inert^inf_X→Inert^inf(R)` 及纤维序列 (1.1)；
- 新增 `\subrun{1.3}{惯性李代数}` 与 `\pnum{1.3.1}`–`\pnum{1.3.3}`：`inert_X:=Lie_X(Inert^inf_X)`、`inert(R):=Lie(Inert^inf(R))`、纤维序列 (1.2)、`R=X×_Y X` 时 `inert(R)≃inert_Y|_X` 与 `T(X/Y)→T(X)→T(Y)|_X` 的 `[-1]` 平移；
- 文件首行 source 改为 `% source: vol2 p.362-365`；补齐 `\Lie`、`\oblvLie`、`\inert` 三个 `\providecommand`；
- 连带核对：`sec-08-02.tex:116`「按 §1.3.2 的记号」、`:118` `ker-anch(L):=inert(R)`、`:138`「纤维序列 (1.2)」三处引用现均有定义，指向正确。

B1（已修）：`src/vol2/ch08/sec-08-intro.tex:25` 改为「（经典概形 $X$ 上的）李代数胚是一个拟凝聚层 $\cL$……」，不再把底概形 $X$ 说成代数胚。

C1（确认，不需改）：`src/vol2/preamble.tex:287-288` 已由 lead 改为下标 `\PreStk_{\mathrm{laft}}` / `\PreStk_{\mathrm{laft}\text{-}\mathrm{def}}`；ch08 各文件无本地 `\PreStklaft` 定义，重编译后渲染页 `build/png/c08fix/p-05.png` 确认已是下标形式。

验证：`python tools/check_chapter2.py ch08 --tag c08fix --units INTRO,01,02,03,04,05,06,07,08,09,A` 两遍 exit=0，0 error，0 缺字，PDF 47 页（补译后较原 46 页增 1 页），日志 0 Overfull；目检补译页 `p-06`、`p-07` 与 B 修改页 `p-01`。新增 errata 见 `reports/errata-c08fix.tsv`（2 条：A1 漏译、B1 误译）。

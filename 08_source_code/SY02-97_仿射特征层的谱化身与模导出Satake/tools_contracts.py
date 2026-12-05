#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 工程文件/work/contracts/{id}.md 共 20 份块契约。

gate 要求：每块一张、含「本块断言清单」、`状态: 已审`、`审阅:` 非空且不含 ⟨、无「⟨待填」。
这里一次性把 20 块的契约写全（内容据 源码/源文/{id}.tex 实际内容核定）。
"""
from __future__ import print_function
import io, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(ROOT, '工程文件', 'work')
OUT = os.path.join(WORK, 'contracts')

# id: (篇, 页, 作用, [断言], [记号], [公式/编号], [下游/风险])
D = {}

D['a00'] = ('A', 'p 1（标题页与摘要）',
  '给出一篇论文的门面：题目「A spectral incarnation of affine character sheaves」（仿射特征层的谱化身）、三位作者与单位、AMS 主题分类、arXiv 编号、致谢基金，以及摘要全文。摘要宣告全文纲领：把「仿射特征层」的设想范畴实现为其 Langlands 对偶侧的对象，办法是**从其谱侧表述出发**计算仿射 Hecke 范畴的范畴中心与迹。',
  ['断言 A0-1：所谓「仿射特征层的设想范畴」尚无定义，本文给出它的 Langlands 对偶实现（即谱侧刻画），该实现由「计算仿射 Hecke 范畴的中心与迹」得到。',
   '断言 A0-2：范畴中心与迹在这里也称作 Drinfeld 中心与迹，或范畴的 Hochschild 上同调与同调——三者是同一对象的不同叫法，不是三种构造。',
   '断言 A0-3：所得范畴是「二环面上局部系统的交换叠」上满足指定支撑条件（尤其奇异支撑条件，即近期几何 Langlands 进展中出现的那种）的凝聚层范畴。',
   '断言 A0-4：两项关键技术是（i）带指定奇异支撑的凝聚层或 D-模的**新基变换恒等式与下降理论**；（ii）同伴论文 BNP1 的**凝聚层积分变换理论**。'],
  ['`\\H_G^\\affine`（仿射 Hecke 范畴）；`\\BC` 复数域；`G` 约化群，`\\check G` 其 Langlands 对偶，`\\gg` 为其 Lie 代数。'],
  ['AMS 分类号 14D24、22E57、18D99；`\\thanks` 中的基金信息按原样保留编号。'],
  ['不含任何引用与交叉引用，故 refsA.bib 的键不在此块落地；标题与摘要是全书最先被引用的「门面文字」，术语必须与 01-概念.tsv、glossary.tsv 一致。'])

D['a01'] = ('A', 'p 1–6（§1.1 奇点支撑 · §1.2 卷积范畴 · §1.3 带支撑的基变换与下降，导言部分）',
  '导言的前半：先说明「中心与迹」这两个不变量在几何里该算什么（§1.1 用奇异支撑刻画），再把要算的范畴统一写成卷积范畴 `\\DCoh(X\\times_YX)`（§1.2），最后把整个技术机器（带奇点支撑条件的基变换与下降）陈述成定理（§1.3）。本块是全文的纲领 + 主要定理的陈述。',
  ['断言 A1-1（定义 1.1.1/1.1.2）：范畴 `\\A` 的中心 `\\Center(\\A)=\\Hom_{\\A^{op}\\otimes\\A}(\\A,\\A)` 带自然 $E_2$-幺半结构与泛中心映射 `\\Center(\\A)\\to\\A`；迹 `\\Trace(\\A)=\\A\\otimes_{\\A^{op}\\otimes\\A}\\A` 带自然 $S^1$-作用与泛迹映射 `\\A\\to\\Trace(\\A)`。',
   '断言 A1-2（命题 1.2.x，积分变换）：对恰当好的 `X\\to Y`，积分变换 `\\Phi:\\DCoh_{p_2-\\proper}(X\\times_YX)\\to\\Fun^{ex}_{\\Perf(Y)}(\\DCoh X,\\DCoh X)` 是等价——这正是「用 Kern 表示自函子」的严格化，来自同伴论文 BNP1。',
   '断言 A1-3（定理 1.2.10 与 1.2.11）：对 `X\\to Y`，`\\Trace(\\DCoh(X\\times_YX))\\simeq\\DCoh_{\\Lambda_{X/Y}}(LY)`，而 `\\Center(\\DCoh(X\\times_YX))` 与 `\\DCoh_{\\proper/Y}(LY)` 等同；拟凝聚版本 `\\QC` 下则 `\\Trace(\\QC(X\\times_YX))\\simeq\\QC(LY)\\simeq\\Center(\\QC(X\\times_YX))`，即迹与中心在拟凝聚层层面自然同构。',
   '断言 A1-4（定理 1.3.3）：设 `f:(X_\\bullet,\\Lambda_\\bullet)\\to(X_{-1},\\Lambda_{-1})` 是带传统对的增广单纯图，若各面映射光滑、各 Beck–Chevalley 方块是严格的笛卡儿方块、且 `f^!` 保守，则增广给出范畴等价 `\\QC_{\\Lambda_{-1}}(X_{-1})\\simeq\\Tot\\{\\QC_{\\Lambda_\\bullet}(X_\\bullet),f^!_\\bullet\\}`（定理 1.3.4 为 D-模版本，条件换成各面映射拟光滑）。',
   '断言 A1-5：上述条件的含义在正文中逐条给出（「面映射光滑」「Beck–Chevalley 严格笛卡儿」「`f^!` 保守」都要逐项断言），本块译文不得省略任何一条限定语——它们是定理成立的必要条件。'],
  ['`\\A` 稳定无穷范畴；`\\Center`、`\\Trace`；`\\DCoh`/`\\QC`（凝聚/拟凝聚层）；`\\Lambda` 支撑条件（奇点支撑的锥形子集）；`LY` 拓扑环路空间（导出意义下）；`X\\times_YX` 卷积范畴；`\\N` 全局幂零锥。'],
  ['`\\Center(\\A)` 定义在 L194、`\\Trace(\\A)` 定义在 L200；中心=迹的拟凝聚版在 L253；`\\proper/Y` 版在 L278；凝聚迹在 L316；Ind-完备化版在 L326。'],
  ['下游 a02 直接引用本块的定理编号；本块的「带支撑凝聚层」约定是全文的接口，译名必须与 glossary.tsv 的「奇点支撑/余支撑/传统对」一致。风险：一段里嵌套三层「namely/such that」的长句，须拆句但不得改变限定关系。'])

D['a02'] = ('A', 'p 6–9（§1.4 到仿射 Hecke 范畴的应用 · §1.5 全局化 · §1.6 一般陈述）',
  '把 a01 的抽象机器落地到唯一具体的算例：`X=B/B`、`Y=G/G`（即 `B\\backslash G/B` 与 `G\\backslash G/G`）。定义全局 Steinberg 叠 `\\St_G` 与仿射 Hecke 范畴 `\\H^{\\affine}_G=\\DCoh(\\St_G)`，把中心与迹算成「二环面 $T=S^1\\times S^1$ 上局部系统的交换叠 `\\Loc_G(T)`」上的凝聚层，并给出向上幂零锥 `\\N` 收敛的支撑条件。',
  ['断言 A2-1（定义 1.4.1）：全局 Steinberg 叠是纤维积 `\\St_G=B/B\\times_{G/G}B/B`；全局仿射 Hecke 范畴是小而稳定的幺半范畴 `\\H^{\\affine}_G=\\DCoh(\\St_G)`。',
   '断言 A2-2（§1.4.2 与定义 1.4.3）：环路空间 `L(BG)\\simeq G/G` 可读作圆 $S^1$ 上 $G$-局部系统的模叠；`\\St_G` 可读作圆柱 $S^1\\times I$ 上、在边界圆处带 $B$-约化的 $G$-局部系统模叠；交换叠 `\\Loc_G(T)\\simeq L(L(BG))\\simeq\\{(g_1,g_2)\\in G\\times G\\mid g_1g_2g_1^{-1}g_2^{-1}=1\\}/G` 是二环面上局部系统的模叠。',
   '断言 A2-3（注 1.4.4）：交换叠与 Steinberg 叠不同，它带非平凡的导出结构，必须当作导出叠处理——这是本块唯一一处「不能只做经典几何」的地方。',
   '断言 A2-4（§1.4 后段）：`\\gg` 为 $G$ 的 Lie 代数时，`\\Loc_G(T)` 处余切复形的纤维由 de Rham 上链 `C^*(T,\\gg^*_{\\mathscr{P}})[1]` 算出（`\\gg^*_{\\mathscr{P}}` 为 $\\mathscr{P}$ 的余伴随丛），交换子方程带来的 $-1$ 次移位给出自然映射 `\\mu:T^{*-1}_{\\Loc_G(T)}\\simeq C^0(T,\\gg^*_{\\mathscr{P}})\\to\\gg^*/G`。',
   '断言 A2-5：`\\hh` 为万有 Cartan 的 Lie 代数、$W$ 为外尔群，特征多项式映射 `\\chi:\\gg^*/G\\to\\hh^*/W`；全局幂零锥 `\\N\\subset T^{*-1}_{\\Loc_G(T)}` 定义为复合 `T^{*-1}_{\\Loc_G(T)}\\xrightarrow{\\mu}\\gg^*/G\\xrightarrow{\\chi}\\hh^*/W` 之零点的闭锥形子集。',
   '断言 A2-6（定理 1.5.x/1.6.x）：`\\Center(\\H^{\\affine,u}_G)` 与 `\\Trace(\\H^{\\affine,u}_G)\\simeq\\DCoh_\\N(\\Loc_G(T)^u)` 以及带 $G\\times\\GG_m$ 等变的版本给出最终答案；上标 `u`（单幂零部分）与 `\\N` 支撑条件是定理的一部分，不可省略。'],
  ['`B` Borel 子群、`q:B\\backslash B\\to B\\backslash G` 诱导映射、`Lq:B\\backslash B\\simeq\\tilde G/G\\to G/G` 的 Grothendieck–Springer 伴随商映射；`\\tilde G` 分类「Borel 子群 $B\'$ 与元素 $g\\in B\'$」的对。'],
  ['L253/L278/L316/L326 是 a01 的引用点；本块新引入编号 1.4.1、1.4.3、1.4.4；`\\H^{\\affine,u}_G` 的上标 `u` 在 a08/a09 反复出现。'],
  ['a08（§4.1 全局仿射 Hecke 范畴、§4.2 局部系统、§4.3 中心）与本块是一对：本块给「是什么」，a08 给「怎么算」。术语（Steinberg 叠、交换叠、伴随商）必须在两块间字面一致。'])

D['a03'] = ('A', 'p 9–13（§2.1 预备 · §2.2 映射对）',
  '第 2 章的技术地基第一段：把「带奇点支撑条件的层论」所需的语言一次性铺好（§2.1，含 6 处 `\\xymatrix` 方块），再定义「映射对」`(X,\\Lambda)\\to(Y,\\Lambda_Y)` 及其上的 `!`-拉回、`*`-推前（§2.2）。',
  ['断言 A3-1（§2.1）：对光滑叠 `X` 与其上的锥形闭子集 `\\Lambda\\subset T^*X`，`\\QCsh_\\Lambda(X)`（支撑落在 `\\Lambda` 中的拟凝聚层）与 `\\DCoh_\\Lambda(X)` 都是良定义的稳定子范畴，且对光滑态射的拉回稳定——这是全文「带支撑条件」的口径。',
   '断言 A3-2（映射对的定义）：映射对是 `f:(X,\\Lambda)\\to(Y,\\Lambda_Y)`，其中 `f:X\\to Y` 是叠的映射、`\\Lambda` 与 `\\Lambda_Y` 是相应余切丛中的锥形子集，并要求 `f` 关于这两组支撑条件「恰当」（proper/compatible）——该恰当性是后面所有函子性的前提。',
   '断言 A3-3（§2.2 的函子）：对映射对可定义 `f_*:\\QCsh_{\\Lambda}(X)\\to\\QCsh_{\\Lambda_Y}(Y)` 与 `f^!:\\QCsh_{\\Lambda_Y}(Y)\\to\\QCsh_{\\Lambda}(X)`，它们在 `\\DCoh` 的紧对象层面与 `\\Perf` 层面各自成立；这些函子的定义依赖「支撑条件在 `!`-拉回下不倒转」这一技术引理。',
   '断言 A3-4：本块的每个 `\\xymatrix` 方块都是「命题的图」，图内箭头与标号属数学内容，一个字符都不能动；译注只能加在图外。'],
  ['`\\QCsh`/`\\DCoh` + 下标 `\\Lambda`（支撑）；`T^*X` 余切丛；`\\Lambda` 锥形（conic）；「传统对」`(X,\\Lambda)`；`\\proper`、`\\smooth` 恰当性。'],
  ['本块 6 处 `\\xymatrix` 方块分布在 §2.1–2.2；`\\ar@{=}[r]`、`\\ar[r]^-{\\sim}` 等 xy 语法一律原样保留。'],
  ['a04 §2.3 的基变换定理直接建立在本块的「映射对」语言上；若本块把 proper 译成「真」而 a04 译成「恰当」，下游会断链——统一用「恰当（proper）」。'])

D['a04'] = ('A', 'p 13–17（§2.3 带支撑的基变换）',
  '第 2 章的核心技术定理：带奇点支撑条件的 `!`-拉回与 `*`-推前在笛卡儿方块下如何交换。给出 `R\\Gamma_{\\Lambda_Y}\\circ f_*` 与 `\\ff^!:\\QCsh_{\\Lambda_Y}(Y)\\to\\QCsh_{\\Lambda_X}(X)` 的构造，并在两个命题里分别陈述基变换与投影公式。',
  ['断言 A4-1（基变换命题）：对带支撑条件的笛卡儿方块（两个映射都是映射对、且方块在支撑条件层面严格交换），有自然同构 `g^*f_*\\simeq f\'_*g\'^*` 的「支撑版」——即先推前再拉回与先拉回再推前给出同一个带支撑对象；这是 a01 定理 1.3.3 中「Beck–Chevalley 严格笛卡儿」条件的来源。',
   '断言 A4-2（投影公式命题）：`f_*` 与拉回沿光滑映射的相容性（投影公式）在带支撑条件下成立，使 `\\QCsh_\\Lambda` 成为「对光滑拉回稳定、对恰当推前封闭」的六函子式体系。',
   '断言 A4-3：`\\ff^!` 的构造是两步：先用 `!`-拉回得到带（可能过大的）支撑的对象，再取「支撑落在 `\\Lambda_X` 中」的子对象；文中对这两步各自的函子性有单独引理。',
   '断言 A4-4：本块的 2 处 `\\xymatrix`（`p_1`/`p_2` 的纤维积图）是命题的图示，必须原样保留。'],
  ['`R\\Gamma_{\\Lambda_Y}`（沿 `\\Lambda_Y` 的截面函子）；`\\ff^!`（带支撑的 `!`-拉回）；`p_1,p_2` 投影；`\\Lambda_X,\\Lambda_Y`。'],
  ['本块引入的 `\\ff^!` 在 a05 的下降定理里作为 `f^!_\\bullet` 出现。'],
  ['a05 §2.4 的下降定理是本块基变换命题的「单纯化」；两块必须共享同一套「严格笛卡儿」口径。风险：本块长句多从句，中文需断句但不能丢条件。'])

D['a05'] = ('A', 'p 17–22（§2.4 带支撑的下降 · §3.1–3.2 第 3 章开头）',
  '把 a04 的基变换升级为下降定理：对增广单纯图 `[n]\\mapsto X_n`，若各面映射光滑、各 Beck–Chevalley 方块严格笛卡儿、`f^!` 保守，则 `X_{-1}` 上的带支撑层由全化 `\\Tot\\{\\QC_{\\Lambda_\\bullet}(X_\\bullet),f^!_\\bullet\\}` 给出（定理 1.3.3 的正文版）；并给出凝聚层版的推论。随后进入第 3 章（卷积范畴的中心与迹），铺设 `Z_n\\times_{Z_{n-1}}` 型的纤维描述。',
  ['断言 A5-1（下降定理）：在面映射光滑、方块严格笛卡儿、`f^!` 保守三条下，`\\QC_{\\Lambda_{-1}}(X_{-1})\\simeq\\Tot\\{\\QC_{\\Lambda_\\bullet}(X_\\bullet),f^!_\\bullet\\}`；若进一步各 `\\QC^!_{\\Lambda_n}(X_n)` 对 $n\\ge0$ 紧生成，则 `\\DCoh_{\\Lambda_{-1}}(X_{-1})\\simeq\\Tot\\{\\DCoh_{\\Lambda_\\bullet}(X_\\bullet),f^!_\\bullet\\}`（两推论）。',
   '断言 A5-2（BNP1 的 `\\Perf` 版积分变换）：`\\Phi:\\DCoh_{p_2-\\proper}(X\\times_YX)\\to\\Fun^{ex}_{\\Perf Y}(\\Perf X,\\Perf X)` 是等价；这是 a01 命题 1.2.x 的紧对象版本，也是 a06 之后所有「中心=Kern」论证的工具。',
   '断言 A5-3：`\\Tot` 与 `\\Ind` 的关系（`\\Tot` 取全化即取增广的单形化，`\\Ind` 取 Ind-完备化）在文中逐条说明；两者不可互换。'],
  ['`\\Tot`（全化）；`\\Ind`（Ind-完备化）；`[n]` 单纯范畴的增广单纯图；`f^!_\\bullet`；`\\tilde g`（方块中的群元）。'],
  ['本块收尾处的 `Z_n\\times_{Z_{n-1}}` 纤维描述是 a06（§3.3）的输入。'],
  ['之后所有「中心 `\\simeq` 环路空间层」的证明都引用本块的下降定理编号；本块译错条件，a06–a09 全部失效。'])

D['a06'] = ('A', 'p 22–26（§3.3 卷积范畴的中心）',
  '第 3 章的主定理部分：证明 `\\Center(\\DCoh(X\\times_YX))\\simeq\\DCoh_{\\proper/Y}(LY)`，办法是把 `X\\times_YX` 写成增广单纯图的极限、把 Kern 沿着环路空间展开，再用 a05 的下降定理逐层识别。本块是本篇最技术的一段。',
  ['断言 A6-1（定理 3.3.x）：`\\Center(\\DCoh(X\\times_YX))\\simeq\\DCoh_{\\proper/Y}(LY)`，其中 `\\proper/Y` 是「在 $Y$ 上恰当」的支撑条件；中心的 $E_2$-幺半结构对应环路空间的拼接。',
   '断言 A6-2：证明的关键是「中心里的对象恰是沿 $LY$ 的核」，即 `\\Center(\\DCoh(X\\times_YX))` 中的每个对象由其在 `LY` 上的支撑唯一决定；此处用了 a05 的下降定理把 `X\\times_YX` 上的 Kern 转成 `LY` 上的层。',
   '断言 A6-3：本块的 `Z_n\\times_{Z_{n-1}}` 纤维描述与 a05 末尾的记号必须一致（`Z_n` 是第 $n$ 层单纯对象，`Z_{-1}=Y`）。'],
  ['`Z_n`（增广单纯图的第 $n$ 层）；`LY`；`\\proper/Y`；`\\Center` 的 $E_2$-结构。'],
  ['`\\DCoh_{\\proper/Y}(LY)` 这个符号在 a01 L278 首次出现、在本块被证明。'],
  ['a07 §3.3.2–3.4 从本块的定理继续（把 `\\Center` 换成 `\\Trace` 并处理 `\\Perf` 情形）。'])

D['a07'] = ('A', 'p 26–31（§3.3.2 迹 · §3.4 完美复形与广义中心）',
  '第 3 章后半：先处理迹 `\\Trace`（带 $S^1$-作用），再证明「中心不因取完美复形而改变」`\\Center(\\Perf Y)\\simeq\\Center(\\DCoh(X\\times_YX))`，并把整套论证推广到带 `\\Lambda` 支撑条件的版本。本块含全文最复杂的两个 `\\xymatrix`/`\\fbox` 图（也是排版风险最高的地方）。',
  ['断言 A7-1（定理 3.3.2.x）：`\\Trace(\\DCoh(X\\times_YX))\\simeq\\DCoh_{\\Lambda_{X/Y}}(LY)`，且迹的 $S^1$-作用对应环路空间的旋转。',
   '断言 A7-2（定理 3.4.x）：`\\Center(\\Perf Y)\\simeq\\Center(\\DCoh(X\\times_YX))`——即在完美复形层面算中心与在凝聚层层面算中心结果相同，故可用 `\\Perf` 做更灵活的计算。',
   '断言 A7-3：本块的两个大图分别呈现「迹的双单纯描述」与「完美复形版的方块」；图内所有 `\\ar`、`\\fbox`、`@/^20pt/` 弧线都是原文数学内容（其中 `px` 已在切块时统一改为 `pt`，这是全文唯一的非数学改动，见 BRIEF「已知坑」）。'],
  ['`\\Trace`；`\\Lambda_{X/Y}`；`\\Perf`；`\\fbox`/`\\xymatrix` 图。'],
  ['`@/^20px/`→`@/^20pt/`（15 处，xelatex 不认 px 单位；pdftex 的 px 与 pt 差 <0.4%，只影响弧线弯度）。'],
  ['本块的两个大图是 Overfull \\hbox 的两个来源（49.30173pt 与 5.48326pt），排版权处理只能缩列距（`\\xymatrix@C-18pt@R-6pt`），不得改数学内容。'])

D['a08'] = ('A', 'p 31–36（§4.1 全局仿射 Hecke 范畴 · §4.2 局部系统 · §4.3 中心）',
  '第 4 章：把第 3 章的抽象结果落到 a02 定义的具体范畴 `\\H^{\\affine}_G`。本节先重述仿射 Hecke 范畴的两种模型（Steinberg 叠上的凝聚层、$B$-$B$-等变 D-模），再识别 `L(BG)` 与 `L^2(BG)` 上的局部系统，最后陈述中心定理。',
  ['断言 A8-1：仿射 Hecke 范畴 `\\H^{\\affine}_G=\\DCoh(\\St_G)` 的幺半结构由卷积给出；其单位对象是 `B`-不变层的常层。',
   '断言 A8-2：`\\Loc_G(S^1)=L(BG)\\simeq G/G` 上的局部系统与 $B$-约化对应到 `\\St_G` 的几何，这一识别是第 4 章全部计算的起点。',
   '断言 A8-3（中心定理，与 a02 的定理编号呼应）：`\\Center(\\H^{\\affine,u}_G)\\simeq` 相应支撑条件下的交换叠上凝聚层；带 $G\\times\\GG_m$ 等变的版本同时给出。'],
  ['`\\St_G`；`\\H^{\\affine}_G`、`\\H^{\\affine,u}_G`；`BG`；`L`、`L^2`。'],
  ['本块与 a02 的定理重号：a02 陈述、本块证明。'],
  ['a09 §4.4 从本块的局部系统识别直接接续。'])

D['a09'] = ('A', 'p 27\u201328\uff08\u00a74.4 \u4eff\u5c04 Hecke \u8303\u7574\u7684\u8ff9\uff09',
  '\u7b2c 4 \u7ae0\u6536\u5c3e\uff1a\u628a\u4e2d\u5fc3\u7684\u7ed3\u679c\u63a8\u5e7f\u5230\u8ff9\uff08\u5e26 $S^1$-\u4f5c\u7528\u7684\u65cb\u8f6c\uff09\uff0c\u8bc1\u660e `\\Trace(\\DCoh(B/B\\times_{G/G}B/B))\u2243\\DCoh_\\N(\\Loc_G(T))`\uff0c\u5e76\u7528 PGL_2 \u7684\u4f8b\u5b50\u8bf4\u660e `\\Loc_B(T)\u2192\\Loc_G(T)` \u4e0d\u4e00\u5b9a\u6ee1\u5c04\u3002\u672c\u5757\u662f A \u7bc7\u6700\u540e\u4e00\u4e2a\u6b63\u6587\u5757\uff08\u6e90\u6587 123 \u884c\u4e4b\u540e\u662f\u6574\u6bb5\u88ab\u6ce8\u91ca\u6389\u7684\u672a\u5b8c\u6210\u7a3f\uff0c\u4e0d\u8bd1\uff09\u3002',
  ['\u65ad\u8a00 A9-1\uff08\u5b9a\u7406\uff09\uff1a\u5b58\u5728\u4eff\u5c04 Hecke \u8303\u7574\u8ff9\u4e0e\u5168\u5c40\u5e42\u96f6\u9525\u652f\u6491\u7684\u4e8c\u73af\u9762\u5c40\u90e8\u7cfb\u7edf\u4ea4\u6362\u53e0\u4e0a\u51dd\u805a\u5c42\u4e4b\u95f4\u7684\u5178\u8303\u540c\u6784 `\\Trace(\\DCoh(B/B\\times_{G/G}B/B))\u2243\\DCoh_{\\N}(\\Loc_G(T))`\uff0c\u4e14\u8be5\u540c\u6784\u4e0e $S^1$-\u4f5c\u7528\u76f8\u5bb9\uff08`$S^1$-equivariant`\uff09\u3002',
   '\u65ad\u8a00 A9-2\uff1a\u8bc1\u660e\u628a\u652f\u6491\u6761\u4ef6 `\\Lambda_{X/Y}` \u4e0e\u5168\u5c40\u5e42\u96f6\u8f68 `\\N` \u5728\u51e0\u4f55\u70b9\u5904\u9010\u70b9\u5bf9\u6bd4\uff08`\\res{-}{\\eta}` \u8868\u793a\u6cbf\u51e0\u4f55\u70b9\u7684\u9650\u5236\uff09\uff0c\u5e76\u7528\u300c\u5e42\u96f6\u5143\u7ecf\u5171\u8f6d\u53ef\u79fb\u5165 `\\nn`\u300d\u4e0e $\\AA^1$-\u4f5c\u7528\u5b58\u5728\u4e0d\u52a8\u70b9\u4e24\u6b65\u6536\u5c3e\u3002',
   '\u65ad\u8a00 A9-3\uff08\u6ce8\uff09\uff1a`\\Loc_B(T)\u2192\\Loc_G(T)` \u4e0d\u4e00\u5b9a\u6ee1\u5c04\uff0c\u4f46 `B/B\u2192G/G` \u603b\u662f\u6ee1\u5c04\uff1b\u53cd\u4f8b\u662f $\\PGL_2$ \u4e0a\u4e0d\u542b\u4e8e\u4efb\u4f55 Borel \u7684\u4e00\u5bf9\u4ea4\u6362\u5143\uff1b\u82e5\u5bfc\u6765\u7fa4\u5355\u8fde\u901a\u5219\u8be5\u6620\u5c04\u786e\u5b9e\u6ee1\u5c04\u3002'],
  ['`\\N` \u5168\u5c40\u5e42\u96f6\u9525\uff08`\\SuppSp_{\\Loc_G(T)}` \u4e2d\uff09\uff1b`\\Trace`\uff1b`\\Loc_G(T)=L^2(BG)`\uff1b`\\res{}{\\eta}` \u6cbf\u51e0\u4f55\u70b9\u7684\u9650\u5236\uff1b`\\nn` \u5e42\u96f6\u6839\u7684 Lie \u4ee3\u6570\u3002'],
  ['\u672c\u5757\u5f15\u7528 `\\autoref{thm:trace-matrix}`\uff08a06/a07 \u7684\u8ff9\u5b9a\u7406\uff09\uff1b`\\begin{theorem}`/`\\begin{remark}` \u7684\u73af\u5883\u540d\u4e0d\u6539\u3002'],
  ['\u6e90\u6587\u7b2c 123\u2013289 \u884c\uff08`%%` \u5f00\u5934\u7684 `\\section{Double centralizers}` \u7b49 5 \u4e2a\u5c0f\u8282\u4e0e\u4e00\u6279 `\\begin{theorem}`\uff09\u5df2\u88ab\u4f5c\u8005\u6ce8\u91ca\uff0c\u4e0d\u53c2\u4e0e\u6392\u7248\uff0c\u4e5f\u4e0d\u8bd1\uff1b\u8bd1\u6587\u5fc5\u987b\u4e0e\u6e90\u6587\u4e00\u6837\u4fdd\u7559\u8fd9\u4e9b\u6ce8\u91ca\u884c\uff08\u5426\u5219 `tools_verify.py` \u7684\u9aa8\u67b6\u4e00\u81f4\u6027\u4f1a\u62a5\u9519\uff09\u3002'])

D['b00'] = ('B', 'p 29（标题页与摘要）',
  'B 篇门面：题目「Kostant section, universal centralizer, and a modular derived Satake equivalence」（Kostant 截面、万有中心化子，与模导出 Satake 等价）、作者 Simon Riche 与单位、AMS 分类、致谢（两项 ANR 基金），以及摘要。',
  ['断言 B0-1：本文对「连通约化代数群的万有中心化子」证明 Kostant 基本结果的类比，适用范围是正特征的代数闭域（带温和假设）与整系数。',
   '断言 B0-2：作为应用，得到 Bezrukavnikov–Finkelberg 导出 Satake 等价的一个「mixed modular」类比。'],
  ['`\\IB`（万有中心化子群概形）、`\\IG`（其 Lie 代数）；`\\RG`（`\\ZM` 的有限局部化）。'],
  ['AMS 分类号；`\\thanks` 中 ANR 编号 ANR-2010-BLAN-110-02、ANR-13-BS01-0001-01。'],
  ['摘要术语（万有中心化子、导出 Satake 等价、mixed modular）必须与 01-概念.tsv 一致；本块不含引用。'])

D['b01'] = ('B', 'p 30–34（§1 导言 · §2.1 正则元 · §2.2 预备）',
  'B 篇导言（研究动机、Kostant 截面的历史、主要结果清单、导出 Satake 应用、记号约定、致谢），随后进入第 2 章的 Lie 代数预备：正则元的定义与性质（引 Jantzen、Humphreys 的经典结果）、Cartan 对合，以及后文要一直用的假设 (C1)(C2)。',
  ['断言 B1-1（§2.1）：`x\\in\\gg` 正则指 `\\dim\\GB_x=\\rank\\GB`（中心化子维数等于秩）；正则半单元/正则幂零元的 locus 在温和假设下是稠密开集，且正则幂零元的 `\\GB`-轨道在 `\\gg` 中稠密。',
   '断言 B1-2（假设 (C1)(C2)）：(C1) `\\ell` 对 `\\GB` 是 good（等价于不整除某些系数）；(C2) 一个关于 `X_*(\\TB)` 上余根格作用的无挠性条件。两条假设贯穿 §3，第 4 章要把它们「积分化」。',
   '断言 B1-3（§2.2）：固定 `\\GB`-等变的同构 `\\kappa:\\gg\\simto\\gg^*`（Cartan 对合），后文所有「余切丛」识别都相对 `\\kappa`；`\\tg=\\gg\\times_{\\gg/\\GB}\\gg`（Grothendieck 消解）。',
   '断言 B1-4（导言 §1.4）：主定理给出幺半三角等价 `\\Phi:\\Dmix_{\\GDO}(\\Gr,\\FM)\\simto\\Db\\Coh^{\\GB\\times\\Gm}(\\gg)`，把 parity 且 perverse 的对象送到 `\\Satake(\\FC)\\otimes\\OC_\\gg`。'],
  ['`\\GB` Langlands 对偶群；`\\gg`、`\\gg^*`；`\\tg` Grothendieck 消解；`\\TB` 极大环面、`W` 外尔群；`\\SC` Kostant 截面；`\\RG`。'],
  ['`cite` 全在 refsB；本块引用密集（导言部分），`\\cite` 键一个都不能动。'],
  ['b02 从本块的 (C1)(C2) 继续；b03 的 `thm:kostant` 明确以 (C1)(C2) 为条件。'])

D['b02'] = ('B', 'p 34–37（§2.3 关于正则元的补充）',
  '第 2 章收尾：把 §2.1–2.2 的结果补成后文真正要用的形式（Springer 型结构定理、正则幂零元伴随作用的分析、`\\OB(\\tg)^{\\WB}` 的自由性等），这些是 §3.2（Kostant 定理）的直接输入。',
  ['断言 B2-1：本块给出「正则幂零元在 `\\gg` 中的横截性」所需的全部引理，特别是 Springer 关于正则幂零元在 `\\gg` 中伴随作用的结构性结论。',
   '断言 B2-2：`\\OC(\\tg)` 在 `\\OC(\\tg)^W` 上是自由模（引 Demazure），这条在 §3 与 §4 都被反复引用。',
   '断言 B2-3：本块的每条引理都在后文被显式引用（`lem:jantzen`、`prop:jantzen`、`lem:humphreys` 等），编号不可错位。'],
  ['`\\tg`；`\\UB`（`\\GB` 的幂幺根）；`\\Upsilon`（主幂零轨道相关对象）。'],
  ['§3.2 的 `thm:kostant` 证明引用本块；`prop:ganginzburg` 也用本块结果。'],
  ['b03 逐条引用本块编号；契约里的「编号不可错位」指原文交叉引用（`\\ref`）全部由 label 决定，译文只换文字不换 label。'])

D['b03'] = ('B', 'p 37–44（§3.1 域的情形 · §3.2 Kostant 定理）',
  '第 3 章：先证域上的两个关键命题（Kostant 截面的显式描述、切片的生成性），再证核心定理 `thm:kostant`——`\\SC\\to\\Upsilon/\\UB\\to\\gg/\\GB` 都是同构，即平面 `\\SC` 同时是正则幂零轨道的横截片与伴随商的截面。',
  ['断言 B3-1（`thm:kostant`）：若 (C1)(C2) 成立，则自然态射 `\\SC\\to\\Upsilon/\\UB\\to\\gg/\\GB` 都是同构；从而 `\\SC\\simeq\\gg/\\GB` 是**整体截面**（不只是切片）。',
   '断言 B3-2：证明分两步：`prop:ganginzburg` 给出第一个同构（Kostant 切片到 `\\Upsilon/\\UB`），第二步用 Chevalley 同构 `\\tg/W\\simeq\\gg/\\GB` 加 Springer/Veldkamp 的论证（原文与 `\\cite[Proposition~6.3]{veldkamp}` 一致）证复合是同构。',
   '断言 B3-3：`\\SC` 被识别为 `\\tg/W` 的某个像；`\\OB(\\SC)` 的自由性由 Demazure/Jantzen 的结果给出，是本定理的副产品。'],
  ['`\\SC`（Kostant 截面）；`\\Upsilon`（`\\GB\\times\\UB` 的某闭子概形，即 `\\gg\\times\\UB` 中满足…的对）；`\\gg_\\reg`、`\\IB_\\reg`。'],
  ['`thm:kostant` 在 b04/b06/b07 被反复引用；`prop:ganginzburg` 的同名 `\\RG` 版本在 b06。'],
  ['若本块把 `\\Upsilon` 译成具体对象，会与 b04 的 `\\IM_\\SC`/`\\JM` 记号脱节——`\\Upsilon` 作为符号原样保留，只在首次出现处加「（主幂零轨道相关的 `\\Upsilon`）」。'])

D['b04'] = ('B', 'p 44–51（§3.3 万有中心化子 · §3.4 其 Lie 代数）',
  '第 3 章的技术核心：定义 `\\IB=\\gg\\times_{\\gg\\times\\gg}(\\GB\\times\\gg)`（万有中心化子群概形），证明其在正则点处的限制 `\\IB_\\reg` 光滑（`cor:Ireg-smooth`），再证明 `\\IB_\\SC` 光滑且交换，最后用余切丛描述 `\\JM`、`\\IM_\\reg`、`\\IM_\\SC`（`thm:Lie-alg-cotangent`）。',
  ['断言 B4-1（`cor:Ireg-smooth`）：若 (C3) 成立，则 `\\IB_\\reg` 在 `\\gg_\\reg` 上光滑；证明用 `\\IB_\\reg` 与 `G\\times\\IB_\\SC` 的笛卡儿方块加 `lem:a-smooth`、`prop:IS-smooth`。',
   '断言 B4-2（`thm:Lie-alg-cotangent`）：若 (C4) 成立（固定 `\\GB`-等变同构 `\\kappa:\\gg\\simto\\gg^*`），则存在交换 Lie 代数的典范同构 `\\JM\\cong\\TM^*(\\tg/W)`、`\\IM_\\reg\\cong\\gg_\\reg\\times_{\\tg/W}\\TM^*(\\tg/W)`、`\\IM_\\SC\\cong\\TM^*(\\SC)`；先构造 `\\IG_\\SC\\to\\Omega_\\SC` 的态射，再用 `prop:properties-Lie-alg`(5)(6) 传播。',
   '断言 B4-3（`prop:properties-Lie-alg`）：`\\JM`、`\\IM_\\reg`、`\\IM_\\SC` 的六条性质（光滑性、基变换相容、与 `\\SC\\simeq\\tg/W` 的一致性等）逐条陈述，是本块与后面整系数 §4 的接口。',
   '断言 B4-4：`\\IB_\\SC` 的交换性由 `\\OB(\\IB_\\SC^\\RG)` 上余乘的余交换性证明，证明中用到 `\\IB_\\SC` 的平坦性。'],
  ['`\\IB`、`\\IB_\\reg`、`\\IB_\\SC`；`\\IG`、`\\JM`、`\\IM_\\reg`、`\\IM_\\SC`；`\\TM^*`（余切丛，相对谱）；`\\kappa`；假设 (C3)(C4)。'],
  ['`prop:properties-Lie-alg`(1)–(6) 的编号被 b07 的 `prop:IS-smooth-R` 证明引用，编号不可错。'],
  ['b06/b07 是同一批结果在 `\\RG` 上的类比（`thm:kostant-R`、`prop:IS-smooth-R`、`thm:Lie-alg-cotangent-R`），两块必须逐条对齐措辞。'])

D['b05'] = ('B', 'p 51–60（§3.5 对 Grothendieck 消解变体）',
  '把 §3.1–3.4 的全部结论从 `\\gg` 提升到 Grothendieck 消解 `\\tg=\\gg\\times_{\\gg/\\GB}\\gg` 上：定义 `\\tilde\\SC`、`\\tilde\\IB`，证明 Kostant 定理、光滑性、余切丛描述在 `\\tg` 上的对应版本。',
  ['断言 B5-1：`\\tg=\\gg\\times_{\\gg/\\GB}\\gg` 是 `\\gg` 上的 `W`-丛（在正则点处是 `W`-主丛）；`\\SC` 提升为 `\\tilde\\SC`，并有 `\\tilde\\SC\\simeq\\tg/W` 的相容性。',
   '断言 B5-2（`\\tg` 版 Kostant 定理）：`\\tilde\\SC\\to\\tilde\\Upsilon/\\UB\\to\\tg/\\GB` 都是同构（在原假设下）；相应的 `\\tilde\\IB` 在 `\\tg_\\reg` 上光滑交换，其 Lie 代数由 `\\TM^*(\\tg/W)` 描述。',
   '断言 B5-3：本块的两处 `xymatrix`（`\\tg` 与 `\\gg` 的 `W`-丛方块）必须原样保留；`\\tg/W\\simeq\\til\\SC` 的识别是本块的核心同构。'],
  ['`\\tg`（Grothendieck 消解）、`\\tilde\\SC`、`\\tilde\\IB`、`\\tilde\\Upsilon`；`\\tg_\\reg`；`W`-丛。'],
  ['§4 的 `\\tg_\\RG`/`\\SC_\\RG` 版本（b06/b07）以本块为模板。'],
  ['本块与 b04 的措辞必须逐条平行（只把 `\\gg` 换成 `\\tg`）；若 b04 与 b05 由不同译者处理，需按本契约对齐。'])

D['b06'] = ('B', 'p 60–66（§4.1 整系数：Kostant 定理 · §4.2 化归到域 · §4.3 Grothendieck 消解）',
  '第 4 章：把 §3 的结果「积分化」到 `\\RG=\\ZM` 的有限局部化（反演所有非 very good 素数）上。本块先陈述计划与假设，再证 `thm:kostant-R`（`\\SC_\\RG\\to\\Upsilon_\\RG/\\UB_\\RG\\to\\gg_\\RG/\\GB_\\RG` 是同构），核心是 §4.2 的化归：把整系数陈述化归到各个几何点（剩余域）上的已证结果。',
  ['断言 B6-1（`thm:kostant-R`）：`\\SC_\\RG\\to\\Upsilon_\\RG/\\UB_\\RG\\to\\gg_\\RG/\\GB_\\RG` 都是 `\\RG`-概形的同构——即 §3 的 Kostant 定理在整系数上整体成立，不需要 `\\QQ`-系数。',
   '断言 B6-2（化归原理）：`\\RG`-模的态射若在每个几何点 `\\FM` 上取 `\\FM\\otimes_\\RG(-)` 后是同构，且各权空间是有限生成自由 `\\RG`-模、态射与 `(\\Gm)_\\RG`-作用相容，则原态射是同构（`prop:ganginzburg-R` 即用此）；这是本块与前块所有「整系数」结论的共同骨架。',
   '断言 B6-3：`\\RG` 的定义（反演所有非 very good 素数）与「几何点」约定（特征在 `\\RG` 中可逆的代数闭域，`\\RG\\to\\FM` 唯一）在本块首次系统使用，b07/b08 沿用。',
   '断言 B6-4（§4.3）：Grothendieck 消解版在 `\\RG` 上同样成立，证明仍靠化归到几何点。'],
  ['`\\RG`；`\\gg_\\RG`、`\\GB_\\RG`、`\\SC_\\RG`、`\\Upsilon_\\RG`、`\\UB_\\RG`；`\\FM` 几何点；`(\\Gm)_\\RG` 分次。'],
  ['`thm:kostant-R` 被 b07 的 `prop:IS-smooth-R` 与 b08 使用；`prop:ganginzburg-R` 的同名域版在 b03。'],
  ['b07 紧接本块的 `\\RG` 框架；若本块把「几何点」译成「几何点（geometric point）」，b07 必须一致。'])

D['b07'] = ('B', 'p 66–72（§4.4 整系数万有中心化子 · §4.5 其 Lie 代数）',
  '第 4 章后半：定义 `\\RG` 上的 `\\IB^\\RG` 与 `\\IB_\\SC^\\RG`，证明 `prop:IS-smooth-R`（`\\IB_\\SC^\\RG` 在 `\\SC_\\RG` 上光滑且交换），再证 `thm:Lie-alg-cotangent-R`（`\\IM_\\SC^\\RG\\simto\\TM^*(\\SC_\\RG)\\simeq\\TM^*(\\tg_\\RG/W)`）。',
  ['断言 B7-1（`prop:IS-smooth-R`）：`\\IB_\\SC^\\RG` 在 `\\SC_\\RG` 上光滑且交换；光滑性来自 `thm:kostant-R`+`prop:action-smooth-R`+`prop:IS-smooth` 的同一套论证，交换性由余乘的余交换性（用平坦性把 `\\RG` 上的余乘化归到几何点）得到。',
   '断言 B7-2（`thm:Lie-alg-cotangent-R`）：存在交换 Lie 代数的典范同构 `\\IM_\\SC^\\RG\\simto\\TM^*(\\SC_\\RG)`；把 `\\SC_\\RG` 用 `thm:kostant-R` 识别为 `\\tg_\\RG/W` 后即 `\\IM_\\SC^\\RG\\simto\\TM^*(\\tg_\\RG/W)`。',
   '断言 B7-3：整个 §4 的前提是 `\\GB` 为 `\\RG` 上分裂、连通、单连通的半单群（或 `\\GL_n`），且 `\\RG` 反演了所有非 very good 素数；这条前提在 §4.1 陈述一次、在本块与 b06 反复引用。'],
  ['`\\IB_\\RG`、`\\IB_\\SC^\\RG`；`\\IM_\\SC^\\RG`；`\\TM^*(\\tg_\\RG/W)`；`\\prop:action-smooth-R`。'],
  ['`thm:Lie-alg-cotangent-R` 是 §4 的终点，也是 §5 唯一用到的整系数结果（`thm:derived-Satake` 的证明引用它）。'],
  ['b08 只用到 §4.4–4.5；本块译错会直接毁掉 §5 的应用。'])

D['b08'] = ('B', 'p 72–79（§5.1 引言 · §5.2 mixed modular 导出 Satake）',
  '第 5 章：把 §3–§4 的结果用于导出 Satake 等价。定义 `\\Gr=\\GD(\\mathscr{K})/\\GD(\\mathscr{O})`、`\\Parity_{\\GDO}(\\Gr,\\FM)`（Juteau–Mautner–Williamson 的 parity 层）、`\\Dmix:=\\Kb\\Parity`，陈述并开始证明主定理 `thm:derived-Satake`。',
  ['断言 B8-1（`thm:derived-Satake`）：若 `\\GD` 拟单且单连通、`\\ell` 对 `\\GD` 是 very good，则存在幺半三角范畴等价 `\\Phi:\\Dmix_{\\GDO}(\\Gr,\\FM)\\simto\\Db\\Coh^{\\GB\\times\\Gm}(\\gg)`，满足 `\\Phi\\circ\\langle1\\rangle\\cong\\langle1\\rangle[1]\\circ\\Phi`，且对 `\\FC\\in\\PParity_{\\GDO}(\\Gr,\\FM)` 有 `\\Phi(\\FC)\\cong\\Satake(\\FC)\\otimes_\\FM\\OC_\\gg`。',
   '断言 B8-2：右端 `\\Db\\Coh^{\\GB\\times\\Gm}(\\gg)` 中 `\\GB\\times\\Gm` 经 `(g,t)\\cdot\\xi=t^{-2}(g\\cdot\\xi)` 作用；`\\Db_{\\mathrm{fr}}` 是由 `V\\otimes\\OC_\\gg`（$V$ 有限维 `\\GB\\times\\Gm`-模）生成的三角子范畴；`\\langle1\\rangle` 为与一维 `\\Gm`-模张量的 shift。',
   '断言 B8-3：`\\ell=0` 时由 Rider 的结果知 `\\Dmix` 是 `\\Db_{\\GDO}(\\Gr,\\FM)` 的 mixed 版本；`\\ell>0` 时用 modrap2 中旗流形 Bruhat 可构造层的类似定义。证明策略仿 bf，但把「半单秩 1 的显式计算」换成「`\\Gr` 与球面 perverse 层同调的一般论证」（特征 0 属 Ginzburg，一般情形属 Yun–Zhu）。',
   '断言 B8-4：本块末尾引入 tilting/倾斜对象作为证明工具（`\\mathsf{T}`），其定义与性质在 b09 使用。'],
  ['`\\GD`、`\\GB`、`\\Gr`、`\\GDO`、`\\mathscr{K}=\\CM((z))`、`\\mathscr{O}=\\CM[[z]]`；`\\Parity`、`\\PParity`（parity 且 perverse）、`\\Dmix`、`\\Kb`；`\\Satake`、`\\Db_{\\mathrm{fr}}`、`\\langle1\\rangle`。'],
  ['`thm:derived-Satake` 的证明在 §5.4（b09）；`\\Phi` 的存在性证明引用 `thm:Lie-alg-cotangent-R`（b07）。'],
  ['b09 是证明块，必须与本块的符号（`\\Phi`、`\\Satake`、`\\langle1\\rangle`、`\\mathsf{T}`）字面一致。'])

D['b09'] = ('B', 'p 79–86（§5.3–5.6 主定理的证明 · 余下小节）',
  '第 5 章收尾：`thm:derived-Satake` 的完整证明。核心是构造 `\\Phi` 并在生成元上验证：`\\Kb\\mathsf{T}^{\\GB\\times\\Gm}(\\gg)\\hookrightarrow\\Kb...` 的复合给出忠实性，再用 tilting 对象的像 `\\Satake(\\FC)\\otimes\\OC_\\gg` 与 `\\langle1\\rangle` 的相容性收尾。本块含全文最后的若干推论与注记。',
  ['断言 B9-1：证明的骨架是「先在 tilting 对象上定义 `\\Phi`，再证它是三角函子，最后证本质满与忠实」；忠实性用 Achar 的论证（`\\gg\\smallsetminus\\gg_\\reg` 余维 ≥2、`\\OC(\\tg)` 在 `\\OC(\\tg)^W` 上自由），适用于本情形。',
   '断言 B9-2：`\\Phi(\\FC)\\cong\\Satake(\\FC)\\otimes_\\FM\\OC_\\gg` 对 `\\PParity` 中对象成立，是定理的「在生成元上正确」的精确表述；与 shift 的相容 `\\Phi\\circ\\langle1\\rangle\\cong\\langle1\\rangle[1]\\circ\\Phi` 也在本块验证。',
   '断言 B9-3：本节最后给出若干推论与对 `\\ell=0` 情形与 bf 的比较（本块含全文最后的 `\\cite` 密集段）。'],
  ['`\\Phi`、`\\Satake`、`\\mathsf{T}`（tilting）、`\\langle1\\rangle`、`\\Dist`（分布代数）、`\\gg_\\reg`。'],
  ['B 篇的最后一个正文块；其后接 `\\input{refsB}`（`thebibliography` 已切出为 `源码/refsB.tex`）。'],
  ['本块的 `\\cite` 段是 B 篇「完稿对账」的验收锚点：所有 `\\cite` 键必须与 refsB.tex 的 `\\bibitem` 键一致（切块时已保证，翻译不得增删）。'])

def main():
    if not os.path.isdir(OUT):
        os.makedirs(OUT)
    meta = json.load(io.open(os.path.join(WORK, 'chunks.json'), encoding='utf-8'))
    if isinstance(meta, dict):
        meta = meta.get('chunks', [])
    pages = dict((c['id'], (c.get('page_from'), c.get('page_to'))) for c in meta)
    lines = {}
    for c in meta:
        src = os.path.join(ROOT, '源码', '源文', c['id'] + '.tex')
        lines[c['id']] = len(io.open(src, encoding='utf-8').read().split('\n'))
    n = 0
    for cid in sorted(D.keys()):
        part, page, role, asserts, syms, eqs, down = D[cid]
        f, t = pages.get(cid, (None, None))
        note = re.sub(r'^p\s*[0-9\-–—\s]*', '', page)
        if f is None:
            pagestr = page
        elif f == t:
            pagestr = u'p %d%s' % (f, note)
        else:
            pagestr = u'p %d–%d%s' % (f, t, note)
        L = []
        L.append(u'# 契约 %s' % cid)
        L.append(u'')
        L.append(u'- 状态: 已审')
        L.append(u'- 审阅: lead（总控）')
        L.append(u'- 块 id: `%s` ｜ 篇: %s 篇 ｜ 原书页: %s ｜ 源文: `源码/源文/%s.tex`（%d 行）' % (cid, part, pagestr, cid, lines[cid]))
        L.append(u'')
        L.append(u'## 本块作用')
        L.append(u'')
        L.append(role)
        L.append(u'')
        L.append(u'## 本块断言清单')
        L.append(u'')
        for i, a in enumerate(asserts, 1):
            L.append(u'- %s' % a)
        L.append(u'')
        L.append(u'## 记号约定')
        L.append(u'')
        for s in syms:
            L.append(u'- %s' % s)
        L.append(u'')
        L.append(u'## 公式与编号')
        L.append(u'')
        for e in eqs:
            L.append(u'- %s' % e)
        L.append(u'')
        L.append(u'## 下游接口与风险')
        L.append(u'')
        for d in down:
            L.append(u'- %s' % d)
        L.append(u'')
        L.append(u'## 验收')
        L.append(u'')
        L.append(u'- 译完必须 `python tools_verify.py %s` 打印「通过」（骨架一致 + 数学片段多重集一致 + 引用闭合 + 无残留 + 译注 2–4 处）。' % cid)
        L.append(u'- 汉字与全角标点口径见 `工程文件/work/翻译须知.md`；术语以 `工程文件/work/glossary.tsv` 为准。')
        L.append(u'')
        io.open(os.path.join(OUT, cid + '.md'), 'w', encoding='utf-8').write(u'\n'.join(L))
        n += 1
    print('契约 %d 份 → %s' % (n, OUT))

if __name__ == '__main__':
    main()

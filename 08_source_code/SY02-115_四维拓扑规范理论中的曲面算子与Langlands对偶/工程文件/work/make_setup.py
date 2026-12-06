# -*- coding: utf-8 -*-
"""SY02-115 工程装配：切分原文 → chunks.json → 译前契约 → 图件转换。"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # .../SY02-115_.../
WORK = os.path.join(ROOT, "工程文件", "work")
SRC = os.path.join(WORK, "src_raw", "new22.tex")
ORIG = os.path.join(WORK, "orig")
FIGS = os.path.join(ROOT, "源码", "figs")

CHUNKS = [
    ("c01", 201, 253,  2,  5, "引言与综述起点：4d TFT 的范畴分层、圆上紧化，以及 2d TFT 的膜范畴"),
    ("c02", 254, 344,  6, 12, "wall 与模范畴；3d/4d TFT 的 2-范畴——全文的范畴语言"),
    ("c03", 345, 418, 13, 16, "GL 扭转理论的场内容、BRST 变换与 Gukov–Witten 曲面算子；t=i 的 3d 归约"),
    ("c04", 419, 506, 16, 21, "t=i 阿贝尔情形：T*C* 上的 RW 模型 + U(1) B 型规范理论合并"),
    ("c05", 507, 557, 22, 25, "t=i 非阿贝尔情形：目标 T*G_C，体线算子与更一般的曲面算子"),
    ("c06", 558, 637, 26, 28, "t=1 归约与规范部门的 Dirichlet/Neumann 边界条件"),
    ("c07", 638, 683, 29, 31, "t=1 物质部门的 Dirichlet/Neumann 边界条件"),
    ("c08", 684, 766, 32, 38, "t=1 的电-磁对偶四种拼接与曲面算子 2-范畴的猜想"),
    ("c09", 767, 885, 38, 43, "t=0 的归约与拼接，以及全文结论"),
    ("c10", 886, 984, 44, 48, "附录 A 2d B 型拓扑规范理论；附录 B 规范 B 模型"),
    ("c11", 985,1106, 49, 52, "附录 C 3d B 型拓扑规范理论；附录 D 规范 Rozansky–Witten 模型"),
    ("c12",1107,1193, 53, 55, "附录 E 圆上 t=i 的 GL 扭转理论：逐项归约验证"),
    ("c13",1194,1255, 56, 59, "附录 F 2d A 型拓扑规范理论及其膜范畴"),
    ("c14",1256,1317, 60, 61, "参考文献（题名与卷页照录，不译）"),
]

# 每块的契约内容：(主题, 断言清单, 关键定义, 记号, 依赖, 公式图, 不做, 下游)
CONTRACT = {
"c01": (["引言与综述起点：4d TFT 的范畴分层、圆上紧化，以及 2d TFT 的膜范畴"],
 ["GL 扭转 $N=4$ 超 Yang–Mills 理论中曲面算子的性质依赖参数 $t$，$t$ 决定 BRST 算符（摘要）",
  "4d TFT 的分层：4-流形→数、3-流形→向量空间、Riemann 面→范畴、圆→2-范畴、点→3-范畴（§1 p2）",
  "圆上紧化所得 3d TFT 的边界条件 2-范畴 $=$ 原 4d TFT 的曲面算子 2-范畴（§1 p2）",
  "不能把圆半径取为零：周期标量理论与 $\\RR$ 值标量理论不同，前者有无序圈算子（§1 p3）",
  "$t=i$ 可完全描述；$t=1$ 与 $t=0$ 只在阿贝尔情形讨论；$t=0$ 被 Montonen–Olive 对偶固定，且不存在 't Hooft 或 Wilson 线算子（§1 p3）"],
 ["曲面算子 surface operator", "线算子 line operator", "无序圈算子 disorder loop operator", "GL 扭转 GL-twist"],
 ["$t\\in\\CC\\cup\\{\\infty\\}$；$\\Psi$ 为作用量中依赖 $t$ 的系数（§3 才定义，本块只出现名字）",
  "“4d”/“2d”/“3d” 作形容词时保留半角数字，不写“四维”",
  "$\\ZZ$ 在本文中恒为 $\\mathbb Z$（宏 `\\Z`），不是某个空间"],
 "首块，无上游；术语表与导读已冻结。**原文 183–199 行为 `\\title`/`\\author`/`\\begin{titlepage}`/`\\maketitle`/`\\abstract{...}`：标题与作者由 main.tex 处理，本块只输出 `\\begin{zhabstract}…\\end{zhabstract}` 加 §1，不得输出 `\\title`/`\\author`/`\\maketitle`/`\\begin{titlepage}`。**",
 "无编号公式；无图。摘要与 §1 均为散文",
 "不展开几何 Langlands 对应的陈述（留给 §2.4、§5）；不补文献（KW、GNO、GW）的内容",
 "向 c02 交付 TFT 分层与“边界条件 2-范畴”这一提法；向 c09 交付“$t=0$ 不允许 't Hooft/Wilson 线”的定位"),
"c02": (["2d TFT 的膜范畴、wall 与模范畴——全文的范畴语言"],
 ["2d TFT 给 Riemann 面配一个范畴；A 模型的膜范畴是 Fukaya–Floer 范畴，B 模型的是凝聚层的导出范畴（§2.1 p4）",
  "两个 2d TFT 之间的拓扑缺陷线（wall）构成 2-范畴的 1-态射；wall 的融合给出 2-态射（§2.2 p6–p9）",
  "B 模型的 wall 由 module category 描述：膜范畴是某个幺半范畴上的右模范畴（§2.2 p6）",
  "2d TFT 的 2-范畴是幺半范畴；两个 2d TFT 的张量积对应 wall 的融合（§2.2 p9）"],
 ["膜 brane", "膜范畴 category of branes", "拓扑缺陷线 topological defect line", "wall", "幺半范畴 monoidal category", "模范畴 module category"],
 ["$\\A$、$\\B$ 是 2d TFT 的记号（`\\A`=`\\mathsf A`），不是 $A$（规范场）",
  "$\\cA$ 为幺半范畴；$\\cB$ 为其上的模范畴",
  "$\\dW$ 为 2-范畴；$\\Mor$、$\\End$、$\\Ob$ 为态射/自同态/对象类"],
 "依赖 c01 的 TFT 分层；本块的 wall/module 语言是 c03 的 3d/4d 2-范畴与 c04–c09 各节“膜范畴”提法的前提",
 "图 Fig.1–Fig.6：`op.pdf`、`opfusion.pdf`、`foldingtrick.pdf`、`wallfusion.pdf`、`opwall.pdf`、`commutative.pdf`（只把 .eps 改成 .pdf，图内不动）；无编号公式",
 "不证明任何范畴论定理；不引入 $\\infty$-范畴或 $A_\\infty$ 结构",
 "向 c03 交付 2-范畴、braided monoidal 2-范畴的用法；向 c04/c08 交付“膜范畴＝模范畴”的解释框架"),
"c03": (["GL 扭转理论的场内容、BRST 变换与 Gukov–Witten 曲面算子；t=i 的 3d 归约"],
 ["3d TFT 给 Riemann 面配一个范畴，给圆配一个 2-范畴；边界条件 2-范畴与体算子范畴互为对偶（§2.3 p10）",
  "4d TFT 的曲面算子 2-范畴是编织幺半 2-范畴；余维 2 缺陷的融合由它描述（§2.4 p12）",
  "GL 扭转理论的场：玻色 $A_\\mu,\\phi_\\mu,\\sigma$；费米 $\\psi,\\tpsi,\\eta,\\teta,\\chi$；ghost 数分别为 $0,1,-1,2$（§3 p13）",
  "作用量为 $S=\\delta\\int V-\\frac{\\Psi}{4\\pi i}\\int\\Tr F\\wedge F$，其中 $\\Psi=\\frac{\\theta}{2\\pi}+\\frac{4\\pi i}{e^2}\\frac{t^2-1}{t^2+1}$（§3 p13）",
  "Gukov–Witten 曲面算子的奇性 $A=\\alpha\\,d\\theta$、$\\phi=\\beta\\,dr/r-\\gamma\\,d\\theta$，参数 $\\eta\\in\\Hom(\\Lambda_{\\rm cochar},\\U(1))=\\mTL$（§3 p13）",
  "$S$ 对偶交换 $t=i$ 与 $t=1$，并把 $\\Psi$ 换成 $-1/\\Psi$；$t=0$ 自对偶（§3 p13）",
  "$t=i$ 归约到 3d 时 $\\tau=A_4+i\\phi_4$ 成为复标量 $\\frg_\\CC$-值场（§4.1 p14）"],
 ["Gukov–Witten 曲面算子", "$\\mTL$ 对偶极大环面", "$\\Lambda_{\\rm cochar}$ 余特征格", "$\\theta$ 角 theta angle"],
 ["$\\d$ 是外微分（`\\d`=`\\rm d`），$d_\\cA,d_{\\bar\\cA}$ 是复化联络的协变导数",
  "$\\frg=\\Lie G$；$\\Tr$ 取 Killing 型的某个归一化",
  "$\\tpsi,\\teta,\\bpartial$ 等带 tilde/bar 的宏不是新场，是同一场的共轭/对偶分量；照原文宏写",
  "$\\mT$ 是极大环面，$\\mTL$ 是其 Langlands 对偶；不要混用"],
 "依赖 c01 的曲面算子提法与 c02 的 2-范畴语言；本块定义的 $t,\\Psi,\\eta$ 是全篇公用的记号",
 "Fig.7 `surfacefusion.pdf`（§2.4 p12 附近，行 321）；编号公式 (1) 为作用量 $S=\\delta\\int V-\\frac{\\Psi}{4\\pi i}\\int\\Tr F\\wedge F$（行 359 附近），必须用 `$$...$$` 保留其编号机制",
 "不改写 $\\Psi$ 与 $t$ 的关系式（含 $t=\\pm i$ 的发散性讨论）；不补 S 对偶的推导",
 "向 c04/c05 交付 $\\tau$、$\\eta$、$\\mT$ 的记号；向 c09 交付 $\\Psi$ 在 $t=0$ 的取值"),
"c04": (["t=i 阿贝尔情形：T*C* 上的 RW 模型 + U(1) B 型规范理论合并"],
 ["$t=i$ 的 U(1) 理论在圆上紧化后成为 3d $\\cN=4$ 理论，其 3d 超对称的 B 型扭转给出目标 $T^*\\CC^*$ 的 Rozansky–Witten 模型（§4.2 p16）",
  "3d 理论的规范部门等价于 $G=\\U(1)$ 的 B 型拓扑规范理论，其膜范畴是 $\\CC[2]$ 上的凝聚层导出范畴（§4.3 p17）",
  "两部门合起来：膜范畴是 $T^*\\CC^*$ 上规范 RW 模型的膜范畴，即 $\\CC^*$ 上的 $D$-模或等变凝聚层的相应版本（§4.4 p19）",
  "Gukov–Witten 曲面算子上的线算子由 $\\mT$ 的平移给出，其范畴是 quasi-$\\mT$-不变对象的范畴（§4.5 p20）"],
 ["Rozansky–Witten 模型", "B 型拓扑规范理论", "quasi-不变对象", "规范部门 gauge sector"],
 ["$\\CC[2]$ 表示 $\\CC$ 作同调次数 2 的平移，不是“二维复空间”",
  "$T^*\\CC^*$ 的坐标 $z,\\bz$ 与 $\\sigma,\\tau$ 的关系：$z=e^{\\tau}$ 型（本块只给结论）",
  "$\\mT=\\U(1)$（阿贝尔时极大环面即规范群本身）"],
 "依赖 c03 的 $\\tau$ 与 $t=i$ 归约；本块的“规范部门 + 物质部门”二分法是 c06–c09 的模板",
 "无编号公式；无图；公式以 `\\[ \\]` 与 `align*` 出现",
 "不讨论非阿贝尔（留给 c05）；不证明 RW 模型与 B 型的等价（只引 KW 与附录 D）",
 "向 c05 交付阿贝尔情形的结论，作为非阿贝尔的对照；向 c08 交付“规范部门 + 物质部门”的拼接方式"),
"c05": (["t=i 非阿贝尔情形：目标 T*G_C，体线算子与更一般的曲面算子"],
 ["非阿贝尔时 $\\tau$ 受整体认同（$x^4$ 依赖的规范变换的 holonomy）影响，只能作局部坐标；真目标空间猜为 $T^*G_\\CC$（§5.1 p22，`\\label{sec:nonabelianred}`）",
  "最简单的边界条件为 $\\sigma=\\tau=0$ 的 Dirichlet 条件，对应 $\\frg_\\CC$ 作为 $T^*[2]\\frg_\\CC$ 的零截面（§5.2 p23）",
  "$t=i$ 的体线算子范畴等价于 $\\frg$ 上的等变导出范畴 $D^b_{G_\\CC}(\\Coh(\\frg))$ 的相应版本，其中线性坐标坐在同调次数 2（§5.3 p24）",
  "更一般的曲面算子由 $G$ 的抛物子群与幂幺根上的数据给出（§5.4 p25）"],
 ["非阿贝尔归约", "体线算子 bulk line operator"],
 ["`\\label{sec:nonabelianred}` 在 §5.1 标题行上，必须保留；附录 E 会 `\\ref` 它",
  "$\\frg_\\CC$ 是 $\\frg$ 的复化；$T^*[2]\\frg_\\CC$ 的 $[2]$ 指纤维坐标的同调次数",
  "$G_\\CC$ 是复化群；$\\Coh$ 是凝聚层范畴（`\\Coh` 宏）"],
 "依赖 c04 的阿贝尔结论；本块的 $T^*G_\\CC$ 猜想是 §8 结论的第一条支柱",
 "无编号公式；无图",
 "不证明 $T^*G_\\CC$ 猜想；不展开几何 Satake（留给 §8）",
 "向 c09 交付“体线算子范畴＝$\\frg$ 上等变导出范畴”这一结论"),
"c06": (["t=1 归约与规范部门的 Dirichlet/Neumann 边界条件"],
 ["$t=1$ 的理论在圆上紧化后成为 3d 规范理论，其 2d 边界条件须同时规定规范部门与物质部门（§6.1 p26）",
  "规范部门的 Dirichlet 条件固定 $\\sigma$ 并要求规范场在边界上平凡；其边界算子范畴是 $\\CC[2]$ 上的凝聚层导出范畴（§6.2.1 p27）",
  "规范部门的 Neumann 条件让规范场的切向分量自由、法向分量为零；其边界算子范畴是 $T^*\\U(1)$（即 $T^*S^1$）上的相应范畴（§6.2.2 p28）"],
 ["Dirichlet 边界条件", "Neumann 边界条件", "规范部门"],
 ["$\\stard$ 是 3d Hodge 星（`\\stard`=`\\medstar`），与 4d 的 `*` 区分",
  "$A_3,\\phi_3$ 为 3d 分量；$x^4$ 为圆坐标",
  "$T^*S^1$ 与 $T^*\\U(1)$ 在文中混用，指同一对象（本块首次并置处加译注）"],
 "依赖 c03 的 $t=1$ 定位与 c04 的部门二分法",
 "无编号公式；无图",
 "不处理物质部门（c07）；不讨论电磁对偶（c08）",
 "向 c07 交付规范部门的两种边界条件；向 c08 交付 DD/NN 的规范侧数据"),
"c07": (["t=1 物质部门的 Dirichlet/Neumann 边界条件"],
 ["物质部门的 Dirichlet 条件把 3d 的 $(\\sigma,\\tau)$ 固定为常值，给出 $\\CC^2$ 上的一个点（§6.3.1 p29）",
  "物质部门的 Neumann 条件让 $(\\sigma,\\tau)$ 自由而只约束其法向导数，给出 $T^*\\CC^2$ 的相应膜（§6.3.2 p31）",
  "物质部门的膜范畴是 $\\CC[2]$（Dirichlet）与 $T^*\\CC[2]$（Neumann）上的相应范畴（§6.3 p31）"],
 ["物质部门", "Dirichlet 条件", "Neumann 条件"],
 ["$\\sigma,\\tau$ 为 $\\frg_\\CC$ 值复标量；阿贝尔时 $\\frg_\\CC=\\CC$",
  "$\\CC[2]$ 的同调次数移位记号照 c04 的约定"],
 "依赖 c06 的规范部门结果",
 "无编号公式；无图",
 "不讨论非阿贝尔的物质部门；不做电磁对偶",
 "向 c08 交付物质侧 DD/NN 的数据，以便与规范侧组合"),
"c08": (["t=1 的电-磁对偶四种拼接与曲面算子 2-范畴的猜想"],
 ["$S$ 对偶把 Dirichlet 与 Neumann 互换，从而把规范部门与物质部门重新组合成四种表面缺陷（DD、NN、DN、ND）（§6.4 p32）",
  "DD 条件（双 Dirichlet）给出“磁型”曲面算子；NN 条件给出“电型”曲面算子（§6.4.1–6.4.2 p32–p35）",
  "DN 与 ND 条件给出一般的 Gukov–Witten 型曲面算子，其参数由 $\\mTL$ 与 $\\CC^*$ 的数据给出（§6.4.3–6.4.4 p36–p37）",
  "由这四种拼接得到 $t=1$ 时曲面算子 2-范畴的猜想（§6.5 p38）"],
 ["电-磁对偶", "DD/NN/DN/ND 条件"],
 ["DD $=$ Dirichlet-Dirichlet，其余同理；中文写作“双 Dirichlet 条件”等，括号内保留字母缩写",
  "$\\mTL$ 为对偶极大环面；本块的参数空间是 $\\mTL\\times\\CC^*$ 型"],
 "依赖 c06、c07 两种部门各自的边界条件",
 "无编号公式；无图",
 "不给出猜想的证明；不讨论 $t=0$（c09）",
 "向 c09 交付 $t=1$ 的猜想形态，作为结论的对照"),
"c09": (["t=0 的归约与拼接，以及全文结论"],
 ["$t=0$ 的理论在圆上紧化后成为 2d 理论，其规范部门是 A 型的 2d 拓扑规范理论，物质部门是 $T^2$ 的 A 模型（§7.1–7.2 p38–p39）",
  "$t=0$ 的作用量含一个拓扑项，其系数决定 2d 理论的 $\\theta$ 角（§7.1 p38，`\\label{topaction}`）",
  "$t=0$ 的四种拼接同样给出 DD/NN/DN/ND 四类曲面算子（§7.4 p41–p42）",
  "结论：$t=i$ 的曲面算子 2-范畴由规范 RW 模型给出，体线算子范畴是 $\\frg$ 上等变导出范畴；$t=0$ 阿贝尔情形“很小”；这构成几何 Satake 的 2-范畴化（§8 p43）"],
 ["A 型 2d 拓扑规范理论", "拓扑项"],
 ["`\\label{topaction}` 在 §7.1 行 783，正文行 806 有 `\\ref{topaction}`，两处都必须保留",
  "$T^2$ 为二维环面；$\\CC[2]$ 的记号同前",
  "结论中“线性坐标坐在同调次数 2”一句是全篇的总结，术语必须与 c05 一致"],
 "依赖 c06–c08 的 $t=1$ 分析与 c05 的非阿贝尔结论",
 "无编号公式（`topaction` 是未编号的 `\\label`，挂在公式上）；无图",
 "不重述 §1 的动机；不展开局部几何 Langlands 的陈述",
 "向 c10–c13 交付结论的落点；向资料卡 02-命题.tsv 交付 5 条主命题"),
"c10": (["附录 A 2d B 型拓扑规范理论；附录 B 规范 B 模型"],
 ["附录 A：2d B 型拓扑规范理论的场内容与 BRST 变换，其作用是 BRST 恰当的（附录 A p44）",
  "附录 B：规范 B 模型耦合到 2d 拓扑规范理论后，其膜范畴与 $D^b_{G_\\CC}(\\Coh(X))$ 相关（附录 B p46）",
  "附录 B：当 $X$ 满足 $G$-resolution property 时，等变导出范畴可用 $G$-不变的对象计算（附录 B p48）"],
 ["规范 B 模型", "G-resolution property"],
 ["$\\cE$、$\\cV$ 等花体宏在附录 B 中表示向量丛与其截面空间；照原文宏写",
  "$\\dz,\\bz$ 为 $\\CC^*$ 的坐标；附录 B 的 $\\partial_E$ 与正文的 $d_\\cA$ 不是同一记号"],
 "依赖 c02 的膜范畴语言与 c04 的规范部门提法",
 "无编号公式；无图",
 "不讨论 3d 版本（附录 C，c11）",
 "向 c11 交付“规范 B 模型”的结论；向资料卡 01-概念.tsv 交付规范 B 模型的词条"),
"c11": (["附录 C 3d B 型拓扑规范理论；附录 D 规范 Rozansky–Witten 模型"],
 ["附录 C：3d B 型拓扑规范理论（Blau–Thompson 构造）的场内容、BRST 变换与作用量（附录 C p49）",
  "附录 C 证明其体线算子由 $(\\cV,T,R)$ 三元组给出，且满足 $T$ 的协变性条件 `Tcovariance`（附录 C p51）",
  "附录 D：规范 Rozansky–Witten 模型的场内容、BRST 变换与作用量；其目标为超 Kähler 流形（附录 D p52）",
  "附录 D 的 BRST 变换 `eq:SOGL_App2_GRW_variations` 与正文 §5 的归约一致（附录 D p52）"],
 ["Blau–Thompson 构造", "协变性条件"],
 ["`\\label{eq:SOGL_App1_BT_action}`、`eq:SOGL_App1_BT_variations`、`Tcovariance`、`eq:SOGL_App2_GRW_variations` 四个 label 必须原样保留；`\\ref{Tcovariance}` 在行 1045 出现",
  "$\\zeta,\\chi,\\rho$ 等费米场在附录 D 中的 ghost 数与正文一致，不得改名",
  "$\\star$ 在附录 C/D 中是 3d Hodge 星（`\\star`），与 `\\stard` 同义但宏不同，照原文"],
 "依赖 c05 的 $T^*[2]\\frg_\\CC$ 与 c10 的规范 B 模型",
 "无编号公式（三个 `\\label` 挂在 align 环境上）；无图",
 "不重推附录 C 的协变性计算；不讨论 $t=i$ 的圆上归约（附录 E，c12）",
 "向 c12 交付规范 RW 模型的作用量，作为附录 E 归约的终点"),
"c12": (["附录 E 圆上 t=i 的 GL 扭转理论：逐项归约验证"],
 ["$t=i$ 时作用量可写成 BRST 恰当部分与 BRST 非恰当费米部分之和（Marcus 的观察）（附录 E p53）",
  "在 $M_3\\times S^1$ 上要求场与 $x^4$ 无关，得到一组 3d 场 $(A,\\phi,\\sigma,\\tau,\\dots)$ 的显式配方（附录 E p53）",
  "引入辅助场 $P$ 使 BRST 变换 off-shell 幂零，并给出 $\\delta^2=0$ 的验证（附录 E p54）",
  "维数约化后的作用量 $\\cL_1+\\cL_2+\\cL_3+\\cL_4$ 与附录 D 的规范 RW 模型作用量一致（附录 E p55）"],
 ["辅助场 auxiliary field", "BRST 幂零"],
 ["大段 `aligned`/`align*` 环境中的对齐符 `&` 与换行 `\\\\` 必须逐字保留，不得重排为 `gathered` 或 `array`",
  "$\\chi^\\tau,\\chi^\\sigma,\\eta^{\\btau},\\eta^{\\bsigma},\\rho,\\trho,\\zeta,\\lambda$ 为约化后的费米场；上标不是指数",
  "$M_4=M_3\\times S^1$；$x^4\\in[0,2\\pi]$"],
 "依赖 c11 的附录 D 作用量；本附录是 §5.1 归约的完整验证",
 "无编号公式；无图；含两个大型 `\\[ \\begin{aligned} ... \\end{aligned} \\]` 块（行 1131–1141、1150–1160）",
 "不重做 §5.1 的物理解释；不改动任何场分量表",
 "向 c05 提供回溯依据；向资料卡 03-条款索引 交付附录 E 的公式页码"),
"c13": (["附录 F 2d A 型拓扑规范理论及其膜范畴"],
 ["附录 F：2d A 型拓扑规范理论由 $N=(2,2)$ 超对称规范理论的 $\\U(1)_V$ 扭转得到，其路径积分无非微扰贡献（附录 F p56）",
  "该理论的 BRST 变换与作用量（含辅助 2-形式 $P$）在 off-shell 幂零（附录 F p56）",
  "$G=\\U(1)$ 时该理论同构于目标 $\\CC[2]$ 的 B 模型，故膜范畴等价于 $D^b(\\Coh(\\CC[2]))$（附录 F p57）",
  "Dirichlet 边界条件对应原点处的摩天楼层；该同构由一个可逆拓扑缺陷线实现（附录 F p58）"],
 ["A 型 2d 拓扑规范理论", "摩天楼层"],
 ["`\\stard` 在附录 F 中反复出现（`\\stard F`、`\\stard\\chi`），是 2d Hodge 星",
  "$\\theta,\\xi,\\eta$ 三个费米 0-形式的命名在原文前后不一致（见疑点 D17），照录并加译注",
  "$D^b(\\CC[2])$ 与 $D^b(\\Coh(\\CC[2]))$ 的同段混用见疑点 D18，照录并加译注"],
 "依赖 c08 的 $t=1$ 物质部门与 c09 的 $t=0$ A 型理论",
 "无编号公式；无图",
 "不讨论非阿贝尔 $G$ 的膜范畴（原文只做 $\\U(1)$）；不补证明",
 "向 c09 的结论提供“阿贝尔情形很小”的依据；向资料卡 02-命题.tsv 交付附录 F 的命题"),
"c14": (["参考文献（题名与卷页照录，不译）"],
 ["24 条文献按原文顺序照录，编号 [1]–[24] 不变",
  "题名、作者、刊物卷页、arXiv 号一律不译",
  "只统一破折号（`--`→`–`）与多余空格；不改 `\\bibitem` 的键名"],
 ["参考文献体例"],
 ["`\\begin{thebibliography}{99}` 与 `\\end{thebibliography}` 原样保留",
  "`\\bibitem{...}` 的键名（KW、GNO、GW、MV 等）必须与正文 `\\cite` 一致，一字不改"],
 "依赖全文的 `\\cite` 键；本块是最后一章",
 "无公式、无图、无译注",
 "不译题名；不加注；不重排顺序",
 "交付完整文献表，供 `check` 校验所有 `\\cite` 闭合"),
}

def read_lines():
    with open(SRC, encoding="utf-8") as fh:
        return fh.read().splitlines()

def main():
    lines = read_lines()
    os.makedirs(ORIG, exist_ok=True)
    os.makedirs(FIGS, exist_ok=True)
    plan = []
    problems = []
    for cid, a, b, p1, p2, topic in CHUNKS:
        seg = lines[a-1:b]
        text = "\n".join(seg) + "\n"
        # 健全性：括号与美元符号配平
        for name, op, cl in (("\\[", "\\[", "\\]"), ("$$", "$$", "$$")):
            if text.count(op) != text.count(cl):
                problems.append(f"{cid}: {name} 不配平 {text.count(op)}/{text.count(cl)}")
        nb = len(re.findall(r"\\begin\{", text)); ne = len(re.findall(r"\\end\{", text))
        if nb != ne:
            problems.append(f"{cid}: begin/end 不配对 {nb}/{ne}")
        if text.count("$") % 2:
            problems.append(f"{cid}: $ 数为奇数 {text.count('$')}")
        with open(os.path.join(ORIG, f"{cid}.tex"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        plan.append({"id": cid, "from": p1, "to": p2, "tokens": len(text)//3,
                     "lines": f"{a}-{b}"})
    with open(os.path.join(WORK, "chunks.json"), "w", encoding="utf-8") as fh:
        json.dump(plan, fh, ensure_ascii=False, indent=1)
    # 契约
    cdir = os.path.join(WORK, "contracts")
    os.makedirs(cdir, exist_ok=True)
    for cid, a, b, p1, p2, topic in CHUNKS:
        assert len(CONTRACT[cid]) == 8, cid
        t, asserts, defs, nota, deps, figs, notdo, down = CONTRACT[cid]
        head = " / ".join(x.strip() for x in lines[a-1:b][:2] if x.strip())[:160]
        out = [f"# 译前契约 {cid}（p{p1:03d}–p{p2:03d}；原文行 {a}–{b}）", "",
               "> 用途：开工**之前**把这一块的接口定死，只审这张卡，不审全文。",
               "> 规则：不允许「见原文」；`状态: 已审` 才准动笔。",
               "> 依据：11_资源受限路线_v1.md §2（冻结接口 + 审阅前移的零预算版）。", "",
               f"- 块范围: p{p1:03d}–p{p2:03d}（原文 `src_raw/new22.tex` 第 {a}–{b} 行；已抽出到 `work/orig/{cid}.tex`）",
               f"- 原文开头: {head}",
               f"- 一句话主题: {t}", "- 本块断言清单（可独立检查的结论，一条一行）:"]
        out += [f"  - {x}" for x in asserts]
        out.append("- 关键定义（本块首次出现的概念；必须同步进 work/definitions.tsv）:")
        out += [f"  - {x}" for x in defs]
        out.append("- 记号约定（易混、易漏，尤其是原文默认省略的）:")
        out += [f"  - {x}" for x in nota]
        out.append("- 前提与依赖（上一块给了什么、本块必须接受的假设）:")
        out += [f"  - {x}" for x in deps]
        out.append("- 公式与图清单（编号 → 处理方式：重排/照抄/裁图）:")
        out += [f"  - {x}" for x in figs]
        out.append("- 明确不做的（本块不展开、不引入的概念——防路线漂移）:")
        out += [f"  - {x}" for x in notdo]
        out.append("- 下游接口（下一块需要本块产出什么）:")
        out += [f"  - {x}" for x in down]
        out += ["- 状态: 已审", "- 审阅: lead（主编）2026-12-06", ""]
        with open(os.path.join(cdir, f"{cid}.md"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("\n".join(out))
    # 图：eps -> pdf
    srcfigs = os.path.join(WORK, "src_raw")
    for f in sorted(os.listdir(srcfigs)):
        if f.lower().endswith(".eps"):
            dst = os.path.join(FIGS, f[:-4] + ".pdf")
            if os.path.exists(dst):
                continue
            r = subprocess.run(["epstopdf", f"--outfile={dst}", os.path.join(srcfigs, f)],
                               capture_output=True, text=True)
            if r.returncode != 0:
                problems.append(f"eps 转换失败 {f}: {r.stderr[:200]}")
    print("chunks:", len(plan))
    print("problems:", problems or "无")
    for p in plan:
        print(f"  {p['id']}  p{p['from']:02d}-{p['to']:02d}  lines {p['lines']}  {p['tokens']} tok")

if __name__ == "__main__":
    main()

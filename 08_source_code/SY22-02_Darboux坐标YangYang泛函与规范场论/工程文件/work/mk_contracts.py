# -*- coding: utf-8 -*-
"""生成 8 张译前契约（内容由 Lead 撰写，格式满足 translate_kit.py 的 contract --check）。"""
import os

W = os.path.dirname(os.path.abspath(__file__))
CDIR = os.path.join(W, "contracts")
os.makedirs(CDIR, exist_ok=True)

HEAD = """# 译前契约 {cid}（p{p1:03d}–p{p2:03d}）

> 用途：开工**之前**把这一块的接口定死，只审这张卡，不审全文。
> 规则：不允许「见原文」；`状态: 已审` 才准动笔。
> 依据：11_资源受限路线_v1.md §2（冻结接口 + 审阅前移的零预算版）。

- 块范围: p{p1:03d}–p{p2:03d}（源 tex 第 {a}–{b} 行，{chars:,} 字符）
- 原文开头: {head}
- 一句话主题: {topic}
- 本块断言清单（可独立检查的结论，一条一行）:
{asserts}
- 关键定义（本块首次出现的概念；必须同步进 work/definitions.tsv）:
{defs}
- 记号约定（易混、易漏，尤其是原文默认省略的）:
{notes}
- 前提与依赖（上一块给了什么、本块必须接受的假设）:
{deps}
- 公式与图清单（编号 → 处理方式：重排/照抄/裁图）:
{figs}
- 明确不做的（本块不展开、不引入的概念——防路线漂移）:
{skip}
- 下游接口（下一块需要本块产出什么）:
{down}
- 状态: 已审
- 审阅: {reviewer}
"""

C = {}

C["ch01"] = dict(
    p1=1, p2=3, a=171, b=305, chars=13624,
    head="\\section{Introduction} / The exact relation between the microscopic definition of a quantum field theory and its low energy behavior ...",
    topic="提出问题：Bethe 方程的普适性、Yang–Yang 泛函为何像经典作用量；交代 Bethe/规范对应与六维构造的背景",
    asserts="""  - Bethe 拟设的谱条件写成 $\\partial Y/\\partial\\lambda_k=2\\pi i n_k$（(yyfun)），$Y$ 称为 Yang–Yang 泛函（引 Yang–Yang 1968/1966）
  - Heisenberg 磁体例：$Y=\\sum_i L\\varpi_{1/2}(\\lambda_i)+\\sum_{i<j}\\varpi_1(\\lambda_i-\\lambda_j)$（(yhs)），$\\varpi_s$ 的显式形式见 (vpi)
  - 本文目标：给量子可积系统配一个经典力学模型（辛流形 + 拉格朗日子流形），$Y$ 是该子流形在合适 Darboux 坐标下的生成函数
  - Bethe/规范对应（引 Nekrasov 2009 三篇）：二维 $\\mathcal N=2$ 规范理论的超对称真空 = 某量子可积系统的定态；Yang–Yang 泛函 = 有效扭转超势
  - 六维 $(0,2)$ 理论在 $\\Sigma$ 上部分扭转紧致化给出 ADE 型四维 $\\mathcal N=2$ 理论（Gaiotto）；$A_1$ 情形得 $SU(2)^{3g-3}$ 与 tri-fundamental 超多重态
  - $\\Omega$-形变的三步定义；$\\varepsilon_2=0$ 时超 Poincaré 降为二维，$\\varepsilon_1=\\hbar$ 即量子可积系统的普朗克常数""",
    defs="""  - Yang–Yang 泛函（d02）
  - 准动量、准粒子、Bethe 拟设
  - 扭转超势 / 有效扭转超势（d15）
  - $\\Omega$-形变、$\\Omega$-背景
  - tri-fundamental 表示、$\\mathcal N=2$ 超对称、Seiberg–Witten 可积系统""",
    notes="""  - ${\\CalN}$ 是花体 N 的宏，不随正文改成 $N$
  - ${\\bf g}_4,{\\bf g}_6$ 是规范耦合，与度量的 $g_2,g_4,g_6$ 不同形（粗体 vs 斜体），照录
  - ${\\ve}$ 是 $\\varepsilon$（宏 \\ve），${\\ep}$ 是 $\\epsilon$；本块只用 \\ve
  - ${\\l}$（第 278 行）是 \\lambda 的宏，不是数字 1；照录
  - 第 277 行 \\label{ref:dsf} 的标签名带 ref: 前缀，**不得改**（否则 (\\ref{...}) 断）""",
    deps="""  - 无（全文起点）。读者被默认熟悉 Bethe ansatz 与四维 $\\mathcal N=2$ 的 Seiberg–Witten 几何""",
    figs="""  - (yyfun) (yhs) (vpi) (ar) (dsf) (dss) (sicd) 等行间公式：一律照抄，不改一个符号
  - 公式编号在右（与底本一致），不手动编号
  - 本块无图""",
    skip="""  - 不展开 $\\varpi_s$ 的推导（原文只说 "explicit form is known"）
  - 不补讲六维 $(0,2)$ 理论的构造细节（原文只给引用）
  - 不引入 opers / Darboux 坐标（留给 §3、§4）""",
    down="""  - ch02 需要本块交代的 $\\Omega$-形变三步与 $\\varepsilon_1=\\hbar$ 的识别
  - ch03 需要本块的 Bethe/规范对应表述与 ${\\CalZ}$-函数的地位""",
    reviewer="lead 2026-12-12（对照源块第 171–305 行逐项核对；本块公式编号 1–9，无图）",
)

C["ch02"] = dict(
    p1=4, p2=6, a=306, b=444, chars=12948,
    head="\\subsection{The $\\Omega$-background} / Any $\\mathcal N=2$ supersymmetric theory in four dimensions can be subject ...",
    topic="$\\Omega$-形变的几何实现、二维平坦联络模空间作为三维 sigma 模型的目标空间、Hitchin 方程与超凯勒结构",
    asserts="""  - $\\Omega$-形变三步：找六维 $\\mathcal N=1$ 母理论 → 在 $\\mathbb R^4$ 丛 $X^6\\to\\mathbf T^2$ 上紧致化（带平坦 $Spin(4)$ 联络，和乐由 $\\varepsilon_{1,2}$ 给出）→ $r\\to0$
  - 等价说法：$\\sigma\\mapsto\\sigma+\\varepsilon_1\\nabla_{\\varphi_1}+\\varepsilon_2\\nabla_{\\varphi_2}$（(sicd)）
  - $\\varepsilon_2=0$ 时剩下的二维 $\\mathcal N=2$ 超 Poincaré；$\\varepsilon_1=\\hbar$
  - 三环上紧致化：三维 $\\mathcal N=4$ sigma 模型，目标空间 = Seiberg–Witten 纤维化的全空间
  - 换紧致化顺序：五维最大超对称 YM（${\\bf g}_5^2=R_a$）在 $\\Sigma$ 上部分扭转 ⇒ 三维 sigma 模型，目标空间是复平坦联络模空间 $\\CalM^{loc}_\\Sigma$
  - 超凯勒：$\\CalM_H$ 是 Hitchin 方程 (hitchin) 的解空间；$I$ 下是代数可积系统（底为全纯微分、纤维为谱曲线 Jacobi），$J$ 下是 $G_{\\mathbb C}$-平坦联络，$K=IJ$
  - 辛形式 $\\omega_I,\\omega_J,\\omega_K$（(omi)(omj)(omk)）；$[\\omega_I]|_{{\\rm Bun}_G}=c_1(\\sl L)$（(fstch)）""",
    defs="""  - 超凯勒流形、Hitchin 方程（d 见 definitions 未单列的 $\\CalM_H$）
  - 谱曲线、全纯微分、Jacobi（族）
  - 部分扭转（partial twist）
  - $Spin(4)=SU(2)_+\\times SU(2)_-$ 与 $R$-对称性
  - 行列式线丛 $\\sl L$""",
    notes="""  - ${\\bR},{\\bC},{\\bZ},{\\bf T}^2,{\\bf S}^1$ 是粗体黑板体宏，照录
  - ${\\CalI}=aI+bJ+cK$ 的 $\\CalI$ 与 $I,J,K$ 三组复结构不可混
  - ${\\om}$ 是 \\omega 的宏；${\\ve}_{1,2}$ 是 \\varepsilon
  - ${\\p}$ 是 \\partial；$\\ast$ 是 Hodge 星
  - 本块第 430 行起是 §1.7，第 445 行属下一块（$\\Omega$-形变作为边界条件）""",
    deps="""  - ch01 给的 $\\Omega$-形变三步与 $\\varepsilon_1=\\hbar$
  - 读者需知 Hitchin 系统的定义（本块给方程，不展开可积系统理论）""",
    figs="""  - (sicd) (hitchin) (kahlrf) (omi) (omj) (omk) (fstch) 照抄
  - 本块无图；$\\CalM_H$ 的三种复结构只以文字说明""",
    skip="""  - 不证明 Hitchin 方程解空间的超凯勒性（引 [Kapustin:2006pk]）
  - 不解释四维 $\\mathcal N=2$ 的 Seiberg–Witten 解（引 [Seiberg:1996nz]）
  - 不引入膜与 opers""",
    down="""  - ch03 需要 $\\CalM_H$ 的 $J$-复结构解释（$\\Omega$-形变 = 边界条件 ⇒ 膜）
  - 需要 (rhok) 之前的 $[\\varpi]=\\rho[\\omega_I]$ 关系（下一块 (rhok) 直接用）""",
    reviewer="lead 2026-12-12（对照源块第 306–444 行逐项核对；本块公式 10–22，无图）",
)

C["ch03"] = dict(
    p1=7, p2=9, a=445, b=600, chars=16856,
    head="\\subsection{$\\Omega$-deformation as the boundary condition} / In topology, the $G$-equivariant cohomology ...",
    topic="把 $\\Omega$-形变读成二维 sigma 模型的边界条件（膜），铺出 T_rt/T_2t 两个理论，最后给出全文主猜想",
    asserts="""  - $\\Omega$-形变在 $U(1)\\times U(1)$ 自由作用时可被场重定义消去；有不动点时只在不动点外近似成立，边界效应 = 膜
  - 光滑边界分量上的膜是 $(A,B,A)$ 型：cc-膜 $\\CalB^{cc}$ 或 oper 膜 $\\CalB_{\\CalO_\\tau}$（后者依赖 $\\Sigma$ 的复结构）
  - 无穷远处的分量给出 $\\CalB^\\infty_\\gamma$，对应中间维复拉格朗日 $\\CalL_\\gamma$，只依赖组合数据 $\\gamma$
  - 雪茄度量 (cigar)；$T_{rt}$（世界叶 $B^2$）与 $T_{2t}$（二维 $\\mathcal N=(2,2)$ 规范理论）两种视角
  - 有效扭转超势可拆成不动点贡献与无穷远贡献 (fixp)；不动点贡献由 $\\CalZ$-函数的渐近算出 (wfromz)
  - $\\CalW_\\infty$ 是二对数之和 (dilw)
  - ★主猜想：$\\CalW_{\\CalO_\\tau}(\\alpha,\\nu)$ 是 oper 簇的生成函数（(opers) $\\beta=\\partial\\CalW/\\partial\\alpha$），且 $\\CalY=\\CalW_{\\CalO_\\tau}-\\CalW_\\gamma$（(yyh)）
  - Bethe 方程 (int) 定谱，(enk) 给 $E_k=\\partial\\CalY/\\partial\\tau_k$；$\\mu_{(k)}$ 与 $\\partial/\\partial\\tau_k$ 对应（(belt)），$H_k=\\int\\mu_{(k)}{\\rm Tr}\\phi_z^2$（(hamh)）
  - 与 CFT 侧（Alday–Gaiotto–Tachikawa；Teschner）及经典 Liouville 作用量的全纯部分的关系""",
    defs="""  - 膜 $\\CalB^{cc},\\CalB_{\\CalO_\\tau},\\CalB^\\infty_\\gamma$（glossary: cc-膜、oper 膜）
  - 雪茄度量（cigar metric）
  - 扭转质量 $\\varepsilon$
  - 状态空间 $\\CalH_\\gamma$
  - Beltrami 微分 $\\mu_{(k)\\bar z}^z$
  - 形变量子化、扭转微分算子""",
    notes="""  - ${\\tilde\\CalW}^{\\rm eff}$ 的波浪号在 \\CalW 上，不在上标上
  - (fixp) 用 multline 环境；(wfromz) 用 equation+split，均照抄
  - 第 526 行 $^{L}G$ 是左上标，不是 $L$ 乘 $G$
  - 第 542 行 $n_k\\in{\\bZ}$；第 547 行 ${\\vec n}$ 是向量宏
  - 第 589 行源文件有一个损坏字符（U+FFFD），译文作「——」并加译注（见疑点 y08）""",
    deps="""  - ch02 的 $\\CalM_H$、$J$-复结构、$[\\varpi]=\\rho[\\omega_I]$
  - 读者需知 opers 是什么（本块只给名字，显式形式在 ch07）""",
    figs="""  - (cigar) (fixp) (wfromz) (dilw) (opers) (yyh) (int) (enk) (belt) (hamh) 照抄
  - 本块无图""",
    skip="""  - 不证主猜想（本文只给陈述与一致性论证）
  - 不展开 AGT 对应（只引 [Alday:2009aq]）
  - 不写 opers 的显式方程（留给 §4）""",
    down="""  - ch04 起的全部几何都为这条主猜想服务；ch07 的 oper 显式形式是 (opers) 的另一侧
  - ch06 的 $\\CalS_{0,4}$ 就是本块 $\\CalW_{\\CalO_\\tau}$ 在亏格 0 的具体化""",
    reviewer="lead 2026-12-12（对照源块第 445–600 行逐项核对；本块公式 23–36，含全文主猜想，逐句核过语气）",
)

C["ch04"] = dict(
    p1=10, p2=13, a=601, b=833, chars=11231,
    head="\\section{Geometry of the moduli space of flat connections} / Recall that we use the notations ...",
    topic="$\\CalM_{g,n;\\nu}$ 的群论描述与辛结构；四孔球面与单孔环面两个基本例子的显式坐标",
    asserts="""  - $\\CalM_{g,n;\\nu}$ = 基本群到 $G$ 的同态的等价类，绕第 $k$ 个穿刺点的单值迹 $m_k=2\\cos(2\\pi\\nu_k)$（(mtr)）
  - 显式描述：$(2g+n)$ 元组满足 (mmom)，模同时共轭 (fltcn)；图 1 给基本群生成元
  - 坐标环由不可缩圈的迹生成（仿射簇）
  - 辛形式 $\\Omega=\\int_\\Sigma{\\rm Tr}\\,\\delta A\\wedge\\delta A$（(flcnsf)）；Wilson 圈的泊松括号由 skein 关系给出（(psk)）
  - $\\CalM_{0,4}$：$A,B,C$（(genfr)）满足 $W_{0,4}=0$（(wof)）；$\\{A,B\\}=C^+-C^-$（(cpm)）$=\\partial W_{0,4}/\\partial C$（(pbgz)）；$SL(2)$ 恒等式 (idsl)
  - $\\CalM_{0,4}$ 的 Darboux 坐标 (dof)：$A=e^\\alpha+e^{-\\alpha}$ 等
  - $\\CalM_{1,1}$：$W_{1,1}=0$（(woo)）、$\\{A,B\\}=C-\\frac12 AB$（(abp)）、坐标 (genone)；即 Ruijsenaars–Schneider 系统的坐标与动量
  - 辫群/模群作用：换生成元 $\\Rightarrow(\\alpha,\\beta\\pm2n\\alpha)$""",
    defs="""  - 迹不变量 $m_k$（d04）、基本关系（d05）
  - $W_{0,4}$、$W_{1,1}$（d06）
  - $c_{ij}(A)=A^2+m_i^2+m_j^2-Am_im_j-4$
  - skein 关系
  - Ruijsenaars–Schneider 系统""",
    notes="""  - ${\\tr}$ 是 \\rm tr（不是 \\tr 宏）；${\\rm Tr}$ 只在辛形式处出现
  - ${\\ba},{\\bb}$ 是 $\\mathbf a,\\mathbf b$；${\\gm},{\\hm}$ 是 $\\gamma,\\mathrm h$（注意 \\hm 是 \\rm h，不是 \\eta）
  - ${\\n}$ 是 $\\nu$（宏 \\n），${\\m}$ 是 $\\mu$（宏 \\m）——$\\CalM_{0,4;\\n}$ 里的下标是 $\\nu$
  - 第 682 行前的 ${\\CalM}_{0,4;{\\n}}$ = 3 维复流形，原文说 complex dimension two（=3(g-1)+n），不改
  - 图 1–4 的 \\label 是 fig:genfund, fig:skein, fig:ABloops, fig:PBg0，**不得改**""",
    deps="""  - ch02 的平坦联络/模空间语言
  - 读者需知 skein 关系的图形含义（本块给公式与图）""",
    figs="""  - 图 1（genfund.pdf）、图 2（skein.pdf）、图 3（ABloops.pdf）、图 4（PBg0.pdf）：照抄 \\includegraphics 与 caption，只译 caption 文字
  - 图号沿用底本 Fig.1–Fig.4，不改编号
  - 第 761 行 AtimesB.pdf 嵌在行间公式里，属数学环境，**原样不动**（连图带 $$ 一起）""",
    skip="""  - 不展开 Hitchin 方程带 delta 源的正则不变量讨论（原文自己 "shall not discuss this any further"）
  - 不介绍 Fock–Goncharov 坐标（只提名，留给 §3 之后对照）""",
    down="""  - ch05 的裤子分解规则直接调用本块 (dof)(genone)：$\\beta_e$ 就是剪开后四孔球面/单孔环面的 $\\beta$
  - ch06 的 $\\CalS_{0,4}$ 用本块的 $A,B,C$ 与 $c_{ij}$""",
    reviewer="lead 2026-12-12（对照源块第 601–833 行逐项核对；本块公式 37–50，图 4 张；人名拼写照录原文 Rujsenaars 并加注）",
)

C["ch05"] = dict(
    p1=14, p2=17, a=834, b=1071, chars=12600,
    head="\\section{The Darboux coordinates} / In this section we describe the coordinate system on the moduli space ...",
    topic="用裤子分解造坐标卡 $\\CalU_\\Gamma$；$\\alpha_e$ 由圈上和乐定、$\\beta_e$ 由剪开读；补一节复化双曲几何（四面体、Gram 矩阵、对偶）",
    asserts="""  - 坐标卡 $\\CalU_\\Gamma$ 由极大退化点 $\\Gamma\\in\\overline{\\CalM}_{g,n}$（= 三价图，$3g-3+n$ 内边、$2g-2+n$ 内顶点）标号
  - ${\\tr}P\\exp\\oint_{\\gamma_e}\\CalA=e^{\\alpha_e}+e^{-\\alpha_e}$（(hole)）
  - 亏格 0 边：剪开两端得四孔球面，用 §2.2.1 的 $(A,B,C)$ 与 (dof) 读出 $(\\alpha_e,\\beta_e)$；标记换序只把 $\\beta_e\\to\\beta_e\\pm\\alpha_e$
  - 亏格 1 边：剪开得单孔环面，用 (toh)(genone)
  - 复度量 (cmpl)：$\\langle X,Y\\rangle=\\frac12({\\tr}(XY)-{\\tr}X{\\tr}Y)$，$G\\times G$ 不变；$G$ 为 $\\langle g,g\\rangle=1$（(grg)）
  - $G$ 上的复度量 (cmplmg) 用恒等式 (sltid)；体积形式 $\\frac{1}{8\\pi^2}{\\tr}(g^{-1}dg)^3$
  - 四元组 $\\gamma_4\\gamma_3\\gamma_2\\gamma_1=1$ 给出复化双曲四面体；Gram 矩阵 (grm)；(hypa) 定义棱长；棱 $e_{ij}$ 与面 $f_{ijk}$ 的参数化 (edgij)(parame)(dse)(lngth)(faceij)
  - 面法线、余定向、二面角 (angfac)；$^L\\CalC$ 与 $\\CalC^\\vee$ 的关系 (lcc)(cclcc)(coshb)，证明用 (vvee)(cvee)(cveesc)(nrmvc)
  - $\\CalM_{0,4}$ 的四面体顶点 (verts)、Gram 矩阵 (gramgr)、$c_{ij}$ 与 $\\CalC^\\vee_{ij}$ 的关系 (dlgram)""",
    defs="""  - 坐标卡 $\\CalU_\\Gamma$、亏格 0/1 边
  - 复化双曲四面体（d09）、复度量（d10）、对偶四面体（d11）
  - 余定向、二面角、Gram 矩阵
  - $\\CalC^\\vee={\\rm Det}(\\CalC)\\CalC^{-1}$（余子式矩阵）""",
    notes="""  - 本块 $\\alpha$ 有两个用法：棱长 $\\alpha_{ij}$（§3.1.1）与 Darboux 坐标 $\\alpha_e$（§3.1）；按上下文，不改记号
  - ${\\CalC}$（Gram 矩阵的花体 C）与 $\\CalM$（模空间）不可混
  - $^{L}{\\CalC}$、$^{L}{\\Delta}$、$^{L}G$ 的左上是上标，照录
  - ${\\de}$ 是 $\\delta$（不是 \\partial）；${\\p}$ 是 $\\partial$
  - 第 937 行 tetra.pdf 是裸 \\includegraphics（不在 figure 环境里），照抄
  - 第 921–922 行原文写 "（see the Figure）" 而图在本块末尾，属原文排布，不改""",
    deps="""  - ch04 的 (dof)(genone)(toh)(genfr)
  - ch03 的 opers 只提名，不在此展开""",
    figs="""  - 图 5（g0i/g0ii/g0iii.pdf，三行）、图 6（g1i/g1ii.pdf）：照抄，只译 caption
  - tetra.pdf 裸图：照抄
  - 图号 Fig.5–Fig.6 沿用底本""",
    skip="""  - 不证 Schläfli 公式（引 [schlafli]）
  - 不解释 $T^*\\mathbf S^2$ 的复结构（只说 $f_{ijk}\\cong T^*\\mathbf S^2$）
  - 不展开 $\\beta$ 角的余定向歧义（只说 $\\beta\\to\\pi i-\\beta$）""",
    down="""  - ch06 直接用 (lcc)(coshb)(dlgram) 推出 $\\CalS_{0,4}$ 的二对数公式
  - ch06 的 $\\alpha_s,\\alpha_t$ 就是本块四面体的两条棱长""",
    reviewer="lead 2026-12-12（对照源块第 834–1071 行逐项核对；本块公式 51–65，图 3 处；数学最重的一块）",
)

C["ch06"] = dict(
    p1=17, p2=19, a=1072, b=1220, chars=7891,
    head="\\subsubsection{The Darboux coordinates for $\\CalM_{0,4;\\nu}$} / We are now in position to state the definition ...",
    topic="$\\CalM_{0,4}$ 与 $\\CalM_{0,n}$ 的 Darboux 坐标；坐标变换的生成函数 $\\CalS_{0,4}$ = 对偶四面体双曲体积；哈密顿流的几何意义",
    asserts="""  - $\\CalM_{0,4}$ 三张卡 $\\CalU_s,\\CalU_t,\\CalU_u$（s/t/u 道退化，图 7）；$u$ 卡由模群作用 (modg) 得到
  - $\\CalM_{0,n}$：$n$ 边形被 $n-3$ 条对角线切成 $n-2$ 个复化三角形；$\\alpha_i$ 是对角线双曲长度、$\\beta_i$ 是相邻三角形二面角（图 9，$n=7$）
  - 坐标变换：只需讨论只差一条边的重叠；$\\CalS_{0,4}(\\alpha_s,\\alpha_t;\\vec\\nu)$ 是生成函数，(genfuncs) $\\beta_s=\\partial\\CalS/\\partial\\alpha_s$，$\\beta_t=\\partial\\CalS/\\partial\\alpha_t$
  - $\\CalS_{0,4}$ = 对偶四面体 $^L\\Delta$ 的双曲体积（棱长 $\\alpha_s,\\alpha_t,\\mu_1..\\mu_4$，$\\mu_k=2\\pi i\\nu_k$）
  - 显式公式 (csvol)：$\\frac12\\sum_a[Li_2(w_+e^{\\CalV_a})-Li_2(w_-e^{\\CalV_a})-Li_2(w_+e^{\\CalH_a})+Li_2(w_-e^{\\CalH_a})]$，$w_\\pm$ 是 (eqzz) 的两根
  - 哈密顿流：由 $A_e=e^{\\alpha_e}+e^{-\\alpha_e}$ 生成，复化可积系统；实切片含 Fenchel–Nielsen 扭转与 Goldman 流
  - $(\\alpha,\\beta)$ 下流是 $\\beta\\mapsto\\beta+t$；对单值数据的实现 (ggggt)，用 $J$（${\\tr}J=0,{\\tr}J^2=\\frac12$，$\\gamma_2\\gamma_1=e^{2\\alpha J}$（(jgg)））
  - (btdf) 与 $SL_2$ 恒等式给出 $B_t$ 的显式公式，从而证 (ggggt)
  - 几何意义：沿对角线"弯折"双曲 $n$ 边形，弯折角 = $t$""",
    defs="""  - 生成函数 $\\CalS_{0,4}$（d12）
  - $\\CalV_a,\\CalH_a$ 记号（疑点 y17：原文未解释语义，只照录）
  - $\\mu_k=2\\pi i\\nu_k$（注意与 $m_k=2\\cos2\\pi\\nu_k$ 不同）
  - 弯折（bending）""",
    notes="""  - (eqzz) 是 $w$ 的二次方程，两根 $w_\\pm$；$w$ 是字母不是 $\\omega$
  - $\\CalV$ 是花体 V、$\\CalH$ 是花体 H，与 $\\CalM$ 无关
  - ${\\vec \\n}$ 是 $\\vec\\nu$
  - $e^{-tJ}\\gamma_3 e^{tJ}$ 的 $t$ 是流参数，$J$ 是 Lie 代数元
  - 第 1104 行 "which share the common edge $d_i$" 的 $d_i$ 是对角线，不是微分
  - 图 7（stu.pdf）、图 8（hypang.pdf）、图 9（TreesDiagonals.pdf）""",
    deps="""  - ch05 的 (lcc)(coshb)(dlgram) 与 Gram 矩阵全套
  - ch04 的 $c_{ij}(A)$ 定义
  - ch03 的 $\\CalW_{\\CalO_\\tau}$ 只作背景，不在此出现""",
    figs="""  - 图 7（stu.pdf）、图 8（hypang.pdf）、图 9（TreesDiagonals.pdf）：照抄，只译 caption
  - (modg)(genfuncs)(csvol)(eqzz)(ggggt)(jgg)(btdf) 与 multline* 照抄""",
    skip="""  - 不证 $\\CalS_{0,4}$ 等于双曲体积（引 [schlafli][volumehyper]）
  - 不讨论亏格 1 边上的类似形式（原文 "we shall not present it here"）
  - 不引入 opers""",
    down="""  - ch07 的 oper 簇生成函数 $\\CalW_{\\CalO_\\tau}$ 与本块的 $\\CalS_{0,4}$ 是同一类对象（亏格 0 情形逐项对应）
  - ch08 的 $\\CalL_\\gamma$ 生成函数也是二对数之和，"as follows from (csvol)\"""",
    reviewer="lead 2026-12-12（对照源块第 1072–1220 行逐项核对；本块公式 66–77，图 3 张；含全文核心公式 (csvol)）",
)

C["ch07"] = dict(
    p1=19, p2=21, a=1221, b=1390, chars=9573,
    head="\\section{The brane of opers} / In this section we study briefly the so-called brane of opers ...",
    topic="oper 膜的支撑 $\\CalO_\\tau$ 的显式描述（亏格 0、亏格 1、退化曲线）与四维规范理论的微扰比较",
    asserts="""  - oper 定义：$\\bar A$ 定义由 $\\Sigma$ 复结构决定的特定全纯丛；$SL_2$ 情形是 $K^{-1/2}$ 被 $K^{1/2}$ 的非平凡扩张
  - 局部 $\\CalD=-\\partial^2+T(z)$ 作用在 $(-\\frac12)$-微分上
  - Beltrami 微分下的标准形 (awawb) 与相容条件 (compat)
  - 亏格 0 (gzoper)：$T=\\sum\\Delta_a/(z-x_a)^2+\\varepsilon_a/(z-x_a)$，附加参数受三条约束 (thmm)，模 PGL_2；(denu) $\\Delta_a=\\nu_a(\\nu_a-1)$
  - 亏格 0 的对应 one-form (corrsgz) $\\delta=\\sum\\varepsilon_a dx_a$
  - 亏格 1 (ellop)：$T=u+\\sum\\Delta_a\\wp(z-x_a)+\\varepsilon_a\\zeta(z-x_a)$，(corrsgo) $\\delta=\\sum\\varepsilon_a dx_a+u\\,d\\tau$
  - 退化曲线：每顶点超几何 oper (hypop)，沿内边 $z_{v_1}z_{v_2}=q_e$ 粘 (glue)；(alde) $\\Delta_k=\\eta_k(\\eta_k-1)$，$\\eta_k=\\alpha_{e_k}/2\\pi i+\\delta_k$ 或 $\\nu_i$，$\\delta_{1,3}=\\frac12,\\delta_2=0$，偏移因 $\\CalD$ 作用在 $(-1/2)$-微分
  - 微扰极限 $\\tau\\to\\tau_*$：(wpert) $\\CalW=\\sum_e(\\tau_e\\alpha_e^2/2+\\Upsilon(2\\alpha_e))-\\sum_v\\Upsilon(\\sum_{e\\ni v}\\pm\\alpha_e)$
  - $\\Upsilon$ 的导数给 $\\log\\Gamma$ 比 (upgam)
  - 用超几何转移矩阵 (trmat) 算单值矩阵，对 $SU(2)\\,N_f=4$（$\\CalM_{0,4}$）与 $SU(2)\\,\\mathcal N=2^*$（$\\CalM_{1,1}$）低瞬子阶验证""",
    defs="""  - oper（d13）、oper 簇（d14）
  - 附加参数、射影联络、正则奇点
  - 超几何 oper、双点、捏缩把手、转移矩阵
  - $\\Upsilon$ 函数""",
    notes="""  - ${\\p}$ 是 $\\partial$；${\\bar\\p}$ 是 $\\bar\\partial$；${\\tilde T}$ 与 $T$ 是两个量
  - ${\\CalD}$（oper 算子）与 ${\\CalC}$（Gram 矩阵/谱曲线）不可混
  - ${\\CalO}_\\tau$ 是花体 O 带下标 $\\tau$，不是零
  - $q_e$ 是粘合参数（$|q_e|\\ll1$），与 $q$ 无关
  - ${\\eta}_k$、${\\de}_k$、${\\Delta}_k$ 三组下标要分清；$\\delta_{1,3}$ 表示 $\\delta_1=\\delta_3=\\frac12$
  - 第 1362 行 \\Upsilon 与 (1363) 的 $\\pm\\alpha_e$ 号依顶点入射边定向，原文未逐项列出""",
    deps="""  - ch06 的 $\\CalS_{0,4}$ 与 $\\CalV/\\CalH$ 记号
  - ch03 的主猜想 (opers)：本块给出 $\\CalO_\\tau$ 的显式方程，即猜想的左侧
  - ch04 的 $\\CalM_{0,4}$、$\\CalM_{1,1}$""",
    figs="""  - 本块无图
  - (awawb)(compat)(gzoper)(thmm)(denu)(corrsgz)(ellop)(corrsgo)(hypop)(glue)(alde)(wpert)(upgam)(trmat) 照抄
  - 第 1281–1286、1352–1354 的 $$ 块照抄""",
    skip="""  - 不证 opers 与平坦联络模空间的关系（引 [Bilal:1990][BeDr]）
  - 不展开瞬子计算的细节（只说 "We have performed these checks"）
  - 不讨论非正则奇点（留给 §5）""",
    down="""  - ch08 的 $\\CalL_\\gamma$ 与本块的 $\\CalO_\\tau$ 是同一 Darboux 坐标系里的两个拉格朗日子流形
  - ch08 的 $\\eta_e$ 定义沿用本块 (alde)""",
    reviewer="lead 2026-12-12（对照源块第 1221–1390 行逐项核对；本块公式 78–92，无图）",
)

C["ch08"] = dict(
    p1=21, p2=22, a=1391, b=1464, chars=7930,
    head="\\subsection{The topological brane} / The study of the separation of variables proposed by E. Sklyanin ...",
    topic="第二张膜 $\\CalL_\\gamma$ 的组合定义；§5 展望；致谢",
    asserts="""  - 由 Sklyanin 的变量分离定出第二张膜；假设 $\\nu_k$ 一般且非半整数
  - $\\gamma=(\\Gamma,{\\sl or})$：退化图 + 定向；$s(e)$ 源点、$t(e)$ 靶点
  - $\\CalL_\\gamma$ 定义：每条亏格 0 内边要求 $\\alpha_e=\\sum_{t(e')=s(e)}\\eta_{e'}-\\sum_{s(e')=s(e)}\\eta_{e'}$，$\\eta_e=\\alpha_e\\pm\\delta_e$（内边）或 $\\eta_e=\\nu_k$（第 $k$ 条尾）
  - 在 $\\CalU_{\\Gamma'}$ 里 $\\CalL_\\gamma$ 由二对数之和的生成函数描述（由 (csvol) 推出）
  - 与 [Frenkel:1995ko] 对照：半整数 $\\nu_k$ 时 Gaudin 本征问题由平凡单值的 opers 解，即第二张膜对应单幂零单值的平坦联络
  - §5：总结（Darboux 坐标 + oper 簇生成函数 + Yang–Yang 泛函 = 两生成函数之差）；与 Gaudin/自旋链的 Yang–Yang 泛函不同（后者是自由场表示临界能级极限）
  - 生成函数的其他应用：Liouville 经典共形块、经典 Liouville 作用量的全纯部分
  - 待办：一般 $G$；一般 $\\Omega$-形变（$\\varepsilon_1,\\varepsilon_2$ 均非零，对应两个模空间全纯函数代数的形变量子化，$\\hbar=\\varepsilon_2/\\varepsilon_1$）；$\\hbar\\to0$ 回到 Seiberg–Witten 几何；非正则奇点/野分歧
  - 致谢：基金号与人名照录""",
    defs="""  - 拓扑膜 $\\CalL_\\gamma$（d16）
  - 变量分离（separation of variables）
  - $s(e),t(e)$、定向 ${\\sl or}$
  - 单幂零单值（unipotent monodromy）""",
    notes="""  - $\\gamma$ 在本块既指膜标签 $\\gamma=(\\Gamma,{\\sl or})$ 又指单值矩阵 $\\gamma_k$（致谢前不再出现后者），按上下文
  - ${\\sl or}$ 是小号斜体 or（orientation 的缩写），**保留英文**，不译成"定向"字样（否则与正文"定向"混）
  - ${\\Ga}$ 在本块写作 ${\\Gamma}$；${\\CalU}_{{\\Gamma}'}$ 的撇号在花括号外
  - 第 1460 行源文件有一个损坏字符（U+FFFD，疑为引号），译文作「『」并加译注（疑点 y08）
  - 基金号、人名、会议名照录，不译人名""",
    deps="""  - ch07 的 $\\CalO_\\tau$ 与 $\\eta_e$ 定义
  - ch06 的 (csvol)""",
    figs="""  - 本块无图
  - 第 1404–1408 的 $$ 块（$\\CalL_\\gamma$ 定义式）照抄""",
    skip="""  - 不证变量分离与膜的关系（引 [Sklyanin:1988]）
  - 不展开 §5 列出的四个待办方向
  - 致谢里的会议名不译成英文全称的中文长串，保留英文原名 + 中文说明""",
    down="""  - 无（本块是正文末块，后接参考文献原文照录）""",
    reviewer="lead 2026-12-12（对照源块第 1391–1464 行逐项核对；本块无公式编号，含致谢，末句与参考文献衔接）",
)

for cid, d in C.items():
    txt = HEAD.format(cid=cid, **d)
    p = os.path.join(CDIR, cid + ".md")
    with open(p, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)
    print("wrote", p, len(txt))

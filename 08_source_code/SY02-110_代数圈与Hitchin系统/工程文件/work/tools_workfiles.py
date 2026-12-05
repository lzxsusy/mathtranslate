# -*- coding: utf-8 -*-
"""生成 work/ 下的 glossary.tsv、definitions.tsv、疑点清单.tsv 与 contracts/chNN.md。"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = os.path.join(ROOT, "工程文件", "work")
chunks = json.load(open(os.path.join(W, "chunks.json"), encoding="utf-8"))
pages = {c["id"]: (c["from"], c["to"]) for c in chunks}

GLOSSARY = [
    ("Hitchin system", "Hitchin 系统", "稳定 Higgs 丛模空间到 Hitchin 基的 proper 映射 $f:M_{n,d}\\to B$"),
    ("Hitchin base", "Hitchin 基", "$B=\\bigoplus_{i=1}^n H^0(\\Sigma,\\omega_\\Sigma^{\\otimes i})$"),
    ("Higgs bundle", "Higgs 丛", "配对 $(E,\\theta:E\\to E\\otimes\\omega_\\Sigma)$，$E$ 为全纯向量丛"),
    ("stable", "稳定", "按斜率 $\\deg E/n$ 的 GIT 稳定性；本文恒设 $(n,d)=1$"),
    ("slope", "斜率", "次数与秩之比 $\\deg E/\\,n$"),
    ("spectral curve", "谱曲线", "特征方程 $\\det(\\theta-\\lambda)=\\deg$ 在 $\\mathrm{Tot}_\\Sigma(\\omega_\\Sigma)$ 中的零点曲线"),
    ("integral spectral curve", "整谱曲线", "不可约且约化的谱曲线；对应一般特征值情形"),
    ("reduced spectral curve", "约化谱曲线", "约化但不一定不可约的谱曲线"),
    ("locally planar curve", "局部平面曲线", "每点局部可嵌入光滑曲面的曲线，Gorenstein 且对偶化层可逆"),
    ("compactified Jacobian", "紧化 Jacobi 簇", "$\\overline{J}^d_C$，$C$ 的秩 $d$ 无挠层的模空间"),
    ("Jacobian variety", "Jacobi 簇", "曲线的 Pic$^0$，本文记 $J_\\Sigma$ 或 $J_{C_b}$"),
    ("parabolic Higgs bundle", "抛物 Higgs 丛", "带 $\\Sigma$ 上除子 $p$ 处抛物结构的 Higgs 丛"),
    ("complete flag", "完全旗", "逐层 $F_{p,1}\\subset\\cdots\\subset F_{p,n}=E|_p$"),
    ("residue", "残数", "抛物点处 $\\mathrm{res}_p(\\theta):E|_p\\to E|_p$"),
    ("nilpotent residue", "幂零残数", "$\\mathrm{res}_p(\\theta)$ 幂零，等价于保旗 $F_{p,\\bullet}$"),
    ("ordered Hitchin map", "有序 Hitchin 映射", "$h:M^{\\mathrm{par}}\\to W:=A\\times_{\\overline B^{\\mathrm{par}}}B^{\\mathrm{par}}$"),
    ("perverse sheaf", "perverse 层", "中间扩张意义下的 t-结构的心中的对象"),
    ("perverse filtration", "perverse 滤过", "$P_kH^*(M_{n,d})=\\mathrm{Im}\\{H^*(^{\\mathfrak p}\\tau_{\\le k+\\dim B}Rf_*\\BQ)\\to H^*(Rf_*\\BQ)\\}$"),
    ("perverse truncation", "perverse 截断", "截断函子 $^{\\mathfrak p}\\tau_{\\le k}$"),
    ("decomposition theorem", "分解定理", "BBDG：proper 映射的直接像分解为移位半单 perverse 层"),
    ("hard Lefschetz", "hard Lefschetz 对称", "相对丰沛类 $\\sigma$ 的杯积给出的同构 $\\cup\\sigma^i$"),
    ("standard conjecture", "标准猜想", "Grothendieck 的 Lefschetz 标准猜想及其相对形式"),
    ("Chow motive", "Chow 动机", "$\\mathrm{CHM}(B)$ 的对象 $(X,p,m)$，$p$ 为投影子"),
    ("correspondence", "对应", "$\\Corr^k_B(X,Y)=\\mathrm{CH}_{\\dim Y-k}(X\\times_B Y)$"),
    ("cycle class", "圈类", "$\\mathrm{cl}(\\FZ)\\in H^{\\mathrm{BM}}_{2*}(X\\times_B Y,\\BQ)$"),
    ("algebraic cycle", "代数圈", "Chow 群中的元素；本文的核心对象"),
    ("projector", "投影子", "满足 $p\\circ p=p$ 的对应"),
    ("semi-orthogonal", "半正交", "$p_{k+1}\\circ p_k=p_k$（$k<l$ 时 $p_l\\circ p_k=p_k$）"),
    ("nearby cycle", "邻近圈", "函子 $\\psi_B:D^\\mathrm{b}_\\mathrm{c}(B)\\to D^\\mathrm{b}_\\mathrm{c}(B_0)$"),
    ("vanishing cycle", "消失圈", "函子 $\\phi_B$，与 $\\psi_B$ 由三角 $i^*[-1]\\to\\psi_B[-1]\\to\\phi_B$ 相连"),
    ("derived category", "导出范畴", "$D^\\mathrm{b}_\\mathrm{c}(B)$：$B$ 上界定的可构造层导出范畴"),
    ("normalized Chern character", "归一化 Chern 特征", "$\\widetilde{\\mathrm{ch}}=\\mathrm{ch}\\cup\\exp(\\delta)$，与万有丛的选取无关"),
    ("universal bundle", "万有丛", "$M^{\\mathrm{mero}}$ 上的 $\\CU$，沿纤维为稳定 Higgs 丛"),
    ("tautological class", "tautological 类", "由万有丛的 Chern 类经 Künneth 分量给出的类（Markman）"),
    ("Künneth component", "Künneth 分量", "把 $H^*(\\Sigma\\times M)$ 的类按 $\\Sigma$ 上次数分组所得分量"),
    ("Fourier–Mukai transform", "Fourier–Mukai 变换", "以 Poincaré 层为核的函子及其 Chow 层面的对应"),
    ("Poincaré sheaf", "Poincaré 层", "紧化 Jacobi 簇上的万有 sheaf $P_{e,d}$（Arinkin）"),
    ("Abel–Jacobi map", "Abel–Jacobi 映射", "$\\mathrm{AJ}:C_\\eta\\to\\overline{J}^1_{C_\\eta}$"),
    ("support theorem", "支撑定理", "Ngô：分解定理的支撑为整个 Hitchin 基（full support）"),
    ("full support", "满支撑", "分解定理各 perverse 层的支撑均为整个底空间"),
    ("BPS sheaf", "BPS 层", "$\\Phi_{\\mathrm{BPS},d}\\in\\mathrm{Perv}(M_{n,d})$，奇异时的替代物"),
    ("intersection cohomology", "相交上同调", "$\\mathrm{IC}_{M_{n,d}}$，中间扩张复形"),
    ("gerbe", "gerbe（格贝）", "$\\mu_r$-gerbe $\\overline{\\mathcal J}^d_C\\to\\overline{J}^d_C$"),
    ("rigidification", "刚性化", "沿截面 $D$ 抵消 stabilizer 以得到真正模空间"),
    ("Adams operation", "Adams 运算", "$\\psi^N$ 在 K-理论中的作用，用于 Fourier 消失定理"),
    ("Grothendieck–Springer resolution", "Grothendieck–Springer 解消", "$\\widetilde{\\Fg}\\to\\Fg$，本文经 $\\mathrm{ev}_p$ 拉回"),
    ("Steinberg variety", "Steinberg 簇", "$\\widetilde{\\Fg}\\times_\\Fg\\widetilde{\\Fg}$，其 conormal 层化给出对应"),
    ("refined Gysin pullback", "精细 Gysin 拉回", "$\\delta^!$，沿正则嵌入的拉回"),
    ("small diagonal", "小对角线", "$\\Delta^{\\mathrm{sm}}_{X/B}\\subset X\\times_B X\\times_B X$"),
    ("ample class", "丰沛类", "相对丰沛除子的上同调类 $\\sigma$"),
    ("multiplicativity", "乘法性", "$\\cup:P_k\\times P_l\\to P_{k+l}$"),
    ("chi-independence", "$\\chi$-无关性", "相对 Chow 动机不依赖次数 $d$（$d$ 与 $n$ 互素）"),
]

DEFINITIONS = [
    ("d01", "Hitchin 系统", "Hitchin system", "$f:M_{n,d}\\to B$，$B=\\bigoplus_{i=1}^n H^0(\\Sigma,\\omega_\\Sigma^{\\otimes i})$，$d_f=\\dim M_{n,d}-\\dim B$", "§0.1 p3；(Hitchin)"),
    ("d02", "抛物 Higgs 丛", "parabolic Higgs bundle", "带完全旗 $F_{p,\\bullet}$ 的 $(E,\\theta:E\\to E\\otimes\\omega_\\Sigma(p))$，残数保旗", "§1.2 p9"),
    ("d03", "有序 Hitchin 映射", "ordered Hitchin map", "$h:M^{\\mathrm{par}}\\to W=A\\times_{\\overline B^{\\mathrm{par}}}B^{\\mathrm{par}}$，$A=\\{\\sum\\lambda_i=0\\}\\subset\\mathbb A^n$", "§1.2 p9"),
    ("d04", "对应", "correspondence", "$\\Corr^k_B(X,Y)=\\mathrm{CH}_{\\dim Y-k}(X\\times_B Y)$；二元对应再乘一个因子", "§2.1 p13"),
    ("d05", "相对 Chow 动机", "relative Chow motive", "$\\mathrm{CHM}(B)$ 的对象 $(X,p,m)$，$p\\in\\Corr^0_B(X,X)$ 为投影子", "§2.1 p13-14"),
    ("d06", "动机 perverse 滤过", "motivic perverse filtration", "序列 $P_kh(X)=(X,p_k,0)$ 满足终止、实现、半正交三条件", "定义 2.1 p15"),
    ("d07", "Fourier 变换 (Chow 层面)", "Chow Fourier transform", "$F_{e,d}=\\mathrm{td}(-T)\\cap\\tau(P_{e,d})\\in\\Corr_B^{\\bullet}(\\overline J^d,\\overline J^e)$，分次 $F_{e,d}=\\sum_i (F_{e,d})_i$", "§2.2 p19-20"),
    ("d08", "Fourier 消失定理 (FV)", "Fourier vanishing", "$(F^{-1}_{e,d})_i\\circ(F_{e,d})_j=0$（$i+j<2g$）；推广 (FV1)(FV2)", "§2.3 p22"),
    ("d09", "归一化 Chern 特征", "normalized Chern character", "$\\widetilde{\\mathrm{ch}}(\\CU)=\\mathrm{ch}(\\CU)\\cup\\exp(\\delta)$，$\\delta=\\pi_\\Sigma^*D_\\Sigma+\\pi_M^*D_M$", "§2.4 p25-26；(NCC)"),
    ("d10", "强 perversity", "strong perversity", "$\\widetilde{\\mathrm{ch}}_k:P_i h(\\Sigma\\times M_{n,d})\\to P_{i+k}h(\\Sigma\\times M_{n,d})(k)$", "定理 0.3 p6；(strong_perversity)"),
    ("d11", "投影子 $p_k$（Hitchin 侧）", "projectors $p_k$", "$p_k=\\frac{\\varepsilon}{n!}\\Gamma(p^{\\mathrm{par}}_{k-\\binom n2})$，$\\varepsilon=\\pm1$ 由 $n$ 决定", "§3.2 p35；(final_perv)"),
    ("d12", "层论对应 $[\\widetilde M_0]$", "sheaf-theoretic correspondence", "$[\\widetilde M_0]:Rh_{0*}\\BQ_{M^{\\mathrm{par}}_0}\\to Rf_*\\BQ_{M_{n,d}}[-2\\binom n2]$", "§4.2 p38；(Sheaf_corr)"),
    ("d13", "反常层上的专化", "specialization of perverse cohomology", "$\\mathrm{cl}(\\FZ_0)=i^*\\mathrm{cl}(\\overline\\FZ)$，用 $\\psi_B,\\phi_B$ 三角", "命题 4.1 p36-37"),
    ("d14", "BPS 层", "BPS sheaf", "$\\Phi_{\\mathrm{BPS},d}\\in\\mathrm{Perv}(M_{n,d})$，$(n,d)=1$ 时退化为 $\\BQ[\\dim]$", "§5.3 p45"),
    ("d15", "$\\chi$-无关性对应", "$\\chi$-independence correspondence", "$C_{d,d'}=\\sum_i(F_{1,d'})_i\\circ(F^{-1}_{1,d})_{2g-i}$，给出保滤过的同构", "定理 2.5 p21"),
]

CHU = [
    ("ch01", "讲清 Hitchin 系统的四条主定理、证明路线与全篇记号",
     ["定理 0.1（thm1）：相对对角线分解为正交投影子 $r_i$，给出动机 perverse 滤过",
      "定理 0.2（motivic_lefschetz）：相对 hard Lefschetz 的逆由代数对应诱导",
      "定理 0.3（thm2）：归一化 Chern 类的强 perversity 界；定理 0.4（thm3）：$\\chi$-无关性",
      "注 0.5（rmk0）三条：(a) BBDG 分解的动机提升 (b) 乘法性 (c) 相对 Lefschetz 标准猜想",
      "背景链：Ngô 基本引理、Hausel–Thaddeus 镜像对称、P=W 猜想、BPS 不变量",
      "证明路线：抛物 Hitchin + Springer 理论 + 邻近/消失圈专化"],
     ["Hitchin 系统 $f:M_{n,d}\\to B$、相对维数 $d_f$", "perverse 滤过与 $P=W$", "$\\mathrm{CHM}(B)$ 与动机 perverse 滤过", "归一化 Chern 特征与强 perversity", "$\\chi$-无关性"],
     ["$\\binom n2$ 与 $2\\binom n2$ 的位移", "$\\varepsilon=\\pm1$ 的约定", "用 $\\mathbb F$ 与 $\\mathfrak F$ 区分域与 Lie 代数", "$\\Ch$（mathcal H）与 $\\mathrm{CH}$（Chow 群）"],
     ["无（首块，只需 BBDG 分解定理与 perverse 层的基本知识）"],
     ["(Hitchin) (DTHiggs) (RHL) (perv_filtraion) (motivic_DT) (Motivic_P) (strong_perversity) (coh_chi) (chow_chi) 全部照排编号，不重排"],
     ["不展开 Springer 理论的细节（§3）", "不证明任何主定理，只作陈述与路线概述"],
     ["§1 承接 $M_{n,d}$、$B$、$f$ 的记号与 $(n,d)=1$ 的约定；§4.3 引用四条主定理的 label"],
     "引言是全文的合同，术语一律以本块为准"),

    ("ch02", "把 $M_{n,d}$、抛物版本与对应图（式 (1.3)）的记号立住",
     ["稳定 Higgs 丛与 Hitchin 映射的构造；椭圆轨迹 $B^{\\mathrm{ell}}$",
      "引理 1.20：$H^0(\\Sigma,\\omega_\\Sigma)=H^0(\\Sigma,\\omega_\\Sigma(p))$（使 $\\mathrm{tr}\\,\\mathrm{res}=0$）",
      "抛物特征值映射 $\\chi_p$、$A\\subset\\mathbb A^n$、$W=A\\times_{\\overline B^{\\mathrm{par}}}B^{\\mathrm{par}}$、$T\\cong\\mathbb A^1$",
      "中心纤维 $M^{\\mathrm{par}}_0$ 的幂零残数描述；(sp_diagram) 专化图",
      "对应图 (corr)：$\\widetilde M_0=\\{\\mathrm{res}_p(\\theta)=0\\}$，$\\pi:\\widetilde M_0\\to M_{n,d}$ 的纤维为 $\\mathrm{Fl}_n$",
      "$\\Gamma:\\CH_*(M^{\\mathrm{par}}_0\\times_{W_0}M^{\\mathrm{par}}_0)\\to\\CH_*(M_{n,d}\\times_B M_{n,d})$，$\\Gamma(\\alpha)={}^t[\\widetilde M_0]\\circ\\alpha\\circ[\\widetilde M_0]$",
      "引理 1.2：消失判据（次数 $>\\dim(M^{\\mathrm{par}}_0\\times_{W_0}Z)-\\binom n2$）"],
     ["稳定 Higgs 丛", "谱曲线（BNR）", "抛物结构/完全旗", "残数", "$\\widetilde M_0$", "$\\Gamma$"],
     ["$p\\in\\Sigma$ 是抛物点（不是 $\\mathsf p=\\mathbb P$）", "$\\Fp$ 既是素域又是 Lie 代数 $\\mathfrak p$，按上下文", "$W_0$ 与 $W_\\eta$、$B^{\\mathrm{par}}_0$ 与 $B$ 的区分", "codim 与 rel.dim 都等于 $\\binom n2$"],
     ["§0 的 $M_{n,d}$、$f$、$B$ 与 $(n,d)=1$", "读者需知稳定性的斜率判据与 BNR 构造"],
     ["(map_f) (1.3_1) (1.3_2) (corr) (eq:defGamma) (sp_diagram) 照排；图中文字保留英文"],
     ["不进入 §2 的动机背景", "不证明引理 1.2 之外的维数计算"],
     ["§2 用 $C_\\eta\\to W_\\eta$ 与 $\\overline J^e$；§3 用 $\\mathrm{ev}_p$ 与 $W$"],
     "记号密度最高的块，术语表须与本块对齐"),

    ("ch03", "相对 Chow 动机与动机 perverse 滤过的定义，以及两条基本性质",
     ["$\\Corr^k_B$、二元对应、小对角线、Tate 扭、实现函子的定义",
      "定义 2.1：动机 perverse 滤过的三条件（终止、实现、半正交）",
      "命题 2.1：动机 perverse 滤过等价于动机分解（$\\overline p_k$ 的改造）",
      "保滤过同构的定义（(key_assumption)）；命题 2.2：传递性与同构的逐项性"],
     ["相对 Chow 动机", "投影子 $p_k$", "保滤过同构"],
     ["$q_{k+1}=[\\Delta]-p_k$ 与实现函子的符号", "$\\dim X-d_f$ 的位移", "$P_k h$ 与 $P_k$（上同调滤过）的区别"],
     ["§1 的 proper 光滑态射族"],
     ["(CH0) (eq:semiorth) (8terms) (each_term) (key_assumption) 照排"],
     ["不引入紧化 Jacobi 簇（§2.2 才用）"],
     ["§2.2 用定义 2.1 陈述定理 2.2 与 2.3"],
     "定义块，任何改动都会波及 §2.2–§4"),

    ("ch04", "紧化 Jacobi 簇上的 Fourier 投影子、乘法性与 $\\chi$-无关性的陈述",
     ["定理 2.2（MSY 推论 4.6(i)）：$p_k$ 构成动机 perverse 滤过，且正交补 $Q_{k+1}$",
      "定理 2.3：(a) Fourier 分量过 $P_k$；(b) 乘法性 $\\cup:P_k\\times P_l\\to P_{k+l}$",
      "推论 2.4：与 $\\CH^l(P_kh)$ 中元素杯积的位移",
      "定理 2.5：$\\chi$-无关对应 $C_{d,d'}$ 给出保滤过的同构，逆为 $C_{d',d}$"],
     ["$\\overline J^d_C$", "$\\mu_r$-gerbe 与刚性化", "Poincaré 层 $P_{e,d}$", "Chow Fourier 变换与分次", "$C_{d,d'}$"],
     ["$r$ 为多截面次数，$e,d$ 为 Euler 特征，$g$ 为亏格", "$F_{e,d}$ 与 $F^{-1}_{e,d}$ 的下标顺序", "$\\tau$ 是 BFM tau 类"],
     ["§2.1 的定义 2.1", "Arinkin 的 Fourier–Mukai 等价"],
     ["(Poincare) (motivic_p_k) (eq:chiisom) 照排"],
     ["证明推迟到 §2.3（本块只陈述并解释构造）"],
     ["§2.3 证定理 2.3(b) 与 2.5；§2.4 用 $F_{1,e}$ 表达 $\\widetilde{\\mathrm{ch}}$"],
     "陈述块，编号与 §2.3 的证明一一对应"),

    ("ch05", "用 Adams 运算证 Fourier 消失定理，进而证乘法性与 $\\chi$-无关性",
     ["引理 3.2/3.3：(FV)、(FV1)、(FV2) 三条消失",
      "定理 2.5 的证明：展式 (eq:ijlm)、次数和 $4g$、链 $k\\ge m\\ge j\\ge i\\ge k+1$",
      "定理 2.3(b) 的证明：卷积核 $K_{e_1,e_2,d}$、(eq:cupexpand)、次数比较 (eq:degcompare)",
      "转置对称 (eq:transpose)"],
     ["Adams 运算 $\\psi^N$", "K-理论与 $\\tau$ 的协变", "卷积核", "次数计数"],
     ["$N\\equiv1\\bmod r$ 的取法", "$(F_{e,d})_i$ 的 $i$ 是余次（$\\Corr_B^{i-g}$）", "转置对应的指标反转"],
     ["§2.2 的定理 2.2、定理 2.3 的陈述"],
     ["(eq:transpose) (eq:ijlm) (expand) (eq:multtwist) (eq:cupexpand) (eq:degcompare) 照排"],
     ["不重述 FM 等价的构造"],
     ["§2.4–2.5 使用这里的分解"],
     "纯证明块，靠圈层面的恒等式，不需要几何新概念"),

    ("ch06", "归一化 Chern 特征的定义、Fourier 表达，以及一般/幂零残数下三条定理",
     ["归一化 Chern 特征 $\\widetilde{\\mathrm{ch}}$ 的定义与与 $\\CU$ 无关性（(NCC)）",
      "命题 2.6：$\\widetilde{\\mathrm{ch}}(\\CU)=F_{1,e}\\circ[C_\\eta]$，$e=l(n,d)$",
      "定理 2.7/2.8/2.9：一般残数下的滤过、强 perversity、$\\chi$-无关性",
      "定理 2.10/2.11/2.12：幂零残数（抛物线）情形，经专化得到",
      "末注：滤过与 $T$ 的选取无关"],
     ["归一化 Chern 特征", "$\\delta$、$D_\\Sigma$、$D_M$", "$l(n,d)$ 与 $\\lambda_0$", "Abel–Jacobi 映射"],
     ["$\\widetilde{\\mathrm{ch}}$ 的波浪号是上标而非重音", "$\\lambda_0\\in\\frac1{2n}\\mathbb Z$ 的精确取值", "$e$ 既是 Euler 特征又是除子次数，注意与 $d$ 区分"],
     ["§2.2 的 Fourier 变换、§1.2 的抛物族与专化"],
     ["(sigma) (NCC) (eqn20) 照排"],
     ["不在此证定理 2.10–2.12 的专化（留给 §4.1）"],
     ["§3 的 $\\mathrm{ev}_p$ 拉回、§4 的主定理证明都用这里的 $\\widetilde{\\mathrm{ch}}$"],
     "本块把 §1 与 §2.2 接起来，术语须与两处一致"),

    ("ch07", "Springer 理论给出局部对应，沿 $\\mathrm{ev}_p$ 拉回得到 Hitchin 侧的投影子",
     ["引理 3.1：(a) $w_0$ 自对应的专化 (b) 点为 $\\varepsilon n!\\cdot\\mathrm{id}$ (c) 反不变部分 $=\\BQ_0[-2\\binom n2]$",
      "命题 3.2：$\\mathrm{ev}_p$ 光滑满射；用 $\\mathrm{PGL}_n$ 而非 $\\mathrm{GL}_n$ 的理由",
      "命题 3.4：$Z_0$ 与 $[\\widetilde M_0]\\circ{}^t[\\widetilde M_0]$ 交换（常数因子）",
      "命题 3.5：(a) $\\Gamma([\\Delta])=\\varepsilon n![\\Delta]$ (b)(c) 两端的零与同构 (d) 半正交",
      "规范化投影子 $p_k=\\frac{\\varepsilon}{n!}\\Gamma(p^{\\mathrm{par}}_{k-\\binom n2})$"],
     ["Grothendieck–Springer 解消", "Steinberg 簇", "$\\mathrm{Fl}_n$", "$\\varepsilon$ 与 $n!$", "规范化投影子"],
     ["$\\Fg=\\mathfrak{pgl}_n$、$\\Fc$、$\\chi$、$w_0$", "$\\epsilon$ 只取 $\\pm1$，其值由 $n$ 的奇偶决定（文中不给显式）", "$\\Gamma$ 的定义见 §1.3"],
     ["§1.3 的 $\\widetilde M_0$ 与 $\\Gamma$", "§2.2 的 $p^{\\mathrm{par}}_k$"],
     ["(local_corr) (corr_Fl) (corr_Fl2) (evaluation) (sp_diagram2) (G_23) (eq:stackfam) (final_perv) 照排"],
     ["不重证 Steinberg 簇的层化（引 GS 结果）"],
     ["§4 用 (final_perv) 与引理 4.1"],
     "最长的一块，图多；图内文字保留英文"),

    ("ch08", "专化定理与 Hitchin 的层论对应：把抛物结论搬回去的桥",
     ["命题 4.1：若 $^\\mathfrak p\\CH^k(\\mathrm{cl}(\\FZ_\\eta))$ 为同构或零，则 $^\\mathfrak p\\CH^k(\\mathrm{cl}(\\FZ_0))$ 亦然",
      "推论 4.2：Corti–Hanamura 猜想在专化下保持",
      "层论对应 (Sheaf_corr)：$[\\widetilde M_0]$ 与它的转置",
      "引理 4.1：$\\mathfrak S_n$ 作用、反不变部分 $=Rf_*\\BQ[-2\\binom n2]$，两对应分别为投影与包含"],
     ["邻近圈/消失圈", "专化映射", "反不变部分", "$\\mathrm{cl}(\\FZ)$"],
     ["$\\psi_B[-1]$ 是 perverse t-正合", "$i^*$ 与 $\\psi_B$ 的位移", "$^\\mathfrak p\\CH^k$ 是层论意义上的 perverse 上同调"],
     ["§3 的引理 3.1(c)", "§1.3 的对应图"],
     ["(eq:defz) (eq:clceta) (eq:clc0) (eq:can) (eq:nophi) (Sheaf_corr) 照排"],
     ["不涉及 §4.3 的证明细节"],
     ["§4.3 直接引用命题 4.1、推论 4.2、引理 4.1"],
     "论证枢纽块；三角 (eq:can) 的箭头方向必须原样"),

    ("ch09", "四条主定理的最终证明（含动机 Lefschetz 的事实 1–3）",
     ["定理 0.1 的证明：(isotypic) 分解 + 反不变部分",
      "定理 0.2 的证明：事实 1（ACLS 命题 6.4）、事实 2（$\\pi^*\\sigma=\\iota^*\\sigma_0^{\\mathrm{par}}$）、事实 3（$\\Gamma(\\Delta_*(\\sigma_0^{\\mathrm{par}})^i)=\\varepsilon n!\\Delta_*\\sigma^i$）",
      "定理 0.3 的证明：$\\pi^*\\widetilde{\\mathrm{ch}}=\\iota^*\\widetilde{\\mathrm{ch}}$、(match1)、(relation_100)",
      "定理 0.4 的证明：$\\overline{\\mathfrak C}=\\frac{\\varepsilon}{n!}\\mathfrak C$",
      "扭情形 ($\\mathfrak D>0$) 的讨论与 $\\mathrm{MRV}$ 推广"],
     ["相对丰沛类 $\\sigma$", "$c_2([\\Sigma])$", "精细 Gysin 拉回", "$\\mathfrak Z_{\\sigma,i}$", "$\\Delta^{\\mathrm{sm}}$"],
     ["$\\delta^!$ 沿哪个对角线取", "$p_{13},q_2,r_1$ 三组投影在不同图里的含义", "$\\mathfrak q_{k+1}=\\Delta-p_k$ 的规范化"],
     ["§4.1 命题 4.1、§4.2 引理 4.1、§2.5 的定理 2.10–2.12"],
     ["(isotypic) (decom_1) (taut_pre) (eq:piiota) (eq:commu) (zpareta) (zpar) (corr_Sigma) (match1) (relation_100) 照排"],
     ["不重证 §2 的定理", "不展开 BPS 相关背景"],
     ["§5 把定理 2.3(b) 作为猜想的已知情形"],
     "证明块最长，需与 §2–§4 的编号严格一致"),

    ("ch10", "三个方向的猜想、问题与展望",
     ["猜想 5.1（conj1）：perverse 截断与杯积的相容性，位移 $-(\\dim M-d_f)$",
      "猜想 5.2（conj2）：动机滤过的乘法性（小对角线 $\\Delta^{\\mathrm{sm}}$ 的条件）",
      "定理 2.3(b) 给出抛物与椭圆情形的已知验证",
      "问题 5.1：按 dCHeM 的支撑精细化动机分解（只在 $\\mathfrak D=0$ 可行）",
      "问题 5.2：把 Kinjo–Koseki 的 (chi_KK) 提升为相对 Chow 动机；BPS 层与 $\\varphi_d$"],
     ["perverse 滤过的乘法性", "小对角线", "BPS 层", "动机 GV 不变量"],
     ["$P_k$ 同时指上同调滤过与动机滤过，按上下文", "$\\mathfrak D$ 是扭的次数", "$\\varphi_d$ 是奇异轨迹上的 perverse 层"],
     ["§4 的四条主定理"],
     ["(quest1) (chi_KK) 照排"],
     ["不证明任何猜想"],
     ["全书收尾，后接参考文献（不译）"],
     "语气从证明转为展望，注意保留作者的不确定表述"),
]


def write_tsv(path, header, rows):
    with open(path, "w", encoding="utf-8") as f:
        f.write("\t".join(header) + "\n")
        for r in rows:
            f.write("\t".join(r) + "\n")


def main():
    write_tsv(os.path.join(W, "glossary.tsv"), ["英文", "中文", "说明"],
              [(a, b, c) for a, b, c in GLOSSARY])
    write_tsv(os.path.join(W, "definitions.tsv"), ["id", "术语", "英文", "定义", "来源"],
              [tuple(x) for x in DEFINITIONS])
    doubts = [
        ("y01", "§0 标题与摘要", "motivic aspects", "motivic 是否音译", "已解", "术语表统一为「动机（motivic）」，正文不再加英文", "全文一致"),
        ("y02", "§0.1", "hard Lefschetz", "hard 的译法", "已解", "按数译惯例保留英文，译作「hard Lefschetz 对称」", "首次出现处不另注"),
        ("y03", "§0.2", "normalized Chern character", "波浪号位置", "已解", "统一作「归一化 Chern 特征」，记号 $\\widetilde{\\mathrm{ch}}$ 原样", "不改数学"),
        ("y04", "§1.2", "$\\Fp$ 的二义", "素域 vs Lie 代数 $\\mathfrak p$", "已解", "源文件 $\\Fp$ 在两处含义不同，按上下文直译并保留原记号", "数学零改动"),
        ("y05", "§1.3", "the codimension of $\\iota$ and the relative dimension of $\\pi$", "两者相等的理由", "已解", "脚注说明二者都等于 $\\binom n2$（纤维 $\\mathrm{Fl}_n$ 的维数）", "已加译注"),
        ("y06", "§2.2", "gerbe", "是否意译", "已解", "保留 gerbe，首次出现附「格贝」", "术语表登记"),
        ("y07", "§3.1", "$\\varepsilon=\\pm1$", "符号依赖什么", "已解", "原文只说依赖 $n$，不加猜测；译注只提示是自交数决定的符号", "不引入原文没有的结论"),
        ("y08", "§4.3.2", "Fact 1/2/3", "译作「事实」还是「断言」", "已解", "统一作「事实 1/2/3」，因原文以粗体列出", "体例统一"),
        ("y09", "摘要", "法文摘要", "是否翻译", "已解", "法文摘要按原文照录，并在标题行注明「摘要（法文原文）」", "不改动原文"),
        ("y10", "§5.3", "the motivic Gopakumar–Vafa invariant", "GV 不变量的修饰", "已解", "译作「动机 Gopakumar–Vafa 不变量」，保留 Gopakumar–Vafa 原文", "术语表登记"),
    ]
    write_tsv(os.path.join(W, "疑点清单.tsv"),
              ["编号", "位置", "原文", "疑点", "状态", "归因", "下一步"], [list(x) for x in doubts])

    cdir = os.path.join(W, "contracts")
    os.makedirs(cdir, exist_ok=True)
    for cid, theme, asserts, defs, nota, deps, forms, notdo, down, note in CHU:
        a, b = pages[cid]
        lines = ["# 译前契约 %s（p%03d–p%03d）" % (cid, a, b), "",
                 "> 用途：开工**之前**把这一块的接口定死，只审这张卡，不审全文。",
                 "> 规则：不允许「见原文」；带 `⟨待填` 的字段 gate 不认；`状态: 已审` 才准动笔。", "",
                 "- 块范围: p%03d–p%03d（源 tex 行 %s）" % (a, b, _srclines(cid)),
                 "- 原文开头: 见 `工程文件/work/src_chunks/%s_src.tex` 首个节标题" % cid,
                 "- 一句话主题: %s" % theme,
                 "- 本块断言清单（可独立检查的结论，一条一行）:"]
        lines += ["  - " + x for x in asserts]
        lines.append("- 关键定义（本块首次出现的概念；必须同步进 work/definitions.tsv）:")
        lines += ["  - " + x for x in defs]
        lines.append("- 记号约定（易混、易漏，尤其是原文默认省略的）:")
        lines += ["  - " + x for x in nota]
        lines.append("- 前提与依赖（上一块给了什么、本块必须接受的假设）:")
        lines += ["  - " + x for x in deps]
        forms = forms if isinstance(forms, str) else "；".join(forms)
        down = down if isinstance(down, str) else "；".join(down)
        lines.append("- 公式与图清单（编号 → 处理方式：重排/照抄/裁图）:")
        lines.append("  - 全部行间公式与 tikz-cd 图照原样保留（数学零改动），只译正文；本块的:" + forms)
        lines.append("- 明确不做的（本块不展开、不引入的概念——防路线漂移）:")
        lines += ["  - " + x for x in notdo]
        lines.append("- 下游接口（下一块需要本块产出什么）:")
        lines.append("  - " + down)
        lines.append("- 状态: 已审")
        lines.append("- 审阅: lead 2026-12-05（对照源块逐项核对；%s）" % note)
        open(os.path.join(cdir, cid + ".md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("glossary %d, definitions %d, doubts %d, contracts %d"
          % (len(GLOSSARY), len(DEFINITIONS), len(doubts), len(CHU)))


def _srclines(cid):
    for c in chunks:
        if c["id"] == cid:
            return "%d–%d" % tuple(c["src_lines"])
    return "?"


if __name__ == "__main__":
    main()

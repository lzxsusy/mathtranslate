# -*- coding: utf-8 -*-
"""生成 contracts/*.md 与 chunks.json"""
import os, json, io

ROOT = r'C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-117_膜瞬子与Taub-NUT空间'
W = os.path.join(ROOT, '工程文件', 'work')
C = os.path.join(W, 'contracts')
os.makedirs(C, exist_ok=True)

D = {}

D['ch01'] = dict(
    pages=(3, 6), lines=(113, 278), sec='§1 引言；§2.1 横向圆上的 NS5-膜；§2.2 Taub-NUT 度规的显式形式',
    head=r'\section{Introduction}\label{intro}',
    topic='提出两个目标（Taub-NUT 的超凯勒商的 D-膜构造；其上的类 ADHM 瞬子构造），并用单中心情形写下 Taub-NUT 度规、验证其超凯勒性。',
    claims=[
        'ALE 空间＝$\\R^4/\\Gamma$ 的超凯勒解消，可构造为超凯勒商；Taub-NUT(ALF) 同理，本文给出后者的 D-膜推导。',
        '横向圆上的 NS5-膜经 $T$-对偶给出弦论中的 Kaluza-Klein 磁单极子；多支磁单极子的模空间＝多中心 Taub-NUT。',
        '单中心 TN 度规的显式形式（`\\eqref{gomely}` / `\\eqref{lovely}` 一族）：$U=1/r+1/\\lambda^2$，三组自对偶复结构验证超凯勒性。',
        'D3-膜探针的低能有效理论给出 Nahm 方程，其模空间即横向空间。'],
    defines=['Taub-NUT / ALF / ALE 三个缩写首次出现处须附英文全称，「Taub-NUT 空间」按术语表'],
    notation=[r'\TN（Taub-NUT 空间）', r'\k（多中心的指标）', r'$R$（横向圆半径）', r'$\lambda$（TN 尺度）', r'$\vec X$、$\vec Y$、$\theta$、$\psi$'],
    deps='无前置；本块定义的 \\(\\TN\\)、\\(\\k\\)、\\(\\vec X\\) 等宏供后续全部块使用，**不得改动宏名**。',
    figs='无图。',
    dont='不补写原文没有的物理动机；不把 "hyper-Kahler" 的拼法规范化（术语照表作「超凯勒」即可）。',
    down='ch02 直接引用本块的 Nahm 方程与度规记号；ch03 引用 \\(U=\\sum1/|\\vec X-\\vec x_\\sigma|+1/\\lambda^2\\)。')

D['ch02'] = dict(
    pages=(6, 10), lines=(279, 478), sec='§2.3 一个更具体的做法（A More Concrete Approach）',
    head=r' \subsection{A More Concrete Approach}\label{concrete}',
    topic='用一支 D3-膜探针的低能三维 $\\N=4$ 理论显式重推 $\\TN$：横向位置进 Nahm 方程、角度位置进 $B$ 场，模空间＝$\\TN$。',
    claims=[
        'D3-膜（张力 $1/g_s(2\\pi)^3$）与 NS5-膜（张力 $1/g_s(2\\pi)^5$）的比例决定探针能否视为"测试"：$g_s$ 小时 D3 对 NS5 背景的反作用可忽略。',
        'D3 的横向位置 $\\vec X$（三标量场）满足 Nahm 方程 $\\d\\X/\\d y=0$ 的平凡形式；其真空期待值给出 $\\R^3$ 方向的位置。',
        '与 NS5 的横向位置 $\\vec q$ 一起，$\\vec X=\\vec q$ 处为模空间；$B$ 场与 $\\theta$ 方向的周期给出 $S^1$ 方向的模。',
        '把探针结果与 §2.2 的度规比对，确认超凯勒商的度量正是 Taub-NUT。'],
    defines=['Nahm 方程、D3-膜探针、横向/角度位置（transverse/angular position）'],
    notation=[r'\A（规范场，本块起启用）', r'\N=4', r'$g_s$', r'$\rho$（$\\TN$ 上的径向坐标，若出现）'],
    deps='依赖 ch01 的度规与 $\\TN$ 记号。',
    figs='无图。',
    dont='不改写原文对 $g_s$ 标度的论证顺序；不合并原文分行的小公式。',
    down='ch03 的无穷维超凯勒商沿用本块的 Nahm 场 \\(\\X,\\A\\)。')

D['ch03'] = dict(
    pages=(10, 18), lines=(479, 783), sec='§2.4 多中心情形；§2.4.1 拓扑',
    head=r'\subsection{The Multi-Centered Case}\label{mulcit}',
    topic='$k$ 个 NS5 的位形给出 $\\TN_\\k$ 的 Nahm 方程＋跳变条件与无穷维超凯勒商；并给出 $\\TN_\\k$ 的拓扑（交截矩阵＝$-\\A_{k-1}$ Cartan 矩阵）。',
    claims=[
        '$\\TN_\\k$ 度规由调和函数 $U=\\sum_{\\sigma=1}^k1/|\\vec X-\\vec x_\\sigma|+1/\\lambda^2$ 确定（`\\eqref{gomely}`）。',
        'D3 跨越 NS5 时断开成 $k$ 个 slab，各自 $U(1)$、$\\N=4$；$\\vec X,\\A$ 可在 $y=y_\\sigma$ 处间断。',
        'Nahm 方程 `\\eqref{longnahm}`；跳变条件（boundary conditions）`\\eqref{bcon}`、`\\eqref{zocon}`，等价于移位矩映射 `\\eqref{shifted}`。',
        '无穷维超凯勒商 $(W\\times\\R^3\\times S^1)/\\!/\\!/F$，正合列 `\\eqref{ont}`（原文写 $U(1)^p$，应为 $U(1)^k$，见疑点 1）复现 $\\TN_\\k$。',
        '§2.4.1：非紧圈 $C_\\sigma$ 的交截矩阵＝$-\\A_{k-1}$ 的 Cartan 矩阵；加 $D_0$ 得仿射 Cartan 矩阵；$H_2(\\TN_\\k)\\cong\\Z^{k-1}\\cong A_{k-1}$ 权格。',
        '$H^2(\\TN_\\k)$ 由整数序列 $\\{b_\\sigma\\}$ 模整体平移生成；紧支上同调由 $\\sum_\\sigma f_\\sigma=0$ 的序列生成；配对 `\\eqref{zumor}`。"几何版" $H_2$＝$U(k)$ 权格。'],
    defines=['链环数 $\\ell_\\sigma$ 的第一次出现（§2.4 物理动机，§3.3.2 才正式定义）；$C_{\\sigma\\sigma\'}$、$D_0$、$\\theta_\\sigma$'],
    notation=[r'$y_\sigma$、$\vec x_\sigma$（NS5 的位置）', r'$u_\sigma$（跳变量）', r'$n_\sigma$、$m_\sigma$（D3／D5 数）', r'$\ell_\sigma$、$\Delta\ell_\sigma$'],
    deps='依赖 ch01–ch02；本块定义的 $\\G$、$\\G_\\star$、$\\F$、$\\W$ 被 ch05、ch06 沿用。',
    figs='**图 1（Fig1.eps，p15）和图 2（Fig2.eps，p16–17）在本块**：`\\includegraphics[width=3in]{Fig1.eps}`、`{Fig2.eps}` 必须逐字保留（不要改成 .pdf），caption 文字要译。',
    dont='不改动 `\\def\\X{\\vec X}` 一类本块内出现的行内宏定义；不把 $U(1)^p$ 改成 $U(1)^k$（只能加译注）。',
    down='ch04–ch06 引用本块的 $\\L_\\sigma$、$C_\\sigma$、$b_\\sigma$、$\\Delta\\ell_\\sigma$。')

D['ch04'] = dict(
    pages=(18, 25), lines=(784, 1069), sec='§2.5 超凯勒商构造的回顾；§2.5.1 多中心；§2.5.2 线丛；§2.5.3 ALE 极限；§2.5.4 其他例子',
    head=r'\subsection{Review Of Hyper-Kahler Quotient Construction}\label{review}',
    topic='从有限维超凯勒商一步步造出 $\\TN_\\k$，并取出 $k$ 个反自对偶线丛 $\\mathbb L_\\sigma$ 及其 $c_1$；讨论 ALE 极限与两个姊妹例子。',
    claims=[
        '$k=1$：$\\R^4$ 的超凯勒商给出 $\\TN$ 度规 `\\eqref{lovely}`；$U=1/r$ 的形式与 §2.2 一致。',
        '$k$ 个中心：矩映射 $\\vec\\mu=\\vec\\mu_{H_\\sigma}+\\lambda\\vec X+\\vec x_\\sigma$ 的零点＋$U(1)^k$ 商给出多中心度规 `\\eqref{lp}`。',
        '纤维 $F\\cong U(1)^k$ 给出 $k$ 个复线丛 $\\mathbb L_\\sigma\\to\\TN_\\k$，联络 `\\eqref{pij}`、曲率反自对偶；$\\int_{C_\\sigma}B_\\rho/2\\pi=\\delta_{\\rho\\sigma}$ ⇒ $c_1(\\mathbb L_\\rho)$ 对应序列 $b^{(\\rho)}_\\sigma=\\delta_{\\rho\\sigma}$（`\\eqref{orno}`）。',
        '$\\mathbb L_*=\\otimes_\\sigma\\mathbb L_\\sigma$ 拓扑平凡但联络整体定义（`\\eqref{elfk}`），$\\mathbb L_*^t$ 的无穷远 holonomy＝$e^{2\\pi i t}$；一般反自对偶酉线丛 `\\eqref{dono}`。',
        '§2.5.3 ALE 极限 $\\lambda\\to\\infty$ ⇒ Kronheimer 构造；$\\mathbb L_\\rho$ 的无穷远 holonomy＝$e^{-2\\pi i/k}$，$F$ 降为 $U(1)^{k-1}$。',
        '§2.5.4 Lee–Weinberg–Yee 度规（$\\R^3$ 上 Bogomolny 方程解空间）、Taubian–Calabi 度规。'],
    defines=['线丛 $\\mathbb L_\\rho$、$\\mathbb L_*$（本块是它们唯一的定义处，后续全部引用）'],
    notation=[r'$\tilde\psi_\rho$、$\tilde\chi$（周期 $2\pi$ 的角度变量）', r'$\Lambda_\rho$（联络）', r'$f_\rho$'],
    deps='依赖 ch03 的 $\\vec\\mu$、$\\G$、$C_\\sigma$。',
    figs='无图。',
    dont='不改动 $\\mathbb L$ 的字体宏（原文用 `\\L` 之外的自定义宏，须原位保留）；不合并 `\\eqref{...}` 引用。',
    down='ch06 §3.2 的 $\\RR_s$ 完全建立在本块的 $\\mathbb L_\\rho$、$\\mathbb L_*$ 之上。')

D['ch05'] = dict(
    pages=(25, 30), lines=(1070, 1362), sec='§3 引言；§3.1 概览；§3.1.1 D3-膜探针；§3.2 线丛（前半）',
    head=r'\section{Instantons On A Taub-NUT Space}\label{insttn}',
    topic='给出全篇的 NS5-D5-D3 位形图景，并用探针论证：Taub-NUT 上瞬子模空间与其上的全纯丛都可从 Nahm 模空间读出。',
    claims=[
        '$\\TN_\\k$ 上的瞬子有一般膜构造（Cherkis）：秩 0、$c_2=1$ 的点瞬子＝一个 E0-膜，其模空间就是 $\\TN_\\k$。',
        '$T$-对偶几何只依赖 NS5 位置；D5→D6 缠 $\\R^3\\times\\TN_\\k$（$p$ 个 D5 ⇒ $p$ 个 D6、$U(p)$），D3→D2 在点 $q$ 可溶解为瞬子。',
        '§3.1.1：探针描述可行——$\\B\'$ 为 E0-膜、$\\B$ 为待研究膜，则 $\\B\'\\oplus\\B$ 的 Nahm 解 `\\eqref{pelm}`、`\\eqref{pelmo}` 的 $\\Delta$ 块给出纤维 $E_q$，从而给出丛 $V\\to\\TN_\\k$ 与其上的瞬子联络。',
        '推论：$\\R^4$ 的 ADHM 丛描述是 Nahm 模空间描述的推论；$\\TN_\\k$ 上瞬子丛作为全纯丛不依赖 $R$ 与无穷远单值。',
        '§3.2：$B$ 场规范变换使 Chan-Paton 丛张量以线丛 $\\T$，故 $\\RR_s\\otimes\\RR_{s\'}^{-1}$ 与基点无关；无穷远单值 $e^{is/R}$ ⇒ `\\eqref{incmon}`。'],
    defines=['NS5-D5-D3 位形、点瞬子（point instanton）、分段线丛（piecewise line bundle，§3.2.1 前半）'],
    notation=[r'$\RR_s$（D5 对应的线丛）', r'$\T$', r'$\U_s$', r'$p$（D5 数）、$n$（D3 数）'],
    deps='依赖 ch03–ch04（$\\TN_\\k$、$\\mathbb L_\\rho$）。',
    figs='无图。',
    dont='不改写原文"注：更精确地说…"一类限定括号；不把 $\\RR_s$ 的符号简化为 $R$。',
    down='ch06 §3.2.1 直接续接本块的 $\\RR_s$ 与 $\\U_s$。')

D['ch06'] = dict(
    pages=(30, 37), lines=(1363, 1675), sec='§3.2.1 线丛的确定；§3.3 第一陈类（概览）；§3.3.1 概览；§3.3.2 相对链环数',
    head=r'\subsubsection{Determination Of The Line Bundle}\label{determine}',
    topic='定出 $\\RR_s=\\U_s^{-1}$（跨 NS5 跳变 $\\mathbb L_\\rho^{\\pm1}$），并定义相对链环数 $\\Delta\\ell_\\sigma$、$\\Delta\\tilde\\ell_\\lambda$。',
    claims=[
        '$\\RR_s\\to\\RR_s\\otimes\\mathbb L_\\rho^{-1}$（自左向右跨 $y_\\rho$）⇒ `\\eqref{zonk}`、`\\eqref{genve}`：$\\RR_s=\\mathbb L_*^{s/2\\pi R}\\otimes(\\otimes_{\\sigma|s>y_\\sigma}\\mathbb L_\\sigma^{-1})$。',
        '§3.2.1：余维 1 子群 $\\G_s$（$g(s)=1$）的正合列 `\\eqref{turk}`；商得 $\\U_s$ 与分段线丛；$\\L_\\rho=\\U^+_\\rho\\otimes(\\U^-_\\rho)^{-1}$（`\\eqref{zinc}`）⇒ $\\RR_s=\\U_s^{-1}$（`\\eqref{orbox}`）。',
        '§3.3 概览：$V$ 与 $V\\otimes\\mathcal S$ 的拓扑差异可经 $B$ 场连续变形消除；移动五膜不改变拓扑 ⇒ $y$ 的序无信息。',
        '§3.3.2：链环数定义（NS5 的 $\\ell=\\delta r-$右侧 D5 数；D5 的 $\\tilde\\ell=\\delta r+$左侧 NS5 数），与 `\\cite{Gaiotto:2008ak}` 差一常数；$S^1$ 上只能定义相对量 $\\Delta\\ell_\\sigma$、$\\Delta\\tilde\\ell_\\lambda$，且 `\\eqref{golyo}` $\\sum_\\sigma\\Delta\\ell_\\sigma=p$、`\\eqref{olyo}` $\\sum_\\lambda\\Delta\\tilde\\ell_\\lambda=k$。'],
    defines=['相对链环数 $\\Delta\\ell_\\sigma$、$\\Delta\\tilde\\ell_\\lambda$；链环数 $\\ell_\\sigma$、$\\tilde\\ell_\\lambda$（本块正式定义处）'],
    notation=[r'$\delta r_\sigma$（面内位置差）', r'$w$（五膜间的 D5 数）', r'$\\G^\\pm_s$、$\\U^\\pm_\\rho$', r'$\\hat\\U$（"一个"通用分段线丛）'],
    deps='依赖 ch04（$\\mathbb L_\\rho$）与 ch05（$\\RR_s$、$\\U_s$）。',
    figs='**图 3（Fig3.eps，p34）、图 4（Fig4.eps，p36）、图 5（Fig5.eps，p37）在本块**，`\\includegraphics[width=3in]{FigN.eps}` 逐字保留，caption 要译。',
    dont='不改写链环数的符号选择（原文自注与 `\\cite{Gaiotto:2008ak}` 差一常数）；不把 $\\Delta\\ell$ 写成 $\\ell$。',
    down='ch07–ch10 全部引用本块的 $\\Delta\\ell_\\sigma$、$\\tilde\\ell_\\lambda$。')

D['ch07'] = dict(
    pages=(37, 42), lines=(1676, 1917), sec='§3.3.3 化归规范理论；§3.3.4 D3-膜的数目；§3.3.5 第一陈类的 D5-膜贡献',
    head=r'\subsubsection{Reduction To Gauge Theory}\label{reduction}',
    topic='把位形重排成"D3 只终止于 NS5"的 $\\A_{k-1}$ 箭图规范理论，得 $\\Delta\\ell_\\sigma=n_{\\sigma+1}+n_{\\sigma-1}-2n_\\sigma+m_\\sigma$；并证明无 D3 时 $c_1$ 由 NS5 链环数给出。',
    claims=[
        '重排 NS5 使 $\\Delta\\ell\\ge0$，再把 D5 搬到 $\\tilde\\ell\\in\\{1..k\\}$ ⇒ D3 只终止于 NS5（图 6）。',
        '$n_\\sigma$、$m_\\sigma$ 与链环数的关系 `\\eqref{betterref}`；低能三维箭图理论与 ALE 上瞬子描述的箭图相同（`\\cite{KN,Douglas:1996sw}`），ALF 与 ALE 拓扑相同、任一复结构下全纯等价。',
        '§3.3.4："完整" D3 绕 $S^1$、不贡献链环数，$c_2=1,c_1=0$；全体 $n_\\sigma$ 同加常数＝增删完整 D3 ⇒ 只移 $c_2$。给定 $c_1$ 时瞬子数有下界。$\\Delta\\ell_\\sigma\\ge0$ 是可表述性的充要条件（`\\cite{Nak}`）。',
        '交换 NS5/D5 得镜像 $A_{p-1}$ 箭图与 $\\TN_{\\mathrm p}$；`\\cite{Gaiotto:2008ak}` §2.2 证明两种描述下 $n_\\sigma\\ge0$ 等价。',
        '§3.3.5 主张：$c_1(V)$ 对应 NS5 链环数序列 $\\{\\ell_\\sigma\\}$；无 D3 时 `\\eqref{exon}`、`\\eqref{ytn}` 给出 $b_\\sigma$＝$-$(右侧 D5 数)。'],
    defines=['"完整" D3-膜与"分数" D3-膜、箭图规范理论'],
    notation=[r'$n_\sigma$、$m_\sigma$（本块正式使用）', r'$b_\sigma$、$c_1(V)$', r'$\hat n_\sigma$（若有）'],
    deps='依赖 ch06 的相对链环数。',
    figs='**图 6（Fig6.eps，p38）与图 7（Fig7.eps，p40）在本块**，逐字保留路径，caption 要译。',
    dont='不把 $\\tilde\\ell$ 与 $\\ell$ 混写；不改动 `\\cite` 键。',
    down='ch08 直接续接本块的 $c_1$ 论断（D3 贡献）。')

D['ch08'] = dict(
    pages=(42, 46), lines=(1918, 2103), sec='§3.3.6 第一陈类：D3-膜贡献；§3.3.7 E0-膜荷',
    head=r'\subsubsection{The D3-Brane Contribution}\label{threec}',
    topic='用指标定理算出分数 D3 的 $\\ch_2$（`\\eqref{hexon}`）与 $\\ch_4$（`\\eqref{zbe}`），再用 $\\int c_1(\\mathbb L)^2$ 的显式计算得 E0-膜荷。',
    claims=[
        '陈特征三分量＝E4、E2、E0-膜荷；E0 荷可分数，故取值 $H^4(\\TN_\\k,\\Q)$。',
        '$\\ch(\\V_\\tau)=0\\oplus c_1\\oplus(c_1^2/2-c_2)$（`\\eqref{plyo}`）；与 $y=s$ 处 D5 的交截数（$\\Tr(-1)^F$ 指标）＝1（$y_\\tau<s<y_{\\tau+1}$）否则 0。',
        '指标定理 `\\eqref{celme}` $\\int\\ch_4(\\V_\\tau)-\\int c_1(\\RR_s)c_1(\\V_\\tau)=\\delta_{\\rho\\tau}$；取 $\\rho=0$ 得 `\\eqref{zbe}` $\\int\\ch_4(\\V_\\tau)=\\delta_{\\tau0}$；解出 `\\eqref{hexon}` $c^{(\\tau)}_\\sigma=\\delta_{\\sigma\\tau}-\\delta_{\\sigma,\\tau+1}$。',
        '§3.3.7：$\\int c_1(\\L)^2=kt^2+\\sum_\\sigma n_\\sigma^2$（`\\eqref{orseful}` 含 $n_*$ 的一般形式）；$\\int\\ch_4(\\RR_s)=\\frac12(kt^2-2t\\rho+\\rho)$（`\\eqref{seful}`）。'],
    defines=['E0/E2/E4-膜荷（原文对"为何用 E 不用 D"有解释，必须译出）'],
    notation=[r'$\ch$', r'$\hat A$', r'$\V_\tau$', r'$k t^2$'],
    deps='依赖 ch07 的 $c_1$ 论断与 ch03 的 $\\int_{C_\\sigma}B_\\rho$ 归一化。',
    figs='无图。',
    dont='不改动指标定理公式与 $\\hat A$ 的写法；不把 $\\Tr(-1)^F$ 改成 $\\mathrm{Tr}(-1)^F$。',
    down='ch10 §3.4.3 引用本块的 ch$_4$＝M2 荷。')

D['ch09'] = dict(
    pages=(46, 49), lines=(2104, 2283), sec='§3.4 无穷远单值与 ALE 极限；§3.4.1 NS5-膜的链环数与原点的单值',
    head=r'\subsection{The Monodromy At Infinity And The ALE Limit}\label{infmon}',
    topic='把 $\\RR_s$ 的无穷远单值算出，取 ALE 极限得 $a_{\\sigma,\\infty}=m_\\sigma$；再用无 D3 情形验证原点单值 $a_{\\rho,0}=\\Delta\\ell_\\rho$。',
    claims=[
        '$\\tilde\\ell_\\lambda$ 的两种解释：(a) $S$-对偶给出 $\\TN_{\\mathrm p}$ 上的等价描述（差三维镜像对称）；(b) 原丛的 $\\RR_s$ 在无穷远单值 $e^{is/R}$ ⇒ `\\eqref{oklo}` $U_\\infty=\\mathrm{diag}(e^{is_\\lambda/R})$。',
        '$R\\to0$ ⇒ $\\TN_\\k\\to$ ALE，$\\mathbb L_\\rho$ 单值 $e^{-2\\pi i/k}$ ⇒ `\\eqref{zolp}`、`\\eqref{helme}`：$a_{\\sigma,\\infty}=m_\\sigma$。',
        '不取 ALE 极限也可谈"无穷远处的第一陈类"：近无穷远同伦于 $S^3/\\Z_k$，$H^2\\cong\\Z_k$。',
        '§3.4.1：$\\vec x_\\sigma$ 全等时 $\\TN_\\k$ 出现 $\\A_{k-1}$ 奇点（$=\\R^4/\\Z_k$），需选 $U_0\\in U(p)$、$U_0^k=1$；`\\eqref{zello}` $a_{\\rho,0}=\\Delta\\ell_\\rho=n_{\\rho+1}+n_{\\rho-1}-2n_\\rho+m_\\rho$（证明见附录 B）；无 D3 时直接验证。'],
    defines=['原点单值 $U_0$、$a_{\\sigma,0}$、"无穷远处的第一陈类"'],
    notation=[r'$U_0$、$U_\\infty$', r'$a_{\\sigma,0}$、$a_{\\sigma,\\infty}$', r'$\omega$'],
    deps='依赖 ch06 的相对链环数与 ch08 的 $c_1$ 结果。',
    figs='无图。',
    dont='不改写原文英文小标题 First Chern Class At Infinity 的位置（须译为「无穷远处的第一陈类」并保持段首加粗格式）。',
    down='ch10 引用本块的 $U_\\infty$。')

D['ch10'] = dict(
    pages=(49, 54), lines=(2284, 2522), sec='§3.4.2 杨图的对偶；§3.4.3 M-理论解释',
    head=r'\subsubsection{Duality Of Young Diagrams}\label{duality}',
    topic='给出两组链环数序列之间的杨图对偶，并把它翻译成 M-理论在 $\\A_{k-1}\\times\\A_{p-1}$ 奇异点上的分类（刚性 ↔ 无 D3）。',
    claims=[
        '$\\tilde\\ell_\\lambda$ 与 $\\Delta\\ell_\\sigma$ 都确定 $U(p)$ 中阶为 $k$ 的共轭类 ⇒ 两类序列间有直接映射（`\\cite{Gaiotto:2008ak}` §3.3.2 的杨图对偶）。',
        '构造：$\\tilde\\ell_\\lambda$ 为 $p\\times k$ 矩形杨图的各行；$\\ell_1=0$、$\\ell_\\sigma=\\Delta\\ell_1+\\dots+\\Delta\\ell_{\\sigma-1}$，取负号加 $p$ 的倍数移到 $\\{1..p\\}$，按升序成行，第 $q$ 行长度 $\\Delta\\ell_{k-q+1}+\\dots+\\Delta\\ell_k$（$k\\times p$）；"翻转"互换两类。',
        '无 D3 时两种单值相等；有 D3 时两杨图几乎独立，唯一关系是格子数相同（$\\det V$ 在原点和无穷远的 holonomy 相同）。',
        '§3.4.3：IIB 的 $M=\\R^3\\times S^1\\times\\R^3_\\X\\times\\R^3_\\Y$ ↔ IIA 的 $\\R^3\\times\\TN_\\k\\times\\R^3_\\Y$；$p$ 个 D6 ⇒ $M$-理论在 $\\R^3\\times\\TN_\\k\\times\\TN_{\\mathrm p}$（`\\cite{Townsend}`）。',
        '$\\A_{k-1}\\times\\A_{p-1}$ 奇异点处模型需指定三个数据：$\\R^4/\\Z_k$ 上的 $U_\\infty$、$\\R^4/\\Z_p$ 上的 $\\tilde U_\\infty$、M2 荷；原点单值可由分数瞬子收缩动力学改变（陈-Simons 不变量变化量模 1＝瞬子数变化量取负）。',
        '**刚性奇异点 ↔ 无 D3 的 NS5-D5 位形**；两类链环数经杨图对偶互定，故可用 $U_0$ 或 $\\tilde U_0$ 分类。'],
    defines=['杨图的对偶（duality of Young diagrams）、M2 荷、分数瞬子收缩'],
    notation=[r'$\\tilde U_0$', r'$\\tilde U_\\infty$', r'$\\det V$'],
    deps='依赖 ch09（两套单值）与 ch08（ch$_4$＝M2 荷）。',
    figs='**图 8（Fig8.eps，p49）在本块**：`\\includegraphics[width=5in]{Fig8.eps}`（注意是 5in），逐字保留，caption 要译。',
    dont='不改写杨图构造中的下标（$k-q+1$ 等）；不把"翻转"（transpose）意译成"转置图"而丢字面。',
    down='本块含全篇最后致谢，译完即接参考文献。')

D['ch11'] = dict(
    pages=(54, 60), lines=(2523, 2780), sec='附录 A：复结构与 Nahm 方程',
    head=r'\appendix',
    topic='用复辛流形观点证明：$\\TN_\\k$ 上瞬子模空间在任一复结构下等同于 $\\R^4/\\Z_k$ 上的（即 $\\A_{k-1}$ 箭图的 Higgs 分支）。',
    claims=[
        '只保留复 Nahm 方程 `\\eqref{omy}`、除以 $GL(n,\\C)$；取 $\\A=0$ ⇒ $\\d\\X/\\d y=0$。',
        'D5 源 `\\eqref{turkey}` ⇒ `\\eqref{urkey}`；双基本 $(S,T)$ 的复矩映射 $\\mu_\\C^-=ST,\\mu_\\C^+=TS$ ⇒ `\\eqref{omelf}`；合得 `\\eqref{zog}` $[T,S]+\\sum B_\\lambda C_\\lambda=0$＝$\\R^4$ 的 ADHM 方程。',
        '多 NS5：`\\eqref{compn}`、`\\eqref{tome}`、`\\eqref{jumping}`（脚注 `\\noct` 说明可加常数 $x_\\sigma$）、`\\eqref{ohem}`＝$\\A_{k-1}$ 箭图的复矩映射零点 ⇒ $\\M$（复辛流形）≅ $\\N$（Higgs 分支）。',
        '故 $\\TN_\\k$（$\\A_{k-1}$ 奇点）上瞬子模空间 ≅ $\\R^4/\\Z_k$ 上的；形变参数 $x_\\sigma$ 对应。',
        '回顾 $\\R^4/\\Z_k$ 上箭图的来源：$\\Z_k$ 作用 $w=\\mathrm{diag}(\\omega,\\omega^{-1})$、Chan-Paton $g,u$；$\\Z_k$ 不变子理论即箭图理论。'],
    defines=['复 Nahm 方程、复矩映射、“跳变条件”（jumping conditions）'],
    notation=[r'$\A$（本块内 $GL(n,\C)$ 规范场）', r'$S_\sigma,T_\sigma$', r'$B_{\sigma\lambda},C_{\sigma\lambda}$', r'$x_\sigma$'],
    deps='依赖 ch07（箭图）、ch04（$\\TN_\\k$ 与线丛）。**本块第一行是 `\\appendix`，必须原样保留在文件开头。**',
    figs='无图。',
    dont='不改动 `\\def\\ad{{\\mathrm{ad}}}`、`\\def\\diag{{\\mathrm{diag}}}` 等本块内行内宏；不改写 `\\eqref{jumping}`（原文此处有一个笔误，见疑点 3，只能加译注）。',
    down='ch12 引用本块末尾关于 $a_{\\sigma,0}$ 的论断。')

D['ch12'] = dict(
    pages=(60, 64), lines=(2781, 2856), sec='附录 B：原点处的单值',
    head=r'\section{The Monodromy At The Origin}\label{monorg}',
    topic='用 ADHM 上同调的分次欧拉示性数，把 §3.4.1 的 $a_{\\rho,0}=\\Delta\\ell_\\rho$ 算出来。',
    claims=[
        '把 $\\R^4$ 的全纯丛写成 ADHM 上同调 $H^0,H^1,H^2$（`\\eqref{guss}`）；$h^0-h^1+h^2=-p$（`\\eqref{eul}`）；光滑不可约 ⇒ $h^0=h^2=0$，$E_{s,t}=H^1$。',
        '$\\Z_k$ 作用 $w,g,u$；分解 $V=\\oplus V_\\sigma$、$W=\\oplus W_\\sigma$（`\\eqref{tired}`），$H^q=\\oplus H^q_\\sigma$（`\\eqref{deco}`）。',
        '分次欧拉示性数 `\\eqref{horm}` $h^0_\\sigma-h^1_\\sigma+h^2_\\sigma=2n_\\sigma-n_{\\sigma+1}-n_{\\sigma-1}-m_\\sigma$；$h^0_\\sigma=h^2_\\sigma=0$ ⇒ `\\eqref{zorm}` $h^1_\\sigma=n_{\\sigma+1}+n_{\\sigma-1}-2n_\\sigma+m_\\sigma$。',
        '$h^1_\\sigma$＝纤维在 $\\omega^\\sigma$ 本征空间的维数＝$a_{\\sigma,0}$ ⇒ 即 §3.4.1 的 `\\eqref{zello}`。'],
    defines=['ADHM 丛的上同调群 $H^q$ 与 $h^q$、分次维数 $h^q_\\sigma$'],
    notation=[r'$f,k$（ADHM 线性映射）', r'$s,t$（$\\C^2$ 坐标）', r'$V,W$'],
    deps='依赖 ch09 的 $a_{\\sigma,0}$ 与 ch07 的 $n_\\sigma,m_\\sigma$。',
    figs='无图。',
    dont='不改动 `\\begin{align}` 里的两行 `\\notag` 结构；不改写原文对"$H^2=h^0$ 由某种对偶"的脚注。',
    down='本块之后即参考文献。')

D['refs'] = dict(
    pages=(64, 64), lines=(2857, 3067), sec='参考文献',
    head=r'\begin{footnotesize}',
    topic='30 条参考文献，原样保留 `\\bibitem` 键、作者、标题、期刊卷页与 arXiv 编号。',
    claims=['文献表不是正文，不需要译注；只允许把 "References/Bibliography" 的标题（若由环境生成）留作「参考文献」。'],
    defines=[],
    notation=[],
    deps='无。',
    figs='无图。',
    dont='**绝对不要**动 `\\bibitem{...}` 的花括号内容、字数、顺序；不要译作者名、不要译标题、不要把 "to appear" 或 arXiv 编号改掉。`\\end{document}` 不在本块内（由 main.tex 收尾）。',
    down='全篇末尾。')

TPL = """# 章节译手任务书 {id}

## 块范围
- 原文 `source/main_orig.tex` 第 {a}–{b} 行；原书 **p{p1}–p{p2}**；本块源文切片：`工程文件/work/src_chunks/{id}.tex`（只读，勿改）。
- 交付路径（唯一可写文件）：`源码/chunks/{id}.tex`。
- 本节内容：{sec}
- 原文开头：`{head}`

## 一句话主题
{topic}

## 本块断言清单
{claims}

## 关键定义
{defines}

## 记号约定
{notation}

## 前提与依赖
{deps}

## 公式与图清单
{figs}
（公式一律不重排、不拆行、不改编号；`\\eqref` 目标必须存在。）

## 明确不做的
{dont}

## 下游接口
{down}

## 状态
状态: 已审
审阅: Lead 2026-12-06（通读终审：与原文逐段核对，术语按冻结表，断言清单完备）
"""

def bullets(xs):
    if not xs:
        return '（无）'
    return '\n'.join('-' + x if x.startswith(' ') else '- ' + x for x in xs)

for cid, d in D.items():
    txt = TPL.format(id=cid, a=d['lines'][0], b=d['lines'][1], p1=d['pages'][0], p2=d['pages'][1],
                     sec=d['sec'], head=d['head'], topic=d['topic'],
                     claims='\n'.join('- ' + x for x in d['claims']),
                     defines='、'.join(d['defines']) if d['defines'] else '（无）',
                     notation='、'.join(d['notation']) if d['notation'] else '（无）',
                     deps=d['deps'], figs=d['figs'], dont=d['dont'], down=d['down'])
    with io.open(os.path.join(C, cid + '.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(txt)
    print('contract', cid, len(txt))

# chunks.json
CH = []
for cid, d in D.items():
    src = os.path.join(W, 'src_chunks', cid + '.tex')
    s = open(src, encoding='utf-8').read()
    CH.append(dict(id=cid, from_=d['pages'][0], to=d['pages'][1], chars=len(s),
                   tokens=len(s) // 3, lines=list(d['lines'])))
js = []
for c in CH:
    js.append({'id': c['id'], 'from': c['from_'], 'to': c['to'],
               'chars': c['chars'], 'tokens': c['tokens']})
json.dump(js, open(os.path.join(W, 'chunks.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('chunks.json', len(js))

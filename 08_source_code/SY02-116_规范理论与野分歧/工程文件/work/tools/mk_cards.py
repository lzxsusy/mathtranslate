# -*- coding: utf-8 -*-
"""重建 资料卡/01-概念.tsv 与 02-命题.tsv（raw string，反斜杠原样）。"""
import io

C = r"""C01	野分歧	wild ramification	联络在极点处的形式型含 n≥2 阶极点（或分数幂），Stokes 数据不为零，不能像驯顺分歧那样只用单极点留数描述	§1 p1	本文主题；与驯顺分歧对照
C02	非正则奇点	irregular singularity	形式解含指数因子 $\exp(Q_j(z))$ 而非仅幂级数的奇点	§2.1 p5	与「不规则奇点」旧译并存，取前一译法
C03	Stokes 射线	Stokes ray	$\operatorname{Im}((q_i-q_j)/z^{n-1})=0$ 的射线，跨过它时两个指数项的大小关系反转	§2.2 p7	每对 $(ij)$ 有 $n-1$ 条
C04	Stokes 矩阵	Stokes matrix	跨过某条射线时一组协变常截面所乘的变换矩阵，必为三角且对角元为 1	§2.4 p11	记作 $M_\alpha$
C05	形式单值性	formal monodromy	形式解绕极点一周的变换 $\exp(-2\pi iT_1)$，与真实单值性一般不同	§2.4 p11	$T_1$ 是形式单值性的指数
C06	广义单值性	generalized monodromy	Stokes 矩阵与形式单值性指数 $T_1$ 合起来的数据，是野分歧的完备局部不变量	§2.6 p13	模 Weyl 变换与单值性关系
C07	等单值形变	isomonodromic deformation	保持广义单值性不变的联络形变族；在野分歧下用来吸收无拓扑意义的参数	§2.8 p16	构成辛流形 $\Y^*(T_1)$
C08	交换奇点	abelian singularity	$A=\alpha d\theta$、$\phi=\frac{dz}{2}(u_n/z^n+\cdots+u_1/z)+c.c.$ 给出的局部模型	§3.1 p19	$u_1=\beta+i\gamma$，$T_1=-i(\alpha-i\gamma)$
C09	近似交换结构	nearly abelian structure	$\MH$ 的 $I$ 全纯结构下非对角分量以超指数速度（$\sim\exp(-4|w|/((n-1)|\bar zz|^{(n-1)/2}))$）衰减	§3.2 p22	作者称之为野分歧的秘密
C10	野分歧曲面算符	wild surface operator	以 $u_1,\dots,u_n$ 与 $\alpha$ 为参数、在 $S$ 上给出高阶奇异性（$n\ge2$）的半 BPS 曲面算符	§3.3 p25	$n=1$ 回到驯顺分歧
C11	量子参数	quantum parameter	$\alpha\in\T$ 与 $\eta\in{}^L\T$；与 $u_k$ 一起参数化曲面算符	§3.4 p26	$S$ 对偶作用 $(\alpha,\eta)\to(\eta,-\alpha)$
C12	仿射形变	affine deformation	把 $T^*\MM$ 的纤维整体平移向量 $\vec u$ 得到的超 Kähler 流形 $T^*\MM(\vec u)$	§5.1 p40	其稠开集即 $\MH(\vec u)$
C13	典范余迷向膜	canonical coisotropic brane	$B_{c.c.}$：以 $\mathcal B$ 为支撑、由场的曲率给出 $(0,2)$ 形式的 A-膜	§5 p38	与自身相交给出作用在 $K^{1/2}\otimes\mathcal L$ 上的算子层
C14	幂零（非半单）奇异	non-semi-simple singularity	最高阶系数幂零的情形；$SL(2,\C)$ 时取二重覆盖 $t^2=z$、$g=\mathrm{diag}(z^{1/2},z^{-1/2})$	§6.2 p53	$\alpha,\eta$ 与形式单值性指数都不存在
"""

S = r"""P01	定理（引 Balser）	非正则奇点的局部不变量由 Stokes 矩阵与形式单值性指数给出，模 Weyl 变换与单值性关系	§2.5 p12	已核：原文引 [35] 定理 12.3、[36] 定理 19.1
P02	公式（参数计数）	$\hat c_n=n\dim G-(n-1)r$；$c_n=(n-1)(\dim G_\C-r)$	§2.4 p11、§2.6 p13	已核：局部与整体两个计数
P03	公式（维数）	$\dim\Y^*(T_1)=(2g-2)\dim G+n(\dim G-r)$；$SL(2,\C)$ 时为 $6g-6+2n$	§2.8 p16	已核：恰为 $T^*\MM$ 的维数
P04	公式（辛形式）	$\Omega=-\frac{i}{4\pi}\int_C\operatorname{Tr}\delta\CA\wedge\delta\CA$	§2.8 p16	已核：Simpson 的构造
P05	命题（近似交换性）	$\MH$ 在 $I$ 全纯结构下非对角分量以超指数速度衰减，使 $J,K$ 结构可由交换情形的数据读出	§3.2 p22	已核
P06	公式（对偶作用）	$(\alpha,\eta)\to(\eta,-\alpha)$，${}^Lu_k=|\tau|u_k^*$，$\tau=\theta/2\pi+4\pi i/e^2$	§3.4 p26	已核
P07	公式（模空间维数）	$\dim\MM=(g-1)\dim G+\frac n2(\dim G-r)$，其中 $\MM=\M^{\{n\}}$（约化到 Borel）	§5.1 p40	已核
P08	公式（上同调类）	$H^2(\MM;\Z)=\Z\oplus\Lambda_{\mathrm{wt}}$；$[\omega_I]=e\oplus(-\alpha^*)$、$[\omega_J]=0\oplus(-\beta^*)$、$[\omega_K]=0\oplus(-\gamma^*)$	§5.2 p43	已核
P09	构造（A-膜到 D-模）	$B_{c.c.}$ 与自身的弦给出作用在 $K_\MM^{1/2}\otimes\mathcal L$ 上的微分算子层；仿射辛形变由 $H^1(\MM,\Omega^1_{\mathrm{cl}})$ 分类	§5.3 p44	已核：$c_1(\mathcal L)=0\oplus(-i\gamma^*)$
P10	命题（放宽假设）	若各阶系数可同时共轭到 $\mathfrak t_\C$（Levi 升链 $\Bbb L_0\subset\cdots\subset\Bbb L_{n-1}$），第 5 节推导逐条成立	§6.1 p50	已核
P11	算例（幂零情形）	$SL(2,\C)$、$k=n$ 或 $n-1$：取二重覆盖 $t^2=z$，$g=\mathrm{diag}(z^{1/2},z^{-1/2})$，模型含半整数幂；只用参数 $\vec v=(v_1,\dots,v_{n-1})$	§6.2 p53	已核：原文写 $v_n$ 属笔误（E06）
P12	算例（附录 A）	三角方程与 Airy 方程的两个算例，可显式算出 Stokes 矩阵	§A p58–p62	已核：指数分母笔误见 E07
"""

io.open("资料卡/01-概念.tsv", "w", encoding="utf-8", newline="\n").write(
    "id\t术语\t英文\t定义\t原文位置\t备注\n" + C)
io.open("资料卡/02-命题.tsv", "w", encoding="utf-8", newline="\n").write(
    "id\t类型\t陈述\t原文位置\t状态/备注\n" + S)

for p, n in (("资料卡/01-概念.tsv", 6), ("资料卡/02-命题.tsv", 5)):
    rows = io.open(p, encoding="utf-8").read().rstrip("\n").split("\n")
    bad = [(i + 1, r.count("\t")) for i, r in enumerate(rows) if r.count("\t") != n - 1]
    print(p, "行数", len(rows), "列数应为", n, "异常", bad)

# BLK-004 第 4 讲笔记：等变局域化、瞬子配分函数与量子 Seiberg–Witten 几何

| 项目 | 内容 |
| --- | --- |
| 课程 | Nikita Nekrasov, *Supersymmetric Gauge Theories, Localization, and Gauge Origami*（Pre-Strings 2026，5 讲迷你课程） |
| 讲次 | 4/5 |
| 日期 | 2026-06-30 |
| 时长 | 01:40:38 |
| 平台/编号 | Bilibili BV1x6TF6hEMb（合集 8443525） |
| 形式 | 黑板讲座（数学与交叉学科研究院） |
| 语料 | 原始 ASR 155 段，切块 114 块，本笔记对应 8 个主题小节；纠错表 60 条、实测替换 109 处 |
| 整理级别 | B 级：ASR + 联络表（每 240 s 一帧）通览，关键处抽帧核对；未逐条回放录像 |

> 说明：本笔记是整理者对第 4 讲的导读与结构化复述，不是逐句翻译。方括号时间锚点取自 ASR 时间戳；〔?〕表示 ASR 或板书无法确认；凡整理者补充、并非讲者原话之处，均以「整理者按：」开头。本讲板书大量使用缩写与彩色粉笔（黄盒、粉盒），以下公式按 1:12:00、1:20:00、1:28:00 附近的画面读数整理。

## 导读

**本讲要回答什么。** 昨天讲了 ADHM 构造与瞬子模空间；但路径积分仍是无穷维的，怎么把它真正化成有限求和？Gieseker–Nakajima 模空间上的积分如何用等变局域化计算？算出的瞬子配分函数能否写成紧凑的 plethystic 指数，并与微扰因子拼成完整配分函数？在引入 Ω-背景后还能观测什么，如何从中读出 Seiberg–Witten 曲线？

**核心结论（≤300 字，整理者判断）。** 本讲把第 3 讲的 ADHM/模空间语言推进为一套可计算的局域化机器：在 Gieseker–Nakajima 模空间上用 \(U(1)^N\times U(1)^2\) 作用，把路径积分化为 \(N\) 元 Young 图求和，得到以 plethystic 指数写出的 Nekrasov 瞬子配分函数；补上微扰因子后，配分函数由 Barnes 双 Gamma 函数组织，并与二维 CFT 相关函数相接。再把超荷 \(Q\) 形变为包含时空旋转的等变微分，构造生成函数 \(Y(x)\) 及其期望值，说明其极点可被角盒组合消去，从而给出量子 Seiberg–Witten 几何，并在 \(\epsilon\to0\) 极限读出经典 Seiberg–Witten 曲线。

## 论证线

1. 昨天的 ADHM 模空间经形变光滑化为 Gieseker–Nakajima 模空间，路径积分变成模空间上带等变微分的指数积分。[t=00:00:01]
2. 等变上同调的固定点公式（Duistermaat–Heckman 与 Atiyah–Bott 版本）把积分化为不动点求和，且对特殊积分没有高圈修正，这是 WKB 的精确化。[t=00:12:00]
3. 对瞬子模空间先取规范群最大环面 \(U(1)^N\)，固定点集不是孤立的而是 Hilbert 概形的乘积；再乘以保持复结构的旋转环面 \(U(1)^2\)，固定点才成为孤立的 \(N\) 元 Young 图。[t=00:25:18]
4. 固定点的 ADHM 数据由 Young 图逐盒给出：\(J=0\)、\(I\) 送入 (1,1) 盒、\(B_1,B_2\) 沿行列平移；稳定性条件保证只有这些解。[t=00:39:02]
5. 把模空间切空间的特征标写成 \(NK^*+N^*Kq_1q_2-KK^*(1-q_1)(1-q_2)\)，展开后负项全部抵消，这是模空间光滑性的反映；再用 plethystic 指数打包权重，得到瞬子配分函数。[t=00:53:35]
6. 引入内容函数与可加/可拆角盒 \(S_\pm\)，令 \(S_\lambda=N-K(1-q_1)(1-q_2)\)，配分函数写成 \(E[-S_\lambda S_\lambda^*/((1-q_1)(1-q_2))+NN^*/((1-q_1)(1-q_2))]\) 的紧凑形式；乘上微扰单圈因子 \(Z^{pert}\) 后出现 Barnes 双 Gamma 函数，衔接 BPS/CFT。[t=01:03:21]
7. 加入 \(\epsilon\) 后 \(Q\) 变成等变 de Rham 微分，局域可观测量只能插在旋转不动点（原点）；生成函数 \(Y(x)=x^N\exp(\sum_l-\mathrm{Tr}\sigma^l/(lx^l))\) 的期望值是带极点的有理函数，极点可由角盒组合消去，得到量子 Seiberg–Witten 几何。[t=01:20:40]
8. 取 \(\epsilon\to0\)，求和由一张巨大 Young 图主导，期望值退化为代数关系，即纯 \(N=2\) \(U(N)\) 的 Seiberg–Witten 曲线；问答补充了微扰因子的单圈来源与 Vershik–Kerov 极限形状的关系。[t=01:32:47]

## 主题小节

### 1. 开场：Gieseker–Nakajima 模空间与待算的等变积分

时间范围 [t=00:00:01–00:03:01]；ASR 段 0–4。

**本节要回答的问题。** 昨天得到 ADHM 模空间后，今天要算的积分究竟是什么？为什么规范群是 \(U(N)\) 而不是 \(SU(N)\)，参数 \(\lambda\) 又是什么？

**板书与口述要点。** 讲者回顾：昨天学了瞬子模空间的 ADHM 构造，并说过可以用一种轻微形变时空的办法使模空间变光滑，从而把复杂的无穷维路径积分降到数学上可控的对象——即对 Gieseker–Nakajima 模空间上的积分求和。他说不会用数学语言定义这个空间，在物理语言里它就是 \(U(N)\)（不是 \(SU(N)\)）瞬子的模空间。讲者特别强调规范群取 \(U(N)\)，随后给出的理由是 ASR 修正后读作 “noncommutative space”（非交换空间）：「不能在非交换空间上定义 \(SU(N)\) 规范场」〔?〕；这句话的字面与上下文仍有歧义，整理者未能在板书上核对，故保留问号。

待算的量是「负的等变微分作用在连接形式（pre-connection form）\(\lambda\bar A\) 上所得表达式的指数」的积分。等变微分依赖于参数 \(a\)，\(a\) 属于规范群的李代数；讲者说可把 \(a\) 看成复参数、\(\bar a\) 是其共轭，但积分实际上与 \(\bar a\) 无关，只依赖 \(a\)。\(\lambda\) 的实归一化没有细讲，目前只需把它看成 fugacity，即瞬子荷的化学势的指数。讲者承认这些定义讲得很快，后面的重点是计算。

**关键公式。** 本段没有在板上留下完整公式；口述的积分结构为
\[
Z(a,\lambda)\sim\int_{\mathcal M_k(N)}\exp\bigl(-d_{\mathrm{eq}}(\lambda\bar A)\bigr),
\]
其中 \(d_{\mathrm{eq}}\) 依赖 \(a\)，\(\lambda\) 按瞬子荷加权。板书此处的具体符号与积分测度未能清晰辨读〔?〕。

**留下的东西。** \(\lambda\) 的归一化、模空间上测度的严格定义都被略过；接下来先补等变局域化的一般理论。

### 2. 等变上同调与局域化回顾：Duistermaat–Heckman、Atiyah–Bott 与 WKB

时间范围 [t=00:03:01–00:25:17]；ASR 段 5–40。

**本节要回答的问题。** 为什么等变闭形式在流形上的积分可以化成不动点处的局部求和？这一公式的几何来源、适用范围和与 WKB 的关系是什么？

**板书与口述要点。** 讲者从一般设定讲起：\(M\) 带 \(G\) 作用，等变形式空间是超流形 \((\Pi TM\times\mathfrak g)/G\) 上的函数，即取值于微分形式的 \(\mathfrak g\)-函数
\[
\Omega_G^*(M)=\operatorname{Fun}\bigl((\Pi TM\times\mathfrak g)/G\bigr)
=\{\alpha:\mathfrak g\to\Omega^*(M)\mid \alpha(g^{-1}\xi g)=g^*\alpha(\xi)\}.
\]
固定 \(\phi\in\mathfrak g\)，\(\alpha_\phi\) 是 \(M\) 上的微分形式；取最高次分量可积分。若忽略边界项（或假定充分衰减），\(Z(\phi)=\int_M\alpha_\phi\) 只依赖 \(\phi\) 的共轭类，并且等变闭性给出 \(Z(\phi)=Z(\phi+\xi)\)（\(\xi\) 满足某种正规化条件）。

接着讲 Duistermaat–Heckman 的原始结果。他们研究辛商上辛形式的上同调类如何依赖矩映射能级，发现它对参数线性，从而得到：对 \((M,\omega)\) 上的 \(U(1)\) 作用、向量场 \(V\) 与哈密顿量 \(H\)（\(\iota_V\omega=dH\)），\(\dim M=2m\) 时
\[
\int_M e^{-\beta H}\frac{\omega^m}{m!}
=\sum_{p:\\,V(p)=0}\frac{e^{-\beta H(p)}}{\prod_{i=1}^{m}\beta w_i(p)} .
\]
固定点假定孤立；\(w_i(p)\) 是把作用线性化到 \(T_pM\) 后得到的权（整数）。讲者提醒权有符号/定向的约定问题，可由辛形式给一对向量定向来固定。此式可推广到环面 \(T^r\)：有多个向量场、多个化学势，分母是权与参数的内积；它不像鞍点近似那样只取最小值点，而是所有固定点都贡献，并带正负号（例如 \(S^2\) 上绕竖直轴旋转、\(H\) 为高度函数时，两个固定点贡献相减）。讲者在板上写 \(T_pM=\bigoplus_i\mathbb R^2_{w_i}\)。

WKB 解读：把 \(\beta\) 取虚，左边是振荡积分，右边是驻相点求和；通常驻相展开还有 \(\hbar\) 的高圈渐近级数，而 Duistermaat–Heckman 说这类特殊积分除一圈项外没有更高圈修正。讲者由此引出 Atiyah–Bott 的重新表述：被积对象是等变闭形式，等变微分 \(d_{\mathrm{eq}}=d+i_V\)；局域化公式对一般等变闭形式成立：
\[
Z(\phi)=\int_M\alpha_\phi^{\mathrm{top}}
=\sum_{p\in M^T}\frac{\alpha_p^{(0)}}{\prod_i\langle\phi,w_i(p)\rangle}.
\]
这里 \(\phi\) 决定一个极大环面（讲者用 Hermann Weyl 的论证：一般 \(\phi\) 生成的一参数子群在某极大环面中稠密），例如对一个迹为零的反 Hermitian \(2\times2\) 矩阵，它在 \(\mathrm{SU}(2)\) 中定义对角极大环面。

把这一套用到瞬子模空间时遇到困难：若只取规范群极大环面，固定点集不是零维，粗略地是 \(k\) 个点在 \(\mathbb R^4\) 中的位形空间（更准确是 Hilbert 概形），法丛也复杂，不能直接用固定点公式。讲者的办法是找一个更大的群作用使固定点孤立：先用较大环面算配分函数，再把额外参数送回零；就像算球面体积时先算带指数的等变体积再让 \(\beta\to0\)，各项发散在求和后相消。

**关键公式。** 以上已列出。讲者还特别给出 \(Z(\phi)=\int_M\alpha_\phi=Z(\phi+\xi)\) 与“\(\phi\) 定义极大环面”的陈述。关于 \(S^2\) 的例子只口述为练习，未写公式。

**留下的东西。** 如何为瞬子模空间找一个有孤立固定点的更大群作用？固定点长什么样？这是下一节的任务。

### 3. 从 Hilbert 概形固定点到扩大环面：\(N\) 个 Young 图作为不动点

时间范围 [t=00:25:18–00:37:57]；ASR 段 41–58。

**本节要回答的问题。** 只用规范群环面时固定点集多大？加入哪些旋转对称性后固定点变成孤立点？这些孤立点如何用组合数据标记？

**板书与口述要点。** 模空间记为 \(\mathcal M_k(N)\) 或等变版本 \(\bar{\mathcal M}_k(N)\)，是 \(\mathbb R^4\) 上 \(U(N)\) 瞬子的 Gieseker–Nakajima 模空间。只取 \(T=U(1)^N\subset U(N)\) 时，固定点集按分拆 \(k=k_1+\cdots+k_N\) 分成若干分支，每个分支是
\[
\prod_{\alpha=1}^N\operatorname{Hilb}^{k_\alpha}(\mathbb C^2),
\]
复维数为 \(2k\)（各分量维数相加）。在 ADHM 矩阵语言里，这对应 \(J=0\)、\(I\) 几乎为零、\(B_1,B_2\) 可交换并可同时对角化：联合本征值就是 \(\mathbb C^2\) 上的 \(k\) 个点。讲者说这只是粗略图像，准确的固定点集正是上述 Hilbert 概形乘积。

为了进一步降维，取保持复结构的旋转群 \(H=U(2)\subset SO(4)\)。Ω-背景的形变参数原本是 \(\mathbb R^3\) 中的向量，可旋转到固定方向，这个选择确定了复结构，也把 \(SO(4)\) 破缺到 \(U(2)\)；在 \(\mathbb R^4=\mathbb C^2\) 的坐标 \(z_1,z_2\) 上，\(U(2)\) 作用为一般酉变换，\(2\times2\) 矩阵 \((\alpha,\beta;\gamma,\delta)\)，不要求行列式为 1。最终使用
\[
U(1)^N\times U(1)^2\subset U(N)\times U(2)
\]
的极大环面：前者是常数规范变换，后者是分别旋转两个复坐标平面。其固定点是孤立的，一一对应于 \(N\) 元 Young 图 \(\lambda=(\lambda^{(1)},\dots,\lambda^{(N)})\)，总盒数 \(k=\sum_\alpha|\lambda^{(\alpha)}|\)。讲者把这些点称为模空间光滑部分上的一批特殊点（昨天画的“锥被形变光滑”的图景）。

讲者还解释了参数：\(a\in\mathfrak u(N)\otimes\mathbb C\) 是规范环面元素，在 \(a\) 对角化的基下就是 \(N\) 个复数 \(a_\alpha\)；\(\epsilon=(\epsilon_1,\epsilon_2)\) 来自四维旋转群极大环面，是引入用来正则化/简化连续固定点集的参数，所以用 \(\epsilon\) 标记；板书上 \(\epsilon_1,\epsilon_2\) 分别对应两个旋转。

**关键公式。**
\[
\mathcal M_k(N):\quad 
\mathcal M_k^T=\bigsqcup_{k_1+\cdots+k_N=k}\ \prod_{\alpha=1}^N\operatorname{Hilb}^{k_\alpha}(\mathbb C^2),
\qquad \dim_{\mathbb C}\mathcal M_k^T=2k,
\]
\[
\lambda=(\lambda^{(1)},\dots,\lambda^{(N)}),\qquad
k=\sum_{\alpha=1}^N|\lambda^{(\alpha)}|,\qquad
G_{\mathrm{loc}}=U(1)^N\times U(1)^2 .
\]

**留下的东西。** 为什么固定点恰好由 Young 图标记、ADHM 数据如何从图读出，还没有交代；这正是下一节。

### 4. ADHM 不动点方程、稳定性条件与 Young 图的组合学

时间范围 [t=00:37:57–00:53:35]；ASR 段 59–80。

**本节要回答的问题。** 给定 \(a,\epsilon_1,\epsilon_2\)，如何具体写出对应的 ADHM 数据 \((B_1,B_2,I,J)\)？为什么这些数据由 \(N\) 个 Young 图完全确定？

**板书与口述要点。** 先写固定点条件：要求 \((B_1,B_2,I,J)\) 在环面元素作用后的差别可由规范变换补回，即
\[
g^{-1}B_i g=q_iB_i,\qquad \ldots,\qquad q_i=e^{\epsilon_i},
\]
完整的 \(I,J\) 变换式讲者说「这里我通常会写错」，未逐一板书〔?〕。解这个方程等价于对稳定点求解 ADHM 矩映射方程；讲者引用一个稳定性定理而不证明：对任意子空间 \(K'\subset K\)，若 \(\operatorname{im}I\subset K'\) 且 \(K'\) 在 \(B_1,B_2\) 下不变，则 \(K'=0\) 或 \(K'=K\)。这样只剩全纯数据，不用再处理带 dagger 的方程。

固定点对应环面 \(T_G\times T_H\) 在 \(\mathbb C^K\) 上的表示。\(K\) 先按规范 \(U(1)^N\) 的特征值 \(a_\alpha\) 分解为 \(K=\bigoplus_\alpha K_\alpha\)，再按旋转环面的权分解
\[
K_\alpha=\bigoplus_{i,j}K_{\alpha,ij},\qquad
\text{权为 }a_\alpha+(i-1)\epsilon_1+(j-1)\epsilon_2 .
\]
允许出现的 \((i,j)\) 恰好构成一张 Young 图 \(\lambda^{(\alpha)}\)。显式地：
\[
J=0,\qquad I\,e_\alpha=(\alpha;1,1),
\]
\[
B_1(\alpha;i,j)=(\alpha;i+1,j)\ \text{若该盒存在，否则为 }0,
\]
\[
B_2(\alpha;i,j)=(\alpha;i,j+1)\ \text{若该盒存在，否则为 }0.
\]
讲者举例：若图是一行六盒，则 \(B_1\) 是一个长度 6 的 Jordan 块，\(B_2=0\)；一般图则有更复杂的行列平移。板书画了带行列坐标的 Young 图，并写 \(|\lambda|=\lambda_1+\lambda_2+\cdots\) 为盒数。

有了固定点，还要算局域化公式的分母：把方程在固定点处线性化，取切空间（线性化方程的核模去规范线性化的像）。记变分为 \((\delta B_1,\delta B_2,\delta I,\delta J)\)，满足
\[
\delta B_1 B_2+B_1\delta B_2+\delta I\,J+I\,\delta J=0
\]
（模去由 \(\psi\in\mathfrak{gl}_K\) 生成的规范方向）。切空间是这一线性化映射的核模去规范方向；环面在其上的权 \(w_i\) 就是分母中的线性函数，总数为模空间的复维数 \(2kN\)。讲者强调这一步的细节需要计算，但结果可以打包成下一节的特征标。

**关键公式。** 以上已列。权的一般形式 \(a_\alpha+(i-1)\epsilon_1+(j-1)\epsilon_2\) 由口述与板上盒坐标一致；切空间维数 \(2kN\) 由口述明确给出。

**留下的东西。** 线性化后权的具体枚举没有在黑板上写完，讲者直接给出打包后的结果。接下来是配分函数的最终公式。

### 5. 瞬子配分函数：切空间特征标与 plethystic 指数

时间范围 [t=00:53:35–01:03:21]；ASR 段 81–94。

**本节要回答的问题。** 把 \(2kN\) 个权乘起来写成分母后，能否用一个统一的对象把 N 元分拆求和写紧凑？为什么展开后只有正项？

**板书与口述要点。** 瞬子配分函数是 \(a,\epsilon,\lambda\)（此处 \(\lambda\) 是瞬子 fugacity）的函数，对所有 \(N\) 元分拆求和，每张图 \(\lambda^{(\alpha)}\) 贡献 \(\Lambda^{2N|\lambda^{(\alpha)}|}\)，总权重 \(\Lambda^{2Nk}\)，\(k=\sum_\alpha|\lambda^{(\alpha)}|\)。盒数权重是容易的部分，困难的是权的乘积。讲者先把权之和写成特征标：令 \(q_i=e^{\epsilon_i}\)，\(N=N(a)=\sum_{\alpha=1}^N e^{a_\alpha}\)，\(K=K(\lambda)=\sum_{e\in\lambda}e^{c(e)}\)，星号把 \(a\to-a,\epsilon\to-\epsilon\)，则
\[
\sum_{i=1}^{2k} e^{w_i(a,\epsilon)}
=NK^*+N^*Kq_1q_2-KK^*(1-q_1)(1-q_2).
\]
这是 \(T_p\bar{\mathcal M}_k(N)\) 的特征标。讲者强调：括号展开后大量项相消，最后只剩正项，这反映了模空间的光滑性。若知道指数和，要还原成权的乘积，就使用 plethystic 指数：
\[
\mathcal E\!\left[\sum_i e^{w_i}\right]=\prod_i\frac{1}{1-e^{w_i}}.
\]
这里在黑板左侧还写了“Plethystic exponents to pack the weights”以及虚拟特征标 \(K\mapsto K(1-q_1)(1-q_2)\) 的口述；讲者说这个对象可把表达式进一步压缩。

内容（content）函数定义为
\[
c(\square_{\alpha,i,j})=a_\alpha+\epsilon_1(i-1)+\epsilon_2(j-1),
\]
它把一张图中的所有盒子映射到复平面上的一片点（“把盒子铺成复平面上的点”）。利用这一函数，特征标可改写成“可加盒减去可拆盒”的差。

**关键公式。** 上述特征标与 plethystic 指数是本节的核心；完整配分函数写成
\[
Z^{\mathrm{inst}}(a,\epsilon,\Lambda)
=\sum_{\lambda=(\lambda^{(1)},\dots,\lambda^{(N)})}\Lambda^{2Nk}\,
\mathcal E\!\left[-\frac{S_\lambda S_\lambda^*}{(1-q_1)(1-q_2)}
+\frac{NN^*}{(1-q_1)(1-q_2)}\right],
\]
其中 \(k=\sum_\alpha|\lambda^{(\alpha)}|\)，\(S_\lambda\) 的定义见下一节；板书的求和号下写“N-tuples of partitions”，全局因子 \(\Lambda^{2Nk}\) 在 1:12:00 的 \(k\)-求和式 \(\sum_k\Lambda^{2kN}\int_{\mathcal M_k(N)}\) 中已出现。

**留下的东西。** \(S_\lambda\) 与角盒的公式、微扰因子以及为什么可以把它写成指数，是下一节；讲者说时间不够，无法细讲把无穷指数和转成乘积的规则。

### 6. 内容函数、\(S_\pm\) 与紧致公式；微扰因子、Barnes 双 Gamma 与 BPS/CFT

时间范围 [t=01:03:21–01:20:40]；ASR 段 95–121。

**本节要回答的问题。** 配分函数的紧凑公式里 \(S_\lambda\) 到底是什么？为什么还要乘一个微扰因子？Barnes 双 Gamma 函数为何在四维瞬子计数中出现？

**板书与口述要点。** 对每张 Young 图，把能往图上加一个盒子仍成图的角盒记为 \(S_+\)（板书画成黄色），能拆掉的角盒记为 \(S_-\)（粉色）。每张图可加盒数比可拆盒数多 1，\(N\) 张图总差为 \(N\)。定义
\[
S_\lambda=N-K(1-q_1)(1-q_2)
=\sum_{e\in S_+}e^{c(e)}
-\sum_{e\in S_-}e^{c(e)+\epsilon_1+\epsilon_2},
\]
其中 \(N,N^*\) 是空图时的值；这张公式由板书 1:28:00 处逐字读出（右端第二项的 \(\epsilon_1+\epsilon_2\) 在指数上，字形较小但可辨）。于是配分函数写成
\[
Z^{\mathrm{inst}}(a,\epsilon,\Lambda)
=\sum_{\lambda=(\lambda^{(1)},\dots,\lambda^{(N)})}
\mathcal E\!\left[-\frac{S_\lambda S_\lambda^*}{(1-q_1)(1-q_2)}
+\frac{NN^*}{(1-q_1)(1-q_2)}\right],
\]
讲者口述认为 \(S_\lambda\) 的收敛性由分子中 \(NN^*\) 项保证（“这个级数会是有限的，因为这一项会抵掉无穷部分”）。板书还写了恒等式
\[
NK^*+N^*Kq_1q_2-KK^*(1-q_1)(1-q_2)
\]
作为切空间特征标的另一种写法。

接着讲微扰部分。若仔细设置 \(\mathbb R^4\) 上的路径积分和无穷远边界条件，除瞬子扇区外还有一个单圈费曼图贡献，即使在零瞬子扇区也存在，且依赖矢量多重态标量 \(\sigma\) 与 \(\epsilon\)。它正好抵消瞬子配分函数中的无限部分，使完整配分函数
\[
Z=Z^{\mathrm{pert}}Z^{\mathrm{inst}}
\]
具有更简单的形式。讲者用 zeta 正则化定义这个行列式：对 s 充分大时收敛的积分 \(\Gamma(s)\int_0^\infty \frac{dt}{t}t^s(\cdots)\) 解析延拓，在 \(s=0\) 取导数；结果是 Barnes 双 Gamma 函数的比值。板上写出其函数方程
\[
\frac{\Gamma_2(x+\epsilon_1)\Gamma_2(x+\epsilon_2)}
{\Gamma_2(x)\Gamma_2(x+\epsilon_1+\epsilon_2)}=x .
\]
普通 Gamma 函数满足一阶差分方程，双 Gamma 满足带两个步长的二阶差分方程；二维持局域化给出普通 Gamma，四维瞬子计数给出双 Gamma。讲者提到 Dorn–Otto–Zamolodchikov 用双 Gamma 写二维 Liouville 三点函数，并说这类函数出现在几乎所有非有理二维 CFT 计算中，虽然它们的“自然居所”是四维全纯理论。以此为引子，他点出 BPS/CFT 对应：四维（有时提升到五、六维）超对称理论中 BPS 扇区的计算，等于二维 CFT 的共形块相关函数（或其 q-形变），这一观察已有 22 年。

**关键公式。** 以上 \(S_\lambda\)、\(Z^{\mathrm{inst}}\)、\(\Gamma_2\) 函数方程均已列出。讲者口述的 zeta 积分细节和 Barnes 函数具体定义没有完整板书，故只给结构性描述。

**留下的东西。** 为什么 Barnes 双 Gamma 一定出现在二维 CFT 中，讲者说「原因仍然神秘」；微扰配分函数的严格推导被留到问答。

### 7. 可观测量的量子形变：\(Y(x)\)、qq-character 与 Seiberg–Witten 曲线

时间范围 [t=01:20:40–01:32:41]；ASR 段 122–139。

**本节要回答的问题。** 有了配分函数，能插入什么局域可观测量？Ω-背景使 \(Q\) 发生什么变化？如何从生成函数的极点结构读出 Seiberg–Witten 几何？

**板书与口述要点。** 讲者说还欠一个可观测量：昨天讨论的 \(Q\) 微分作用在伴随标量 \(\sigma\) 的不变多项式上，给出局域可观测量 \(P(\sigma(x))\)。加入 \(\epsilon\) 后，理论被形变，\(Q\) 变成同时包含规范变换与时空旋转的等变 de Rham 微分，于是规范不变的 \(\sigma\) 函数只在旋转不动点 \(x=0\) 处才 \(Q\)-闭；但因为位置平移不改变期望值，可以把所有局域可观测量插在原点。于是只需计算插在原点的不变多项式期望值。讲者引入所有单迹算符的生成函数（板上带引号地称为“\(\det(x-\sigma)\)”）：
\[
Y(x)=x^N\exp\!\left(\sum_{l=1}^\infty-\frac{1}{lx^l}\operatorname{Tr}\sigma^l\right).
\]
对普通 \(n\times n\) 矩阵，这个级数可求和成 \(\det(x-\sigma)\) 的多项式；但在规范理论中 \(\operatorname{Tr}\sigma^l\) 是量子算符，其乘积不满足普通矩阵关系，所以 \(\langle Y(x)\rangle\) 不必是 \(x\) 的多项式。讲者给出（板书画出并标“rational with degree N”）：
\[
\langle Y(x)\rangle
=\sum_{\lambda}\frac{Z_\lambda(a,\epsilon,\Lambda)\,
\prod_{\square\in S_+}\bigl(x-c(\square)\bigr)}
{\prod_{\square\in S_-}\bigl(x-\epsilon_1-\epsilon_2-c(\square)\bigr)} .
\]
分子来自可加盒，分母来自可拆盒；因此这是一个在可拆角盒的内容处有极点的有理函数，瞬子荷越高极点越多。讲者说，令人惊奇的是，可以找到这些可观测量的一个巧妙组合，使极点全部相消，于是得到 \(x\) 的 \(N\) 次多项式——这正是量子 Seiberg–Witten 几何的起点。具体是哪个组合，讲者只说“如下可观测量”而未写清〔?〕。

接着讲极限 \(\epsilon\to0\)：此时求和由一张非常大的 Young 图（很大的瞬子荷）主导，期望值退化为一个代数关系，即 Seiberg–Witten 曲线，编码纯 \(N=2\) \(U(N)\) 超 Yang–Mills 的低能有效物理。讲者说这部分只给“一瞥”，没有展开证明。

**关键公式。** \(Y(x)\) 的定义和 \(\langle Y(x)\rangle\) 的有理函数表达式均按板书与口述整理；极点相消后的多项式组合与 Seiberg–Witten 曲线方程未写出，留作〔?〕。

**留下的东西。** 极点相消的具体组合、\(\epsilon\to0\) 下大图极限的严格论证、以及由此得到的曲线方程，均未完成；讲者说时间不够，明天/后续再讲。

### 8. 问答：微扰部分从何而来、预势的跑动与 Vershik–Kerov 极限形状

时间范围 [t=01:32:47–01:40:37]；ASR 段 140–154。

**本节要回答的问题。** 若 \(N=2\) 配分函数是瞬子扇区之和，微扰因子从何而来？它的单圈计算如何体现渐近自由？大 Young 图极限与随机分拆的极限形状理论有何关系？

**板书与口述要点。** 提问者问：完整配分函数为何有微扰部分？讲者答：它一直在那里，看零瞬子扇区（空图，\(k=0\)）就能看到——这是围绕平凡规范场 \(A=0\) 的涨落积分，是一个非平凡的行列式之比，依赖标量 \(\sigma\) 与 \(\epsilon\)。随后他给出更具体的推导图像：把 \(\mathbb R^4\)（原点附近局部解析）上的规范场展开成幂级数，\(A_\mu(x)\) 按多指标展开；在超对称下要求解 \(F^+=0\)，把这些方程也展开，再减去方程个数与规范变换个数，发现并非全部相消，剩下的是全纯规范变换，其权为 \(a_\alpha-a_\beta+\epsilon_1\cdot(\text{指标})\) 等。对这些全纯规范变换取乘积就得到微扰配分函数，用 Barnes 双 Gamma 表示。其渐近行为是
\[
\exp\!\left[\frac{1}{\epsilon_1\epsilon_2}
\sum_{\alpha,\beta}(a_\alpha-a_\beta)^2
\log\frac{a_\alpha-a_\beta}{\Lambda_{UV}}+\cdots\right]
\]
（ASR 在指数中的系数、\((a_\alpha-a_\beta)^2\) 与 \(-3/2\) 项上含糊，故只保留结构〔?〕）；它需要与裸耦合 \(\tau_0(\Lambda_{UV})\) 合并成有限标度 \(\Lambda\)，这正是 1980 年代算出的微扰预势。对数项反映渐近自由：在 \(U(N)\) 破缺到极大环面的阿贝尔背景中，有带 \(U(1)_\alpha,U(1)_\beta\) 荷的 \(W\) 玻色子跑动，直到能标降到 \(W\) 质量以下，跑动停止。讲者说「这是一个复杂的故事，我今天只能给你们一些片段」。

最后提问：大 Young 图极限是否与 Vershik–Kerov 极限形状有关？讲者答这是其推广；Vershik–Kerov 情形对应 \(N=1\)，当 \(\epsilon_1=-\epsilon_2\)、\(N=1\) 时正是 Vershik–Kerov–Logan–Shepp 的极限形状，此时 Seiberg–Witten 曲线就是反正弦律背后的代数曲线，可作为该结果的快捷推导。讲者说这是“1970 年代的故事”。

**关键公式。** 问答中的微扰渐近式与 \(F^+=0\) 仅口述；\(\Gamma_2\) 的函数方程已在第 6 节列出。Vershik–Kerov 的极限形状方程未在黑板上写出，讲者只说明对应关系。

**留下的东西。** 微扰配分函数的完整细节、预势归一化、以及极限形状与曲线对应的一般证明没有展开；剩余问题留到咖啡时间。

## 讲者留下的问题与未完成事项

1. \(\lambda\) 的实归一化没有给出，只作为 fugacity 使用；Gieseker–Nakajima 模空间的数学定义也被略过。
2. 从「只取规范环面时固定点不孤立」到「加入 \(U(2)\) 旋转环面」的论证只给了物理图像，未证明稳定点与 Young 图的等价（讲者明确说「我不解这个方程，只引用结果」）。
3. 切空间线性化的具体权枚举没有在黑板上逐项完成，直接跳到特征标与 plethystic 打包；把无穷指数和转成乘积的规则「没有时间解释」。
4. 极点相消得到 \(N\) 次多项式的「如下可观测量」没有写清；\(\epsilon\to0\) 时大图主导与 Seiberg–Witten 曲线的论证只是轮廓。
5. 微扰配分函数的 zeta 正则化、裸耦合与 \(\Lambda\) 的合并细节，以及 \(-3/2\) 项，讲者说只能给「一瞥」；关于 Barnes 双 Gamma 在二维 CFT 中普遍出现的「原因仍然神秘」。
6. 剩余问题留到 coffee break；关于更一般理论（含物质、其他维数）的推广只作为承诺提出，本讲没有展开。

## 术语与记号表

| 术语 | 译名 | 本讲中的用法 |
| --- | --- | --- |
| instanton | 瞬子 | \(\mathbb R^4\) 上有限作用量、反自对偶的规范场解 |
| moduli space of instantons | 瞬子模空间 | \(\mathcal M_k(N)\) 的物理名称；数学上是 Gieseker–Nakajima 空间 |
| equivariant localization | 等变局域化 | 把等变闭形式积分化为固定点求和 |
| equivariant cohomology | 等变上同调 | 等变形式的上同调，\(d_{\mathrm{eq}}=d+i_V\) 闭合 |
| fixed point | 不动点 | 环面作用的不动点，本讲中由 \(N\) 元 Young 图标记 |
| equivariant parameter | 等变参数 | 本讲的 \(a_\alpha,\epsilon_1,\epsilon_2\)；也作化学势/fugacity |
| Hilbert scheme | Hilbert 概形 | \(\operatorname{Hilb}^k(\mathbb C^2)\)，只取规范环面时的固定点分支 |
| Young diagram | 杨图 | 盒数为 \(k\) 的分拆图形，画成带行列坐标的格图 |
| partitions | 分拆 | 整数分拆；\(N\) 元分拆标记孤立的固定点 |
| instanton partition function | 瞬子配分函数 | \(Z^{\mathrm{inst}}(a,\epsilon,\Lambda)\)，对 \(N\) 元分拆求和 |
| Nekrasov partition function | Nekrasov 配分函数 | 通常指含瞬子与微扰部分的规范理论配分函数 |
| plethystic exponential | plethystic 指数 | 把权的指数和转成乘积的生成操作 \(\mathcal E[\sum e^{w_i}]\) |
| Seiberg–Witten curve | Seiberg–Witten 曲线 | \(\epsilon\to0\) 极限下由期望值退化得到的代数曲线 |
| prepotential | 预势 | \(N=2\) 低能有效作用量的全纯函数；微扰部分由单圈给出 |
| BPS/CFT correspondence | BPS/CFT 对应 | 四维 BPS 扇区计算等于二维 CFT 共形块相关函数 |

记号说明：\(a_\alpha\) 为 \(a\in\mathfrak u(N)\) 的对角分量；\(\epsilon_1,\epsilon_2\) 为旋转环面参数；\(q_i=e^{\epsilon_i}\)；\(c(\square)=a_\alpha+(i-1)\epsilon_1+(j-1)\epsilon_2\) 为内容；\(S_+\)（黄）与 \(S_-\)（粉）为可加/可拆角盒；\(N=\sum_\alpha e^{a_\alpha}\)、\(K=\sum_{e\in\lambda}e^{c(e)}\)；星号 \(*\) 表示 \(a\to-a,\epsilon\to-\epsilon\)；\(\mathcal E\) 为 plethystic 指数。

## 时间轴

| 时间 | 内容 | 对应小节 |
| --- | --- | --- |
| 00:00:01 | 昨天 ADHM 回顾；Gieseker–Nakajima 模空间、\(U(N)\) 与等变积分 | 1 |
| 00:03:01 | 等变上同调设定；Duistermaat–Heckman 公式 | 2 |
| 00:12:00 | Atiyah–Bott 固定点公式、WKB 与高圈问题 | 2 |
| 00:20:00 | 瞬子模空间的固定点困难；扩大环面的策略 | 2 |
| 00:25:18 | 规范环面固定点 = Hilbert 概形乘积；加入 \(U(2)\) | 3 |
| 00:37:57 | 固定点方程、稳定性、Young 图与 \(B_1,B_2,I,J\) | 4 |
| 00:48:00 | Young 图坐标、Box 平移、Jordan 块例子 | 4 |
| 00:53:35 | 切空间特征标；plethystic 指数；\(Z^{inst}\) | 5 |
| 01:03:21 | 虚拟特征标、内容函数、\(S_\pm\) 与紧致公式 | 6 |
| 01:12:00 | 模空间积分与 \(N\) 元分拆求和的对应（板书） | 6 |
| 01:15:00 | 微扰因子、zeta 正则化、Barnes 双 Gamma、BPS/CFT | 6 |
| 01:20:40 | 可观测量、\(Q_\epsilon\) 形变、\(Y(x)\) 与 qq-character | 7 |
| 01:28:00 | \(\langle Y(x)\rangle\) 的有理函数表达式；极点相消；SW 极限 | 7 |
| 01:32:47 | 问答：微扰因子的单圈来源、预势跑动、Vershik–Kerov | 8 |
| 01:40:37 | 结束，剩余问题留到咖啡时间 | 8 |

## 方法与可信度

- **语料处理。** 原始 ASR 共 155 段（JSON 下标 0–154），全部通读；按 240 s 联络表通览全讲，并对 0:12、0:24、1:12、1:20、1:28、1:36 等关键时间抽帧读板书（`frame_at.py`；录像 852×480，个别小字仍难辨）。纠错表 `source/p04/BLK-004_p04_fixes.tsv` 共 60 行，实测命中并替换 109 处；未改动原始 ASR。
- **纠错类型。** 主要是专名与术语的同音误识：moduli→modular、Duistermaat–Heckman（ASR 多种拼法）、Atiyah–Bott、Seiberg–Witten（Zyberg-Whitman/Zabrik-Witten）、Vershik–Kerov–Logan–Shepp、Zamolodchikov、Barnes 双 Gamma、plethystic（platistic/pretistic/logistic）、Young diagram（Yang diagram）、\(U(N)\)/\(SU(N)\)/\(U(1)\)、Hilbert 概形、equivariant、stability 等；另修正少量数学词（anti-Hermitian、de Rham differential、\(F^+=0\)、\(S S^*\)）。
- **保留的不确定处。** 开场 \(U(N)\) 理由的 “noncommutative space” 虽按读音修正，语义仍有歧义；第 4 节固定点方程中 \(I,J\) 的写法和第 7 节极点相消的具体组合未完整板书；第 8 节微扰渐近式的系数与 \(-3/2\) 项 ASR 含糊。这些在正文以〔?〕标出，未自行补全。
- **整理级别。** B 级：以 ASR 与联络表/抽帧为主，未逐条回放录像；所有整理者补充均以「整理者按：」或明确说明标出。第 3 步只生成翻译批次（11 个 batch），未自行翻译。


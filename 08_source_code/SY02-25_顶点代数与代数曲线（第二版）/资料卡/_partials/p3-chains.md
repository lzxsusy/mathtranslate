# Part III 论证链（第 11–15 章）

> 说明：链中「卡 id」指向 `p3-concepts.tsv` 或 `p3-statements.tsv` 的同名条目；括号内为原书印刷页。

### 链 1：自由场实现如何把 KZ 方程的解写成积分

- 问题：$\fg$ 上的 KZ 方程组是高维超几何型方程组，怎样用自由场把它的解显式写出来？
- 起点：SY02-25.concept.semi-infinite-delta（205）
- 步骤：
  1. SY02-25.concept.semi-infinite-delta（205）：取 $\KK=\C((t))$、$\OO=\C[[t]]$、$\Omega_\KK=\KK\,dt$，把 §11.3 的外尔代数完备化为 $\widetilde A$，其模 $M$ 是支集在 $\OO\oplus\Omega_\OO$ 上的 $\delta$ 函数模，即「半无限」子空间上的泛函。
  2. SY02-25.stmt.12.1.6（206）：$\widetilde A_{\le1}$ 是李代数、$\widetilde A_0\simeq\Fun\KK$ 是理想、商同构于 $\Vect\KK$，故半无限对象自带一层「函数—向量场」正合列，水平（中心扩张类）只能从二层上同调读出。
  3. SY02-25.stmt.12.2.6（211）：在 $M$ 上取正规序与收缩，Wick 公式把任意两个正规序单项式的 OPE 展成所有配对求和——这是后面一切 OPE 计算的引擎。
  4. SY02-25.stmt.12.2.13（214）：把这套 OPE 直接算到底，得水平 $-2$ 的 $\widehat{\fsl}_2$ 嵌入；warrant 是 (12.2.1) 的扩张类在 $L\fsl_2$ 上的限制恰为水平 $-2$ 的中心扩张类。
  5. SY02-25.stmt.12.3.1（214）：把水平 $-2$ 的嵌入形变为水平 $k$——$e(z)\mapsto a(z)$、$h(z)\mapsto-2{:}a^*(z)a(z){:}+b(z)$、$f(z)\mapsto-{:}a^*(z)^2a(z){:}+k\partial_za^*(z)+a^*(z)b(z)$，常数项由 $k$ 控制。
  6. SY02-25.concept.wakimoto-module（215）：张量 Fock 表示得 $W_{\nu,k}=M\otimes\pi^{2(k+2)}_\nu$，其对顶点代数是 $V_k(\fsl_2)$、对李代数是水平 $k$ 的 $\widehat{\fsl}_2$。
  7. SY02-25.stmt.12.3.10（217）：对一般 $\fg$ 同样有单同态 $V_k(\fg)\to W_k$ 与 $\widehat\fg\to U(W_k)$，$K\mapsto k$——自由场实现不依赖 $\fsl_2$ 的特殊性。
  8. SY02-25.stmt.14.2.2（238）：在 $W_k$ 中取奇异向量 $B=a_{-1}v_{-2,k}$，算出 $e_nB=h_nB=0\ (n\ge0)$、$f_nB=0\ (n>1)$、$f_1B=-(k+2)v_{-2,k}$，于是 $f(z)Y(B,w)$ 的极点只剩 $1/(z-w)$ 与 $1/(z-w)^2$ 两项。
  9. SY02-25.stmt.14.3.2（241）：把多出的 $w_j$ 积掉——这两个极点在 $\Omega^{1}(\C-\{w_j\})$ 的 de Rham 复形里都是恰当形式，沿闭链积分为零，剩下的积分满足 $z$ 变量的 KZ 方程。
- 收口：SY02-25.stmt.14.3.2（241）——KZ 方程的解写成 $\int_{\Delta_{\mathbf z}}\Phi(\mathbf z;\mathbf w)dw_1\cdots dw_m$，取值于 $\bigotimes_{i=1}^n M_{\lambda_i}$。
- 反事实：若缺第 8 步的奇异向量计算，$f(z)Y(B,w)$ 的 $1/(z-w)$ 极点无法化为全导数，积分就不是 KZ 的解；若缺第 3 步的 Wick 公式，第 4–5 步的 OPE 计算无从下手。

### 链 2：共形块丛上的平坦联络怎样变成 KZ 方程组

- 问题：共形块空间随基点 $x_i$ 变动时，为什么满足一个正则奇异的完整方程组？
- 起点：SY02-25.concept.conformal-block（223）
- 步骤：
  1. SY02-25.concept.conformal-block（223）：亏格零时共形块可写成不变泛函空间 $\mathcal C_{\pi^\kappa}(\mathbb P^1,(x_i),(\pi^\kappa_{\nu_i})_{i=1}^N)=\Hom_{\mathcal H_{\vec x}}(\pi^\kappa_{\vec\nu},\C)$。
  2. SY02-25.stmt.13.1.5（223）：用 Čech 分解算这个交集，得它等于 $\C$（若 $\sum_i\nu_i=0$）或 $0$——维数不随 $x_i$ 变动。
  3. SY02-25.concept.corrected-conformal-block（224）：通常的共形块对共形向量的选取敏感，故改取 $\mathcal H^0_{\vec x}$-不变泛函，得恒一维的修正共形块空间 $\mathcal C^0(\vec x,\pi^\kappa_{\vec\nu})$。
  4. SY02-25.concept.flat-connection（226）：修正后的一维空间拼成线丛 $\mathcal L$，它带 $\mathcal C_N$ 上的自然平坦联络；平凡化后即一族交换的一阶算子 $\nabla_i$，沿水平截面的方向导数就是 $\nabla_i$。
  5. SY02-25.stmt.13.2.3（226）：交换性 $[\nabla_i,\nabla_j]=0$ 与「$\nabla_i$ 规范化 $\mathcal H^0_{\mathbf x}$」由逐项交换子计算得到——这是「平坦」二字的实质内容，不是定义。
  6. SY02-25.stmt.13.2.6（228）：海森堡情形下算子显式为 $\nabla_i=\frac{\partial}{\partial x_i}-\frac{1}{\kappa}\sum_{j\ne i}\frac{\nu_i\nu_j}{x_i-x_j}$，其解由 $\prod_{i<j}(x_i-x_j)^{\nu_i\nu_j/\kappa}$ 张成。
  7. SY02-25.stmt.13.3.7（231）：换成 $V_k(\fg)$ 后同样的交换性成立，算子为 $\nabla_i=\frac{\partial}{\partial x_i}-\frac{1}{k+h^\vee}\Xi_i$，$\Xi_i=\sum_{j\ne i}\frac{\Omega_{ij}}{x_i-x_j}$，$\Omega=\sum_a J_a\otimes J^a$。
  8. SY02-25.concept.kz-equation（232）：$\nabla_i\Phi=0$ 即 $(k+h^\vee)\frac{\partial}{\partial x_i}\Phi=\Xi_i\Phi$——KZ 方程组就是这条平坦联络的水平性条件；正则奇异性沿对角线 $x_i=x_j$。
  9. SY02-25.concept.gauss-manin-connection（242）：再换视角，水平截面由纤维闭链上的积分给出，故 KZ 联络等于某个 Gauss–Manin 联络——这解释了第 2 步的一维性为何是「局部系统」式的。
- 收口：SY02-25.concept.kz-equation（232）——KZ 方程 = 共形块丛平坦联络的水平截面方程。
- 反事实：若不做第 3 步的「修正」，共形块随共形向量改变而改变，丛没有典范平凡化，第 6–7 步的显式公式无从写出；若缺第 5 步的交换性，$\nabla_i$ 只是若干算子而非平坦联络，KZ 方程组的可积性失去保证。

### 链 3：W-代数的三重身份——上同调、生成元、核之交

- 问题：W-代数究竟该定义成什么？量子 Drinfeld–Sokolov 约化、重构定理、筛选算子三种说法为何一致？
- 起点：SY02-25.concept.brst-complex（247）
- 步骤：
  1. SY02-25.concept.brst-complex（247）：取 $\fn_+((t))$ 的 Clifford 顶点超代数，用标准微分 $d_{st}$ 与特征标 $\chi$（$\chi(e^\alpha_n)=1$ 当 $\alpha$ 单根且 $n=-1$，否则 $0$）造出 $d=d_{st}+\chi$，$d^2=0$。
  2. SY02-25.concept.semi-infinite-cohomology（247）：这个复形正是 $\fn_+((t))$ 系数在 $V_k(\fg)\otimes\C_\chi$ 中的半无限上同调标准复形，记其（按荷分次的）上同调为 $H^\bullet_k(\fg)$。
  3. SY02-25.stmt.15.1.9（249）：用谱序列把 $C^\bullet_k(\fg)_0$ 约化到 $\mathcal V(\fa_-)$，其余上同调为零，于是 $H^0_k(\fg)=\mathcal W_k(\fg)$ 且 $H^i_k=0\ (i\ne0)$——复形的「零阶」才是 W-代数。
  4. SY02-25.stmt.15.1.9（249）：在 $\mathcal V(\fa_-)$ 中写出单项式基，得 $\mathcal W_k(\fg)$ 由 $\ell$ 个元素 $W_i$（次数 $d_i+1$，$d_i$ 为指数）按重构定理生成——这是第一个具体描述。
  5. SY02-25.concept.screening-operator（262）：换一个角度，把 $\mathcal W_k(\fg)$ 实现为海森堡顶点代数 $\pi_0$ 的顶点子代数，用筛选算子 $\int V_{-\alpha_i/\nu}(z)dz$（$\nu=\sqrt{k+h^\vee}$）把多余的自由度切掉。
  6. SY02-25.stmt.15.4.12（262）：核之交恰好等于 $\mathcal W_k(\fg)$，即 $\mathcal W_k(\fg)=\bigcap_{i=1}^{\ell}\Ker\int V_{-\alpha_i/\nu}(z)dz$——这是第二个具体描述。
  7. SY02-25.stmt.15.4.12（262）：之所以恰好相等而不只是包含，是因为生成场 $W_i(z)$ 有显式表达（$\fsl_n$ 时即 $\overline h^i(z)$），它落在每个核里，且次数已占满 $\pi_0$ 的独立生成元。
  8. SY02-25.stmt.15.4.16（264）：这条自由场描述还给出对偶性——把根与对偶根互换，$\mathcal W_k(\fg)\simeq\mathcal W_{k'}({}^L\fg)$，参数满足 $(k+h^\vee)r^\vee=(k'+{}^Lh^\vee)^{-1}$。
  9. SY02-25.concept.langlands-dual-lie-algebra（264）：对偶性把 W-代数与 Langlands 对偶群 ${}^LG$ 的几何（${}^LH$-丛上的联络）接起来，与 §12.3.8 的注相呼应。
- 收口：SY02-25.stmt.15.4.16（264）——上同调定义与自由场定义在 Langlands 对偶下互相印证。
- 反事实：若缺第 3 步的谱序列退化，就无法断言 $H^i_k=0\ (i\ne0)$，$\mathcal W_k$ 只是复形而非顶点代数；若缺第 6 步的生成元显式表达，筛选算子核之交可能严格大于 $\mathcal W_k$，第 7 步的对偶性也就无从建立。

# gaiotto21 资料卡索引

共 30 张：概念卡 30 张、例子卡 0 张、推导卡 0 张。

## 轨道 §1

**概念卡**

- [解析几何 Langlands 的顶点代数路线](concepts/analytic-gl-vertex-program.md) —— 用二维手征代数（辛玻色子）的关联函数，去解解析几何 Langlands 中出现的微分方程与积分方程；亏格零时这些方程与解都能显式写出。
- [$\mathfrak{sl}_2$ Gaudin 哈密顿量](concepts/gaudin-hamiltonians.md) —— 由 $n$ 个位置上的 $\mathfrak{sl}_2$ 生成元 $e_i,f_i,h_i$ 两两耦合而成的哈密顿量 $H_i$，是解析 GL 微分方程的核心对象。
- [核的交织关系](concepts/kernel-intertwining.md) —— $K_3$ 被三组 Gaudin 哈密顿量以同一特征值作用，并且对三组变量的同时 $\mathfrak{sl}_2$ 旋转不变。
- [乘法核 $K_3$](concepts/multiplication-kernel.md) —— $K_3=1/\sqrt{\det A}$ 是三组变量 $x,x',x''$ 的多值函数，作为 $\mathcal V_{\mathfrak{sl}_2,3}$ 的球面关联函数实现三组 Gaudin 哈密顿量的交织。

## 轨道 §1.1

**概念卡**

- [分式线性协变](concepts/fractional-linear-covariance.md) —— $K_3$ 在 $x_i\mapsto(ax_i+b)/(cx_i+d)$ 下乘以 $\prod_i(cx_i+d)$，这是 (1.4) 的整体协变版本。
- [非手征核与实核](concepts/nonchiral-and-real-kernels.md) —— 把手征理论与其反手征版本组合成真 2d CFT $T_{\mathfrak{sl}_2,3}$，得到单值核 $1/|\det A|$；在盘/十字帽上由反射技巧得到实核 $\theta(\det A)/\sqrt{\det A}$。

## 轨道 §1.2

**概念卡**

- [Hecke 算子与谱流 Ward 恒等式](concepts/hecke-operators.md) —— 解析 GL 中的 Hecke 算子 $H^S(z)$ 是谱流 Ward 恒等式的解；对 $T_{\mathfrak{sl}_2,3}$，三个 $SL(2)$ 因子的 $S(z)$ 相同，故三组 Hecke 算子也相同。

## 轨道 §1.3

**概念卡**

- [一般权与积分表示](concepts/general-weights.md) —— 把 $\mathfrak{sl}_2$ 生成元改成自旋 $j_i$ 的形式后，核由围道积分 $\int\prod_i\lambda_i^{-2j_i-1}d\lambda_i\,e^{-\lambda^tA\lambda}$ 给出；非手征单值核用复积分。

## 轨道 §2.1

**概念卡**

- [辛玻色子](concepts/symplectic-bosons.md) —— $2n$ 个维度 $\tfrac12$ 的玻色 $\beta\gamma$ 系统，具有 $Sp(2n)$ 整体对称性；其双线性流构成临界水平 $-\tfrac12$ 的 Kac-Moody 代数。

## 轨道 §2.2

**概念卡**

- [经典解、零模与 $V_v$ 的模](concepts/classical-solution.md) —— 关联函数发散的位置对应 $Z^a$ 的经典解（零模）；$V_v$ 生成的模由 $|v;m\rangle$ 张成，模式作用给出 $\mathbb{CP}^{2n-1}$ 上的 D 模结构。
- [关联函数与行列式公式](concepts/correlation-determinant.md) —— 指数型顶点算子的球面关联函数化为高斯积分，结果为 $1/\sqrt{\det M}$；$M$ 的零本征向量对应经典零模，使关联函数发散。
- [Neveu-Schwarz 顶点算子 $V_v$](concepts/ns-vertex-operators.md) —— NS 扇区的顶点算子是辛玻色子绕其单值的算子，模式指标为半整数；非真空模算子可用拉格朗日乘子写成 $V_v=\oint d\lambda\,e^{\lambda v_aZ^a}\simeq\delta(v_aZ^a)$。

## 轨道 §2.3

**概念卡**

- [子代数初级与纯向量](concepts/subalgebra-primaries.md) —— 当辛玻色子取约化群 $G$ 的辛表示 $R$ 时，只有 $\mathfrak g$ 的 Kac-Moody 流相关；纯向量 $v$（动量映射为零）给出 $\mathfrak g$ 的最高权顶点算子。

## 轨道 §2.4

**概念卡**

- [加权幂顶点算子](concepts/weighted-powers.md) —— $V_{v;\alpha}=\oint d\lambda\,\lambda^{-\alpha-1}e^{\lambda v_aZ^a}$ 表示基本场的分数幂 $(v_aZ^a)^\alpha$；$\alpha$ 改变算子按 $v$ 缩放的权，从而扭曲线丛。

## 轨道 §2.5

**概念卡**

- [Ramond 顶点算子](concepts/ramond-vertex-operators.md) —— Ramond 扇区的顶点算子带 $Z^a\to-Z^a$ 的割线，必须成对出现；最高权 Ramond 算子构成零模 Weyl 代数的模。

## 轨道 §2.6

**概念卡**

- [Ramond 关联函数与行列式 ansatz](concepts/ramond-correlators.md) —— 单对 $\beta\gamma$ 的 $2k$ 点 Ramond 关联函数由零模条件猜出：$\prod_{i<j}(z_i-z_j)^{1/4}/\sqrt{\det P}$，再由谱流 Ward 恒等式验证。

## 轨道 §2.7

**概念卡**

- [谱流](concepts/spectral-flow.md) —— 谱流是辛玻色子 VOA 的一族手征代数自同构，由位置相关的全纯 $Sp(2n)$ 旋转 $g(z)$ 实现；它把 NS 与 Ramond 模联系起来，并给出谱流 Ward 恒等式。

## 轨道 §2.8

**概念卡**

- [边界条件与实核](concepts/boundary-conditions.md) —— 非手征辛玻色子理论可放在带边界或不可定向的曲面上；最简单的边界条件为 $\bar Z^a=\pm iZ^a$，用加倍技巧把盘/十字帽关联函数化为球面上的手征关联函数，给出实核。

## 轨道 §3

**概念卡**

- [Tri-fundamental 辛玻色子](concepts/trifundamental-bosons.md) —— $\mathbb C^8=\mathbb C^2\otimes\mathbb C^2\otimes\mathbb C^2$ 上带 $SL(2)^3$ 不变辛形式的 8 个辛玻色子，给出 $\mathcal V_{\mathfrak{sl}_2,3}$：三套临界水平 $\mathfrak{sl}(2)_{-2}$ 流，其 Sugawara 向量重合。

## 轨道 §3.1

**概念卡**

- [亏格零关联函数与抛物丛](concepts/parabolic-bundles.md) —— $V(x,x',x'';z)$ 是纯向量 $v^{\alpha\beta\gamma}=x^\alpha x'^\beta x''^\gamma$ 的 $\delta$ 函数算子，构成 $\mathbb{CP}^1\times\mathbb{CP}^1\times\mathbb{CP}^1$ 上 $\mathcal O(-1,-1,-1)$ 的一族；其球面关联函数即 $K_3$，并解释为抛物丛模空间上的半密度。

## 轨道 §3.2

**概念卡**

- [Gaudin 哈密顿量与量子 Hitchin 哈密顿量](concepts/hitchin-hamiltonians.md) —— 在 $SL(2)$ 不变的半密度波函数上，$n$ 点 Gaudin 哈密顿量成为 $M_0(SL(2),\mathbb{CP}^1_n)$ 上的量子 Hitchin 哈密顿量；$K_3$ 因此是解析 Langlands 纲领的核。

## 轨道 §3.3

**概念卡**

- [Oper 方程与极小 Hecke 算子](concepts/oper-equation.md) —— 中心 Ramond 算子 $M(z)$ 与三套 $\mathfrak{sl}(2)_{-2}$ 流 OPE 正则；level 2 处两个 $SL(2)^3$ 不变向量只有一个非中心，故 $M(z)$ 满足 oper 方程 $\partial_z^2M+S(z)M=0$，$S$ 为经典应力张量。
- [Tri-fundamental 的 Ramond 模](concepts/ramond-modules.md) —— Tri-fundamental 辛玻色子有特殊的最高权 Ramond 模 $\bigoplus_{n\ge1}\mathbb C^n\otimes\mathbb C^n\otimes\mathbb C^n$，$SL(2)^3$ 在其上可积；循环向量 $|M\rangle$ 由 $\epsilon\epsilon(Z_0Z_0+Z_0Z_0)|M\rangle=0$ 递归确定全部结构。

## 轨道 §3.4

**概念卡**

- [四点核的显式公式](concepts/four-point-explicit.md) —— 固定 $z_0=x_0=0$、$z_1=x_1=1$ 并把一个算子放到无穷远（$A_{i,m+1}=1$），四点核写成显式 (3.24)；谱流 Ward 恒等式给出 $S_0\circ K_3=S'_0\circ K_3=S''_0\circ K_3$ (3.27)。
- [Lamé 算子](concepts/lame-operator.md) —— 四点时四个 Gaudin 哈密顿量坍缩为 Lamé 算子 $L=\partial_x\,x(x-1)(x-z)\partial_x+x$，且 $K_3$ 同时被 $L,L',L''$ 湮灭 (3.26)。

## 轨道 §4

**概念卡**

- [$\mathrm{SO}(2N+1)\subset\mathrm{SO}(2N+2)$ 对偶核](concepts/so-dual-kernel.md) —— $Z^{\alpha a}$（$\alpha=1,\dots,2N$，$a=1,\dots,2N+2$）带辛形式 $\omega_{\alpha\beta}\delta_{ab}$ 的手征代数有临界水平 $\mathfrak{sp}(2N)\times\mathfrak{so}(2N+2)$ 子代数；两中心满足 Langlands 对偶于 $\mathrm{SO}(2N+1)\subset\mathrm{SO}(2N+2)$ opers 嵌入的关系。

## 轨道 §5

**概念卡**

- [非手征 BRST 约化 $SbV/G$](concepts/brst-reduction.md) —— 对取在 $G$ 表示 $V$ 中的辛玻色子（$\mathfrak g$ 流水平为临界值两倍）加 $bc$ 鬼场，用 $Q\sim bcc+cJ$、$\{Q,b\}=J$ 作 BRST 约化，得 $SbV/G$——复辛商的手征版本。

## 轨道 §5.1

**概念卡**

- [$V_{\mathfrak{sl}(2),n}$ 与更一般的推广](concepts/chiral-algebra-generalizations.md) —— 把 $V_4$ 的构造推广到 $V_{\mathfrak{sl}(2),n}$：有生成元 $W^{\alpha_1\cdots\alpha_n}$，顶点算子写成 $V_n=\int d\lambda\,e^{\lambda x_{1,\alpha_1}\cdots x_{n,\alpha_n}W^{\alpha_1\cdots\alpha_n}}$；更一般的 $V_{\mathfrak g,n}$ 仍是开放问题。
- [四点核 $K_4$ 与顶点算子 $V_4$](concepts/four-point-kernel.md) —— $K_4$ 由 $K_3(x,x',y)K_3(y,x'',x''')$ 对 $y$ 积分（规范固定三个 $y$）得到 (5.1)，分部积分显式表明它交织四组 Gaudin/Hecke；$V_4=\oint dy\,V\otimes V$ 的显式形式 (5.3)–(5.6) 只用 $V_{\mathfrak{sl}(2),4}$ 生成元并显式四重对称。
- [$V_{\mathfrak{sl}(2),4}$ 与 $T_{\mathfrak{sl}(2),4}$](concepts/sl2-four-algebra.md) —— $V_{\mathfrak{sl}(2),4}=Sb\,\mathbb C^{18}/\mathrm{SL}(2)$ 由 $V_{\mathfrak{sl}(2),3}\times V_{\mathfrak{sl}(2),3}$ 对对角 $\mathrm{SL}(2)$ 作 BRST 约化得到；它有 $\mathrm{Spin}(8)$ 整体对称性，四个 $\mathrm{SL}(2)$ 在 triality 下平等——此对称只在约化后出现。


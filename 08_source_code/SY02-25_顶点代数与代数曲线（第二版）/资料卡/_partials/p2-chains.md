# p2 论证链（Part II：第 6–10 章）

## 链 1：从抽象圆盘到共形块

**问题**：顶点代数只在标准圆盘上有坐标；怎样把它搬到任意曲线的任意点，并让顶点算子成为与坐标无关的对象？

**起点**：`SY02-25.concept.abstract-disc`（原书 p.100）——抽象圆盘 $\Spec\widehat R$ 与标准圆盘 $D=\Spec\C[[z]]$ 的差别只在「有无优先坐标」。

**步骤**

1. `SY02-25.concept.twist`（p.109）：$V_S=S\times_G V$ 把 $G$-模沿 $G$-torsor 扭成集合，使「换坐标」有对象可作用。
2. `SY02-25.concept.vertex-algebra-bundle`（p.113）：取有限维滤 $V^i$，得 $\mathcal V_X=\varinjlim\mathcal V^i_X$，即 $X$ 上的无限秩丛。
3. `SY02-25.stmt.6.5.4`（p.114）：$\langle(z,\varphi),\mathcal Y_x(\imath_z(A))\cdot(z,v)\rangle=\langle\varphi,Y(A,z)v\rangle$ 定义的 $\mathcal Y_x$ 与坐标 $z$ 无关。
4. `SY02-25.stmt.6.6.3`（p.118）：$\nabla_{\partial_z}=\partial_z+L_{-1}$ 给出 $\mathcal V$ 上的典范联络。
5. `SY02-25.stmt.6.6.9`（p.120）：$\mathcal Y_x^\vee$ 在全导数上为零，穿过 $U(\mathcal V_x)=\Gamma(D_x^\times,\mathcal V\otimes\Omega)/\operatorname{Im}\nabla$。
6. `SY02-25.concept.coinvariant-space`、`SY02-25.concept.conformal-block`（p.157）：取 $\mathcal V_x$ 对 $U_{X\setminus x}(\mathcal V_x)$ 的商及其对偶不变泛函。

**收口**：6.5.4 保证 $\mathcal Y_x$ 坐标无关，6.6.3 保证 $\nabla$ 典范，二者合起来使「顶点算子 = 水平截面」成立；定义 9.2.12 的延拓条件才写得下。

**反事实**：若缺 6.6.3，$\mathcal Y_x$ 不是水平截面，$U(\mathcal V_x)$ 的李代数结构无从定义，9.2.7 的 $U_{X\setminus x}$-不变泛函也就没有作用对象，整条第 9 章的构造塌回逐点计算。

## 链 2：从仿射 $\lambda$-联络到 $\mathfrak{sl}_2$-oper

**问题**：第 8 章为何先讲仿射/射影联络，再讲海森堡与 Virasoro 丛？oper 在其中扮演什么角色？

**起点**：`SY02-25.concept.affine-lambda-connection`（p.135）：$\Omega$ 上的 $\lambda$-联络，$\lambda=1$ 即仿射联络。

**步骤**

1. 引理 8.1.5（p.135）：$\mathcal B_\lambda^*$ 的分裂集与仿射 $\lambda$-联络集自然双射。
2. §8.2.1（p.137–139）：扩张 $0\to\OO_X\to\mathcal T_c\to\Omega^{-2}\to0$ 定义 Virasoro 丛，$\Theta_2(f)=\frac{f'''}{f'}-\frac32(\frac{f''}{f'})^2$ 控制 $T(z)$ 的变换。
3. `SY02-25.concept.projective-connection`（p.139）：主象征为 $1$ 的自伴二阶算子 $\partial_z^2+q(z)$；引理 8.2.3 把 $\mathcal T_c^*$ 的分裂等同于主象征 $c/6$ 的这类算子。
4. `SY02-25.concept.projective-structure`（p.139）：过渡函数为 Möbius 变换的图册；引理 8.2.5 用 $(\partial_z^2+q)\eta=0$ 的两解之比给出与射影联络的双射。
5. `SY02-25.concept.sl2-oper`（p.140）：主 $PGL_2$-丛 + 到 $B$ 的约化 + 切丛同构的联络；引理 8.2.9 与射影结构自然等价。
6. §8.5（p.148）：同一模式用于仿射 Kac–Moody，引理 8.5.1 把 $(\mathcal V_k(\fg)^{\mathcal P}_{\le1})^*$ 的分裂等同于 $k$-联络。

**收口**：仿射 $\lambda$-联络、射影联络、$k$-联络是同一个「分裂丛 ↔ 联络」机制的三次实例；oper 是它的结构群版本。

**反事实**：若没有 8.2.5 的两解之比，oper 只是丛上的装饰，无法从联络回到坐标图册；第 16 章的 $\mathfrak g$-oper 也失去「射影结构的推广」这一动机。

## 链 3：共形块的两种定义与泛函实现

**问题**：定义 9.1.9 用 Fock 表示 $\Pi_x$ 定义共形块，定义 9.2.7 用 $\mathcal V_x$ 的泛函定义；二者为何一致？共形块能否具体算出来？

**起点**：`SY02-25.concept.coinvariant-space`（p.157）：$H(X,x,V)=\mathcal V_x/(U_{X\setminus x}(\mathcal V_x)\cdot\mathcal V_x)$，其对偶即共形块。

**步骤**

1. 定义 9.1.9（p.153）：$\tilde H=\Pi_x/\mathcal H_{out}(x)\cdot\Pi_x$，$\tilde C=\Hom_{\mathcal H_{out}(x)}(\Pi_x,\C)$。
2. 定理 9.2.9（强留数，p.157）：留数配对非退化，$\nu$ 正交于 $\Gamma(X\setminus x,\mathcal E\otimes\Omega)$ 当且仅当 $\nu$ 正则延拓。
3. 定义 9.2.12（p.158）：$\varphi$ 是共形块，当且仅当各 $\langle\varphi,\mathcal Y_x\cdot A\rangle$ 延拓为 $\mathcal V^*$ 的正则截面。
4. 定理 9.3.3（p.159）：$\langle\varphi,b(t_x)\cdot A\rangle dt_x$ 的延拓性推出 $\langle\varphi,\mathcal Y_x\cdot A\rangle$ 的延拓性，故 $\tilde C(X,x,\pi)\simeq C(X,x,\pi)$。
5. 定理 10.3.1（p.171）：插入真空不改变共形块，$C_V(\dots,y,\dots,V)\simeq C_V(\dots)$。
6. 定义 10.5.1 与命题 10.5.3（p.182–183）：$\Pi_x^*\simeq\Omega_\infty(D_x)$，$\omega_n=\langle\varphi,b(z_1)\cdots b(z_n)|0\rangle\rangle dz_1\cdots dz_n$。

**收口**：强留数定理把「留数为零」翻译成「可延拓」，两种定义在 9.3.3 汇合；10.3.1 把 $n$ 点函数归结为真空插入，10.5.3 把海森堡情形写成显式的多重微分。

**反事实**：若缺 9.2.9，9.3.3 的「若」无法转成「正则截面」，两种定义只能并列而不能等同；10.5.3 中的 $\omega_n$ 也无从验证自举条件 (10.5.2)。

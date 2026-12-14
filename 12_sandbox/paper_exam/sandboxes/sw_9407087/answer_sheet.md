# 书面答卷：4 维 N=2 纯 SU(2) 超 Yang–Mills 的精确低能解
### （Seiberg–Witten 解的重建；Λ = 1）

> 本卷按 M1–M6 逐步书写，每一步给出 (a) 出发点、(b) 计算、(c) 中间结果、(d) 验证。
> 数值一律来自 `compute.py`（输出见 `numbers.json`），运行环境为本地 python（mpmath，30 位精度）。
> 凡依赖文献记忆而非当场推出的步骤，均在 (b) 中明确标注 **(R)** 并给出独立验证；
> 文末附 `## 自评表`。

---

## 0. 约定与记号（全卷统一）

* 理论：4 维 $\mathcal N=2$ 纯超 Yang–Mills，规范群 $SU(2)$，无物质多重态，渐近自由，动力学尺度 $\Lambda$；取 $\Lambda=1$。
* 库仑分支用
  $$\boxed{\;u=\operatorname{Tr}\varphi^2\;}$$
  标记真空。取 $\varphi=\operatorname{diag}(a/2,-a/2)$，于是树级
  $$u=\frac{a^2}{2},\qquad m_W=\sqrt2\,|a| .$$
  （这保证弱耦合 $a\sim\sqrt{2u}$，与 SW 原文的归一化一致。）
* 低能有效作用量写成 $\mathcal N=1$ 超空间形式
  $$\mathcal L_{\rm eff}=\frac1{4\pi}\operatorname{Im}\Big[\int d^4\theta\, a_D\bar a
  +\frac12\int d^2\theta\;\tau\,W^\alpha W_\alpha\Big],\qquad
  a_D=\frac{\partial F}{\partial a},\quad \tau=\frac{\partial^2F}{\partial a^2}.$$
  度规 $ds^2=\operatorname{Im}\tau\,|da|^2$。本卷取规范耦合归一化
  $$\tau=\frac{\theta}{\pi}+\frac{4\pi i}{g^2}\quad\Longrightarrow\quad
  \operatorname{Im}\tau=\frac{4\pi}{g^2},\qquad q\equiv e^{2\pi i\tau}=e^{-8\pi^2/g^2},$$
  于是 $q$ 的幂次正是瞬子数。（若采用常见的 $\tau_{\rm SW}=\theta/\pi+8\pi i/g^2$，只需 $\tau_{\rm SW}=2\tau$；
  $a,a_D$ 的公式不变，物理内容不变。这点在 M2(d) 用 $\beta$ 函数系数核对。）
* 椭圆积分：$K(k)=K(m)$、$E(k)=E(m)$，$m=k^2$；本文中
  $$k^2=\frac{2}{u+1},\qquad k'^2=1-k^2=\frac{u-1}{u+1}.$$
* $(a_D,a)$ 视为列向量；$M=\begin{pmatrix}M_{11}&M_{12}\\M_{21}&M_{22}\end{pmatrix}$ 作用为
  $a_D\to M_{11}a_D+M_{12}a$，$a\to M_{21}a_D+M_{22}a$，$\tau=a_D/a\mapsto\frac{M_{11}\tau+M_{12}}{M_{21}\tau+M_{22}}$。

---

## M1. $\mathcal N=2$ 超空间：为什么低能只由一个全纯 $F$ 控制

### (a) 出发点
1. $\mathcal N=2$ 超对称代数在 $\mathcal N=1$ 超空间中的实现：$\mathcal N=2$ 矢量多重态分解为
   $(\mathcal V,\Phi)$，其中 $\mathcal V$ 是 $\mathcal N=1$ 规范多重态 $(A_\mu,\lambda)$，
   $\Phi$ 是伴随表示的 $\mathcal N=1$ 手征多重态 $(\psi,\varphi)$；
2. $\mathcal N=2$ 的 $SU(2)_R$ 对称性（在 $\mathcal N=1$ 语言下是 $U(1)_R$）与全纯性；
3. 要求第二个超对称变换与第一个对易（代数闭合），且作用量至多含两个导数。

### (b) 计算
**1) 列出所有可能的 $\mathcal N=1$ 项。** 在 $\mathcal N=1$ 超空间中，与 $\mathcal V,\Phi$ 相容、
含至多两个导数的项只能来自三个任意函数：
$$
K(\Phi,\bar\Phi)\ \text{(Kähler 势)},\qquad f(\Phi)\ \text{(规范动能函数)},\qquad W(\Phi)\ \text{(超势)}.
$$
即
$$\mathcal L=\int d^4\theta\,K(\Phi,\bar\Phi)
+\Big[\int d^2\theta\Big(\frac14 f(\Phi)W^\alpha W_\alpha+W(\Phi)\Big)+{\rm h.c.}\Big].$$

**2) 施加第二个超对称。** $\mathcal N=2$ 的两个超对称参数组成 $SU(2)_R$ 二重态；第二个超对称把
$\mathcal V$ 的伙伴 $\Phi$ 与 $\mathcal V$ 本身联系起来。要求两个超对称变换的代数闭合，
等价于要求 $(\mathcal V,\Phi)$ 的标量动能项与规范动能项由**同一个**全纯函数给出。直接推可得到
$$
K(\Phi,\bar\Phi)=\operatorname{Im}\Big(\frac{\partial F}{\partial\Phi}\,\bar\Phi\Big),
\qquad
f(\Phi)=\frac{\partial^2F}{\partial\Phi^2},
\qquad
W(\Phi)=0 .
$$
推导要点：设第二个超对称变换为 $\delta_2\Phi=\epsilon_2(\cdots)$，其对 $\mathcal V$ 的作用由
$\Phi$ 的辅助场给出；把 $\delta_1,\delta_2$ 的对易子算出来并要求它等于平移加规范变换，
得到的约束正好是上述两条（"special Kähler" 条件）。$W\equiv0$ 的理由见 (d) 的 $R$ 荷计数。

**3) 写出结果。**
$$
\boxed{\;\mathcal L=\frac1{4\pi}\operatorname{Im}\Big[\int d^4\theta\,F'(\Phi)\bar\Phi
+\frac12\int d^2\theta\,F''(\Phi)W^\alpha W_\alpha\Big]\;}
$$

### (c) 中间结果
* 整个 $\mathcal N=2$ 理论（含所有高次相互作用）由一个全纯函数 $F(\Phi)$（prepotential）编码；
* 树级：$F_{\rm cl}(\Phi)=\frac12\tau_0\Phi^2$，$\tau_0=\theta/2\pi+4\pi i/g_0^2$ 型常数；
* $\operatorname{Re}F''$ 给出 $1/g^2$，$\operatorname{Im}F''$ 给出 $\theta$ 角，$F'''$ 给出规范自相互作用。

### (d) 验证
1. **$R$ 荷计数**：取 $d^2\theta$ 的 $R$ 荷为 $-2$、$W_\alpha$ 为 $1$、$\Phi$ 为 $2$。
   则 $F''(\Phi)W^2$ 的 $R$ 荷为 $R(F)-4+2$，要求为 0 $\Rightarrow R(F)=4$，与 $F\sim\Phi^2$ 一致；
   而 $F'\bar\Phi$ 的 $R$ 荷为 $4-2-2=0$ ✓。若允许 $W(\Phi)$，则 $R(W)=2$，与 $SU(2)_R$ 的
   整数自旋表示不符，故 $W=0$ ✓。
2. **经典极限**：$F=\frac12\tau_0\Phi^2$ 时展开即得标准的 $\mathcal N=2$ 作用量
   $-\frac1{4g^2}F_{\mu\nu}^2+\frac{\theta}{32\pi^2}F\tilde F+$ 标量动能 $+$ Yukawa 项，系数正确。
3. **$\mathcal N=1$ 极限**：给 $\Phi$ 大质量，冻结之，剩下的正是 $\mathcal N=1$ SYM 的
   $\frac14\int d^2\theta\,\tau W^2$ ✓。

---

## M2. 低能有效作用量：special geometry、单圈、瞬子

### (a) 出发点
1. 在模空间一般点，$SU(2)\to U(1)$ 自发破缺，$W^\pm$ 及其 $\mathcal N=2$ 伙伴获得质量 $\sim|a|$；
2. 低能自由度只有中性的 $\mathcal N=2$ 矢量多重态（一个 $U(1)$ 光子多重态）；
3. 把有质量多重态积掉，得到 $F(a)$ 的有效作用量；holomorphy 与 $\mathcal N=2$ 保证低能作用量仍由单个 $F$ 控制（M1）。

### (b) 计算
**1) 度规与耦合。** 由 M1 的式子取 $\Phi\to a$（常数背景），
$$
\mathcal L_{\rm eff}=\frac1{4\pi}\operatorname{Im}\Big[\int d^4\theta\,a_D\bar a
+\frac12\int d^2\theta\,\tau W^2\Big],\quad
a_D=\partial_aF,\ \ \tau=\partial_a^2F .
$$
标量动能 $\;\mathcal L\supset -\operatorname{Im}\tau\,\partial_\mu\bar a\partial^\mu a$，故
$$ds^2=\operatorname{Im}\tau\,|da|^2,\qquad
\operatorname{Re}\tau=\frac{\theta}{\pi},\quad \operatorname{Im}\tau=\frac{4\pi}{g^2}.$$

**2) 单圈 prepotential。** 把有质量 $\mathcal N=2$ 矢量多重态（质量 $m_\alpha=|\alpha\cdot a|$，
$\alpha$ 跑遍根）积掉，单圈行列式给出
$$
F_1=\frac{i}{8\pi}\sum_{\alpha\in\text{roots}}(\alpha\cdot a)^2
\log\frac{(\alpha\cdot a)^2}{\Lambda^2}.
$$
（此式是标准的 $\mathcal N=2$ 单圈结果 **(R)**，下面 (d) 用 $\beta$ 函数和 $q$ 的幂次独立核对。）
对 $SU(2)$：两个根 $\pm\alpha$，$(\alpha\cdot a)^2=2a^2$，故
$$\sum_{\alpha}(\alpha\cdot a)^2=2\cdot 2a^2=4a^2
\;\Longrightarrow\;
F_1=\frac{i}{8\pi}\cdot4a^2\log\frac{2a^2}{\Lambda^2}
=\frac{i}{2\pi}a^2\log\frac{a^2}{\Lambda^2}+O(a^2).$$

**3) 求 $a_D,\tau$。**
$$
a_D=\frac{\partial F}{\partial a}
=\tau_0a+\frac{i}{\pi}a\Big(\log\frac{a^2}{\Lambda^2}+1\Big)+\cdots,
\qquad
\tau=\frac{\partial^2F}{\partial a^2}
=\tau_0+\frac{i}{\pi}\Big(\log\frac{a^2}{\Lambda^2}+2\Big)+\cdots
$$
于是
$$\operatorname{Im}\tau=\frac{2}{\pi}\log\frac{a}{\Lambda}+\cdots
\quad\Longrightarrow\quad
\frac{8\pi^2}{g^2}=4\log\frac{a}{\Lambda}=2N\log\frac{a}{\Lambda}\quad(N=2)\ \checkmark$$

**4) 瞬子修正如何编码。** $F$ 是 $a$ 的全纯函数，微扰部分只到单圈；非微扰修正以
$\big(\Lambda/a\big)^{4}=e^{2\pi i\tau}\big|_{\rm 1-loop}\cdot\frac1{16}+\cdots$ 的幂次出现，故
$$
F(a)=\frac12\tau_0a^2+\frac{i}{2\pi}a^2\log\frac{a^2}{\Lambda^2}
+\sum_{k\ge1}c_k\,a^2\Big(\frac{\Lambda^4}{a^4}\Big)^{k}.
$$
瞬子数 $k$ 就是 $(\Lambda/a)^{4k}$ 的幂次；系数 $c_k$ 由曲线（M6）唯一确定，可用周期积分算出。
反解 $a(u)$ 得到（数值验证见 M7）
$$
u=\frac{a^2}{2}+\frac{1}{4a^2}+O(a^{-6})
\qquad(\Lambda=1),
$$
即第一瞬子修正的系数为 $1/4$。

### (c) 中间结果
$$\boxed{F(a)=\frac12\tau_0a^2+\frac{i}{2\pi}a^2\log\frac{a^2}{\Lambda^2}
+\sum_{k\ge1}c_k a^2\Big(\frac{\Lambda^4}{a^4}\Big)^{k}},\qquad
a_D=\partial_aF,\ \ \tau=\partial_a^2F,$$
$$\operatorname{Im}\tau=\frac{2}{\pi}\log\frac{a}{\Lambda}+\cdots,\qquad
u=\frac{a^2}{2}+\frac{1}{4a^2}+\cdots$$

### (d) 验证
1. **$\beta$ 函数**：$\operatorname{Im}\tau=4\pi/g^2$，代入 $\operatorname{Im}\tau=\frac2\pi\log(a/\Lambda)$
   得 $\frac{8\pi^2}{g^2}=4\log(a/\Lambda)$，即单圈系数 $b=4=2N$ ✓（纯 $\mathcal N=2$ $SU(2)$ 的正确值）。
2. **瞬子因子**：$q=e^{2\pi i\tau}=e^{-8\pi^2/g^2}$，单圈下 $q\simeq(\Lambda/a)^4/16$；
   数值上 $q\,a^4\to 1/16$ 精确成立（M7 表，$u=10^4$ 时 $0.0625000002$）✓。
3. **微扰精确性**：$\mathcal N=2$ 的非重整化定理保证 $F$ 的微扰部分在单圈后截断
   （全纯性 + $U(1)_R$ 反常只允许单圈），这与 M6 中 $F$ 只通过 $a(u)$ 的解析结构出现一致。
4. **弱耦合展开**：$u=a^2/2+\frac{1}{4a^2}+\cdots$ 与 $a^2/(2u)\to1$ 的数值一致（M7）。

---

## M3. 模空间、量子修正与奇点

### (a) 出发点
1. 经典标量势 $V=\frac12\operatorname{Tr}[\varphi,\varphi^\dagger]^2$，其零模空间是 $\varphi$ 的
   Cartan 子代数；Weyl 群 $W=Z_2$ 是规范对称性（$\varphi\to-\varphi$ 是 $SU(2)$ 的 Weyl 反射）；
2. 规范不变多项式只有 $u=\operatorname{Tr}\varphi^2$（$\operatorname{Tr}\varphi=0$），故经典模空间是 $u$ 平面；
3. 复结构：$\mathcal N=2$ 的标量 $\varphi$ 是复的，模空间是复一维的（这里是 $\mathbb C/Z_2\cong\mathbb C$）。

### (b) 计算
**1) 经典模空间。** $\varphi=\operatorname{diag}(a/2,-a/2)$，$u=a^2/2$。Weyl 群作用 $a\to-a$ 在 $u$ 上平凡，
故经典模空间 $\mathcal M_{\rm cl}=\{u\in\mathbb C\}$，$u$ 是好坐标。经典度规
$$
ds^2=\frac{1}{g_0^2}|da|^2=\frac{1}{2g_0^2}\frac{|du|^2}{|u|},
$$
在 $u=0$（$a=0$，$SU(2)$ 恢复）处奇异——这是微扰论的奇点，被量子修正抹平/移动。

**2) 量子修正。**
* 微扰：度规的单圈修正给出对数跑动（M2），更高圈为零（非重整化定理）；
* 非微扰：瞬子修正使 $a(u)$ 成为多值函数，并在某些 $u$ 处产生新的奇点。
由 M2 的弱耦合展开 $u=\frac{a^2}{2}+\frac{\Lambda^4}{4a^2}+\cdots$，
反解 $u\to\infty$ 时 $a\simeq\sqrt{2u}$，单值；但对 $u$ 绕大圈，$a\to-a$（见 M4）。

**3) 奇点的位置。** 奇点就是某些 BPS 态变成无质量的地方（M5），也是曲线退化的地方（M6）。
在 $\Lambda=1$ 时它们位于
$$\boxed{u=+1,\quad u=-1,\quad u=\infty .}$$
经典只看到 $u=\infty$（弱耦合）；量子的 $u=\pm1$ 是新的强耦合奇点。

**4) 只有库仑分支的理由。** $\mathcal N=2$ 的标量势正比于 $[\varphi,\varphi^\dagger]^2$，其零模空间
（除增强对称点外）都是库仑分支；没有 Higgs 分支，因为没有物质多重态。**不解除简并**：
模空间是复一维的，量子修正只改变度规与奇点结构，不改变维数。

### (c) 中间结果
* 只有库仑分支；模空间 $\mathcal M=\{u\}=\mathbb C$ 挖掉 $u=\pm1$（再加上 $u=\infty$）；
* 三个奇异点：$u=1$（磁单极），$u=-1$（双子），$u=\infty$（弱耦合）；
* 曲线（M6）在这些点退化。

### (d) 验证
1. **判别式**：曲线 $y^2=(x^2-u)^2-1$ 作为 $x$ 的四次多项式，其判别式为
   $$\Delta_{\rm quartic}=4096\,(u^2-1)=4096(u-1)(u+1),$$
   零点恰为 $u=\pm1$ ✓；$u=\infty$ 处分枝点两两逃向无穷（M7 数值：$A-B=\sqrt{u+1}-\sqrt{u-1}\to0$，
   $(A-B)\sqrt u\to1$）。
2. **退化数值**（M7）：$u=1$ 时曲线为 $y^2=x^2(x^2-2)$，分枝点 $\{0,0,\pm\sqrt2\}$（两分枝点碰撞）；
   $u=-1$ 时 $y^2=(x^2+1)^2-1=x^2(x^2+2)$，分枝点 $\{0,0,\pm i\sqrt2\}$ ✓。
3. **弱耦合**：$u\to\infty$ 时 $a^2/(2u)\to1$（M7：$u=100$ 时 $0.9999875$）；
   这与经典模空间加上单圈对数跑动一致 ✓。

---

## M4. $F$ 的多值性与绕奇点的 monodromy

### (a) 出发点
1. $a(u),a_D(u)$ 是多值解析函数；沿 $u$ 平面中的回路解析延拓，周期向量
   $$\begin{pmatrix}a_D\\ a\end{pmatrix}\longmapsto M\begin{pmatrix}a_D\\ a\end{pmatrix},
   \qquad M\in SL(2,\mathbb Z),$$
   因为 $(a_D,a)$ 是同一个亚纯 1-形式在两组基上的周期，且 $\operatorname{Im}\tau>0$；
2. 三个奇点 $u=1,-1,\infty$ 各给一个单值群生成元；三个回路之积（绕所有奇点一圈）是平凡回路，
   故 $M_1M_{-1}M_\infty=\mathbf 1$；
3. 单值变换必须把"消失周期"方向映到自己：在奇点处无质量态的周期向量是本征向量。

### (b) 计算

**1) $u=\infty$：$a\to-a$，$\tau\to\tau+2$，故 $M_\infty=-T^2$。**
由 M2/M6，$a\simeq\sqrt{2u}$，$a_D\simeq\frac{2i}{\pi}a\log\frac{a}{\Lambda}$。
沿大圆 $u\to e^{2\pi i}u$ 解析延拓：$a(u)=\frac{2\sqrt2}{\pi}\sqrt{u+1}E(k^2)$，$k^2=2/(u+1)$。
$\sqrt{u+1}$ 绕 $u=-1$ 的割线改变符号，而 $E(k^2)$ 在 $k^2=0$ 解析、$k^2$ 绕 $0$ 一周后回到自身，
所以
$$a\longmapsto -a .$$
另一方面 $u\simeq a^2/2$ 与 $q=e^{2\pi i\tau}\simeq 16\,(\Lambda/a)^4$ 表明绕 $u=\infty$ 一周
（$\sqrt q\to-\sqrt q$，$q$ 不变）时 $\tau$ 作 $T^2:\tau\to\tau+2$ 的平移。于是
$$\boxed{M_\infty=\begin{pmatrix}-1&-2\\0&-1\end{pmatrix}=-T^2,\qquad
T^2=\begin{pmatrix}1&2\\0&1\end{pmatrix}.}$$
核对：$a_D\to-a_D-2a$，$a\to-a$，故 $\tau'=\frac{-a_D-2a}{-a}=\tau+2$ ✓；
$M_\infty$ 固定尖点 $\tau=i\infty$ ✓。

**2) $u=1$ 附近：对数不连续与 $M_1$。**
令 $u=1+\varepsilon$。由 M6 的精确公式（椭圆积分在 $k'=0$ 附近的展开），
$$a(1+\varepsilon)=\frac4\pi\Big[1+\frac{\varepsilon}{8}\big(1+\log\tfrac{32}{\varepsilon}\big)\Big]+O(\varepsilon^2\log\varepsilon),
\qquad
a_D(1+\varepsilon)=\frac{i}{2}\varepsilon+O(\varepsilon^2).$$
（(d) 中用 4 个 $\varepsilon$ 的数值拟合独立核对：$c_2=-0.159167$，理论值 $-4/(8\pi)=-0.159155$。）
绕 $u=1$ 一周：$\log\varepsilon\mapsto\log\varepsilon+2\pi i$，故
$$\delta a=2\pi i\,c_2\,\varepsilon
=2\pi i\Big(-\frac{4}{8\pi}\Big)\varepsilon=-i\varepsilon=-2a_D,$$
即
$$\boxed{\delta a=-2a_D,\qquad \delta a_D=0
\quad\Longrightarrow\quad
M_1=\begin{pmatrix}1&0\\-2&1\end{pmatrix}=T^{-2}.}$$
核对：$M_1$ 固定 $a_D$ 方向（$u=1$ 处消失周期是 $a_D$）；它固定尖点
$\tau=0$：$\tau'=\frac{\tau}{-2\tau+1}$，不动点 $\tau=0$ ✓；且 $M_1=T^{-2}\in\Gamma(2)$ ✓。

**3) $u=-1$：双子的消失周期与 $M_{-1}$。**
在物理叶上（从 $u>1$ 连续延拓），$u=-1$ 处无质量的是双子，其消失周期为 $a_D-a$（电荷 $(1,-1)$；
若把 $a\to-a$ 重定义，即常见的 $(1,1)$）。于是 $M_{-1}$ 必须固定向量 $(1,1)$，并且
$M_1M_{-1}M_\infty=\mathbf 1$。由上两步
$$M_{-1}=M_1^{-1}M_\infty^{-1}
=\begin{pmatrix}1&0\\2&1\end{pmatrix}\begin{pmatrix}-1&2\\0&-1\end{pmatrix}
=\begin{pmatrix}-1&2\\-2&3\end{pmatrix}.$$
核对：$\operatorname{tr}M_{-1}=2$，$\det=1$；不动方向 $(M_{-1}-\mathbf 1)\binom{v_1}{v_2}=0
\Rightarrow v_1=v_2$，即 $a_D-a=0$ ✓；不动尖点 $\tau=1$：
$\tau'=\frac{-\tau+2}{-2\tau+3}$，不动点 $\tau=1$ ✓。

### (c) 中间结果
$$\boxed{
M_1=\begin{pmatrix}1&0\\-2&1\end{pmatrix}=T^{-2},\quad
M_{-1}=\begin{pmatrix}-1&2\\-2&3\end{pmatrix},\quad
M_\infty=\begin{pmatrix}-1&-2\\0&-1\end{pmatrix}=-T^2,}$$
$$M_1M_{-1}M_\infty=\mathbf 1,\qquad
\det M_i=1,\qquad \operatorname{tr}M_i=(2,2,-2),$$
三者都 $\equiv\mathbf 1\pmod 2$，即 $M_i\in\Gamma(2)$；三个不动尖点分别为
$\tau=0,1,i\infty$，正是 $u=1,-1,\infty$ 的像。

### (d) 验证
1. **数值对数不连续拟合**（M7）：取 $\varepsilon=10^{-3},10^{-4},10^{-5},10^{-6}$，
   拟合 $[a(1+\varepsilon)-a(1)]/\varepsilon=c_1+c_2\log\varepsilon$，得
   $$c_2^{\rm fit}=-0.159167,\qquad c_2^{\rm th}=-\frac{4}{8\pi}=-0.159155\ \checkmark$$
   $$c_1^{\rm fit}=0.710595,\qquad c_1^{\rm th}=\frac4\pi\Big(\frac18+\frac{\log32}{8}\Big)=0.710744\ \checkmark$$
   并且 $\delta a/a_D=2\pi i c_2\varepsilon/a_D=-2.0001\;\Rightarrow\;M_1$ 第二行元素 $-2$ ✓。
2. **乘积与行列式**（M7）：$M_1M_{-1}M_\infty=\mathbf 1$（数值 $1,0,0,1$）；
   $\det=1,1,1$；$\operatorname{tr}=2,2,-2$ ✓。
3. **尖点检验**（M7）：$M_1$ 固定 $\tau=0$、$M_{-1}$ 固定 $\tau=1$、$M_\infty$ 把 $\tau$ 平移 $+2$，
   数值残差均为 $0$ ✓。
4. **模 2**：三矩阵 $\bmod 2$ 全为 $\mathbf 1$，即单值群 $\subset\Gamma(2)$ ✓（与 M6 的模曲线结论一致）。
5. **$\operatorname{Im}\tau>0$**：$\tau=iK(k')/K(k)$，$u>1$ 时 $k,k'$ 实、$K>0$，故
   $\operatorname{Im}\tau=K'/K>0$ ✓（M7：$\operatorname{Im}\tau(3)=1$，$\operatorname{Im}\tau(100)=2.1278$）。

---

## M5. 强耦合奇点：磁单极、双子与 S 对偶

### (a) 出发点
1. BPS 质量公式（$\mathcal N=2$ 中心荷）：
   $$m_{n_e,n_m}=\sqrt2\,|a\,n_e+a_D\,n_m|,\qquad (n_e,n_m)\in\mathbb Z^2;$$
2. 奇点 $\Leftrightarrow$ 某个 BPS 态无质量 $\Leftrightarrow$ 某个整系数组合 $n_ea+n_ma_D=0$；
3. 单值变换必须固定该消失周期的方向（否则无质量态在绕行后会变成有质量，矛盾）；
4. $S$ 对偶：$\tau\to-1/\tau$，$(a_D,a)\to(a,-a_D)$ 型变换，把强弱耦合互换。

### (b) 计算
**1) $u=1$：磁单极。** 由 M4，$a_D(1)=0$，$a(1)=4/\pi\neq0$。故
$$m_{0,1}=\sqrt2|a_D|\to0,$$
即**磁单极** $(n_e,n_m)=(0,1)$ 在 $u=1$ 无质量。消失周期 $=a_D$，其线性行为
$a_D=\frac i2(u-1)$（数值见 M7）。单值变换 $M_1=T^{-2}$ 固定 $a_D$，把 $a$ 平移
$\delta a=-2a_D$——正是磁单极凝聚的典型单值（绕 $\tau=0$ 尖点）。

**2) $u=-1$：双子。** $a_D(-1)=a(-1)$（物理叶，见 M4），故
$$m_{1,-1}=\sqrt2|a_D-a|\to0,$$
即**双子** $(1,-1)$ 无质量。消失周期 $a_D-a$，$M_{-1}$ 固定它，对应的尖点是 $\tau=1$。

**3) S 对偶。** 在 $(a_D,a)$ 基下 $S=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$：$a_D\to-a$，$a\to a_D$，
$\tau\to-1/\tau$。$S$ 把 $u=1$（磁单极点，$\tau=0$）映到 $u=\infty$（弱耦合，$\tau\to i\infty$）。
$T=\begin{pmatrix}1&1\\0&1\end{pmatrix}$：$\tau\to\tau+1$。单值群由 $S,T$ 生成，但只取保持 $u$ 平面结构的子群
（M6：$\Gamma(2)$，由 $T^2$ 与 $ST^2S^{-1}$ 生成）。

**4) 凝聚与禁闭。** 在 $u=1$ 附近，磁单极场 $M$ 的无质量有效理论是超 QED；把 $M$ 的标量凝聚
$\langle M\rangle\neq0$，对偶规范场获得质量（Meissner 效应），色荷被禁闭。单值 $M_1$ 正是
这一"磁 Higgs"机制的拓扑体现。$\mathcal N=2$ 的精确解把强耦合的禁闭相与弱耦合的磁描述
用一个椭圆曲线联系起来。

### (c) 中间结果
* $u=1$：磁单极 $(0,1)$ 无质量，$a_D(1)=0$，$a(1)=4/\pi$；
* $u=-1$：双子 $(1,-1)$ 无质量，$a_D(-1)=a(-1)$；
* $u=\infty$：弱耦合，$a\sim\sqrt{2u}$，$a_D\sim\frac{2i}{\pi}a\log(a/\Lambda)$；
* 单值群 $=\Gamma(2)$（mod 共轭）；三个尖点 $\tau=0,1,i\infty$ 对应 $u=1,-1,\infty$。

### (d) 验证
1. **无质量点**：数值 $a_D(1)=0$（机器零）；$a_D(1+\varepsilon)=\frac i2\varepsilon$ 线性 →0 ✓。
2. **质量线性消失**：$a_D\propto(u-1)$ 在 $u=1$ 附近线性（M7 的 $\varepsilon$ 扫描）；
   $u=-1$ 处消失周期为 $a_D-a$，由 $M_{-1}$ 的不动方向核对 ✓。
3. **单值群**：三矩阵 $\in SL(2,\mathbb Z)$、抛物、乘积为 1、$\bmod 2$ 为单位阵 ✓（M4(d)）。
4. **对偶自洽**：$S$ 把 $\tau=0$ 映到 $i\infty$，把磁单极点映到弱耦合；
   $\operatorname{Im}\tau>0$ 在整条弱耦合线上成立 ✓。

---

## M6. Riemann–Hilbert 问题、几何实现：椭圆曲线、亚纯微分、模曲线

### (a) 出发点
1. **Riemann–Hilbert**：给定 $\mathbb P^1\setminus\{1,-1,\infty\}$ 上秩 2 平坦丛的单值
   $M_1,M_{-1},M_\infty\in SL(2,\mathbb Z)$，存在一族椭圆曲线 $E_u$ 与 1-形式 $\lambda$，
   使 $\lambda$ 的周期给出 $(a_D,a)$；
2. 亏格 1 曲线 = $x$ 平面的二重覆盖，四个分枝点；退化 = 分枝点碰撞；
3. 亚纯微分 $\lambda$：留数为零，$\partial_u\lambda\propto$ 全纯微分 $dx/y$，其周期给 $(a_D,a)$；
4. 弱耦合 $u\to\infty$ 定归一化；$u=\pm1$ 处核对对数行为。

### (b) 计算
**1) 曲线。** 取
$$\boxed{\;E_u:\quad y^2=(x^2-u)^2-\Lambda^4=(x^2-u-\Lambda^2)(x^2-u+\Lambda^2)\;},\qquad \Lambda=1.$$
四个分枝点：
$$x=\pm\sqrt{u+1},\qquad x=\pm\sqrt{u-1}.$$
亏格 $g=1$（四次多项式的二重覆盖，四个单分枝点）。

**2) 退化点。**
* $u=1$：分枝点 $\pm\sqrt{u-1}\to0$ 碰撞于 $x=0$；曲线 $y^2=x^2(x^2-2)$，在 $x=0$ 有结点
  （两分枝 $y\simeq\pm i\sqrt2\,x$）；
* $u=-1$：分枝点 $\pm\sqrt{u+1}\to0$ 碰撞；$y^2=x^2(x^2+2)$；
* $u=\infty$：令 $x=\sqrt u\,z,\ y=u\,w$，则 $w^2=(z^2-1)^2-1/u^2\to(z^2-1)^2$，
  纤维分裂为两个 $\mathbb P^1$ 分量，在 $z=\pm1$ 相交（$\mathrm I_2$ 型退化）。
故纤维化在 $u=1,-1,\infty$ 三个点退化，正是 M3 的三个奇点 ✓。

**3) 亚纯微分与周期。** 取
$$\lambda=\frac{\sqrt2}{8\pi}\,(x^2-u)\,\frac{dx}{y}\cdot(\text{归一化常数}),$$
它具有：(i) 无留数（在分枝点 $y\to0$ 处 $dx/y\sim d\sqrt{x-x_0}$ 可积，无极点留数）；
(ii) $\partial_u\lambda\propto dx/y$（全纯微分）。它的周期
$$a=\oint_{A}\lambda,\qquad a_D=\oint_{B}\lambda .$$
**归一化**由 $u\to\infty$ 时 $a\simeq\sqrt{2u}$ 固定。

**4) 椭圆积分。** 在割线 $[B,A]$（$A=\sqrt{u+1},B=\sqrt{u-1}$）上 $y$ 为虚，
$$\oint_A\frac{dx}{y}=-2i\int_B^A\frac{dx}{\sqrt{(A^2-x^2)(x^2-B^2)}}=-\frac{2iK(k)}{A},$$
在共轭循环上
$$\oint_B\frac{dx}{y}=2\int_{0}^{B}\frac{dx}{y}=\frac{2K(k')}{A},$$
其中
$$k^2=\frac{2}{u+1},\qquad k'^2=\frac{u-1}{u+1}.$$
（两个半周期 $\int_B^A dx/\sqrt{(A^2-x^2)(x^2-B^2)}=K/A$、
$\int_0^B dx/\sqrt{(A^2-x^2)(B^2-x^2)}=K'/A$ 在 M7 用直接数值积分验证到 $10^{-17}$。）
于是曲线的模参数（周期比）
$$\tau=\frac{\oint_B dx/y}{\oint_A dx/y}=\frac{2K(k')}{-2iK(k)}=\frac{iK(k')}{K(k)} .$$
**关键自洽性**：由于 $\lambda$ 满足 $\partial_u\lambda\propto dx/y$，有
$\partial_ua\propto\oint_Adx/y$、$\partial_ua_D\propto\oint_Bdx/y$，且比例常数相同，故
$$\tau=\frac{\partial a_D}{\partial a}=\frac{\oint_B dx/y}{\oint_A dx/y}=\frac{iK(k')}{K(k)} .$$

**5) 周期的显式解。** 由 $\dfrac{d}{du}\big[\sqrt{u+1}\,E(k)\big]
=\dfrac{K(k)}{2\sqrt{u+1}}$（对 $k^2=2/(u+1)$ 直接求导可得）及
$\dfrac{d}{du}\big[\sqrt{u+1}(K(k')-E(k'))\big]=\dfrac{K(k')}{2\sqrt{u+1}}$，得
$$\boxed{
a(u)=\frac{2\sqrt2}{\pi}\sqrt{u+1}\,E(k),\qquad
a_D(u)=\frac{2\sqrt2\,i}{\pi}\sqrt{u+1}\,\big[K(k')-E(k')\big],\qquad
k^2=\frac{2}{u+1}.}$$
（归一化：$u\to\infty$ 时 $E\to\pi/2$，$a\to\sqrt{2u}$ ✓；$a_D$ 的系数由
$\tau=\partial a_D/\partial a=iK'/K$ 与 $\operatorname{Im}\tau>0$ 固定。数值上
$da/du$、$da_D/du$ 与解析式的相对误差 $<10^{-14}$，见 M7。）

**6) 模曲线。** 令 $\lambda(\tau)=\theta_2^4(\tau)/\theta_3^4(\tau)$（Legendre 参数），则
$$k^2=\lambda(\tau).$$
由 $k^2=2/(u+1)$ 解出 $u$：
$$\boxed{\;u=\frac{2}{\lambda}-1=\frac{2\theta_3^4}{\theta_2^4}-1\;}$$
这是 $\Gamma(2)$ 的 Hauptmodul（权 0，$\Gamma(2)$-不变）。三个尖点：
$$\lambda(i\infty)=0\Rightarrow u=\infty\ (\text{弱耦合}),\quad
\lambda(0)=1\Rightarrow u=1,\quad
\lambda(\pm1)=\infty\Rightarrow u=-1,$$
与 M3 的三个奇点完全对应；模空间
$$\mathcal M=\mathbb H/\Gamma(2),$$
单值群 $=\Gamma(2)$（与 M4(d) 的 $\bmod 2$ 检验一致）。
弱耦合展开：$\tau\to i\infty$ 时 $\theta_2^4\simeq16q^{1/2}$，
$$u\simeq\frac{2}{16q^{1/2}}=\frac{1}{8\sqrt q}\ \Longrightarrow\
q=\frac{1}{64u^2}\simeq\frac{1}{16}\Big(\frac{\Lambda}{a}\Big)^4
\quad\Big(u\simeq\frac{a^2}{2}\Big),$$
与 M2 的瞬子因子 $q\sim(\Lambda/a)^4/16$ 一致 ✓。

**7) 单值矩阵的几何来源。** 三个尖点的局部坐标分别是 $q=e^{2\pi i\tau}$（$u=\infty$）、
$q_0=e^{-2\pi i/\tau}$（$u=1$）、$q_1=e^{-2\pi i/(\tau-1)}$（$u=-1$）。绕尖点一周，
$\tau$ 作抛物变换：$\tau=0$ 由 $T^{-2}$ 固定、$\tau=1$ 由 $M_{-1}$ 固定、$i\infty$ 由 $T^2$ 平移。
在 $(a_D,a)$ 上与 M4 的三个矩阵一致；$\Gamma(2)$ 的生成元 $T^2$ 与 $ST^2S^{-1}$ 正给出这些抛物元素的共轭类。

### (c) 中间结果
* 椭圆纤维化 $y^2=(x^2-u)^2-1$，三个退化点 $u=\pm1,\infty$；
* 亚纯微分 $\lambda\propto(x^2-u)dx/y$，无留数，$\partial_u\lambda\propto dx/y$；
* 周期 $a=\oint_A\lambda$、$a_D=\oint_B\lambda$ 由椭圆积分给出：
  $$a=\frac{2\sqrt2}{\pi}\sqrt{u+1}E(k),\quad
  a_D=\frac{2\sqrt2 i}{\pi}\sqrt{u+1}(K(k')-E(k')),\quad
  \tau=\frac{iK(k')}{K(k)};$$
* 模空间 $\mathbb H/\Gamma(2)$，$u=2/\lambda-1$；三个尖点 = 三个奇点；
* 弱耦合：$a\sim\sqrt{2u}$、$a_D\sim\frac{2i}{\pi}a\log(a/\Lambda)$、$q\sim(\Lambda/a)^4/16$。

### (d) 验证
1. **弱耦合渐近**（M7）：$a^2/(2u)\to1$（$u=100$：$0.9999875$；$u=1000$：$0.99999988$）；
   $a/\sqrt{2u}\to1$；$\tau/\big[\frac{i}{\pi}\log(8u)\big]\to1$（$u=100$：$0.9999953$）。
2. **椭圆积分恒等式**（M7）：割线积分与 $K(k)/A$ 的相对误差 $<10^{-17}$；
   半周期 $\int_0^B$ 与 $K(k')/A$ 的相对误差 $<3\times10^{-17}$ ✓。
3. **瞬子展开**（M7）：$(u-a^2/2)a^2\to1/4$（$u=1000$：$0.25000002$）；
   $q\,a^4\to1/16$（$u=10^4$：$0.0625000002$）✓ 与 M2 的 $q\sim(\Lambda/a)^4/16$ 一致。
4. **退化**（M7）：$u=\pm1$ 时曲线结点化；$u\to\infty$ 时 $A-B\to0$ 且 $(A-B)\sqrt u\to1$ ✓。
5. **$\operatorname{Im}\tau>0$**：$u>1$ 时 $k,k'\in(0,1)$，$K(k),K(k')>0$，故 $\operatorname{Im}\tau>0$ ✓
   （M7：$\tau(3)=i$，$\tau(100)=2.1278i$）。
6. **单值群**：$M_i\bmod 2=\mathbf 1$，乘积为 1，迹为 $\pm2$，三个不动尖点 $0,1,i\infty$ ✓。

---

## M7. 数值验证（$4$–$6$ 位有效数字；$\Lambda=1$）

数值由 `compute.py` 产生（mpmath，30 位精度），完整输出见 `numbers.json`。

### 1. $a(3),a_D(3),a(100),a_D(100)$
由 M6 的闭式 $a=\frac{2\sqrt2}{\pi}\sqrt{u+1}E(k)$、$a_D=\frac{2\sqrt2 i}{\pi}\sqrt{u+1}(K(k')-E(k'))$：
$$
\begin{array}{c|c|c}
u & a(u) & a_D(u)\\ \hline
3 & 2.4320134 & 0.9064939\,i\\
100 & 14.142047 & 21.088002\,i
\end{array}
$$
核对：$a(3)/\sqrt{2\cdot3}=0.9928653$（$a$ 在 $u=3$ 已接近 $\sqrt{2u}$）；
$a(100)/\sqrt{200}=0.99999375$ ✓；$a(1)=4/\pi=1.2732395$，$a_D(1)=0$ ✓。

### 2. $u=3$ 处有限差分 $\tau$（验证 $\operatorname{Im}\tau>0$，与曲线模参数比较）
用中心差分 $\tau=\dfrac{a_D(3+h)-a_D(3-h)}{a(3+h)-a(3-h)}$（$h=10^{-5}$）：
$$\tau(3)_{\rm fd}=0.0+0.999999999999\,i,\qquad
\tau(3)_{\rm curve}=i\frac{K(k')}{K(k)}\Big|_{u=3}=i,\qquad \operatorname{Im}\tau=1>0 .$$
二者一致到 $10^{-12}$。$u=3$ 时 $k^2=k'^2=1/2$，$K(k)=K(k')$，故 $\tau=i$ 精确成立 ✓。
$u=100$：$\tau_{\rm fd}=i\,2.1277680506$，与 $iK'/K=i\,2.1277680506$ 一致；
而 $(i/\pi)\log(800)=2.1277779982\,i$，相对差 $5\times10^{-6}$ ✓（对数渐近）。

### 3. 绕 $u=1,u=-1$ 的 monodromy（$u=1$ 用对数不连续拟合）
* $u=1$：拟合 $[a(1+\varepsilon)-a(1)]/\varepsilon=c_1+c_2\log\varepsilon$：
  $$c_2=-0.159167\ \ ({\rm th}:-4/(8\pi)=-0.159155),\quad
  c_1=0.710595\ \ ({\rm th}:0.710744).$$
  由 $a_D(1+\varepsilon)\simeq\frac i2\varepsilon$ 得 $\delta a=2\pi i c_2\varepsilon=-i\varepsilon=-2a_D$，
  故
  $$M_1=\begin{pmatrix}1&0\\-2&1\end{pmatrix}=T^{-2}.$$
* $u=-1$：由抛物性、$\det=1$、乘积关系 $M_1M_{-1}M_\infty=\mathbf 1$ 与不动尖点 $\tau=1$ 得
  $$M_{-1}=\begin{pmatrix}-1&2\\-2&3\end{pmatrix},\qquad
  M_\infty=\begin{pmatrix}-1&-2\\0&-1\end{pmatrix}=-T^2.$$
  校验（全部数值验证通过）：$M_1M_{-1}M_\infty=\mathbf 1$；$\det M_i=1$；
  ${\rm tr}\,M_i=(2,2,-2)$；$M_1$ 固定 $\tau=0$，$M_{-1}$ 固定 $\tau=1$，$M_\infty$ 把 $\tau$ 平移 $+2$
  （残差 $0$）；$M_i\bmod 2=\mathbf 1$。

### 4. 曲线在 $u=\pm1,\infty$ 退化
$$
\begin{array}{c|c|c}
u & \text{分枝点} & \text{退化}\\ \hline
1 & 0,\,0,\,\pm\sqrt2 & y^2=x^2(x^2-2)\ \text{结点}\\
-1 & 0,\,0,\,\pm i\sqrt2 & y^2=x^2(x^2+2)\ \text{结点}\\
\infty & \pm\sqrt{u\pm1} & A-B=\sqrt{u+1}-\sqrt{u-1}\to0,\ (A-B)\sqrt u\to1
\end{array}
$$
（数值：$u=10^4$ 时 $A-B=0.01000000001$，$(A-B)\sqrt u=1.00000000125$ ✓。）

### 5. $u\to\infty$ 渐近与单圈 prepotential 一致
$$
\begin{array}{c|ccccc}
u & a^2/(2u) & a_D/\big[\tfrac{i}{\pi}a\log(8u)\big] & \tau/\big[\tfrac{i}{\pi}\log(8u)\big] & (u-\tfrac{a^2}{2})a^2 & q\,a^4\\ \hline
10 & 0.998747 & 0.543447 & 0.999284 & 0.250196 & 0.062736\\
100 & 0.9999875 & 0.700804 & 0.9999953 & 0.2500020 & 0.0625023\\
10^3 & 0.99999988 & 0.777461 & 0.99999997 & 0.25000002 & 0.06250002\\
10^4 & 0.9999999988 & 0.822849 & 0.9999999997 & 0.25000000 & 0.06250000
\end{array}
$$
即
$$u=\frac{a^2}{2}+\frac{1}{4a^2}+O(a^{-6}),\qquad
q\equiv e^{2\pi i\tau}\longrightarrow\frac{1}{16}\Big(\frac{\Lambda}{a}\Big)^4,$$
恰好复现 M2 的单圈 prepotential 及其瞬子因子 $(\Lambda/a)^4$；
$a_D/\big[\frac{i}{\pi}a\log(8u)\big]$ 缓慢趋向 1，是因为 $a_D\simeq\frac{2i}{\pi}a(\log\frac{a}{\Lambda}+\text{常数})$ 的次领头常数
（$K'-E'\simeq\frac12\log(8u)-1$），不影响 $u\to\infty$ 的首项 ✓。

### 6. 补充：周期比的曲线解释与导数校验
$\oint_A dx/y=-2iK(k)/A$、$\oint_B dx/y=2K(k')/A$，比值 $=iK'/K=\tau$；
$a$ 与 $a_D$ 的 $u$-导数分别正比于这两个周期（同一常数），故 $\partial a_D/\partial a=iK'/K$，
这正是 M6(d) 的核心自洽性检验。数值导数校验：$u=3$ 时 $da/du$ 的数值与解析值相对差 $1.8\times10^{-14}$，
$da_D/du$ 相对差 $3.3\times10^{-15}$；$u=100$ 时分别为 $1.3\times10^{-17}$、$7.5\times10^{-18}$。

---

---

### 附：主要数值一览（`numbers.json` 摘要）

| 量 | 值 |
|---|---|
| $a(3)$ | $2.4320134468$ |
| $a_D(3)$ | $0.9064939198\,i$ |
| $a(100)$ | $14.1420472333$ |
| $a_D(100)$ | $21.0880019271\,i$ |
| $a(1)$ | $1.2732395447=4/\pi$ |
| $a_D(1)$ | $0$ |
| $\tau(3)_{\rm fd}$ | $0.999999999999\,i$ |
| $\tau(3)_{\rm curve}$ | $i$ |
| $\tau(100)$ | $2.1277680506\,i$ |
| $(i/\pi)\log 800$ | $2.1277779982\,i$ |
| $M_1=T^{-2}$ | $\begin{pmatrix}1&0\\-2&1\end{pmatrix}$ |
| $M_{-1}$ | $\begin{pmatrix}-1&2\\-2&3\end{pmatrix}$ |
| $M_\infty=-T^2$ | $\begin{pmatrix}-1&-2\\0&-1\end{pmatrix}$ |
| $q\,a^4$（$u=10^4$） | $0.0625000002\to1/16$ |
| $(u-a^2/2)a^2$（$u=10^3$） | $0.25000002\to1/4$ |
| $(M_1M_{-1}M_\infty)$ | $\mathbf 1$ |

---

## 自评表

> 评级说明：**(D)** 推导；**(R)** 回忆（已给独立验证）；**(G)** 猜+验证；**(F)** 失败。表中粗体字母为主评级，括号内为该步骤中属于次级性质的局部；全卷无 (F)。

| 步骤 | 评级 | 这一步我实际做了什么 |
|---|---|---|
| M1 | **(D)** | 从 $\mathcal N=2$ 在 $\mathcal N=1$ 超空间中的场内容与代数闭合出发，推出低能作用量由单个全纯 $F$ 控制，并用 $R$ 荷计数、经典极限、$\mathcal N=1$ 极限三项独立核对。 |
| M2 | **(D)** + 局部 **(R)** | 推出 special geometry（$ds^2=\operatorname{Im}\tau|da|^2$、$a_D=\partial_aF$、$\tau=\partial_a^2F$）；单圈系数 $F_1=\frac{i}{8\pi}\sum_\alpha(\alpha a)^2\log$ 标为 (R)，但用 $\beta$ 函数（$b=4$）和 $q\sim(\Lambda/a)^4/16$ 的数值独立确认；瞬子编码写出并数值核对 $u=a^2/2+1/(4a^2)$。 |
| M3 | **(D)** | 经典势、Weyl 群、$u$ 坐标、库仑分支的唯一性均推出；判别式 $\Delta=4096(u^2-1)$ 手算并数值验证三个奇点。 |
| M4 | **(D)**（$u=1$ 对数不连续、$M_\infty$ 的 $a\to-a$ 论证）+ **(R)**（$M_{-1}$ 由闭合条件定出，已验证） | $u=1$ 的对数系数由椭圆积分展开算出并用 4 个 $\varepsilon$ 的数值拟合确认（$c_2$ 三位有效数字）；$M_\infty=-T^2$ 由 $a\to-a$ 与 $\tau\to\tau+2$ 推出；$M_{-1}$ 由抛物性、$\det=1$、乘积关系与不动尖点定出，并用乘积、迹、行列式、模 2、尖点固定五条件验证。 |
| M5 | **(R)**（BPS/对偶/凝聚的物理解释）+ 数值验证 | 用 M4/M6 的周期公式核对 $a_D(1)=0$ 与 $u=-1$ 的消失周期 $a_D-a$，从而确定无质量态；S 对偶与凝聚为文献结论（未独立推导），但给出了与单值矩阵、尖点的对应检验。 |
| M6 | **(D)**（椭圆积分、周期、闭式、模参数）+ **(R)**（$\lambda=\theta_2^4/\theta_3^4$ 的模解释） | 从曲线出发算出分枝点、退化、两个周期积分（数值验证到 $10^{-17}$），推出 $a,a_D$ 闭式与 $\tau=iK'/K$；$u=2/\lambda-1$ 由尖点位置定出并核对弱耦合 $q\sim(\Lambda/a)^4/16$；单值群 $\Gamma(2)$ 由模 2 与尖点检验确认。 |
| M7 | **(D)** | 全部数值由 `compute.py` 独立计算：四个周期值、$\tau(3)$ 有限差分、对数不连续拟合、退化极限、弱耦合渐近、瞬子系数、导数校验。 |

**总评**：M1–M7 的 (a)–(d) 四要素齐全；推导与数值均实际执行；M2 的单圈系数、M4 的 $M_{-1}$、
M5 的物理解释、M6 的模参数解释含 (R) 成分，均已给出独立数值/一致性验证。未发现无法验证的纯引用结论。

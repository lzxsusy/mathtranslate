# Schubert 胞腔与维数公式 $\langle2\rho,\mu\rangle$

> `satake17/concept/schubert-cell` · 轨道 B · 仿射 Grassmann 簇 · 状态 dev

> **先自测**：为什么 Schubert 胞腔的维数是 $\langle2\rho,\mu\rangle$，而它的闭包只在 $\mu$ 极小时才光滑？

## 一句话

支配余权 $\mu$ 对应的 $Gr_\mu=G(O)\cdot t^\mu$ 是光滑局部闭子簇，维数 $\langle2\rho,\mu\rangle$，闭包为射影的 $Gr_{\le\mu}$；胞腔奇偶由 $2\rho$ 配对给出，对应 $\pi_0(Gr_G)=\pi_1(G)$。

## 定义

设 $T\subset B\subset G$，$\lambda:\mathbb G_m\to T$ 为余特征标，$L_\lambda:=t^\lambda G(O_K)\in Gr_G$。定义 $Gr_\lambda:=G(O_K)\cdot L_\lambda$（Schubert 胞腔）与 $Gr_{\le\mu}:=\bigcup_{\lambda\le\mu}Gr_\lambda$（球面 Schubert 簇），其中 $\lambda\le\mu$ 指 $\mu-\lambda$ 是正余根的非负整组合。

**记号**：$X_*(T)^+$：支配余权；$P^a_\mu=G(O_K)\cap t^\mu G(O_K)t^{-\mu}$；$\rho=\frac12\sum_{\alpha\in\Phi^+}\alpha$。

## 要点（为什么需要它）

1. $Gr_\mu$ 是 $G(O_K)$-轨道，同构于 $G(O_K)/P^a_\mu$；作为特征 $0$ 下的齐性空间它光滑、拟射影，$P^a_\mu$ 是 $G(O_K)$ 作用在 $L_\mu$ 上的稳定化子。
2. 维数：$T_{L_\mu}Gr_\mu\cong\mathfrak g(O_K)/(\mathfrak g(O_K)\cap\mathrm{Ad}_{t^\mu}\mathfrak g(O_K))$，根分解后每个正根 $\alpha$ 贡献 $\langle\alpha,\mu\rangle$ 维，求和得 $\sum_{\alpha>0}\langle\alpha,\mu\rangle=\langle2\rho,\mu\rangle$。
3. 闭包：$\overline{Gr_\mu}=Gr_{\le\mu}$（命题 4.12），是射影簇；一般奇异，仅当 $\mu$ 极小（$\langle\mu,\alpha\rangle\le1$ 对所有正根）时 $Gr_\mu=Gr_{\le\mu}$ 光滑。
4. 到部分旗簇的投影 $p_\mu:Gr_\mu\to G/P_\mu$ 的纤维是仿射空间（命题 4.15）；这把胞腔的几何化为旗簇的几何，也是「气球分解」的来源。
5. 奇偶：$p(\mu)=(-1)^{\langle2\rho,\mu\rangle}$ 给出 $\pi_0(Gr_G)=\pi_1(G)=X_*(T)/Q^\vee$ 到 $\mathbb Z/2$ 的映射，把 $Gr_G$ 分成偶、奇两半；它与 $B,T$ 的选择无关。

## 核心公式

$$
\dim Gr_\mu=\langle2\rho,\mu\rangle,\qquad 2\rho=\sum_{\alpha\in\Phi^+}\alphaGr_\mu\cong G(O_K)/P^a_\muGr_\mu\ \mathrm{smooth}\iff Gr_\mu=Gr_{\le\mu}\iff\langle\mu,\alpha\rangle\le1\ (\forall\alpha\in\Phi^+)
$$

$$
Gr_\mu\cong G(O_K)/P^a_\mu
$$

$$
Gr_\mu\ \mathrm{smooth}\iff Gr_\mu=Gr_{\le\mu}\iff\langle\mu,\alpha\rangle\le1\ (\forall\alpha\in\Phi^+)
$$

## 定理与证明（或缺口）

### 命题 4.8（光滑性与维数）

$Gr_\mu$ 是光滑拟射影簇，维数 $\langle2\rho,\mu\rangle$。

None. 把 $Gr_\mu$ 写成 $G(O_K)/P^a_\mu$，其中 $P^a_\mu=G(O_K)\cap t^\mu G(O_K)t^{-\mu}$ 是 $G(O_K)$ 在 $L_\mu$ 处的稳定化子。
   - *为什么*：齐性空间描述把光滑性与维数化归为李代数的商，并说明 $Gr_\mu$ 是特征 $0$ 下群作用的轨道，故拟射影。
None. 计算 $\mathrm{Ad}_{t^\mu}\mathfrak g(O_K)$ 的根分解，得 $\mathfrak g(O_K)\cap\mathrm{Ad}_{t^\mu}\mathfrak g(O_K)=\mathfrak t(O_K)\oplus\bigoplus_{\alpha\in\Phi^+}(\mathfrak g_\alpha(O_K)\oplus\mathfrak g_{-\alpha}(O_K))$。
   - *为什么*：对 $x_\alpha\in\mathfrak g_\alpha$ 有 $\mathrm{Ad}_{t^\mu}(x_\alpha)=t^{\langle\alpha,\mu\rangle}x_\alpha$，故正根项被缩小、负根项被放大，交集中两者都退回 $O_K$。
None. 商为 $\bigoplus_{\alpha\in\Phi^+}\mathfrak g_\alpha(O_K)/t^{\langle\alpha,\mu\rangle}\mathfrak g_\alpha(O_K)$，每项维数 $\langle\alpha,\mu\rangle$，求和得 $\langle2\rho,\mu\rangle$。
   - *为什么*：$\dim\mathfrak g_\alpha=1$ 且 $2\rho=\sum_{\alpha>0}\alpha$，故维数恰为支配余权与 $2\rho$ 的配对。

出处：`A p.10`

### 命题 4.12（闭包）

$Gr_\mu$ 的 Zariski 闭包是 $Gr_{\le\mu}$，因而是射影簇。

> 证明状态：**sketch**。底本只给思路：对 $\lambda\le\mu-\alpha^\vee$ 构造 $\mathrm{SL}_2$ 的 $\mathbb P^1$（气球）把 $t^{\mu-\alpha^\vee}$ 移进 $Gr_\mu$；归纳细节未展开。

出处：`A p.10`

## 常见误解

- 维数是 $\langle2\rho,\mu\rangle$ 而不是 $\langle\rho,\mu\rangle$：$2\rho$ 来自全部正根求和，漏掉因子 $2$ 是最常见的错。
- $Gr_\mu$ 是局部闭子簇而非闭子簇，$\overline{Gr_\mu}=Gr_{\le\mu}$ 才射影。底本例 4.16 后把「$Gr_{\le\mu}=Gr_\mu$」误印为「$Gr_\mu=Gr_\mu$」（页图 p.12），后者是同义反复、无信息（勘误卡 gr-mu-closure-typo）。
- 奇偶映射商掉的是余根格 $Q^\vee$：$\pi_0(Gr_G)\cong\pi_1(G)\cong X_*(T)/Q^\vee$，不是 $X_*(T)/Q$；用错格会把 $\pi_0$ 算错。
- 底本 p.10 证明中 $\mathrm{Ad}_{t^\mu}(x_\alpha)=t^{\langle\alpha,\mu\rangle}x_2$ 的 $x_2$ 应为 $x_\alpha$（勘误卡 x2-should-be-xalpha）；照抄会把根向量的下标读错。

## 相关卡

[仿射 Grassmann 簇](../concepts/affine-grassmannian.md) · [$K^2$ 中的格与主除子定理](../concepts/lattice-in-k2.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md) · [Hecke 算子与经典 Satake 定理](../concepts/hecke-operator.md)

## 出处（印刷页）

- A p.8–12（A p.10）
- A p.10（A p.10）

> 说明：据底本 §4（pp.8–12）与译注本 §4 改写；维数证明按底本 (4.9)–(4.11) 的根分解重排为三步，$x_2$ 笔误据页图 p.10 核对。

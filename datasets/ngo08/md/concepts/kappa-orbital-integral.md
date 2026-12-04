# κ-轨道积分

> `ngo08/concept/kappa-orbital-integral` · 轨道 §1.7 · 状态 dev

> **先自测**：给定试验函数 $f$ 与稳定类 $a$，如何把稳定类内各个 $G(F_v)$-共轭类的轨道积分合成一个数，使它可与内窥群的稳定轨道积分比较？

## 一句话

$\kappa$-轨道积分是普通轨道积分沿稳定类内各共轭类按 $\langle\mathrm{inv}(\gamma_0,\gamma),\kappa\rangle$ 加权后的和。它是基本引理左边的对象，右边是内窥群上的稳定轨道积分。

## 定义

设 $F_v$ 为非 Archimedes 局部域，$G$ 为 $\mathcal{O}_v$ 上的拟分裂约化群，$dg_v$ 为 $G(F_v)$ 的 Haar 测度并归一化 $\mathrm{vol}(G(\mathcal{O}_v))=1$。对 $\gamma\in\mathfrak{g}(F_v)$ 正则半单，取 $dt_v$ 为 $I_\gamma(F_v)$ 的 Haar 测度，定义轨道积分 $O_\gamma(f,dt_v)=\int_{I_\gamma(F_v)\backslash G(F_v)}f(\operatorname{ad}(g_v)^{-1}\gamma)\,dg_v/dt_v$。对 $\kappa\in\hat T^{\pi^\bullet_{\rho,a}(\Gamma_v)}$，定义 $\kappa$-轨道积分 $O^{\kappa}_a(f,dt_v)=\sum_{\gamma}\langle\mathrm{inv}(\gamma_0,\gamma),\kappa\rangle\,O_\gamma(f,dt_v)$，其中 $\gamma$ 跑遍稳定类 $a$ 中各 $G(F_v)$-共轭类，$\gamma_0=\varepsilon(a)$。

**记号**：$f$：$\mathfrak{g}(F_v)$ 上局部常值紧支撑函数；$dt_v$：$J_a(F_v)$（经 $J_a\cong I_\gamma$ 搬到 $I_\gamma$）的 Haar 测度；$\kappa\in\hat T^{\pi^\bullet_{\rho,a}(\Gamma_v)}$；$\langle\cdot,\kappa\rangle$：Tate–Nakayama 配对。

## 要点

1. 归一化：$dg_v$ 使 $\mathrm{vol}(G(\mathcal{O}_v))=1$；$dt_v$ 同时用于 $J_a$ 与（经同构）$I_\gamma$，换测度时两边按同一因子缩放。
2. 权重是 $\langle\mathrm{inv}(\gamma_0,\gamma),\kappa\rangle$，其中 $\mathrm{inv}\in H^1(F_v,I_{\gamma_0})$ 经 Tate–Nakayama 与 $\hat T$ 的 $\pi_0$ 对偶（1.6.4）。
3. $\kappa=1$ 时 $O^{1}_a$ 退化为稳定类内各轨道积分的无权求和，即稳定轨道积分（另见 §8 的计数论证）。
4. 定义依赖 $\tilde X_{\rho,a}$ 中几何点 $x_{\rho,a}$ 的选取（p.18 明确警告）；不同选取只差一个标量，不影响 1.11.1 的陈述。
5. 1.11.2：$a\notin\mathfrak{c}(\mathcal{O}_v)$ 时 $\kappa$-轨道积分为 $0$，因为 $1_{\mathfrak{g}_v}$ 的支撑是 $\mathfrak{g}(\mathcal{O}_v)$。
6. 结果只依赖 $(a,dt_v,\kappa)$，与 $\gamma_0$ 的选取无关（$\mathrm{inv}$ 的类不随代表元改变）。

## 核心公式

$$
O_\gamma(f,dt_v)=\int_{I_\gamma(F_v)\backslash G(F_v)}f(\operatorname{ad}(g_v)^{-1}\gamma)\,\frac{dg_v}{dt_v}
$$

$$
O^{\kappa}_a(f,dt_v)=\sum_{\gamma}\langle \mathrm{inv}(\gamma_0,\gamma),\kappa\rangle\,O_\gamma(f,dt_v)
$$

$$
\mathrm{vol}(G(\mathcal{O}_v),dg_v)=1
$$

## 定理与证明（或缺口）

### Définition 1.7.1

对上式定义的 $f$ 与稳定类 $a$，$\kappa$-轨道积分 $O^{\kappa}_a(f,dt_v)$ 是稳定类内各共轭类轨道积分的 $\kappa$-加权和。

> 证明状态：**none**。这是定义，无证明；p.18 补充说明其对 $x_{\rho,a}$ 的依赖。

出处：`§1.7 / 原书 p.17–18`

## 常见误解

- 不要让 $\gamma$ 跑遍所有 $\gamma\in\chi^{-1}(a)(F_v)$：求和只对 $G(F_v)$-共轭类，且每类取一个代表元，否则重复计数。
- $\kappa$ 不是任意字符，必须固定在 $\hat T^{\pi^\bullet_{\rho,a}(\Gamma_v)}$ 中，并与内窥数据 $(\kappa,\rho^{\bullet}_\kappa)$ 用同一个 $\kappa$。
- $\kappa$ 加在稳定类内的共轭类上（通过 $\mathrm{inv}$），不是加在 $a$ 上；对 $a$ 的依赖经 $\gamma_0=\varepsilon(a)$ 进入。
- 把 $dt_v$ 换成 $c\cdot dt_v$ 会同时改变 $O_\gamma$ 与 $SO$，1.11.1 两边一致；但单独引用 $O^{\kappa}$ 的数值时必须带 $dt_v$。

## 相关卡

- [Langlands–Shelstad 猜想](../concepts/langlands-shelstad-conjecture.md)
- [稳定共轭](../concepts/stable-conjugacy.md)

## 出处（印刷页）

- §1.7 Intégrales orbitales κ-pondérées / p.17（`工程文件/work/pages/p017.txt:L40-L41`）
  > Pour tout γ comme ci-dessus, pour toute fonction localement constante f à support compact sur g(Fv ), on peut alors définir l’intégrale orbitale
- §1.7 Intégrales orbitales κ-pondérées / p.18（`工程文件/work/pages/p018.txt:L5-L7`）
  > où γ parcourt l’ensemble des classes de G(Fv )-conjugaison dans la classe stable de caractéristique a, où le point base γ0 = ǫ(a) est défini par la section de Kostant et où dtv est une mesure de Haar du tore Ja (Fv ).

> 说明：据原书 §1.7（p.17–18） 重写；术语按工程 glossary.tsv；引文由 pages/p017.txt 逐字抽取（NFC 规范化、换行压平）。

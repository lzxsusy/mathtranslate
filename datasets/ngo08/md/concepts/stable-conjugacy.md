# 稳定共轭

> `ngo08/concept/stable-conjugacy` · 轨道 §1.5 · 状态 dev

> **先自测**：$\mathfrak{g}(F)$ 中两个正则半单元在什么意义下「稳定共轭」？一个稳定类里究竟有多少个 $G(F)$-共轭类？

## 一句话

在 Ngô 的用法里，「正则半单稳定共轭类」就是基空间 $\mathfrak{c}^{\mathrm{rs}}$ 的一个点 $a$。同一稳定类中的各个 $G(F)$-共轭类由 $H^1(F,I_{\gamma_0})$ 的核（群胚版本中则是整个 $H^1$）参数化，这把李代数的共轭问题翻译成 $\mathfrak{c}$ 上的几何。

## 定义

设 $G$ 是 $\mathbb{G}$ 在域 $F$（含 $k$）上的拟分裂形式。原书的约定是：$\mathfrak{g}$ 在 $F$ 上的正则半单稳定共轭类就是 $\mathfrak{c}^{\mathrm{rs}}(F)$ 的一个元素 $a$；$\gamma\in\mathfrak{g}(F)$ 属于该稳定类当且仅当 $\chi(\gamma)=a$，而 $\gamma_0=\varepsilon(a)$ 是该类的典范代表元。取 $g\in G(\bar F)$ 使 $\gamma=\operatorname{ad}(g)\gamma_0$，则 $g^{-1}\sigma(g)\in I_{\gamma_0}(\bar F)$ 的上同调类 $\mathrm{inv}(\gamma_0,\gamma)$ 不依赖 $g$ 的选取，且落在 $\ker\big(H^1(F,I_{\gamma_0})\to H^1(F,G)\big)$ 中。

**记号**：$a\in\mathfrak{c}^{\mathrm{rs}}(F)$：稳定共轭类；$\gamma_0=\varepsilon(a)$：典范代表元；$\mathrm{inv}(\gamma_0,\gamma)\in H^1(F,I_{\gamma_0})$：相对不变量；$I_{\gamma_0}$：中心化子，在正则半单情形是极大环面。

## 要点

1. 定义见 §1.5 开头（p.14）：稳定共轭类 $=$ $\mathfrak{c}^{\mathrm{rs}}(F)$ 的元素；原书明说 Langlands 的原始定义更复杂，但限制到正则半单李代数元时二者一致。
2. 1.5.1：$\gamma\mapsto\mathrm{inv}(\gamma_0,\gamma)$ 给出 $\chi^{-1}(a)(F)$ 中 $G(F)$-共轭类与 $\ker\big(H^1(F,I_{\gamma_0})\to H^1(F,G)\big)$ 的双射（Langlands，原书引 [48]）。
3. 1.5.2：群胚 $[\mathfrak{g}/G](F)$ 的版本把双射的靶换成整个 $H^1(F,I_{\gamma_0})$，不再取核。
4. 对 $a\in\mathfrak{c}^{\mathrm{rs}}$，$\chi^{-1}(a)$ 是单个 $G$-轨道（1.4，p.13）；所以稳定类 $=$ 一个 $G$-轨道在 $F$-点上的「分裂」，分裂方式由 $H^1$ 度量。
5. 1.7.1 的 $\kappa$-轨道积分正是沿同一稳定类中各 $G(F_v)$-共轭类求和并加权，权重就是 $\mathrm{inv}$ 与 $\kappa$ 的配对。
6. $I_{\gamma_0}$ 是极大环面，故 $H^1(F,I_{\gamma_0})$ 可用 Tate–Nakayama 对偶（1.6.4）与 $\hat T$ 的 $\pi_0$ 比较。

## 核心公式

$$
\chi(\gamma)=a,\qquad \gamma=\operatorname{ad}(g)\gamma_0,\qquad \mathrm{inv}(\gamma_0,\gamma)=[g^{-1}\sigma(g)]\in H^1(F,I_{\gamma_0})
$$

$$
G(F)\text{-共轭类}\ \subset\ \chi^{-1}(a)(F)\ \longleftrightarrow\ \ker\big(H^1(F,I_{\gamma_0})\to H^1(F,G)\big)
$$

$$
[\mathfrak{g}/G](F)\ \longleftrightarrow\ H^1(F,I_{\gamma_0})\qquad(1.5.2)
$$

## 定理与证明（或缺口）

### 1.5.1（原文未编号命题）

$\gamma\mapsto\mathrm{inv}(\gamma_0,\gamma)$ 给出 $\chi^{-1}(a)(F)$ 中 $G(F)$-共轭类集合到 $\ker(H^1(F,I_{\gamma_0})\to H^1(F,G))$ 的双射。

> 证明状态：**cited**。原书归于 Langlands [48] 的一般结论并直接引用（p.15），未给证明。

出处：`§1.5 / 原书 p.15`

### 1.5.2（群胚版本）

在群胚 $[\mathfrak{g}/G](F)$ 中，同一稳定类的对象构成的群胚等价于 $H^1(F,I_{\gamma_0})$ 的 torsor 范畴；特别地，$G(F)$-共轭类被整个 $H^1(F,I_{\gamma_0})$ 参数化。

> 证明状态：**cited**。原书 p.16 说明这是 1.5.1 的群胚改写，细节从略。

出处：`§1.5 / 原书 p.16`

## 常见误解

- 常见误读：「稳定共轭类」不是 $G(F)$-共轭类。一个稳定类可能分裂成多个 $G(F)$-共轭类，个数由 $H^1$ 的核（或整个 $H^1$）控制；混淆二者会读错 1.11.1 的求和范围。
- $F$ 必须是 $k$ 的扩域且 $G$ 是 $\mathbb{G}$ 的拟分裂形式（§1.5 开头的假设）；对内窥群 $H$ 要用它自己的 $\mathfrak{c}_H$ 与 $\nu:\mathfrak{c}_H\to\mathfrak{c}$，不能直接套 1.5.1。
- 1.5.1 的双射只是集合层面的，不带群结构；$\kappa$-轨道积分里的 $\langle\mathrm{inv},\kappa\rangle$ 需要 Tate–Nakayama 对偶，$\mathrm{inv}$ 本身并不住在 $\hat T$ 里。
- $a$ 必须正则半单（$a\notin D_G$）；$a$ 在判别式除子上时 $\chi^{-1}(a)$ 不再是单个轨道，1.5.1 失效。

## 相关卡

- [κ-轨道积分](../concepts/kappa-orbital-integral.md)
- [正则半单](../concepts/regular-semisimple.md)

## 出处（印刷页）

- §1.5 Classes de conjugaison dans une classe stable / p.15（`工程文件/work/pages/p015.txt:L19-L22`）
  > D’après Langlands, l’application γ 7→ inv(γ0 , γ) définit une bijection de l’ensemble des classes de G(F )-conjugaison dans l’ensemble des F -points de χ−1 (a) sur la fibre de l’application H1 (F, Iγ0 ) → H1 (F, G) au-dessus de l’élément neutre cf. [48].
- §1.5 Classes de conjugaison dans une classe stable / p.14（`工程文件/work/pages/p014.txt:L40-L43`）
  > La définition originale de Langlands des classes de conjugaison stable est plus compliquée mais une fois restreinte aux éléments semi-simples réguliers de l’algèbre de Lie, elle coı̈ncide avec la nôtre.

> 说明：据原书 §1.5（p.14–16） 重写；术语按工程 glossary.tsv；引文由 pages/p015.txt 逐字抽取（NFC 规范化、换行压平）。

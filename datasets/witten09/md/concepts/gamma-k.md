# $\Gamma_k$：二阶上同调的替代物

> `witten09/concept/gamma-k` · 轨道 §5.4.1 · 状态 dev

> **先自测**：为什么 $H^2(\mathrm{TN}_k,\mathbb Z)$ 不够用，$\Gamma_k$ 的二次型与 $U(k)$ 权格怎样对应？

## 一句话

$\Gamma_k$ 是 $\mathrm{TN}_k$ 上“在无穷远平凡”的线丛类组成的离散群，代替通常的 $H^2(\mathrm{TN}_k,\mathbb Z)$；它带整值二次型 $(L,L)=-\int F\wedge F/4\pi^2$，同构于 $\mathbb Z^k$，对应 $U(k)$ 的权格。$\tilde H^3(W\times\mathrm{TN}_k,\mathbb Z)=H^1(W,\mathbb Z)\otimes\Gamma_k$。

## 定义

对 $\mathrm{TN}_k$，通常的 $H^2(\mathrm{TN}_k,\mathbb Z)$ 没有正确反映无穷远的行为；正确的替代物是 $\\Gamma_k$：由“在无穷远平凡”的线丛类组成，定义为反自对偶且平方可积曲率的线丛 $L$，二次型 $(L,L)=-\int_{\mathrm{TN}_k}F\wedge F/4\pi^2$。$\\Gamma_k\cong\mathbb Z^k$，二次型对应 $k$ 个变量的平方和 $y_1^2+\cdots+y_k^2$，因此 $\\Gamma_k$ 对应 $U(k)$ 的权格。对 $M_6=W\times\mathrm{TN}_k$（$W$ 为 Riemann 面），共形块所需的群是 $\tilde H^3(W\times\mathrm{TN}_k,\mathbb Z)=H^1(W,\mathbb Z)\otimes\Gamma_k$（5.12）。

**记号**：$\Gamma_k$：无穷远平凡的线丛类群；$F$：线丛曲率；$(L,L)$：整值二次型；$W$：Riemann 面；$\tilde H^3$：替代上同调。

## 要点

1. $\Gamma_k$ 的元素是无穷远平凡、反自对偶、$L^2$ 曲率的线丛。
2. 二次型 $(L,L)=-\int F\wedge F/4\pi^2$ 整值；$\Gamma_k\cong\mathbb Z^k$，对应 $U(k)$ 权格。
3. $H^2(\mathrm{TN}_k,\mathbb Z)$ 不反映无穷远行为，不能直接用。
4. (5.12)：$\tilde H^3(W\times\mathrm{TN}_k,\mathbb Z)=H^1(W,\mathbb Z)\otimes\Gamma_k$。

## 核心公式

$$
(L,L)=-\int_{\mathrm{TN}_k}\frac{F\wedge F}{4\pi^2},\qquad \Gamma_k\cong\mathbb Z^k
$$

$$
\tilde H^3(W\times\mathrm{TN}_k,\mathbb Z)=H^1(W,\mathbb Z)\otimes\Gamma_k
$$

## 常见误解

- $\Gamma_k$ 不是 $H^2$ 的子群，而是“带无穷远条件”的替代物；原文强调这一点。
- 二次型是负定的（取决于定向约定），不要漏掉负号。

## 相关卡

- [多 Taub-NUT 空间 $\mathrm{TN}_k$](../concepts/multi-taub-nut.md)
- [$\Gamma_k$ 的基与对偶非紧 2-圈](../concepts/dual-cycles.md)
- [共形块空间：六维理论的“配分函数”](../concepts/conformal-blocks.md)

## 出处（印刷页）

- §5.4.1 二阶上同调（p.21） / p.22（`工程文件/work/pages/p022.txt:L14-L16`）
  > In many string theory problems involving Taub-NUT spaces, one must use Γk as a substitute for H2(TNk, Z), which does not properly take into account the behavior at infinity.

> 说明：据 §5.4.1（p.21–22）重写；术语按工程 glossary.tsv（上同调、二次型、权格）。

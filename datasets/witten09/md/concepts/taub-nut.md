# Taub-NUT 空间：超凯勒度规与三全纯 $U(1)$

> `witten09/concept/taub-nut` · 轨道 §5.4 · 状态 dev

> **先自测**：Taub-NUT 度规为什么在无穷远离平坦 $\mathbb R^4$ 很远，三全纯 $U(1)$ 又怎样选出 $\mathbb R^3$ 的坐标？

## 一句话

Taub-NUT 是一个拓扑为 $\mathbb R^4$ 的超凯勒四流形，带一个三全纯 $U(1)$ 等距；度规在无穷远不是平坦 $\mathbb R^4$ 的度规，而是以周长 $2\pi R$ 的圆为纤维的 Hopf 纤维化。它是 §5 全部构造的几何基座。

## 定义

Taub-NUT 空间 $\mathrm{TN}$ 是拓扑为 $\mathbb R^4$ 的超凯勒四流形，带三全纯 $U(1)$ 等距。度规取 Gibbons–Hawking 形式 $\mathrm{d}s^2=U\,\mathrm{d}\vec x\cdot\mathrm{d}\vec x+U^{-1}(\mathrm{d}\theta+\omega\cdot\mathrm{d}\vec x)^2$（5.7），其中 $\vec x\in\mathbb R^3$、$\theta$ 周期 $2\pi$，$U$ 在 $\mathbb R^3$ 上调和、$\mathrm{d}\omega=\star\,\mathrm{d}U$。单中心取 $U=1/R^2+1/(2|\vec x|)$（5.9）：在无穷远 $U\to1/R^2$，圆纤维周长趋于 $2\pi R$；在原点附近则像 $\mathbb R^4$。因此 TN 在无穷远的度规与平坦 $\mathbb R^4$ 相当不同。

**记号**：$U$：调和函数；$\vec x\in\mathbb R^3$：基空间坐标；$\theta$：纤维坐标，周期 $2\pi$；$R$：无穷远圆周长参数；$\omega$：连接 1-形式。

## 要点

1. 拓扑 $\mathbb R^4$，但度规非平坦；超凯勒结构有三个复结构。
2. 三全纯 $U(1)$：度规 (5.7)，$U$ 调和、$\mathrm{d}\omega=\star\mathrm{d}U$。
3. 单中心 $U=1/R^2+1/(2|x|)$（5.9）：无穷远圆周长 $2\pi R$。
4. 纤维化 $\mu:\mathrm{TN}\to\mathbb R^3$ 在 §5.4.1–5.4.2 反复使用。

## 核心公式

$$
\mathrm{d}s^2=U\,\mathrm{d}\vec x^{\,2}+U^{-1}(\mathrm{d}\theta+\omega\cdot\mathrm{d}\vec x)^2
$$

$$
U=\frac{1}{R^2}+\frac{1}{2|\vec x|}\qquad(\text{单中心})
$$

## 常见误解

- TN 不是 $\mathbb R^4$ 的平坦度规；无穷远的圆纤维是它区别于 $\mathbb R^4$ 的关键。
- 三全纯 $U(1)$ 不是任意等距：它在三个复结构下都全纯。

## 相关卡

- [多 Taub-NUT 空间 $\mathrm{TN}_k$](../concepts/multi-taub-nut.md)
- [具体论证：M 理论、D4 膜与级 1 流代数](../concepts/concrete-argument.md)
- [超凯勒紧化 $M_6=\mathbb R\times S^1\times X$](../concepts/hyperkahler-compactification.md)

## 出处（印刷页）

- §5.4 Taub-NUT（p.20） / p.21（`工程文件/work/pages/p021.txt:L4-L5`）
  > Accordingly, the hyper-Kahler metric on TN is quite diﬀerent at infinity from the usual ﬂat hyper-Kahler metric on R4.

> 说明：据 §5.4（p.20–21）重写；术语按工程 glossary.tsv（Taub-NUT、三全纯、超凯勒）。

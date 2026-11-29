# 六维实自对偶三形式理论的量子化

> `witten09/concept/selfdual-threeform-qft` · 轨道 §3 · 状态 dev

> **先自测**：没有作用量时怎样定义这个理论的量子化，欧氏解析延拓起什么作用？

## 一句话

实自对偶三形式理论在六维的量子化不能靠路径积分写作用量：自对偶约束把场的一半自由度去掉，配分函数依赖于 $M_6$ 上 gerbe 的拓扑类。解析延拓到欧氏号差后 $H$ 仍自对偶但复化，这是构造该理论的标准工具。

## 定义

六维实自对偶三形式理论的经典方程是 $H=\star H$、$dH=0$。由于候选作用量恒为零，量子化不能走通常的路径积分；原文的处理是固定 $M_5$ 上 $U(1)$ gerbe 的拓扑类型，在自对偶约束下量子化，并把 $H$ 看成 gerbe 联络的曲率。脚注 4 指出：该理论可解析延拓到欧氏号差，延拓后 $H$ 仍自对偶但不再是实的；从 Lorentz 号差到欧氏号差再返回的解析延拓是量子场论中的重要工具，其可行性来自 Lorentz 号差下能量非负。

**记号**：$H$：自对偶三形式；$M_6$：六维流形；$M_5$：Cauchy 超曲面；$U(1)$ gerbe 的拓扑类 $a\in H^3(M_6,\mathbb Z)$。

## 要点

1. 自对偶约束 $H=\star H$ 去掉一半自由度，剩下的是“手征”部分。
2. 没有作用量：量子化靠固定 gerbe 拓扑类 + 约束量子化。
3. 欧氏解析延拓：$H$ 复化但仍自对偶，便于定义配分函数。
4. 该线性理论是 §4 非 Abel 六维理论的热身。

## 核心公式

$$
H=\star H,\qquad H\in\Omega^3(M_6;\mathbb C)\ \text{（欧氏延拓后）}
$$

## 常见误解

- 欧氏化后 $H$ 不再是实的；“自对偶”是复线性条件。
- 这个理论不是自由的普通三形式理论：约束改变自由度计数。

## 相关卡

- [六维自对偶 gerbe 理论](../concepts/selfdual-gerbe.md)
- [六维 (0,2) 型超共形理论](../concepts/six-dimensional-theory.md)

## 出处（印刷页）

- §3 脚注 4（p.6） / p.7（`工程文件/work/pages/p007.txt:L50-L51`）
  > The quantum theory of a real selfdual threeform in six dimensions can be analytically continued to Euclidean signature, whereupon H is still selfdual but is no longer real.

> 说明：据 §3 与脚注 4（p.6–7）重写；术语按工程 glossary.tsv（解析延拓、自对偶、gerbe）。

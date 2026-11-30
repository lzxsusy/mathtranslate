# 分式线性协变

> `gaiotto21/concept/fractional-linear-covariance` · 轨道 §1.1 · 状态 dev

> **先自测**：$K_3$ 在分式线性变换下怎样变换？

## 一句话

$K_3$ 在 $x_i\mapsto(ax_i+b)/(cx_i+d)$ 下乘以 $\prod_i(cx_i+d)$，这是 (1.4) 的整体协变版本。

## 定义

对每一组变量同时作分式线性变换 $x_i\to\dfrac{ax_i+b}{cx_i+d}$，有 $K_3\to K_3\prod_i(cx_i+d)$。这由 $A_{ij}\to\dfrac{A_{ij}}{(cx_i+d)(cx_j+d)}$ 立即推出：$\det A$ 乘以 $\prod_i(cx_i+d)^{-2}$。

**记号**：$a,b,c,d$ 为 $SL(2)$ 矩阵元；变换对每组变量分别施加。

## 要点

1. (1.7) 是 (1.4) 的有限版本；对无穷小变换展开即得 (1.4)。
2. (1.9) 说明 $A$ 的每一行、列各带一个因子。
3. 三组变量可各自独立变换，核相应地乘三组因子的乘积。

## 核心公式

$$
K_3\to K_3\prod_i(cx_i+d)
$$

$$
A_{ij}\to\dfrac{A_{ij}}{(cx_i+d)(cx_j+d)}
$$

## 常见误解

- 变换是同时对同一组的全部 $i$ 施加，不是逐点独立。
- 因子是 $cx_i+d$ 而不是 $|cx_i+d|$；取绝对值属于非手征版本。

## 相关卡

- [核的交织关系](../concepts/kernel-intertwining.md)
- [乘法核 $K_3$](../concepts/multiplication-kernel.md)
- [一般权与积分表示](../concepts/general-weights.md)

## 出处（印刷页）

- §1 / p.3（`工程文件/work/pages/p004.txt:L1-L1`）
  > The relations (1.4) are the infinitesimal version of a covariance property

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。

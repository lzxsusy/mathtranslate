# 非手征核与实核

> `gaiotto21/concept/nonchiral-and-real-kernels` · 轨道 §1.1 · 状态 dev

> **先自测**：多值的手征核怎样变成单值核？边界条件给出什么样的“实”核？

## 一句话

把手征理论与其反手征版本组合成真 2d CFT $T_{\mathfrak{sl}_2,3}$，得到单值核 $1/|\det A|$；在盘/十字帽上由反射技巧得到实核 $\theta(\det A)/\sqrt{\det A}$。

## 定义

手征代数 $\mathcal V_{\mathfrak{sl}_2,3}$ 只是 relative 2d 理论，关联函数多值。把 $Z^a$ 与复共轭 $\bar Z^{\bar a}$ 组合，取自然积分围道，得到真 2d CFT $T_{\mathfrak{sl}_2,3}$，其球面关联函数为 $K_3=1/|\det A|$。在盘或十字帽上，反射技巧把每个体算子映成一对位于复对合点上的手征算子，得到实核 $K_3^R=\theta(\det A)/\sqrt{\det A}$。

**记号**：$\theta$ 为 Heaviside 阶跃函数；$T_{\mathfrak{sl}_2,3}$ 为非手征理论；$K_3^R$ 为实核。

## 要点

1. 非手征理论是真正的 2d CFT，关联函数单值。
2. 非手征核同时满足全纯与反全纯两套交织关系。
3. 实核来自盘/十字帽上的反射技巧，$\det A$ 在实条件为实数。
4. GSO 投影把局部算子限制为半整数自旋偶数个，允许 NS 与 Ramond 两个扇区。

## 核心公式

$$
K_3=\dfrac{1}{|\det A|}
$$

$$
K_3^R=\dfrac{\theta(\det A)}{\sqrt{\det A}}
$$

## 常见误解

- $1/|\det A|$ 与 $1/\sqrt{\det A}$ 不是同一个核；前者单值，后者多值。
- 实核的分支依赖边界条件，不是普适公式。

## 相关卡

- [乘法核 $K_3$](../concepts/multiplication-kernel.md)
- [边界条件与实核](../concepts/boundary-conditions.md)
- [解析几何 Langlands 的顶点代数路线](../concepts/analytic-gl-vertex-program.md)

## 出处（印刷页）

- §1.1 / p.4（`工程文件/work/pages/p005.txt:L48-L48`）
  > The 2d chiral algebra Vsl2,3 is not quite a fully fledged 2d CFT.

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。

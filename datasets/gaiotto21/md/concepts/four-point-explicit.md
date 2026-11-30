# 四点核的显式公式

> `gaiotto21/concept/four-point-explicit` · 轨道 §3.4 · 状态 dev

> **先自测**：四点核 $K_3$ 能否写成初等函数？它怎样体现 Hecke 算子的作用？

## 一句话

固定 $z_0=x_0=0$、$z_1=x_1=1$ 并把一个算子放到无穷远（$A_{i,m+1}=1$），四点核写成显式 (3.24)；谱流 Ward 恒等式给出 $S_0\circ K_3=S'_0\circ K_3=S''_0\circ K_3$ (3.27)。

## 定义

取 $m+2$ 个 $V$，把 $V(x_{m+1},\dots;z_{m+1})$ 放到无穷远（$z$ 平面与 $x,x',x''$ 变量都取无穷），此时 $A_{i,m+1}=A_{m+1,i}=1$。再令 $z_0=x_0=x'_0=x''_0=0$、$z_1=x_1=x'_1=x''_1=1$ 固定整体 $PSL(2)^3$，四点核为 $K_3=\dfrac{|z|^2|1-z|^2}{|(z(z-1)+(1-x)(1-x')(1-x'')z+xx'x''(1-z))^2+4xx'x''(x-1)(x'-1)(x''-1)z(z-1)|}$。用 $Z^{\pm\beta\gamma}\to z^{\pm\frac12}Z^{\pm\beta\gamma}$ 的谱流把 $W$ 换成 $V$，再作反演，得到 $S_0$ 变换 (3.27)。

**记号**：$S_0$：同时在 $0$ 与 $\infty$ 作特殊 Hecke 修改；$z$：交叉比。

## 要点

1. (3.24) 的分子给出半密度权，分母是二次式的模平方加修正项。
2. $S_0$ 是 [4] 中的特殊 Hecke 修改，满足 (3.27) 的三重交织。
3. 类似可定义并检验 $S_i$ 作用于 $i$ 与 $\infty$。
4. 对任意点数可用同样策略，但直接验证很繁。

## 核心公式

$$
K_3(x,x',x'';z)=\dfrac{|z|^2|1-z|^2}{|(z(z-1)+(1-x)(1-x')(1-x'')z+xx'x''(1-z))^2+4xx'x''(x-1)(x'-1)(x''-1)z(z-1)|}
$$

$$
S_0\circ K_3=S'_0\circ K_3=S''_0\circ K_3
$$

## 常见误解

- (3.24) 是半密度，不是普通函数；不要丢掉 $|z|^2|1-z|^2$ 因子。
- 原文说直接验证“cumbersome but not impossible”，不要把它当作已完成的普遍证明。

## 相关卡

- [乘法核 $K_3$](../concepts/multiplication-kernel.md)
- [Lamé 算子](../concepts/lame-operator.md)
- [Hecke 算子与谱流 Ward 恒等式](../concepts/hecke-operators.md)

## 出处（印刷页）

- §3.4 / p.26（`工程文件/work/pages/p027.txt:L36-L36`）
  > It is easy to reproduce in this language the complex Hecke operators from [4].

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。

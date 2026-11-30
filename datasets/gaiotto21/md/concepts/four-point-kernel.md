# 四点核 $K_4$ 与顶点算子 $V_4$

> `gaiotto21/concept/four-point-kernel` · 轨道 §5.1 · 状态 dev

> **先自测**：四点核 $K_4$ 怎样由 $K_3$ 构造？它的顶点算子为什么四重对称？

## 一句话

$K_4$ 由 $K_3(x,x',y)K_3(y,x'',x''')$ 对 $y$ 积分（规范固定三个 $y$）得到 (5.1)，分部积分显式表明它交织四组 Gaudin/Hecke；$V_4=\oint dy\,V\otimes V$ 的显式形式 (5.3)–(5.6) 只用 $V_{\mathfrak{sl}(2),4}$ 生成元并显式四重对称。

## 定义

把 $K_3(x,x',y)K_3(y,x'',x''')$ 对 $y$ 积分，规范固定三个 $y$（如 $0,1,\infty$），得 $K_4(x,x',x'',x''')$；只要积分收敛，分部积分就显式给出四组 Gaudin 哈密顿量与 Hecke 算子的交织。顶点算子方面，$V_4(x,x',x'',x''';z)=\oint dy\,V(x,x',y;z)\otimes V(x'',x''',y;z)$，其显式形式为 $\int d\lambda\,e^{\lambda x_\alpha x'_\beta x''_\gamma x'''_\delta J^{\alpha\beta\gamma\delta}}$，$J^{\alpha\beta\gamma\delta}=\epsilon_{\alpha'\beta'}Z^{\alpha\beta\alpha'}\widetilde Z^{\gamma\delta\beta'}$。

**记号**：$y$：中间插入点；$J^{\alpha\beta\gamma\delta}$：$V_{\mathfrak{sl}(2),4}$ 的生成元；$\lambda$：辅助积分变量。

## 要点

1. $K_4$ 的四重对称不是显然的，实验上成立，预期来自 $V_4$ 的对称性。
2. $V_4$ 的表达式只含 $V_{\mathfrak{sl}(2),4}$ 的生成元，故对称性显式。
3. 分部积分使交织关系变成显然。
4. 同一构造可推广到 $V_{\mathfrak{sl}(2),n}$。

## 核心公式

$$
K_4(x,x',x'',x''')=\int dy\,K_3(x,x',y)K_3(y,x'',x''')
$$

$$
V_4(x,x',x'',x''';z)=\int d\lambda\,e^{\lambda x_\alpha x'_\beta x''_\gamma x'''_\delta J^{\alpha\beta\gamma\delta}}
$$

## 常见误解

- $y$ 积分要规范固定三个点，否则重复计数。
- $K_4$ 的对称性是“experimental”，不要写成已证明的定理。

## 相关卡

- [乘法核 $K_3$](../concepts/multiplication-kernel.md)
- [$V_{\mathfrak{sl}(2),4}$ 与 $T_{\mathfrak{sl}(2),4}$](../concepts/sl2-four-algebra.md)
- [$V_{\mathfrak{sl}(2),n}$ 与更一般的推广](../concepts/chiral-algebra-generalizations.md)

## 出处（印刷页）

- §5.1 / p.30（`工程文件/work/pages/p031.txt:L35-L35`）
  > Schematically, we can produce the kernel

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。

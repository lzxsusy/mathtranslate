# $V_{\mathfrak{sl}(2),n}$ 与更一般的推广

> `gaiotto21/concept/chiral-algebra-generalizations` · 轨道 §5.1 · 状态 dev

> **先自测**：四点构造能否推广到更多点？更一般的群 $G$ 呢？

## 一句话

把 $V_4$ 的构造推广到 $V_{\mathfrak{sl}(2),n}$：有生成元 $W^{\alpha_1\cdots\alpha_n}$，顶点算子写成 $V_n=\int d\lambda\,e^{\lambda x_{1,\alpha_1}\cdots x_{n,\alpha_n}W^{\alpha_1\cdots\alpha_n}}$；更一般的 $V_{\mathfrak g,n}$ 仍是开放问题。

## 定义

$V_{\mathfrak{sl}(2),n}$ 由 $4N(N+1)$（$n=N+2$）个辛玻色子构成，临界水平；其生成元 $W^{\alpha_1\cdots\alpha_n}$ 类比 $J^{\alpha\beta\gamma\delta}$，顶点算子 (5.7) 只含该代数的生成元，故对 $n$ 组 $SL(2)$ 显式对称。更一般的 $V_{\mathfrak g,n}$ 需要先构造对应手征代数，论文未给出。

**记号**：$n$：$SL(2)$ 因子个数；$W^{\alpha_1\cdots\alpha_n}$：推广的生成元；$V_n$：对应的顶点算子。

## 要点

1. $\mathfrak{sl}(2)$ 情形由 $4N(N+1)$ 个辛玻色子给出。
2. (5.7) 的推导与 $V_4$ 完全平行。
3. 更一般的 $V_{\mathfrak g,n}$ 是 open problem。
4. 这类代数与 3d $\mathcal N=4$ 理论的顶点代数构造相关。

## 核心公式

$$
V_n(x_1,\dots,x_n;z)=\int d\lambda\,e^{\lambda x_{1,\alpha_1}\cdots x_{n,\alpha_n}W^{\alpha_1\cdots\alpha_n}}
$$

$$
4N(N+1)\ \text{symplectic bosons}
$$

## 常见误解

- $V_{\mathfrak{sl}(2),n}$ 的生成元不是简单的 $J$ 的高阶推广，需重新构造。
- $n>4$ 时核的对称性与收敛性都未证明。

## 相关卡

- [$V_{\mathfrak{sl}(2),4}$ 与 $T_{\mathfrak{sl}(2),4}$](../concepts/sl2-four-algebra.md)
- [四点核 $K_4$ 与顶点算子 $V_4$](../concepts/four-point-kernel.md)
- [一般权与积分表示](../concepts/general-weights.md)

## 出处（印刷页）

- §5.1 / p.31（`工程文件/work/pages/p032.txt:L31-L32`）
  > Incidentally, this expression and its derivation can be generalized to define the relevant vertex operators

> 说明：依 arXiv:2110.02255v2 原文与工程译文（SY02-63）整理；引文按 pages/pNNN.txt 逐字核对。

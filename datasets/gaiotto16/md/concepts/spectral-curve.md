# 谱曲线

> `gaiotto16/concept/spectral-curve` · 轨道 §4.1 · 状态 dev

> **先自测**：谱曲线与谱数据如何从 Higgs 丛 $ (\Phi,E)$ 构造？它在本文哪些论证里出现，又为什么不能只记住曲线而丢掉线丛？

## 一句话

谱曲线是 $T^*C$ 中由 $\det(y-\Phi)=0$ 给出的分支覆盖 $\Sigma$，它把 $C$ 上的 Higgs 丛 $(\Phi,E)$ 编码成「谱数据」：$\Sigma$ 连同线丛 $L$，使 $E$ 是 $L$ 沿投影的 pushforward。它把 Hitchin 模空间中的点翻译成 $T^*C$ 里的复曲线，是本文处理界面与 BAA 膜时最常用的几何词典。

## 定义

设 $C$ 为紧 Riemann 面，$(\Phi,E)$ 为 $C$ 上 Hitchin 方程的解（Higgs 丛），$y$ 为 $T^*C$ 沿纤维的坐标。谱曲线是 $T^*C$ 中的分支覆盖 $\Sigma:\det(y-\Phi)=0$，其次数等于 $E$ 的秩。谱数据指 $(\Sigma,L)$：$L$ 是 $\Sigma$ 上的线丛，使得 $E\simeq\pi_*L$（$\pi:\Sigma\to C$ 为投影）；$\Sigma$ 上还有 $\Phi$ 的本征值 1-形式 $\lambda$ 与相应本征向量 $v$。本文在 D5 界面的 BAA 分析里要求 Hitchin 基处于一般位置，才用两侧的谱曲线 $\Sigma$、$\Sigma'$ 编码两侧 Higgs 丛（p.18）；附录 B 里又给出 $U(N)$ 情形的说法：$\Sigma^{(N)}_\mu$ 是 $C$ 的 $N$ 重分支覆盖、带平坦 $U(1)$ 丛（可映为线丛），参数是 $U(N)$ Hitchin 方程解的谱数据 $\mu$（p.48）。

**记号**：$C$：紧 Riemann 面；$T^*C$：余切丛，$y$ 为纤维坐标；$\Phi$：Higgs 场（$K_C$ 取值的伴随丛截面）；$E$：$C$ 上的 $G$-丛；$\Sigma$：谱曲线；$\pi:\Sigma\to C$：投影；$L$：$\Sigma$ 上的线丛；$\lambda$：$\Phi$ 的本征值 1-形式；$\mu$：谱数据（Hitchin 模空间的点）。

## 要点

1. 定义句在 p.18：Higgs 丛 $(\Phi,E)$ 的谱数据是 $T^*C$ 中的谱曲线 $\det(y-\Phi)=0$ 配上线丛 $L$，使 $E$ 是 $L$ 沿投影到 $C$ 的 pushforward。
2. 谱曲线上同时住着两个对象：$\Phi$ 本征值的 1-形式 $\lambda$ 与相应本征向量 $v$；后者可看成 $E$ 拉回到 $\Sigma$ 后的截面（p.18）。
3. 附录 B 的 $U(N)$ 版本：$\Sigma^{(N)}_\mu$ 是 $C$ 的 $N$ 重分支覆盖，配平坦 $U(1)$ 丛（可映为线丛）；这一族以 $U(N)$ Hitchin 方程解的谱数据 $\mu$ 为参数（p.48）。
4. 谱曲线与 BAA 膜的经典支撑是同一件事的两种说法：$\Phi$ 的谱数据在复结构 $I$ 下给出 $T^*\mathrm{Bun}(C,G)$ 中的复拉格朗日子流形，再配上线丛（p.5 脚注）。
5. 本文只在 Hitchin 基的「generic location」上使用谱曲线；分歧点处谱曲线退化，界面分析要另行处理（p.18）。

## 核心公式

$$
\Sigma=\{(x,y)\in T^*C\;|\;\det(y-\Phi(x))=0\}
$$

$$
E\;\simeq\;\pi_*L,\qquad \lambda\in H^0(\Sigma,K_\Sigma)
$$

$\Sigma^{(N)}_\mu:\ C\ \text{的 } N\ \text{重分支覆盖}\ +\ \text{平坦 } U(1)\ \text{丛}$（$U(N)$ Hitchin 解，p.48）

## 定理与证明（或缺口）

### 原文未编号（谱数据 = 谱曲线 + 线丛）

在 Hitchin 基的一般位置，Higgs 丛 $(\Phi,E)$ 的谱数据是 $T^*C$ 中的谱曲线 $\det(y-\Phi)=0$ 与 $\Sigma$ 上的线丛 $L$，且 $E$ 是 $L$ 沿 $\pi:\Sigma\to C$ 的 pushforward；$\Sigma$ 上还带有 $\Phi$ 的本征值 1-形式 $\lambda$ 与相应本征向量。

> 证明状态：**cited**。原文以「In the notation of [2]」引用 Witten 的谱数据约定，未在此证明；本卡按原文陈述，不补充证明。

出处：`§4.1 / 原书 p.18`

## 常见误解

- 常见误读：以为 $y$ 是 $C$ 上的函数。$y$ 是 $T^*C$ 的纤维坐标，$\det(y-\Phi)=0$ 定义的是 $T^*C$ 中的曲线（p.18）。
- 常见误读：只记谱曲线、丢掉线丛 $L$。谱数据是 $(\Sigma,L)$ 一对；没有 $L$ 就还原不出原来的丛 $E$（p.18）。
- 谱曲线只在 Hitchin 基的一般位置（「a generic location」）上用来编码 Higgs 丛；在分歧轨迹附近 $\Sigma$ 退化，本文的界面论证不覆盖那里（p.18）。
- 不要把一般 $G$ 的 $\det(y-\Phi)=0$ 与附录 B 的 $U(N)$ 描述混用：后者额外把 $\Sigma^{(N)}_\mu$ 说成 $N$ 重分支覆盖加平坦 $U(1)$ 丛，这种简化只在 $U(N)$ 情形成立（p.48）。

## 相关卡

- [opers（保留英文）](../concepts/oper.md)

## 出处（印刷页）

- §4.1 BAA analysis of a D5 interface / p.18（`工程文件/work/pages/p019.txt:L38-L42`）
  > Consider a generic location on the bases of the Hitchin moduli spaces where we can encode the Higgs bundles into spectral curves Σ and Σ′ in T ∗C. In the notation of [2], the spectral data of the Higgs bundle (Φ, E) is the spectral curve det(y −Φ) = 0 in T ∗C equipped with a line bundle L such that E is the pushforward of L along the projection to C.
- §1.1.4 Twisted compactiﬁcation（脚注 2） / p.5（`工程文件/work/pages/p006.txt:L35-L36`）
  > In complex structure I the spectral data of the pair (A, Φ) gives a complex Lagrangian submanifold in T ∗Bun(C, G) equipped with a line bundle.
- §B.3.7 From branes so SQM / p.48（`工程文件/work/pages/p049.txt:L34-L39`）
  > A second family of BAA branes can be a collection of spectral curves Σ(N) µ in T ∗C, a ramiﬁed N-sheeted cover of C equipped with a ﬂat U(1) bundle, which can be mapped to a line bundle. This family is parameterized by the spectral data µ of a solution of U(N) Hitchin equations on C.

> 说明：据原书 §4.1（p.18）、§1.1.4 脚注（p.5）与 §B.3.7（p.48）重写；术语按工程 glossary.tsv（谱曲线、谱数据、Higgs 丛、局部系统）。定义句的引用来源标为 [2]（Witten），原文未证。

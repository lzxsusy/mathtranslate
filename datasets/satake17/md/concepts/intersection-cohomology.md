# 相交上同调与相交复形

> `satake17/concept/intersection-cohomology` · 轨道 C · 反常层、导出范畴与分解定理 · 状态 dev

> **先自测**：相对于普通上同调，相交上同调究竟「修正」了什么，使 Poincaré 对偶在奇异簇上重新成立？

## 一句话

分层伪流形上按「允许链」定义的（上）同调：$p$-允许链构成相交复形 $I^pC_ullet$，其（超）上同调即相交上同调；层论上由相交复形 $IC(Y,L)$ 给出，修正 Poincaré 对偶并分类 $P(X)$ 的单对象。

## 定义

设 $X$ 是 $n$ 维分层伪流形、$p$ 是反常度。$p$-允许链（$|ξ|\subset X$ 是 $(p,i)$-允许的，且 $|\partial ξ|$ 是 $(p,i-1)$-允许的）构成复形 $I^pC_\bullet(X,L)$，称为相交复形；其同调 $I^pH_i(X,L)$ 称相交上同调。层论版本取超上同调 $I^pH^k(X):=H^k(X,I^pC_X^\bullet)$，而 $IC(Y,L)\in P(X)$ 是局部系统 $L$ 沿 $Y\hookrightarrow X$ 的极小延拓（命题 6.14、6.16）。

**记号**：$I^pC_\bullet$、$I^pC_X^\bullet$ 为链复形与层复形；$IC(Y,L)$ 为相交上同调复形；$q=p^*$ 表示对偶反常度（$p+q=t$）。

## 要点（为什么需要它）

1. 链论定义只依赖「允许性」：$Z$ 是 $(p,i)$-允许的指 $\dim Z\le i$ 且对每层 $S_\alpha$ 有 $\dim(S_\alpha\cap Z)\le i-\mathrm{codim}S_\alpha+p(\alpha)$；这是横截性在奇异空间上的推广。
2. $IC(Y,L)$ 存在且唯一（命题 6.14）：$i<-d_Y$ 时 $H^i=0$，$H^{-d_Y}(IC(Y,L))|_Y\simeq L$，且命题 6.12 的支撑不等式对它是严格的；它就是 $P(X)$ 的单对象。
3. 正规空间上退化为普通（上）同调：$I^tH_*(X)\cong H_*(X)$、$H^{n-i}(X)\cong I^0H_i(X)$（命题 5.9）；这是「修正」而非「另起炉灶」的证据。
4. 修正 Poincaré 对偶（定理 5.11，Goresky–MacPherson）：$L,L'$ 对偶、$q=p^*$ 时 $I^pH_i(X,L)\otimes I^{p^*}H_{k-i}(X,L')\to\mathbb Q$ 是完美配对，可读作相交数。
5. 在几何 Satake 中它提供「单对象 + $\Ext^k=0\,(k<0)$」这两个技术前提：$\mathrm{Sat}_G$ 的单对象就是 $IC_\mu$，卷积的直和分解也以 $IC$ 为单位。

## 核心公式

$$
I^pH^k(X):=H^k\bigl(X,I^pC_X^\bullet\bigr),\qquad I^pH_i(X,L):=H_i\bigl(I^pC_\bullet(X,L)\bigr)I:\ I^pH_i(X,L)\otimes I^{p^*}H_{k-i}(X,L')\longrightarrow\mathbb Q,\qquad q=p^*\iff p+q=tIC(Y,L)|_Y\simeq L[-d_Y],\qquad H^i(IC(Y,L))=0\ \ (i<-d_Y),\qquad IC(Y,L^*)\simeq IC(Y,L)^\vee
$$

$$
I:\ I^pH_i(X,L)\otimes I^{p^*}H_{k-i}(X,L')\longrightarrow\mathbb Q,\qquad q=p^*\iff p+q=t
$$

$$
IC(Y,L)|_Y\simeq L[-d_Y],\qquad H^i(IC(Y,L))=0\ \ (i<-d_Y),\qquad IC(Y,L^*)\simeq IC(Y,L)^\vee
$$

## 定理与证明（或缺口）

### 相交对偶（定理 5.11，Goresky–MacPherson）

设 $k=\dim X$，$L$ 与 $L'$ 是对偶局部系统，则存在完美配对 $I^pH_i(X,L)\otimes I^{p^*}H_{k-i}(X,L')\to\mathbb Q$。

> 证明状态：**cited**。原文只陈述并说明「应把它想成交点数」；证明属 Goresky–MacPherson 的原文，本讲未展开。

出处：`A p.15`

### 相交复形的存在唯一性（命题 6.14）

$Y\subset X$ 光滑局部闭、$L\in\mathrm{Loc}(Y)$、$d_Y=\dim Y$，则存在唯一的 $IC(Y,L)\in P(X)$ 满足 $i<-d_Y$ 时 $H^i=0$、$H^{-d_Y}(IC(Y,L))|_Y\simeq L$、且命题 6.12 的不等式严格。

> 证明状态：**cited**。原文只陈述；唯一性由「极小延拓」刻画（命题 6.16）给出。

出处：`A p.19`

## 常见误解

- 取名与分次错位：链论先给同调 $I^pH_i$ 却称「相交上同调」，上同调版本到定义 5.12 才出现并记 $I^pH^k$；且 $I^pH^k=I^pH_{-k}$，集中在负次数（p.16），不是通常的正次数。
- $IC(Y,L)$ 依赖 $(Y,L)$ 而不只是 $X$：$Y$ 光滑局部闭、$L$ 不可约局部常值时它才是单对象；$Y$ 换成闭子簇或 $L$ 可约都会改变对象。
- 反常度 $p$ 可以取负值（例 5.7 用 $p=-1,0,1$），对偶是 $p+q=t$（逐层 $p(\alpha)+q(\alpha)=\alpha-2$）而非 $p+q=0$；把 $p^*$ 当成 $-p$ 会算错配对。
- 底本例 5.7 的 $I^0H_1$ 与 $I^1H_1$ 编号混排、$p=-1$ 栏第三行印 $H^{-1}H_0$；按定义重算应为 $I^1H_2\cong\mathbb Q^2$、$I^1H_1\cong\mathbb Q$（由 $[\Sigma a-\Sigma b]$ 张成）、$I^1H_0\cong\mathbb Q$（勘误卡见 `satake17/correction/intersection-homology-indices`）。

## 相关卡

[反常层](../concepts/perverse-sheaf.md) · [t-结构与心](../concepts/t-structure.md) · [反常分解定理](../concepts/decomposition-theorem.md)

## 出处（印刷页）

- A p.14（A p.14）
- A p.15（A p.15）
- A p.16（A p.16）
- A p.19（A p.19）

> 说明：据底本 pp.14–16（§5 定义 5.5–5.12、例 5.7、定理 5.11）与 p.19（§6 命题 6.14–6.16）改写；例 5.7 的重算结果照 `工程文件/reports/s05-s06-perverse-derived.md` ③-5 与 ④-3。

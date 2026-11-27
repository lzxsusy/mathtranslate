# t-结构与心

> `satake17/concept/t-structure` · 轨道 C · 反常层、导出范畴与分解定理 · 状态 dev

> **先自测**：为什么几何 Satake 范畴必须取「反常 t-结构的心」，而不能直接用可构造层的 abelian 范畴？

## 一句话

三角范畴的一对全子范畴，把「复形的正/负部分」形式化；其交是 abelian 的心。反常 t-结构把标准 t-结构逐层平移 $-d_\lambda$，心即反常层，使奇异簇上的导出范畴重获同调代数。

## 定义

三角范畴 $\mathcal C$ 上的 t-结构是一对全子范畴 $(\mathcal C^{\le0},\mathcal C^{\ge0})$：$\mathrm{Hom}(\mathcal C^{\le0},\mathcal C^{\ge1})=0$；$\mathcal C^{\le-1}\subseteq\mathcal C^{\le0}$ 且 $\mathcal C^{\ge1}\subseteq\mathcal C^{\ge0}$；每个 $X\in\mathcal C$ 落在 distinguished triangle $A\to X\to B\to A[1]$ 中，$A\in\mathcal C^{\le0}$、$B\in\mathcal C^{\ge1}$。其心 $\mathcal C^\heartsuit:=\mathcal C^{\ge0}\cap\mathcal C^{\le0}$ 是 abelian 范畴（定理 6.4）。

**记号**：$\tau_{\le n}$、$\tau_{\ge n}$ 为截断函子（分别右、左伴随于包含）；$H^i(X):=\tau_{\ge0}\tau_{\le0}(X[i])$ 为上同调函子；${}^pD^{\le0}$、${}^pD^{\ge0}$ 为反常 t-结构。

## 要点（为什么需要它）

1. t-结构是「相对」的：同一个 $D^b(X)$ 上标准 t-结构的心是层范畴、反常 t-结构的心是反常层；对象不变，变的是截断与上同调函子。
2. 心是 abelian（定理 6.4）且 $\tau_{\le0}\tau_{\ge0}:\mathcal C\to\mathcal C^\heartsuit$ 是上同调函子，因此可以在心内做同调代数（$\mathrm{Ext}$、扩张、子商），而不只是操作复形。
3. 反常 t-结构逐层定义：在 $X_\lambda$ 上取 $d_\lambda=\dim X_\lambda$ 的平移（${}^pD_\lambda^{\le0}$ 为 $H^i=0\,(i>-d_\lambda)$），因为 Verdier 对偶在光滑层上恰好移 $2d_\lambda$（$\mathbb DL\simeq L^\vee[2\dim X]$），只有这个平移与对偶相容。
4. 它是 t-结构需要论证：先用引理 6.6（平移仍是 t-结构）在最小层上验证，再用粘合（定理 6.9）与 BBD 粘合定理（定理 6.10）沿分层归纳（命题 6.8 的证明）。
5. 对分层的依赖被余极限消去：加细 $\Lambda'\ge\Lambda$ 给出全忠实嵌入 $P_\Lambda(X)\hookrightarrow P_{\Lambda'}(X)$，取余极限得 $P(X)$，故「反常层」指对某个分层而言的反常层。

## 核心公式

$$
\mathrm{Hom}(\mathcal C^{\le0},\mathcal C^{\ge1})=0,\qquad \mathcal C^{\le-1}\subseteq\mathcal C^{\le0},\qquad \mathcal C^{\ge1}\subseteq\mathcal C^{\ge0}\mathcal C^\heartsuit:=\mathcal C^{\ge0}\cap\mathcal C^{\le0},\qquad H^i(X)=\tau_{\ge0}\tau_{\le0}(X[i]){}^pD_\lambda^{\le0}=\{F\in D^b_{const}(X_\lambda)\mid H^i(F)=0\ (i>-d_\lambda)\},\qquad {}^pD^{\le0}=\{F\mid i_\lambda^*F\in{}^pD_\lambda^{\le0}\ \forall\lambda\}
$$

$$
\mathcal C^\heartsuit:=\mathcal C^{\ge0}\cap\mathcal C^{\le0},\qquad H^i(X)=\tau_{\ge0}\tau_{\le0}(X[i])
$$

$$
{}^pD_\lambda^{\le0}=\{F\in D^b_{const}(X_\lambda)\mid H^i(F)=0\ (i>-d_\lambda)\},\qquad {}^pD^{\le0}=\{F\mid i_\lambda^*F\in{}^pD_\lambda^{\le0}\ \forall\lambda\}
$$

## 定理与证明（或缺口）

### 心是 abelian（定理 6.4）

t-结构的心 $\mathcal C^\heartsuit$ 是 abelian 范畴，且 $\tau_{\le0}\tau_{\ge0}:\mathcal C\to\mathcal C^\heartsuit$ 是上同调函子（把 distinguished triangle 送成长正合列）。

> 证明状态：**cited**。原文只陈述；证明是 t-结构的标准形式论证（用两条截断的伴随性造核与余核）。

出处：`A p.17`

### 反常 t-结构存在（命题 6.8）

按 ${}^pD^{\le0}=\{F\mid i_\lambda^*F\in{}^pD_\lambda^{\le0}\ \forall\lambda\}$ 定义的两个子范畴确实构成 $D^b(X)$ 上的 t-结构，其心 $P_\Lambda(X)$ 是 abelian 的反常层范畴。

> 证明状态：**cited**。原文沿分层归纳证明（最小层用引理 6.6，递推用粘合定理 6.9 与 BBD 定理 6.10）；本卡不重复该归纳。

出处：`A p.18`

## 常见误解

- 定义 6.2 第二条原文印 $\mathcal C^{-1}\subseteq\mathcal C^{\le0}$，按语义应为 $\mathcal C^{\le-1}\subseteq\mathcal C^{\le0}$；照原式读会把「向左封闭」误解成「只差一个平移」。
- 定理 6.4 的投影写成 $\tau_{\le0}\tau_{\ge0}$，顺序不可对调：先 $\tau_{\ge0}$ 再 $\tau_{\le0}$ 才是到心上的上同调；写成 $\tau_{\ge0}\tau_{\le0}$ 会得到不同的（一般不在心中的）对象。
- 「心 abelian」与「心半单」是两件事；$P(X)$ 一般不半单，「有限长度」只保证 Jordan–Hölder 型分解，不等于直和分解。
- t-结构依赖分层：$P_\Lambda(X)$ 里的对象与 $P_{\Lambda'}(X)$ 里的对象只在公共加细上对应；跨分层比较前必须先加细。

## 相关卡

[反常层](../concepts/perverse-sheaf.md) · [相交上同调与相交复形](../concepts/intersection-cohomology.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md)

## 出处（印刷页）

- A p.17（A p.17）
- A p.18（A p.18）
- A p.19（A p.19）

> 说明：据底本 pp.17–19（§6.2–6.3 定义 6.2–6.7、引理 6.6、命题 6.8、定理 6.4/6.9/6.10/6.11）改写；笔误按 `工程文件/reports/s05-s06-perverse-derived.md` ③-1 处理。

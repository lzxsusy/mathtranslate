---
id: ags/deriv/deformation-theory-of-maps
type: derivation
track: I
---

# 映射空间的形变理论（附录 B）

> 若$\mathcal{Z}$容许可表的$(-k)$-连接形变理论、$\mathcal{X}$为$l$-余连接，则$\mathrm{Maps}(\mathcal{X},\mathcal{Z})$容许$(-k-l)$-连接的形变理论，其 pro-余切空间由(B.4)给出；紧合$X$时得到$\mathrm{Bun}_G(X)$与$\mathrm{LocSys}_G(X)$的形变理论。

**问题**：$\mathrm{Maps}(\mathcal{X},\mathcal{Z})$的 pro-余切空间是什么？为什么连通性从$(-k)$降到$(-k-l)$？

## 目标

证明命题 B.3.2：(a) 若$\mathcal{Z}$容许可表的$(-k)$-连接形变理论、$\mathcal{X}$为$l$-余连接，则预叠$\mathrm{Maps}(\mathcal{X},\mathcal{Z})$容许$(-k-l)$-连接的形变理论；(b) 其在点$z$处的 pro-余切空间作为函子$\mathrm{QCoh}(\mathcal{S})^{\leq0}\to\mathrm{Vect}^{\leq0}$由(B.4)给出。

## 设定

- 记$\mathrm{Maps}(\mathcal{X},\mathcal{Z})(\mathcal{S}):=\mathrm{Maps}(\mathcal{S}\times\mathcal{X},\mathcal{Z})$（B.1.1）。按定义 B.2.12，$(-k)$-连接的形变理论 = 收敛 + $(-k)$-连接的 pro-余切复形 + 无穷小黏合；「余可表」指余切空间可由$\mathrm{QCoh}(\mathcal{S})$的对象表示。引理 B.2.7 把平方零扩张的映射函子等同于$\tau^{\leq0}\mathrm{Maps}_{\mathrm{QCoh}(\mathcal{S})}(T^*_z(\mathcal{Z}),\mathcal{F})$，这是全部计算的入口。

## 步骤

1. pro-余切空间：由引理 B.2.7，$\mathrm{Maps}(\mathcal{X},\mathcal{Z})$在$z$处的 pro-余切空间等同于(B.4)：$\mathcal{F}\mapsto\tau^{\leq0}\mathrm{Maps}_{\mathrm{QCoh}(\mathcal{S}\times\mathcal{X})}(T^*_z(\mathcal{Z}),\mathcal{F}\boxtimes\mathcal{O}_{\mathcal{X}})$。  
   *为什么*：B.2.7 对任意$\mathcal{S}$与$z:\mathcal{S}\to\mathcal{Z}$给出该等同；把$\mathcal{S}$换成$\mathcal{S}\times\mathcal{X}$并对第二因子取映射即可。
2. 连通性：需证$\mathcal{F}\in\mathrm{QCoh}(\mathcal{S})^{\geq0}$时(B.4)的值落在$\mathrm{Vect}^{\geq-k-l}$。  
   *为什么*：这正是$(-k-l)$-连接的定义：pro-余切空间对$\mathrm{QCoh}(\mathcal{S})^{\geq0}$的取值落在$\geq-k-l$。
3. 把$\mathcal{X}$写成$\mathcal{X}=\mathrm{colim}_{\mathcal{U}\in{}^{(\leq l)}\mathrm{DGSch}^{\mathrm{aff}}_{/\mathcal{X}}}\mathcal{U}$，则(B.4)等于$\lim_{\mathcal{U}}\tau^{\leq0}\mathrm{Maps}_{\mathrm{QCoh}(\mathcal{S}\times\mathcal{U})}(T^*_z(\mathcal{Z})|_{\mathcal{S}\times\mathcal{U}},\mathcal{F}\boxtimes\mathcal{O}_{\mathcal{U}})$。  
   *为什么*：$l$-余连接即$\mathcal{X}$为$(\leq l)$-截断仿射 DG 概形的余极限；$\mathrm{QCoh}$把余极限送到极限。
4. 若$\mathcal{F}\in\mathrm{QCoh}(\mathcal{S})^{\geq0}$，则$\mathcal{F}\boxtimes\mathcal{O}_{\mathcal{U}}\in\mathrm{QCoh}(\mathcal{S}\times\mathcal{U})^{\geq-l}$；又$T^*_z(\mathcal{Z})$是$(-k)$-连接的，故每个映射空间落在$\geq-k-l$。  
   *为什么*：$\mathcal{U}$为$(\leq l)$-截断，故$\mathcal{O}_{\mathcal{U}}$的连通度为$-l$；张量积把下界相加，而$\mathrm{Maps}(T^*_z(\mathcal{Z}),-)$保持连通度。
5. 另外两条：无穷小黏合由(B.2)、(B.3)按定义为同构推出；收敛性由$\mathcal{Z}$的形变理论收敛推出。  
   *为什么*：两者都是逐点条件，可在映射空间上逐点检验（B.2.9、B.2.12）。
6. 推论 B.3.4：若$X$为$l$-余连接且在$\mathrm{Spec}(k)$上紧合，则$\mathrm{Maps}(X,\mathcal{Z})$容许可表的$(-k-l)$-连接形变理论，$\mathrm{Maps}(X_{\mathrm{dR}},\mathcal{Z})$的相应连通度为$(-k)$。  
   *为什么*：由$\mathrm{QCoh}(\mathcal{S}\times X)\simeq\mathrm{QCoh}(\mathcal{S})\otimes\mathrm{QCoh}(X)$与(B.5)的紧性，$\mathcal{F}\mapsto\mathcal{F}\boxtimes\mathcal{O}_{X}$有左伴随，于是余切空间可表（B.3.4 的证明）。

## 结果

命题 B.3.2 与推论 B.3.4 成立：$\mathrm{Maps}(\mathcal{X},\mathcal{Z})$的形变理论为$(-k-l)$-连接，余切空间由(B.4)显式给出。取$\mathcal{Z}=\mathrm{pt}/G$即得$\mathrm{Bun}_G(X)=\mathrm{Maps}(X,\mathrm{pt}/G)$与$\mathrm{LocSys}_G(X)=\mathrm{Maps}(X_{\mathrm{dR}},\mathrm{pt}/G)$的形变理论（B.1.3）。

## 缺口

- 连通性论证只用到$T^*_z(\mathcal{Z})$的$(-k)$-连接与$\mathcal{O}_{\mathcal{U}}$的$-l$界；底本未讨论$\mathcal{X}$非$l$-余连接时的替代陈述。
- 「无穷小黏合由定义为同构推出」「收敛性由$\mathcal{Z}$收敛推出」两条底本未逐项验证，本卡照录其说法。
- 定理 B.2.14（DG 概形 ⇔ 经典预叠 + 0-连接余可表形变理论）引自 [IndSch, Theorem 5.1.1] 与 [Lu2, Theorem 3.1.2]，其证明不在附录 B 内。
- 译本注：§B.4（局部几乎有限型）的译文在推论 B.4.4 的证明中途中断，原文续于底本 p.134，本卡不涉及该节。

## 出处

- Arinkin–Gaitsgory, Singular support of coherent sheaves and the geometric Langlands conjecture（arXiv:1201.6343v4），App. B.3，p.131-132，`源码/sections/sB-maps.tex:L190-L225`
  > The prestack Maps(X, Z) admits a (−k − l)-connective deformation theory.

## 制作说明

按底本 §B.2–B.3（p.131–132）重建；(B.4) 与 B.2.7、B.2.12 的编号照录，步骤切分是编者所加。

## 关联

- `ags/deriv/finite-generation-of-exts`
- `ags/concept/quasi-smooth-dg-scheme`
- `ags/concept/indcoh-with-support`

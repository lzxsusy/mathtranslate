# 等变上同调与库仑分支

> `satake17/concept/equivariant-cohomology` · 轨道 G · 物理、Hecke 算子与导出 Satake · 状态 dev

> **先自测**：为什么等变上同调恰好是普通上同调沿库仑分支 $\mathfrak{h}/W$ 的形变？

## 一句话

定义 $H^*_G(X):=H^*(X/G)$ 的商叠上同调；它是底环 $H^*(BG)\cong\mathbb{C}[\mathfrak{h}[2]]^W$ 上的代数，作为 $\mathfrak{h}/W$ 上的族给出普通上同调的形变。

## 定义

设 $G$ 是（紧）群、$X$ 是 $G$-空间，定义 $G$-等变上同调 $H^*_G(X):=H^*(X/G)$，其中 $X/G$ 是商叠。由 $G$-等变映射 $X\to\bullet$ 得 $X/G\to\bullet/G$，故 $H^*_G(X)$ 是 $H^*_G(\bullet)=H^*(BG)$-代数；而 $H^*(BG)\cong\mathbb{C}[p_1,\dots,p_\ell]\cong\mathbb{C}[\mathfrak{g}[2]]^G\cong\mathbb{C}[\mathfrak{h}[2]]^W$，$\ell=\operatorname{rank}G$。

**记号**：$\mathfrak{h}$ 是极大环面的李代数；$W$ 是 Weyl 群；$[2]$ 是度数移位（$\mathfrak{g}$ 在度 $2$，故 $\mathfrak{g}[2]$ 在度 $0$）。

## 要点（为什么需要它）

1. 定义是「商叠的上同调」，不是不变量 $H^*(X)^G$：$H^*_G(X):=H^*(X/G)$，$X/G\to\bullet/G$ 给出 $H^*_G(\bullet)\to H^*_G(X)$ 的代数结构。
2. 底环三种写法：$H^*(BG)\cong\mathbb{C}[p_1,\dots,p_\ell]\cong\mathbb{C}[\mathfrak{g}[2]]^G\cong\mathbb{C}[\mathfrak{h}[2]]^W$；$\ell=\operatorname{rank}G$，故形变的秩等于群的秩。
3. 算例：$H^*(B\mathrm{SL}_2)\cong\mathbb{C}[v]$，$|v|=4$（Casimir）；$H^*(BU_1)=H^*(\mathbb{C}P^\infty)=\mathbb{C}[u]$，$|u|=2$。
4. 形变：$H^*_G(X)$ 看作 $\mathfrak{h}/W$ 上的代数，$0\in\mathfrak{h}/W$ 处的纤维是普通上同调；故等变上同调是普通上同调沿 $\mathfrak{h}/W$ 的形变。
5. 在几何 Satake 中：整个对应沿库仑分支 $\mathfrak{h}/W$ 形变，等变参数就是库仑分支的坐标；这给出导出 Satake 的多参数形变图景。

## 核心公式

$$
H^*_G(X):=H^*(X/G)H^*(BG)\cong\mathbb{C}[\mathfrak{g}[2]]^G\cong\mathbb{C}[\mathfrak{h}[2]]^WH^*(B\mathrm{SL}_2)\cong\mathbb{C}[v],\ |v|=4;\qquad H^*(BU_1)=\mathbb{C}[u],\ |u|=2
$$

$$
H^*(BG)\cong\mathbb{C}[\mathfrak{g}[2]]^G\cong\mathbb{C}[\mathfrak{h}[2]]^W
$$

$$
H^*(B\mathrm{SL}_2)\cong\mathbb{C}[v],\ |v|=4;\qquad H^*(BU_1)=\mathbb{C}[u],\ |u|=2
$$

## 常见误解

- $H^*_G(X)\neq H^*(X)^G$：等变上同调是商叠的上同调，含比不变量更多的信息；只有作用自由时它才接近 $H^*(X/G)$ 的通常意义。
- $\mathbb{C}[\mathfrak{g}[2]]$ 里的 $2$ 是度数移位（$\mathfrak{g}$ 在度 $2$）；底本脚注 41 自承「其实是 $\mathfrak{h}[2]/W$，妙在分次不重要」。
- 生成元度数不齐：$\mathrm{SL}_2$ 的 $v$ 度 $4$、$U_1$ 的 $u$ 度 $2$；「忽略度数就是 $\mathfrak{h}/W$ 上的函数」只是粗看。
- 底本把 $H^*_G(X):=H^*(X/G)$ 的严格性推给脚注 40（有些东西应在余链层面处理），不要把它当作已严格化的定义。

## 相关卡

[导出几何 Satake](../concepts/derived-satake.md) · [Wilson 线与算子](../concepts/wilson-line.md) · [几何 Satake 定理](../concepts/geometric-satake.md) · [Satake 范畴 $\mathrm{Sat}_G$](../concepts/satake-category.md)

## 出处（印刷页）

- A p.37（A p.37）

> 说明：据底本 p.37 等变上同调一段（含脚注 40、41）改写；「商叠上同调与不变量的区别」「度数移位」两点为本卡按原文展开（B 级）；底本给出的页锚写作 p.37，§13 实际从 p.34 起。

# 中心 Z、离散 flux 与 S-对偶的作用

> `kw/deriv/center-and-flux` · 轨道 E · Langlands 与翻译器 · 状态 dev · 5 步

> **要回答的问题**：中心 $Z$ 上的完美配对如何给出离散 flux 的配对，$S$-对偶又如何交换电、磁荷？

## 一句话

中心 $Z$ 上的完美配对 $\Upsilon$ 把闭流形上的离散电、磁 flux 配对起来；在 $M=S^1\times W$ 上 $\xi(E)=a\oplus m$，$S$ 作用为 $(e,m)\mapsto(-m,e)$，把纯电扇区与纯磁扇区互换。

## 目标

用中心上的完美配对写出离散 flux 的配对，并把 $S$ 对 $(e,m)$ 的作用算清楚。

## 前提

- B p.104 eq (7.1)：$\Upsilon:Z\times Z\to U(1)$ 是中心上的完美配对。
- B p.104 eq (7.2)：$\Upsilon(a,b)=\exp(2\pi\mathrm{i}\langle a,b\rangle)$；单边时 $Z=\Lambda^\vee/\Lambda$。

## 推导链

| # | 步骤 | 为什么 | 出处 | 可信度 |
|---|---|---|---|---|
| 1 | 中心 $Z=\pi_1(G_{\mathrm{ad}})$ 带完美配对 $\Upsilon(a,b)=\exp(2\pi\mathrm{i}\langle a,b\rangle)$；单边时 $Z=\Lambda^\vee/\Lambda$ 是权格模根格。 | 配对的非退化性保证「相位」把中心元素与对偶侧元素一一对应，这是后面所有离散数据的来源。 | `B p.104 eq (7.2)` | A·原文明确写了 |
| 2 | $Z$ 是有限阿贝尔群：除 $G=\mathrm{Spin}(4n)$ 外循环（Table 3）；紧流形上丛的拓扑荷 $\xi(E)\in H^2(M,Z)$ 的磁分量取值在 $Z$ 中。 | 这解释了为什么有中心的规范群才有离散的、拓扑的磁荷标签。 | `B p.104` | A·原文明确写了 |
| 3 | 在 $M=S^1\times W$ 上（$W$ 紧三维），$H^2(M,Z)=H^1(W,Z)\oplus H^2(W,Z)$，故 $\xi(E)=a\oplus m$，$a\in H^1(W,Z)$、$m\in H^2(W,Z)$ 是离散磁 flux；电 flux 是 $e:H^1(W,Z)\to U(1)$，按 (7.6) 也可看作 $H^2(W,Z)$ 的元素。 | 把连续场论约化后，剩下的拓扑数据正是这两个上同调类，它们不能连续形变。 | `B p.105 eq (7.6)` | A·原文明确写了 |
| 4 | $S$ 交换这两类 flux：$S:(e,m)\mapsto(-m,e)$，故 $\oplus_e H_{e,0}$ 与 $\oplus_m H_{0,m}$ 在 $S$ 下互换。 | 这正是电-磁对偶在离散扇区上的体现：$S$ 把纯电扇区送到纯磁扇区。 | `B p.106 eq (7.9)` | A·原文明确写了 |
| 5 | 把 $H_{e,m}$ 按电、磁指标分解可得 $\oplus_e H_{e,0}$ 与其对偶 $\oplus_m H_{0,m}$；一般 $(e,m)$ 给出混合扇区，只有 $(0,m)$ 与 $(e,0)$ 在 $S$ 下互变。 | 这给出紧流形上 Hilbert 空间的完整分解，并说明 $S$ 是其中的对偶变换。 | `B p.106 eq (7.10)` | A·原文明确写了 |

## 结论

中心 $Z$ 上的完美配对 $\Upsilon$ 给出离散 flux 的配对；在 $M=S^1\times W$ 上 $\xi(E)=a\oplus m$，电、磁 flux $e,m$ 都落在 $H^2(W,Z)$，$S$ 作用为 $(e,m)\mapsto(-m,e)$，把纯电扇区与纯磁扇区互换。

## 缺口

- 流形有奇点时 universal bundle 的障碍可能还有局部贡献，原文只在脚注中提及（B p.107 脚注 32）。

## 最容易讲错的地方

- $Z=\Lambda^\vee/\Lambda$ 只在单边时成立；非单边时中心平凡或为 $\mathbb Z_2$，自对偶配对唯一。
- $S$ 把 $(e,m)$ 换成 $(-m,e)$，不是 $(m,e)$；负号来自定向与 $S$ 的矩阵形式。

## 相关卡

[universal bundle 的障碍与 twisted 丛](../derivations/twisted-bundles.md) · [电特征膜 = 平坦 ^LG_C 联络](../derivations/electric-eigenbranes.md) · [S-对偶](../concepts/s-duality.md) · [拓扑量子场论](../concepts/topological-qft.md)

## 出处（印刷页）

- B p.103–106（B p.104 eq (7.1)）

> 说明：steps 的 provenance 分布：A×5（共 5 步）；gaps 1 条、pitfalls 2 条。

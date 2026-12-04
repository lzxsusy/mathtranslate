# 't Hooft 算子与 Hecke 算子的对偶

> `fw07/concept/t-hooft-hecke-duality` · 轨道 §5.3 · 状态 dev

> **先自测**：'t Hooft 算子与 Hecke 算子为什么是一对？

## 一句话

镜像对称把 't Hooft 算子送到 Hecke 算子：前者在规范场一侧，后者在 $\mathrm{Bun}_G$ 一侧；本征值由 ${}^{L}G$-局部系统给出。

## 定义

在 A-模型一侧，'t Hooft 算子由 ${}^{L}G$ 的表示标记；在 B-模型一侧，Hecke 算子作用在 $\mathrm{Bun}_G$ 的 D-模上。镜像对称把两者配对，使 Hecke 本征层的本征值等于 't Hooft 算子的标签所对应的局部系统。

**记号**：$T_V$：'t Hooft 算子；$H_V$：Hecke 算子；$V\in\mathrm{Rep}({}^{L}G)$。

## 要点

1. 't Hooft 算子的标签是 ${}^{L}G$ 的表示，不是 $G$ 的表示。
2. Hecke 算子的本征值是局部系统，不是标量。
3. 配对不是把算子等同，而是把两个范畴里的对象对应起来。

## 核心公式

$$
T_V\leftrightarrow H_V
$$

## 定理与证明（或缺口）

### 对偶 S4/T

镜像对称把 't Hooft 算子与 Hecke 算子配对。

> 证明状态：**sketch**。物理图景加几何论证；本文用谱覆盖计算支持。

出处：`§5.3 / p.64–72`

## 常见误解

- 把 't Hooft 算子当成 Wilson 算子；两者标签群不同（$G$ vs ${}^{L}G$）。

## 相关卡

- [谱覆盖](../concepts/spectral-cover.md)

## 出处（印刷页）

- §5.3 / p.64–72（`源码/sections/s05b-hecke.tex:L1-L260`）

> 说明：据 §5.3 与资料卡 S4 重写。

# Wilson 算子与 't Hooft 算子

> `witten09/concept/wilson-t-hooft-operators` · 轨道 §2 · 状态 dev

> **先自测**：两种线算子的定义差别是什么，S-对偶为什么正好交换它们？

## 一句话

Wilson 算子沿环路插入表示 $R$ 的和乐；'t Hooft 算子规定绕环路的奇性落在给定共轭类。四维电磁对偶交换二者，从而把“点支撑凝聚层”与“Hecke 特征层”对应起来。

## 定义

Wilson 算子 $W_R(S)$ 沿环路 $S$ 插入 $G$ 规范场的和乐，取表示 $R$ 的迹；它依赖表示 $R$。't Hooft 算子则规定绕 $S$ 的和乐落在 $G$ 的给定共轭类中（等价地，$S$ 附近有规定的奇性）。电磁对偶把 $G$ 的 Wilson 算子（表示 $R$）送到 $G^\vee$ 的 't Hooft 算子（表示 $R^\vee$），反之亦然；在几何 Langlands 里，'t Hooft 算子对应 Hecke 算子。

**记号**：$S$：环路；$R$：$G$ 的表示；$W_R(S)$：Wilson 算子；$R^\vee$：对偶表示；$\mathrm{Hol}_S(A)$：沿 $S$ 的和乐。

## 要点

1. Wilson 算子 $W_R(S)=\mathrm{Tr}_R\,\mathrm{Hol}_S(A)$，只依赖联络与表示。
2. 't Hooft 算子靠奇性/单值定义，不靠插入可观测量的迹。
3. S-对偶交换 $G$ 的 Wilson 与 $G^\vee$ 的 't Hooft（同一表示 $R^\vee$）。
4. 在几何 Langlands 中，'t Hooft 算子对应 Hecke 算子；点支撑凝聚层对偶于 Hecke 特征层。

## 核心公式

$$
W_R(S)=\mathrm{Tr}_R\,\mathrm{Hol}_S(A)
$$

$W_R(S)\;\longleftrightarrow\;T_{R^\vee}(S)$（S-对偶）

## 常见误解

- Wilson 算子不是“把理论换成另一个”，而是插入一个可观测量；'t Hooft 算子则是改变场的奇性。
- 原文用 $R^ee$ 给 't Hooft 算子标号，读时不要误以为两边用同一表示。

## 相关卡

- [电磁对偶（S-对偶）作为几何 Langlands 的物理来源](../concepts/electric-magnetic-duality.md)
- [几何 Langlands 对应：两个范畴的等价](../concepts/geometric-langlands-correspondence.md)

## 出处（印刷页）

- §2 线算子（p.4） / p.5（`工程文件/work/pages/p005.txt:L56-L57`）
  > When included as a factor in a quantum path integral, WR(S) is known as a Wilson operator.

> 说明：据 §2（p.4–5）重写；术语按工程 glossary.tsv（Wilson 算子、't Hooft 算子、和乐）。

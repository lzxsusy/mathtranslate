# 典范余各向同性膜

> `gaiotto16/concept/canonical-coisotropic-brane` · 轨道 §1.1.3 · 状态 dev

> **先自测**：「量子化 BAA 膜为 D-模」是什么意思，典范余各向同性膜在其中起什么作用？

## 一句话

Kapustin–Witten [1] 用来解释「把 BAA 膜量子化为 $\mathrm{Bun}(C,G)$ 上的（扭）D-模」的辅助对象。原文只引用这一概念，不重新定义它；本卡按原文语境说明它的作用与边界。

## 定义

按 [1] 的标准图像，典范余各向同性膜是复辛流形上的 A-膜，支撑全空间、CP 联络的曲率取复辛形式，从而给出几何量子化的框架。原文在标准 GL 应用中把 $M_H(C,G)$ 大致等同于 $T^*\mathrm{Bun}(C,G)$，并把 BAA 膜「量子化」为 $\mathrm{Bun}(C,G)$ 上的（扭）D-模；这一步由 [1] 的典范余各向同性膜概念解释（并参 [11,12]）。原文未展开该膜的定义，细节见 [1]。

**记号**：$M_H(C,G)$：Hitchin 模空间；$I$：复结构；$\mathrm{Bun}(C,G)$：$G$ 丛模空间；$T^*\mathrm{Bun}(C,G)$：其余切丛；$\mathcal B_{\mathrm{cc}}$：典范余各向同性膜（本文只引用）。

## 要点

1. 原文：BAA 膜到 $\mathrm{Bun}(C,G)$ 上（扭）D-模的量子化，由 [1] 的典范余各向同性膜概念解释（p.4）。
2. 这一步的前提是把 $M_H(C,G)$ 大致等同于 $T^*\mathrm{Bun}(C,G)$（p.4）。
3. 本文不重新定义该膜，只在解释 D-模来源时引用 [1]（并参 [11,12]）（p.4）。
4. 量子化是标准 GL 应用的入口：BAA 膜的经典支撑是复拉格朗日流形，量子化后变成 D-模（p.4）。

## 核心公式

$$
M_H(C,G) \;\rightsquigarrow\; T^*\mathrm{Bun}(C,G)
$$

$$
\mathcal B_{\mathrm{BAA}} \;\rightsquigarrow\; \mathcal D\text{-mod}(\mathrm{Bun}(C,G))
$$

## 常见误解

- 不要把典范余各向同性膜与 BAA 膜本身混为一谈：前者是 [1] 中解释量子化的辅助对象，后者是本文构造的边界条件（p.4）。
- 原文只说「由 [1] 的概念解释」，没有在此给出构造；本卡不把 [1] 的细节当作原文结论（p.4）。
- 「余各向同性」（coisotropic）与「各向同性」（isotropic）不同：前者支撑维数更高，不要混用。

## 相关卡

- [复拉格朗日子流形](../concepts/complex-lagrangian.md)
- [BAA 膜](../concepts/baa-brane.md)

## 出处（印刷页）

- §1.1.3 BAA branes / p.4（`工程文件/work/pages/p005.txt:L33-L35`）
  > In standard Geometric Langlands applications, one roughly identiﬁes MH(C, G) with the cotangent bundle to the space Bun(C, G) of G bundles on C and “quantizes” the BAA brane to a (twisted) D-module on Bun(C, G).
- §1.1.3 BAA branes / p.4（`工程文件/work/pages/p005.txt:L35-L36`）
  > The quantization is explained in [1] through the notion of a “canonical coisotropic brane” (see also [11, 12]).

> 说明：据原文 §1.1.3（p.4）中文重写；术语按工程 glossary.tsv（典范余各向同性膜、BAA 膜、D-模）。

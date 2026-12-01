---
id: ag/concept/ind-completion
zh: 归纳完备化
en: ind-completion
aliases: [Ind-completion, Ind C, 归纳完备]
layer: L0
prereqs: [dg-category, filtered-colimit]
sources:
  - "Gaitsgory, Ind-Coherent Sheaves, arXiv:1105.4857v8, §1.1（定义 1.1.3 前的准备）、§0.4（∞-范畴插曲）"
  - "Lurie, Higher Topos Theory §5.3.5（Ind-完备化的一般理论）"
  - "Gaitsgory–Roques, Ind-Coherent Sheaves I（[GR] 1.1）"
status: draft
review: 未冷启动盲测
glossary_refs: [ind-completion, filtered-colimit, compact-object]
symbols_refs: [Ind, Coh, QCoh, Perf]
updated: 2026-12-01
---

# 归纳完备化（ind-completion）

## 1 一句话

把一个小范畴「自由地」补成在滤过余极限下封闭的范畴，同时保持原来的对象成为紧对象。

## 2 为什么需要它

底本要回答「为什么是 `IndCoh` 而不是 `QCoh`」，第一步就得说清 `Ind` 是什么：`Coh(S)` 本身不封闭于余极限（凝聚层做无限直和会丢掉凝聚性），而层论必须允许余极限。**`Ind` 是唯一保持紧对象不变的完备化方式**——这正是 `IndCoh^c = Coh` 的来源。

## 3 定义

对（DG）范畴 `C`，`Ind(C)` 是满足下述泛性质的范畴：存在 `C → Ind(C)`，且对任意在滤过余极限下封闭的 `D`，`Fun_{cont}(Ind(C), D) ≃ Fun(C, D)`（限制到 `C` 是等价）。

等价刻画：`Ind(C) ≃ Fun_{ex}(C^{op}, Vect)`（右正合函子），即 `C` 上的「归纳对象」构成的范畴。

底本 §1.1 的用法：`IndCoh(S) := Ind(Coh(S))`。

## 4 最小例子

- `C =` 有限维向量空间：`Ind(C) =` 全体向量空间。紧对象 = 有限维，恰好对应原 `C`。
- `C = Perf(S)`：`Ind(Perf(S)) ≃ QCoh(S)`（这是「拟凝聚层」的定义式刻画）。
- `C = Coh(S)`：`Ind(Coh(S)) = IndCoh(S)`。
- 反例：`Ind` 不是「饱和化」，`C → Ind(C)` 一般不全忠实，除非 `C` 本身已经是有限余极限下的…（见待核）。

## 5 关键性质

1. **紧对象不变**：`Ind(C)^c ≃ C`（当 `C` 是幂等的且可数…标准假设下）。底本中的形式是 1.2.6：`IndCoh(S)^c = Coh(S)`。
2. **连续性**：`Ind(C)` 在滤过余极限下封闭，且 `Ind(C) → Ind(D)` 由 `C → D` 唯一决定（`Ind` 是 2-函子）。
3. **与 `t`-结构相容**：若 `C` 带 `t`-结构且「有界」，则 `Ind(C)` 上有唯一的 `t`-结构使包含成为 `t`-正合——底本 §1.2 用的正是这条。
4. **`Ind` 不保持 `!`-结构**：归纳完备化只保证 `*`/余极限方向良好；`!`-方向需要额外假设，这是 §5 的全部动机。

## 6 推导流程

- **D1**：`Coh(S) ⊂ QCoh(S)` 不封闭于无限直和。
- **D2**：取 `Ind(Coh(S))`，由泛性质得到 `Ψ_S`（因为 `QCoh(S)` 已在滤过余极限下封闭，包含 `Coh ⊂ QCoh` 唯一延拓）。
- **D3**：由 D2 与紧对象刻画得 `IndCoh^c = Coh`（1.2.6）。
- **D4**：把 `Coh` 上的 `t`-结构延拓到 `Ind`，得 1.2.4 的分层等价。

## 7 常见误解

1. **「`Ind(C)` 是 `C` 的完备化（completion）」——不准确。** `Ind` 补上的是**滤过**余极限（正向极限），而 Cauchy/绝对完备化补的是另一类极限。中文文献里「完备化」一词被 `QCoh` 的左完备化（1.3.4）占用，此处一律译「归纳完备化」。
2. **「`Ind(C)` 里的对象都是 `C` 中对象的余极限」——对，但不唯一。** 表示一般不正则，故「余极限的表示」不唯一；这也是为什么 `Ψ` 一般不是等价。
3. **「`C ⊂ Ind(C)` 是全子范畴」——不一定。** 只有在 `C` 已经幂等完备且满足额外条件时才对。

## 8 文献坐标

| 内容 | 来源 |
|---|---|
| 泛性质与 `Fun_{ex}(C^{op}, Vect)` 刻画 | [Lu, HTT 5.3.5]（A 级） |
| `Ind(Coh) = IndCoh`、`Ind(Perf) = QCoh` | 底本 §1.1（A 级） |
| 术语「归纳完备化」 | 香蕉空间「归纳极限」条、本库 `glossary.tsv`（B/I 级） |

## 9 前置与后继

- 前置：DG 范畴、滤过余极限、紧对象。
- 后继：`IndCoh` 的定义、`t`-结构的延拓、左完备化（1.3.4）。

## 10 形式化接口

- `Ind : DGCat → DGCat_{cont}`（2-函子）。
- `Ind(C)^c ≃ C`；`Ind(C) ≃ Ind(C^{op})^{op}`（在对称情形）。
- 底本接口：`IndCoh := Ind ∘ Coh`，`QCoh := Ind ∘ Perf`。

## 11 待核清单

- [ ] `C → Ind(C)` 全忠实的精确条件（幂等完备 + 可数？），需查 [Lu, HTT 5.3.5] 原文。
- [ ] 「归纳完备化」这一中译在香蕉空间是否有独立词条（本卡只引到「归纳极限」）。
- [ ] 与「左完备化」（`ag/concept/eventually-coconnective` 相关，底本 1.3.4）的区别需在概念卡之间加显式链接。

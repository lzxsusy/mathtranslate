---
id: ag/concept/gorenstein-morphism
zh: Gorenstein 态射
en: Gorenstein morphism
aliases: [Gorenstein, Gorenstein scheme, 相对 Gorenstein]
layer: L0
prereqs: [ag/concept/bang-pullback, dualizing-sheaf, flat-morphism]
sources:
  - "Gaitsgory, Ind-Coherent Sheaves, arXiv:1105.4857v8, §7.3（定义 7.3.2、命题 7.3.8）、§7.4（三条刻画）、§7.5（光滑）"
  - "Gaitsgory–Roques, Ind-Coherent Sheaves（[GR] 7）"
  - "Hartshorne, Residues and Duality §III.10（经典 Gorenstein，A 级）"
status: draft
review: 未冷启动盲测
glossary_refs: [Gorenstein, dualizing sheaf, relative dualizing line bundle, perfect complex]
symbols_refs: [omega, IndCoh, Perf]
updated: 2026-12-01
---

# Gorenstein 态射

## 1 一句话

`!`-拉回与 `*`-拉回只差一个（可逆的）相对对偶线丛的态射；它让对偶变成「张量」这种具体运算。

## 2 为什么需要它

`f^!` 一般很难算：它既不是 `f^*`，也不保余极限。但几何里绝大多数关心的态射都是 Gorenstein 或光滑的；一旦如此，`f^!` 就退化成「`f^*` 再张一个线丛」，所有对偶问题都变成可算的线性代数。§9 的 Serre 对偶之所以能写成 `−⊗ω_S` 的形态，根基就在 Gorenstein/光滑。

## 3 定义

- **Gorenstein 概形**：`ω_S` 是可逆的（即一个线丛），且 `IndCoh(S)` 与 `QCoh(S)` 在 `!`-结构上一致（等价说法：`O_S` 是 `D^{Serre}`-意义下的「自对偶」）。
- **Gorenstein 态射**（定义 7.3.2，大意）：`f : S_1 → S_2` 使得 `f^{QCoh,!(O_{S_2})}` 是不可逆的线丛（相对对偶线丛 `K_{S_1/S_2}`），且 `f` 满足有限性假设。
- **光滑态射**：`f` 平坦且纤维光滑——是 Gorenstein 的特例（此时 `K_{S_1/S_2} = ω_{S_1/S_2}`）。

## 4 最小例子

- `f : pt → S`（`S` 光滑）：Gorenstein，`K = ω_S`。
- `f` 是开嵌入：`K = O`，`f^! = f^*`；开嵌入紧合时也是 Gorenstein。
- 反例：`f` 是 `Spec k[x,y]/(xy) → Spec k` 的一端（即 `pt` 到结点曲线）：`ω` 不是线丛，不是 Gorenstein。
- 反例：`P^1_k → Spec k` 是光滑（故 Gorenstein）；`Bl_pt(A^2) → A^2` 也是。

## 5 关键性质

1. **`f^! ≃ f^* ⊗ K_{S_1/S_2}`**（7.3.8）：`!` 与 `*` 只差一个线丛，这是「Gorenstein 有用」的全部内容。
2. **三条等价刻画**（7.4.2、7.4.5、7.4.7）：`f^{QCoh,!(O)}` 属于 `Perf`；自然变换 (7.3) 是同构；自然变换 (7.10) 是同构。三条可任选一条作为判据。
3. **光滑情形**（7.5.9）：`f` 光滑时 `!`-拉回与张量结构相容，且 `K = ω_{S_1/S_2}`。
4. **基变换**（7.2.9 / 3.4.2）：Gorenstein 时基变换同构的证明大幅简化（因为 `!` 化成了 `*`）。
5. **Serre 对偶的相容**：Gorenstein 时 `D^{Serre}(F) ≃ F^∨ ⊗ K`，与经典 Serre 对偶一致（§9.5）。

## 6 推导流程

- **D1**：先证 `f^{QCoh,!(O)}` 存在且有界上同调幅度（7.2.2）。
- **D2**：把它作为 `K_{S_1/S_2}` 的候选，定义 Gorenstein（7.3.2）。
- **D3**：证 `f^! ≃ f^* ⊗ K`（7.3.8），把 `!` 化归为 `*`。
- **D4**：给出三条等价判据（7.4），便于实际验证。
- **D5**：光滑作为特例（7.5），并接上 §9 的 `Υ_S = −⊗ω_S`。

## 7 常见误解

1. **「Gorenstein = 光滑」——错。** 结点曲线不是 Gorenstein，但很多奇点（有理奇点、商奇点）是；光滑只是最强情形。
2. **「`K_{S_1/S_2}` 一定存在」——错。** 它只在 Gorenstein 态射上才作为线丛存在；一般只有 `f^{QCoh,!(O)}` 这个（可能非可逆的）对象。
3. **「Gorenstein 是关于概形的、不是关于态射的」——不完整。** 底本用的是**相对**版本（关于态射），概形版本是取 `S_2 = pt` 的特例；相对版本才能处理基变换。

## 8 文献坐标

| 内容 | 来源 |
|---|---|
| 定义 7.3.2 | 底本 p76 附近（A） |
| `f^! ≃ f^* ⊗ K`（7.3.8） | 底本 p78（A） |
| 三条刻画 7.4.2 / 7.4.5 / 7.4.7 | 底本 p78–79（A） |
| 光滑 7.5.9 | 底本 p80（A） |
| 经典 Gorenstein | [Hartshorne, R&D §III.10]（A） |

## 9 前置与后继

- 前置：`!`-拉回、对偶层、平坦/光滑态射、完美复形。
- 后继：Serre 对偶（`ag/concept/serre-duality-indcoh`）、基变换、几何 Langlands 中的光滑性假设。
- 同族：Cohen–Macaulay、有理奇点、`ω` 可逆。

## 10 形式化接口

- 谓词：`Gorenstein(f) := IsLineBundle(f^{QCoh,!(O)})`（加上有限性假设）。
- 等式：`f^! ≃ f^* ⊗ K_{S_1/S_2}`（7.3.8）。
- 特例：`f` 光滑 ⟹ Gorenstein，`K = ω_{S_1/S_2}`（7.5.9）。

## 11 待核清单

- [ ] 定义 7.3.2 的**原文措辞**（本卡只记了「大意」），需抄全并核「有限性」的具体条件。
- [ ] 7.4 三条刻画中 (7.3)/(7.10) 的准确形式（本卡只记了作用）。
- [ ] 结点曲线「不是 Gorenstein」这一断言需以 `ω` 的具体计算支撑（目前只给结论）。
- [ ] 与 SY02-50（奇异支撑）里 Gorenstein 用法的口径是否一致，需交叉一条。

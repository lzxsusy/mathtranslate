---
id: ag/concept/dualizing-sheaf-omega
zh: 对偶层 ω
en: dualizing sheaf / dualizing complex ω_S
aliases: [omega_S, ω_S, 对偶复形, dualizing complex]
layer: L0
prereqs: [ag/concept/ind-coherent-sheaves, ag/concept/bang-pullback]
sources:
  - "Gaitsgory, Ind-Coherent Sheaves, arXiv:1105.4857v8, §7.1–7.2、§9.3（9.3.3）、§9.6"
  - "Hartshorne, Residues and Duality §II（经典对偶复形，A 级）"
  - "Stacks Project, 章节「Duality」（Tag 0A7X 附近，B 级，需按 Tag 核）"
status: draft
review: 未冷启动盲测
glossary_refs: [dualizing sheaf, dualizing complex, relative dualizing line bundle]
symbols_refs: [omega, Upsilon, Psi]
updated: 2026-12-01
---

# 对偶层 `ω`（dualizing sheaf / complex）

## 1 一句话

`ω_S := p^!(k)`（`p : S → pt` 的 `!`-拉回）：把「对偶」这个操作编码成一个具体对象，于是对偶 = 张量 `ω_S`。

## 2 为什么需要它

若对偶只是抽象的函子，就无法计算；`ω_S` 把「对偶」变成「⊗ 一个对象」这种可算的运算（`Υ_S = −⊗ω_S`，9.3.3）。经典 Serre 对偶、Verdier 对偶、Gorenstein 判据全都以它为中心。

## 3 定义

- **对偶复形**：`ω_S := p^!(k)`，其中 `p : S → pt`，`k` 是基域。
- **对偶层**：当 `ω_S` 是（可逆）线丛时，称它为对偶层（Gorenstein/光滑情形）。
- **相对版本**：`ω_{S_1/S_2} := f^!(O_{S_2})`（`f : S_1 → S_2` 光滑时即为相对对偶线丛）。
- **`Υ_S`**：`− ⊗ ω_S : QCoh(S) → QCoh(S)`。

## 4 最小例子

- `S = pt`：`ω_pt = k`，`Υ = id`。
- `S = A^n`：`ω_S = O_S`（自由），故 `Υ = id`；这也解释了为什么仿射空间上 Serre 对偶「看起来像」线性对偶。
- `S = P^1`：`ω_S = O(−2)`（典范层），`Υ = −⊗O(−2)`；此时 `D^{Serre}(O) = O(−2)`。
- `S` Gorenstein：`ω_S` 是线丛；非 Gorenstein 时它只是复形（例如结点曲线上 `ω` 不是可逆的）。

## 5 关键性质

1. **`Ψ^∨ ≃ Υ`**（9.3.3）：`IndCoh` 的自对偶转置以后就是「张量 `ω_S`」——这是 `ω` 的全部用处。
2. **函子性**：对态射 `f`，`f^!(ω_{S_2}) ≃ ω_{S_1}`（由 `!`-函子性）。
3. **紧性与判据**（9.6.12）：`ω_S` 紧 ⟺ `S` 最终余连接 ⟺ `Ψ_S` 有左伴随。
4. **Gorenstein**：`ω_S` 可逆 ⟺ `S` Gorenstein（相对版本见 `ag/concept/gorenstein-morphism`）。
5. **与张量的相容**：`ω_{S_1 × S_2} ≃ ω_{S_1} ⊠ ω_{S_2}`（外张量积）。

## 6 推导流程

- **D1**：由 `p^!` 定义 `ω_S`（需要 `p` 的 `!`-拉回；紧合情形直接是 `p_*` 的右伴随）。
- **D2**：证 `Ψ^∨ ≃ Υ`（9.3.3）——把抽象对偶落到具体对象。
- **D3**：由 D2 得紧性判据（9.6.12）。
- **D4**：相对化，得 `ω_{S_1/S_2}` 与 Gorenstein 判据（§7.3–7.4）。

## 7 常见误解

1. **「`ω_S` 总是线丛」——错。** 只在 Gorenstein（或光滑）时是；一般只是复形。
2. **「`ω_S = K_S`」——记号陷阱。** 经典文献用 `K_S` 表示典范层（线丛情形），而 `ω_S` 在 `IndCoh` 语境里是任意复形；本译本统一用 `ω_S`，`K_{S_1/S_2}` 只用于相对可逆情形。
3. **「`ω_S` 与微分形式无关」——过强。** 光滑时 `ω_S ≃ Ω^n_S`（最高外形式），这是它的几何来源；只是 `IndCoh` 的定义不依赖这个具体形态。

## 8 文献坐标

| 内容 | 来源 |
|---|---|
| 定义 `ω = p^!(k)` | 底本 §7.1（A）；[Hartshorne, R&D §II]（A） |
| `Ψ^∨ ≃ Υ`（9.3.3） | 底本 p93（A） |
| 紧性判据 9.6.12 | 底本 p99（A） |
| 相对版本 | 底本 §7.3（A） |

## 9 前置与后继

- 前置：`IndCoh`、`!`-拉回。
- 后继：Serre 对偶（`ag/concept/serre-duality-indcoh`）、Gorenstein（`ag/concept/gorenstein-morphism`）、几何 Langlands 中的对偶层。
- 同族：典范层、相对典范层、Verdier 对偶的核。

## 10 形式化接口

- `ω_S := p^!(k)`；`Υ_S := − ⊗ ω_S`。
- 等式：`Ψ^∨ ≃ Υ`（9.3.3）；`f^! ω_{S_2} ≃ ω_{S_1}`。
- 谓词：`Gorenstein(S) ⟺ ω_S` 可逆。

## 11 待核清单

- [ ] Stacks Project 中「dualizing complex」的确切 Tag（本卡只写到章节，未给 Tag，避免误引）。
- [ ] `ω_{S_1×S_2} ≃ ω_{S_1} ⊠ ω_{S_2}` 在 `IndCoh` 语境下的精确形式（是 `⊠` 还是 `⊗` 完备化）。
- [ ] 结点曲线上 `ω` 的具体计算（配合 `gorenstein-morphism` 的待核项）。

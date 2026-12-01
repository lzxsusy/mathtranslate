---
id: ag/concept/serre-duality-indcoh
zh: IndCoh 上的 Serre 对偶
en: Serre duality on IndCoh
aliases: [D^{Serre}, 自对偶, Verdier duality, 对偶函子]
layer: L1B
prereqs: [ag/concept/ind-coherent-sheaves, ag/concept/bang-pullback, dualizing-sheaf]
sources:
  - "Gaitsgory, Ind-Coherent Sheaves, arXiv:1105.4857v8, §9 全节（9.1.4 主定理、9.3.3、9.5.7、9.6.12）、(9.2) 与 9.2.1"
  - "Gaitsgory–Roques, Ind-Coherent Sheaves II（[GR] 9）"
  - "Hartshorne, Residues and Duality（经典 Serre 对偶，A 级）"
status: draft
review: 未冷启动盲测
glossary_refs: [Serre duality, self-duality, dualizing sheaf, dualizing complex, Verdier duality]
symbols_refs: [D^Serre, omega, Psi, Upsilon]
updated: 2026-12-01
---

# IndCoh 上的 Serre 对偶

## 1 一句话

在 `IndCoh(S)` 上存在一个全忠实的自对偶函子 `D^{Serre}_S`，它把 `Ψ_S` 换成 `−⊗ω_S`，从而把「对偶」与「张量对偶层」画上等号。

## 2 为什么需要它

几何 Langlands 的谱侧要能被「自己与自己的对偶」配对（特征层的 Hecke 作用、Verdier 对偶、Fourier 变换都指望它）。`QCoh` 上不存在这样的全忠实自对偶——这是 `IndCoh` 的第二条存在理由（§0.2 之二）。

## 3 定义

- **自对偶**（9.2.1，(9.2)）：存在函子 `D^{Serre}_S : IndCoh(S) → IndCoh(S)` 与自然同构 `D^{Serre}_S ∘ D^{Serre}_S ≃ id`，使得对任意 `F, G ∈ IndCoh(S)` 有典范配对
  `Hom(F, D^{Serre}(G)) ≃ Hom(G, D^{Serre}(F))`（对称、且与 `⊗` 相容）。
- **`Υ_S`**：`Υ_S := − ⊗ ω_S : QCoh(S) → QCoh(S)`（对偶层张量）。
- **`Ψ_S^∨`**：`Ψ_S` 在 `IndCoh` 的对偶范畴上的「转置」。

底本 9.1.4 的交换图（函子图）：`D^{Serre}_S ∘ Ψ_S ≃ Ψ_S ∘ D^{Serre}_S` 与 `Υ_S`、对偶化上的对合结构全部协调。

## 4 最小例子

- `S = pt`：`IndCoh(pt) = Vect`，`D^{Serre}` = 线性对偶 `V ↦ V^∨`，`ω_pt = k`。这是唯一一个「对偶 = 取向量空间对偶」的情形。
- `S` 光滑：`IndCoh(S) ≃ QCoh(S)`，`D^{Serre}(F) ≃ F^∨ ⊗ ω_S`（Verdier 对偶的通常形态）。
- `S = Spec k[x]`：`ω_S = k[x]`（自由），故 `D^{Serre}` 就是 `F ↦ F^∨`（在 `QCoh` 里）。

## 5 关键性质

1. **是等价**（定理 9.1.4 与 (9.2)）：`D^{Serre}_S: IndCoh(S)^{\vee} \simeq IndCoh(S)` 是范畴等价（`IndCoh(S)` 是「自对偶」的）；它与 `!`-拉回、`*`-直像的相容性见 9.2.3 的 (9.3)(9.4)。
2. **`Ψ^∨ ≃ Υ`**（命题 9.3.3）：`Ψ_S` 的对偶转置等同于「张量 `ω_S`」——这是把抽象对偶落到具体可算形态的关键。
3. **自然性**（9.4.3 / 9.4.6）：`Ψ^∨ ≃ Υ` 作为自然变换相容，且与对称幺半结构相容；于是 `D^{Serre}` 与 `!`-函子性也相容。
4. **三套 D 的一致性**（9.5.7）：`D^{Serre}_S ≃ ′D^{Serre}_S`；`𝔻^{Serre}`（经典 Serre 对偶）在最终余连接时与它们相容。
5. **判据 9.6.12**：`Ψ_S` 有左伴随 ⟺ `Ψ_S^∨ ≃ Υ_S` 保紧 ⟺ `ω_S` 紧 ⟺ `S` 最终余连接。

## 6 推导流程

- **D1**：在 `IndCoh(S)` 上由「内 Hom + 对偶层」造 `D^{Serre}`（9.1.2 附近）。
- **D2**：证明 `D^{Serre}` 与 `Ψ` 的交换图（9.1.4）——这是全书技术含量最高的一步，用 §9.2 的 `ε_S, μ_S` 显式公式。
- **D3**：由交换图读出 `Ψ^∨ ≃ Υ`（9.3.3）。
- **D4**：把 D3 升级为自然变换并验证对称幺半相容（9.4.3、9.4.6）。
- **D5**：与经典 `𝔻^{Serre}` 比较（9.5.7），并给出判据（9.6.12）。

## 7 常见误解

1. **「`D^{Serre}` 是 `F ↦ F^∨`」——只在 `ω_S` 平凡时对。** 一般是 `D^{Serre}(F) ≃ F^∨ ⊗ ω_S`（诚然 `F^∨` 需在 `IndCoh` 的内 Hom 里解释）。
2. **「三套 `D` 是同一个东西」——错。** `D^{Serre}`（IndCoh 自对偶）、`𝔻^{Serre}`（Coh 的经典 Serre 对偶）、`′𝔻^{Serre}`（带撇版本）只在最终余连接时一致（9.5.7）；底本用同一个字母 `D` 承载三个层次，读时必须分清（正文 p92 有专门译注）。
3. **「Serre 对偶是 `IndCoh` 独有的魔法」——不准确。** 经典凝聚层上早有 `𝔻^{Serre}`；`IndCoh` 的贡献是让它在**任意**（诺特、几乎有限型）概形上成为范畴层面的全忠实自对偶，并且与 `!`-函子性、`⊗` 相容。

## 8 文献坐标

| 内容 | 来源 |
|---|---|
| 自对偶（等价） | 定理 9.1.4、(9.2)、9.2.1（A） |
| 函子图 9.1.4 | 底本 p90（A） |
| `Ψ^∨ ≃ Υ` | 命题 9.3.3（A） |
| 自然性与幺半相容 | 9.4.3、9.4.6（A） |
| 经典 Serre 对偶 | [Hartshorne, Residues and Duality, Ch. III]（A） |
| 完整验证 | [GR] 第 9 章（A） |

## 9 前置与后继

- 前置：`IndCoh`、`!`-拉回、对偶层 `ω`、内 Hom。
- 后继：几何 Langlands 的谱侧对偶、奇异支撑的 Serre 对偶版本（SY02-50）、叠上的 Serre 对偶（§11 之后的工作）。
- 同族：Verdier 对偶（`D`-模情形）、Grothendieck 对偶（经典情形）。

## 10 形式化接口

- `D^Serre : IndCoh(S) → IndCoh(S)`，`D^Serre ∘ D^Serre ≃ id`（9.1.2）。
- `Ψ^∨ ≃ Υ := − ⊗ ω_S`（9.3.3）。
- 判据：`Ψ` 有左伴随 ⟺ `ω_S` 紧 ⟺ `S` 最终余连接（9.6.12）。

## 11 待核清单

- [ ] 9.1.2 的精确定义（本卡未抄原文，只记了性质）——需回 p89–90 抄全。
- [ ] `ε_S, μ_S` 显式公式（9.2）与「投影公式」的具体形态。
- [ ] `𝔻^{Serre}` 与 `′𝔻^{Serre}` 的差别只在 9.5.7 处一致，二者的**定义式**需分别抄录。
- [ ] 与 `D`-模 Verdier 对偶（本库 SY02-12）的类比是否成立，需一条对照。

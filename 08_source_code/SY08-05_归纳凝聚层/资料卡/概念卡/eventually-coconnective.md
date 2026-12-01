---
id: ag/concept/eventually-coconnective
zh: 最终余连接的
en: eventually coconnective
aliases: [eventually coconnective, 最终余连接, eventually connective]
layer: L0
prereqs: [t-structure, dg-scheme, ag/concept/ind-coherent-sheaves]
sources:
  - "Gaitsgory, Ind-Coherent Sheaves, arXiv:1105.4857v8, §0.6（约定）、§1.5（最终余连接情形）、§7（整节）、§9.6（判据 9.6.12）"
  - "Gaitsgory–Roques, Ind-Coherent Sheaves I（[GR] 1.5, 7）"
status: draft
review: 未冷启动盲测
glossary_refs: [eventually coconnective, connective, t-structure, eventually coconnective morphism]
symbols_refs: [tau, IndCoh, QCoh, Psi]
updated: 2026-12-01
---

# 最终余连接的（eventually coconnective）

## 1 一句话

一个 DG 概形（或态射）在 `t`-结构的「足够高处」变成余连接的：存在 `n` 使 `H^i = 0` 对所有 `i > n` 成立；把 `n` 取负即「连接的」。

## 2 为什么需要它

`IndCoh` 与 `QCoh` 的差别只发生在「无穷远」的 `t`-结构方向。若一个概形在某个有限高度以上就「没有东西」，`Ψ` 的塔就会稳定，很多定理（`Ξ` 的存在、`f^!` 的构造、Serre 对偶的相容性）就退化成可算的情形。**全书最常用的技术假设就是它**，且 §9.6.12 把它与「`Ψ_S` 有左伴随」画上等号——这是本书把「几何假设」翻译成「范畴性质」的典范。

## 3 定义

- **概形**：`S` 最终余连接，若存在 `n`，使 `O_S ∈ IndCoh(S)^{≥ −n}`（等价地，`H^i(O_S) = 0` 对 `i > n`）。
- **态射**：`f : S_1 → S_2` 最终余连接，若其纤维上的 `O` 在足够高处没有上同调（底本 §0.6）。
- 对偶概念：**连接的**（connective）——存在 `n` 使 `H^i = 0` 对 `i < −n`。

## 4 最小例子

- 光滑、有限型概形：局部是 `Spec A`，`A` 在 degree 0 集中，故最终余连接（取 `n = 0`）。
- 任意经典（非 DG）诺特概形：`O_S` 集中在 degree 0，故自动最终余连接。
- 反例：`S =` 一个在无穷多正度数上都有 `O` 的「无穷维」DG 概形（例如某些形式完备化 / 无穷维射影极限），此时 `IndCoh(S) ≠ QCoh(S)`。
- 反例：`A = k[ε]`（`ε` 在 degree 1）的谱是 `Spec k[ε]`，仍最终余连接（只到 degree 1）。

## 5 关键性质

1. **判据 9.6.12**：`Ψ_S` 有左伴随 ⟺ `Ψ_S^∨ ≃ Υ_S` 把紧对象送到紧对象 ⟺ `ω_S` 紧 ⟺ `S` 最终余连接。四条等价，是全书最实用的「查表」。
2. **`Ξ_S` 的存在**（1.5.3）：`Ψ_S` 有左伴随 `Ξ_S`，且 `Ξ_S` 全忠实——在最终余连接时 `QCoh ⊂ IndCoh` 成为一个**反射**子范畴。
3. **`f^!` 的构造**（§5、§7.1）：先对最终余连接态射定义 `f^!`，再分解一般态射。
4. **Gorenstein 判据**（§7.4）：`f^QCoh,!(O)` 属于 `Perf` 是 Gorenstein 的等价条件之一，而这条假设只在 `f` 最终余连接时可验证。
5. **`t`-结构的稳定化**：最终余连接 ⟹ `IndCoh(S)^{≥n}` 与 `QCoh(S)^{≥n}` 的等价（1.2.4）在每个 `n` 都成立，从而 `Ψ` 的塔可以「从某一层开始截断」。

## 6 推导流程

- **D1**：定义「有上界」：`O_S ∈ IndCoh^{≥−n}`。
- **D2**：由 1.2.4 得 `Ψ` 在每个 `≥n` 段上等价。
- **D3**：由 D2 造 `Ξ_S`（1.5.3）并验证全忠实。
- **D4**：在 `S` 最终余连接时把 `f^!` 的构造化归到有限 `n` 的情形（§7.1）。
- **D5**：把四条等价串起来（9.6.12）。

## 7 常见误解

1. **「最终余连接 = 有限维 / 光滑」——错。** 它只约束 `t`-结构的一侧（高处无东西），中间可以无限；经典诺特概形全都满足它。
2. **「connecting 与 coconnective 可以互换」——错。** 「连接的」约束低处（`i < −n` 无东西），「余连接的」约束高处。二者的对偶性正是 `Ψ` 与 `Ξ` 的方向。
3. **「`eventually` 是『最终』（时间上的最后）」——误读。** 这里的 eventually 指「存在足够大的 `n` 之后」，译「最终」是取「在足够远处」之义；不要理解成「最后才变成」。

## 8 文献坐标

| 内容 | 来源 |
|---|---|
| 定义与约定 | 底本 §0.6（A） |
| `Ξ_S` 与全忠实 | 底本 §1.5（A） |
| 四条等价 9.6.12 | 底本 §9.6（A） |
| Gorenstein 判据 | 底本 §7.4（A） |
| 与 `IndCoh` 关系的综述 | [GR] 1.5、7（A） |

## 9 前置与后继

- 前置：`t`-结构、`IndCoh`、DG 概形。
- 后继：`!`-拉回的构造（`ag/concept/bang-pullback`）、Gorenstein（`ag/concept/gorenstein-morphism`）、Serre 对偶（`ag/concept/serre-duality-indcoh`）。

## 10 形式化接口

- 谓词：`EventuallyCoconnective(S) := ∃ n, O_S ∈ IndCoh(S)^{≥ −n}`。
- 等价：`EventuallyCoconnective(S) ⟺ Ψ_S` 有左伴随 `⟺ ω_S` 紧。
- 态射版本：`EventuallyCoconnective(f) :=` 纤维上 `O` 有上界。

## 11 待核清单

- [ ] 态射版本的精确定义（按纤维还是按相对 `ω`），底本 §0.6 与 §7.1 的措辞需并列。
- [ ] 「最终余连接」与「左完备化」（1.3.4）的**逻辑依赖方向**：是 `S` 最终余连接推出左完备化，还是反过来？需回原文核。
- [ ] 香蕉空间是否有「余连接层」一类词条可交叉（当前只有本库内部依据）。

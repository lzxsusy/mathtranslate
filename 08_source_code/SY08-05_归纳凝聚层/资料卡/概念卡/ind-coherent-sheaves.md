---
id: ag/concept/ind-coherent-sheaves
zh: 归纳凝聚层
en: ind-coherent sheaves
aliases: [IndCoh, ind-coherent, 归纳凝聚层范畴]
layer: L0
prereqs: [ag/concept/ind-completion, ag/concept/coherent-sheaves, dg-scheme]
sources:
  - "Gaitsgory, Ind-Coherent Sheaves, arXiv:1105.4857v8, §1.1（定义 1.1.2、1.1.3）"
  - "Gaitsgory–Roques, Ind-Coherent Sheaves I/II（[GR]，完整验证）"
  - "香蕉空间 wiki「凝聚层」「拟凝聚层」条（术语约定）"
status: draft
review: 未冷启动盲测
glossary_refs: [ind-coherent sheaves, coherent sheaves, quasi-coherent sheaves]
symbols_refs: [IndCoh, Coh, QCoh, Perf, Psi]
updated: 2026-12-01
---

# 归纳凝聚层（ind-coherent sheaves, IndCoh）

## 1 一句话

把「凝聚层」这一层原料做归纳完备化后得到的 DG 范畴，是 `QCoh` 的「更完整」的近亲：它牺牲了紧性，换回了 `!`-函子性与 Serre 自对偶。

## 2 为什么需要它

范畴化几何 Langlands 猜想把谱侧写成 `IndCoh(LocSys_Ǧ)`，而不是 `QCoh(LocSys_Ǧ)`。三条理由（底本 §0.1–0.2）：

1. **`!`-函子性**：`QCoh` 上没有对任意态射的 `!`-拉回；谱侧的对象本质上是 `!`-方向（Betti 侧的推前、对偶化），只有 `IndCoh` 让 `f^!` 成为函子（且要打个折扣，见 `ag/concept/correspondence-paradigm`）。
2. **自对偶**：`IndCoh(S)` 上的 Serre 对偶 `D^{Serre}_S` 是等价（底本定理 9.1.4 与 (9.2)），`QCoh(S)` 上没有对应物。
3. **奇点**：`LocSys` 不光滑、非 Gorenstein；其上只有 `IndCoh` 能看见正确的层论（凝聚层在奇点处「太大」，`QCoh` 又「太小」）。

一句话：**`IndCoh` 是为「奇异的、需要对偶的」几何量量身定做的凝聚层范畴。**

## 3 定义

设 `S` 是诺特 DG 概形（非诺特情形见底本 §2）。

- **1.1.2**：`Coh(S) ⊂ QCoh(S)` 是由满足「有界上同调幅度（存在 `n` 使 `H^i = 0` 对 `i<n`、`i>0`）+ 凝聚上同调」的对象构成的全子范畴。
- **1.1.3**：`IndCoh(S) := Ind(Coh(S))`，即 `Coh(S)` 的**归纳完备化**（在滤过余极限下自由完备化）。

记 `Ψ_S : IndCoh(S) → QCoh(S)` 为由 `Coh(S) ⊂ QCoh(S)` 诱导的连续函子（`Ψ` 读作 Psi）。

## 4 最小例子（可算）

**`S = pt`**：`Coh(pt)` = 有限维复形的范畴，`Ind(Coh(pt)) = QCoh(pt) = Vect`。此时 `Ψ_pt = id`。

**`S = Spec k[x]`（光滑曲线）**：仍 `IndCoh(S) = QCoh(S)`，因为光滑时凝聚层 = 完美复形（`Coh = Perf`，在光滑概形上）。

**第一个真正的例子：`S = Spec k[x,y]/(xy)`**（结点曲线，非 Gorenstein 之外的奇点）。`QCoh(S)` 的紧对象是完美复形，而 `Coh(S)` 里有非完美对象（例如 `k[x]` 作为 `k[x,y]/(xy)`-模，其无穷 `y`-挠部分使它在 `QCoh` 中不是紧的）。于是 `IndCoh(S) ≠ QCoh(S)`，且 `Ψ_S` 不是等价——差在「无穷远」（`IndCoh^{nil}`）方向。

## 5 关键性质（3–6 条）

1. **`Coh(S) = IndCoh(S)^c`**（1.2.6）：紧对象恰是凝聚层；`IndCoh` 不是「小范畴的层叠」，而是一个大范畴。
2. **`Ψ_S` 的分层等价**（1.2.4，核心引擎）：对每个 `n`，`Ψ_S : IndCoh(S)^{≥n} → QCoh(S)^{≥n}` 是等价，且纤维（逐层）落在 `≤ −n`。
3. **`QCoh` 是 `IndCoh` 的左完备化**（1.3.4）：`QCoh(S) ≃ IndCoh(S)` 沿 `IndCoh(S)^{≥−n}` 的极限；由此 `Ψ_S` 有左伴随 `Ξ_S`（1.5.3），且 `Ξ_S` 全忠实。
4. **`!`-拉回不是函子**（§5）：`f^!` 只在「对应范畴」上拼成函子（定理 5.2.2）；这是 `IndCoh` 与其他层范畴最大的差别。
5. **Serre 对偶存在**（§9）：`D^{Serre}_S : IndCoh(S) → IndCoh(S)` 全忠实；Gorenstein / 最终余连接时它与 `−⊗ω_S` 相容（9.3.3）。
6. **关于 `h`/fppf 拓扑是层**（§8）：`IndCoh` 满足 `!`-下降，因此可以搬到叠上（§10–§11）。

## 6 推导流程（从定义到主定理）

- **D1**：`Coh(S)` 有界上同调幅度 + 凝聚上同调 → 良定义的全子范畴（1.1.2）。
- **D2**：取归纳完备化得 `IndCoh(S)`；`Ψ_S` 由包含 `Coh ⊂ QCoh` 诱导。
- **D3**：证 `Ψ_S` 在每个 `≥n` 段上等价（1.2.4）——用 `Coh(S)` 里「可被有限个 `≤n` 对象生成」的局部性，把 `Ψ` 化归到单项情形。
- **D4**：由此得 `IndCoh` 的 `t`-结构、紧对象（1.2.5/1.2.6），以及 `QCoh` 是左完备化（1.3.4）。
- **D5**：用左完备化与「最终余连接」假设造 `Ξ_S`（1.5.3），并给出 `Ψ` 有左伴随的判据（9.6.12）。
- **D6**：把 `!`-流形推广到对应范畴（§5–§6），再在 `!`-下降（§8）之上造叠上的版本（§10–§11）。

## 7 常见误解（≥2 条）

1. **「`IndCoh(S)` ⊂ `QCoh(S)`」——错。** 二者是同一片原料（`Coh`）的两种完备化方式；`IndCoh` 更大（`QCoh` 是它的左完备化 / 一个「带权」的完备化），且 `Ψ_S` 一般不是全忠实。只有当 `S` 最终余连接时 `Ψ_S` 的性质才足够好，而在光滑、有限型的情形 `IndCoh ≃ QCoh`。
2. **「`Coh(S)` = `QCoh(S)` 的紧对象」——错。** 后者是 `Perf(S)`（完美复形）。`Coh` 里的对象一般不是完美复形，这正是 `IndCoh ≠ QCoh` 的来源。
3. **「`IndCoh` 就是 `Ind` 完备化之后就天下太平」——错。** 归纳完备化修复了 `Coh` 不封闭于余极限的问题，却同时让 `!`-拉回不再是函子；必须再走「对应范畴」（定理 5.2.2）。

## 8 文献坐标

| 内容 | 底本（A） | 交叉（A/B） |
|---|---|---|
| 定义 1.1.2 / 1.1.3 | p13 | [GR] 第 1 章；香蕉空间「凝聚层」 |
| 引擎 1.2.4 | p14 | [GR] 1.2 |
| 左完备化 1.3.4 | p16 | [GR] 1.3 |
| 非诺特版本 §2 | p18–21 | [GR] 第 2 章 |
| 类比/动机 §0.1–0.2 | p3–7 | [GL:QCoh]、[GL:DG] |

## 9 前置与后继

- **前置**：归纳完备化 `Ind`（`ag/concept/ind-completion`）、凝聚层与拟凝聚层的基础、DG 概形的语言（底本 §0.6）。
- **后继**：`t`-结构与 `Ψ` 的性质 → `!`-拉回 → 对应范式 → Serre 对偶 → 叠上的推广。
- **同族概念**：奇异支撑（本库 SY02-50）、`Perf`、`QCoh`、`Coh^∧`。

## 10 形式化接口（给后续形式化留钩子）

- 类型：`IndCoh : DGSch_{Noeth} → DGCat_cont`（提升为函子见 3.2.4）。
- 关系：`Ψ : IndCoh ⇒ QCoh`（自然变换，3.2.4）；`Ξ ⊣ Ψ`（1.5.3，仅特定情形）。
- 等价刻画：`IndCoh(S) ≃ Ind(Coh(S))`、`IndCoh(S)^c ≃ Coh(S)`、`IndCoh(S)^{≥n} ≃ QCoh(S)^{≥n}`（逐 `n`）。

## 11 待核清单

- [ ] 与 [GR] 第 1 章的逐条对照（本卡只对照了底本 §1.1–1.5 与 §0.1–0.2）。
- [ ] 结点曲线例子的具体计算（`k[x,y]/(xy)` 上 `Coh ≠ Perf`）需写成可复算的一页，目前只给结论。
- [ ] 「`IndCoh` 与 `QCoh` 何时等价」的完整条件（光滑 + 有限型 vs 最终余连接）需与底本 §1.5、§7 交叉复核。
- [ ] 香蕉空间是否有独立的「归纳凝聚层」词条（现有依据只到「凝聚层 / 拟凝聚层」）。

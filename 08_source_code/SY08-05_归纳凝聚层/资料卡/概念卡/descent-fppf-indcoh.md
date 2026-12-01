---
id: ag/concept/descent-fppf-indcoh
zh: IndCoh 的 !-下降
en: !-descent for IndCoh
aliases: [fppf descent, h-descent, flat descent for IndCoh, 下降]
layer: L0
prereqs: [ag/concept/ind-coherent-sheaves, ag/concept/bang-pullback, faithfully-flat]
sources:
  - "Gaitsgory, Ind-Coherent Sheaves, arXiv:1105.4857v8, §8（8.1 保守性、8.2 h-下降、8.3 fppf-下降、8.4–8.5 证明）"
  - "Gaitsgory–Roques, Ind-Coherent Sheaves II（[GR] 8）"
  - "Lurie, Higher Topos Theory（∞-层的下降，A 级）"
status: draft
review: 未冷启动盲测
glossary_refs: [descent, fppf, faithfully flat, h-topology, conservative functor, Henselisation]
symbols_refs: [IndCoh, fat, Psi]
updated: 2026-12-01
---

# IndCoh 的 `!`-下降

## 1 一句话

`IndCoh` 满足关于 `h`-拓扑与 fppf-拓扑的 `!`-下降：一个对象由它在覆盖上的拉回唯一决定，且可在覆盖上拼接。

## 2 为什么需要它

「下降」是「把局部数据拼成整体」的合法性证明。`IndCoh` 要在叠上定义（§10–§11），就必须先证明它是**层**而不是预层：给定覆盖（光滑、平坦、fppf 或 `h`），整体范畴由各层的范畴沿 `!`-拉回取极限得到。`QCoh` 的下降是经典的（`*`-方向），`IndCoh` 的下降要难得多，因为 `!`-拉回不是函子（§5），必须先有对应范式。

## 3 定义

- **下降数据**：覆盖 `{U_i → S}`（`h` 或 fppf），且给出 `IndCoh(U_i)` 的对象及 `|U_i ×_S U_j|` 上的相容同构（`!`-拉回意义下）。
- **满足下降**：`IndCoh(S) → lim_{|Δ_S|} IndCoh(Δ_S)` 是等价，其中 `Δ_S` 是覆盖的 Čech 脉（`h` 或 fppf）。
- **`h`-拓扑**：由全体忠实平坦（fppf）+ 紧合满射 + 开嵌入生成的 Grothendieck 拓扑；**fppf** 是有限表现意义下的忠实平坦。

## 4 最小例子

- `S = Spec k`，覆盖 `{pt → pt}`（平凡）：下降就是 `IndCoh(pt) ≃ IndCoh(pt)`，即 `Vect ≃ Vect`。
- `S = P^1`，覆盖 `{A^1, A^1}`（两个仿射片）：`IndCoh(P^1)` 由两片的数据加贴合上的相容同构决定——这是 Zariski 下降的特例（4.2.1）。
- 非例子：`QCoh` 关于 `h`-拓扑的 `!`-方向**不**下降（`!` 与 `*` 在 `QCoh` 上不一致），这就是为什么 §8 必须先有 `IndCoh`。

## 5 关键性质

1. **保守性**（8.1.2）：一族 `!`-拉回的函子若合起来保守（反映同构），则它们 jointly 反映等价——下降的技术核心。
2. **`h`-下降**（定理 8.2.2）：`IndCoh` 关于 `h`-拓扑满足 `!`-下降。
3. **fppf-下降**（定理 8.3.2，引用 Lurie）：`IndCoh` 关于 fppf 态射满足 `!`-下降；比 `h`-下降强，因 fppf 覆盖更细。
4. **Hensel 化**（8.4–8.5）：fppf-下降的证明用 Hensel 化把问题化归到严格局部环。
5. **叠上的接口**：有了 8.2.2/8.3.2，§10 才能用「沿仿射光滑覆盖取极限」定义 `IndCoh(Y)`（10.1.4），§11 才能对 Artin 叠做下降（11.2）。

## 6 推导流程

- **D1**：证保守性（8.1.2）：用「`!`-拉回族 jointly conservative」把「两个映射相等」化归为逐层检验。
- **D2**：对 `h`-覆盖验证 Čech 条件（8.2），得定理 8.2.2。
- **D3**：把覆盖类收窄到 fppf，用 Hensel 化处理严格局部情形（8.4、8.5），得定理 8.3.2。
- **D4**：把「层」的性质传下去：Zariski 下降（4.2.1）是它的特例。
- **D5**：在叠上定义 `IndCoh(Y) := lim IndCoh(S)`（10.1.4）并用 D2/D3 证明自洽（10.2 收敛性、10.5 两定义一致）。

## 7 常见误解

1. **「有 `!`-下降就意味着 `!` 是函子」——错。** 下降说的是「层的拼接」，函子性仍只在对应范畴上成立（5.2.2）；两者是不同层面的修补。
2. **「Zariski 下降是 `!`-下降的全部」——错。** Zariski 只是开覆盖；`h`/fppf 才是 §10–§11 需要的（因为叠的图册一般是光滑/平坦而不仅是开的）。
3. **「`QCoh` 与 `IndCoh` 的下降性质一样」——错。** `QCoh` 的下降是 `*`-方向的经典结果；`IndCoh` 的 `!`-下降依赖「对应范式 + 保守性 + Hensel 化」三件套，是本书的技术高点之一。

## 8 文献坐标

| 内容 | 来源 |
|---|---|
| 保守性 8.1.2 | 底本 p85（A） |
| `h`-下降 8.2.2 | 底本 p85（A） |
| fppf-下降 8.3.2 | 底本 p86（A，引用 [Lu]） |
| 证明 8.3–8.5 | 底本 p86–88（A） |
| ∞-层的下降 | [Lu, HTT 6.2.3]（A） |
| 完整验证 | [GR] 第 8 章（A） |

## 9 前置与后继

- 前置：`IndCoh`、`!`-拉回、对应范式、忠实平坦态射、Čech 脉。
- 后继：叠上的 `IndCoh`（§10–§11）、几何 Langlands 中的叠上构造（`Bun_G`、`LocSys`）。
- 同族：`QCoh` 的 fpqc 下降、`D`-模的下降（本库 SY02-12）。

## 10 形式化接口

- 断言：`IndCoh(S) ≃ lim_{|Δ_S|} IndCoh(Δ_S)`（`Δ_S` 为 `h`/fppf 覆盖的 Čech 脉）。
- 保守性：`{f_i^!}` jointly conservative ⟹ jointly reflect equivalences（8.1.2）。
- 叠上：`IndCoh(Y) := lim_{S→Y} IndCoh(S)`（10.1.4）。

## 11 待核清单

- [ ] `h`-拓扑的精确定义（由哪些覆盖生成），底本 §8.2 开头需抄全。
- [ ] 8.3.2 引用 Lurie 的具体条目（本卡只记了「引用 [Lu]」，未定位到节）。
- [ ] Hensel 化（8.4–8.5）的两条引理（8.4.7、8.5.x）的准确陈述。
- [ ] fppf 与 `h` 两种下降**谁更强**的措辞需回原文核（本卡说 fppf 更强，需确认方向）。

---
id: ag/concept/indcoh-on-stacks
zh: 叠上的 IndCoh
en: IndCoh on stacks (prestacks and Artin stacks)
aliases: [IndCoh(Y), 预叠上的归纳凝聚层, IndCoh^∧, IndCoh^!]
layer: L2
prereqs: [ag/concept/ind-coherent-sheaves, ag/concept/descent-fppf-indcoh, artin-stack, prestack]
sources:
  - "Gaitsgory, Ind-Coherent Sheaves, arXiv:1105.4857v8, §10（预叠）、§11（Artin 叠）"
  - "Gaitsgory–Roques, Ind-Coherent Sheaves II（[GR] 10–11）"
  - "Gaitsgory–Lurie, [GL:Stacks]（叠的语法）"
status: draft
review: 未冷启动盲测
glossary_refs: [prestack, Artin stack, algebraic stack, smooth covering, quotient stack, laft]
symbols_refs: [IndCoh, PreStk, laft]
updated: 2026-12-01
---

# 叠上的 IndCoh（§10–§11）

## 1 一句话

把 `IndCoh` 从概形推广到预叠与 Artin 叠：定义为沿仿射光滑覆盖的极限 `IndCoh(Y) := lim_{S→Y} IndCoh(S)`，并证明它自带 `!`-函子性与 `t`-结构。

## 2 为什么需要它

几何 Langlands 的舞台（`Bun_G`、`LocSys`、`Hecke` 叠）全是**叠**，不是概形。若 `IndCoh` 只能在概形上用，整台机器就落不了地。§10–§11 的任务就是把前九节的全部结论搬到叠上，且保证「换覆盖不改变结果」。

## 3 定义

- **预叠** `Y ∈ PreStk_{laft}`：`laft` = 局部几乎有限型（locally almost of finite type）。
- **`IndCoh(Y)`**（10.1.4）：`lim_{S → Y} IndCoh(S)`，极限沿仿射 `S` 与 `!`-拉回取（等价说法：沿仿射光滑/平坦覆盖的 `!`-下降数据）。
- **两个版本**：`IndCoh^!(Y)`（`!`-版本，由紧合/开嵌入生成）与 `IndCoh^∧(Y)`（`∧`-版本，由平滑覆盖的完备化给出）；11.4.3 证明它们在局部几乎有限型的代数叠上等价。

## 4 最小例子

- `Y = S`（概形）：`IndCoh(Y) = IndCoh(S)`，退化为 §1 的情形。
- `Y = BG`（`G` 光滑）：`IndCoh(BG) ≃ IndCoh(pt)` 上带 `G`-等变结构——具体形式由 11.2 的下降给出（`G`-表示的同伦不动点）。
- `Y = Bun_G`（几何 Langlands 的主角）：其 `IndCoh` 由所有从仿射概形到 `Bun_G` 的映射的数据拼成；11.7.5 保证 `t`-结构存在且唯一。

## 5 关键性质

1. **两定义一致**（10.5.3）：`IndCoh(Y) ≃ IndCoh^!(Y)`（对 DG 概形），说明定义自洽。
2. **直像函子性**（10.6.5）：概形态射下的直像与极限相容，函子图典范交换。
3. **紧合伴随**（10.7.2/10.7.6/10.7.7）：`Q^!_*` 的存在、与限制的相容、沿 `proper;all → all;all` 的限制。
4. **`!` 版本 ≃ `∧` 版本**（11.4.3）：局部几乎有限型的代数叠上两者等价——这是把「§5 的 `!`-构造」与「§10 的极限构造」缝合的关键。
5. **`t`-结构存在唯一**（11.7.5）：由平坦映射拉回一致刻画；这是所有「有界性」论证在叠上的落脚点。

## 6 推导流程

- **D1**：定义 `IndCoh(Y)` 为极限（10.1.4），验证收敛性（10.2）。
- **D2**：证明与 `QCoh` 的关系、乘法结构（10.3）。
- **D3**：证两定义一致（10.5.3），以及直像函子性（10.6–10.7）。
- **D4**：对 Artin 叠做下降（11.2）：类 `smooth ⊂ flat ⊂ all` 的限制相容（11.2.10）。
- **D5**：比较 `!` 与 `∧` 版本（11.4），得 `IndCoh^{!,∧}` 函子（11.5.2）与对应范畴版本（11.6.2）。
- **D6**：由平坦拉回刻画 `t`-结构（11.7.5）。

## 7 常见误解

1. **「`IndCoh(Y) = Ind(Coh(Y))`」——错。** 叠上的 `Coh(Y)` 本身很难定义（叠不是概形），`IndCoh(Y)` 是**极限**定义的，两者在叠上不是同一个东西。
2. **「换一个覆盖会换一个 `IndCoh(Y)`」——错。** 这正是 11.2.10/11.2.11 与 11.4.3 要证的内容：不同覆盖类给出等价的范畴。
3. **「`IndCoh^!` 与 `IndCoh^∧` 总是一样」——错。** 只在局部几乎有限型的代数叠上等价（11.4.3）；更一般的叠上需要 `∧` 版本作为「正确」的那个。

## 8 文献坐标

| 内容 | 来源 |
|---|---|
| 预叠上的定义 10.1.4 | 底本 p100（A） |
| 两定义一致 10.5.3 | 底本 p105（A） |
| 下降 11.2 | 底本 p111–113（A） |
| `!` ≃ `∧`（11.4.3） | 底本 p115（A） |
| `t`-结构 11.7.5 | 底本 p123（A） |
| 叠的语法 | [GL:Stacks]（A） |

## 9 前置与后继

- 前置：`IndCoh`、`!`-下降（`ag/concept/descent-fppf-indcoh`）、Artin 叠、预叠。
- 后继：几何 Langlands 的谱侧（`LocSys` 上的 `IndCoh`）、Hecke 特征层（本库 SY02-50）、`Bun_G` 上的 D-模。
- 同族：`QCoh` 在叠上（经典）、`D`-模在叠上。

## 10 形式化接口

- `IndCoh : PreStk_{laft} → DGCat_cont`，`Y ↦ lim_{S→Y} IndCoh(S)`（10.1.4）。
- 等价：`IndCoh^!(Y) ≃ IndCoh^∧(Y)`（11.4.3，局部几乎有限型代数叠）。
- `t`-结构：唯一使平坦拉回与概形情形一致的结构（11.7.5）。

## 11 待核清单

- [ ] `IndCoh^∧` 的精确定义（10.x 的哪一条给出），本卡只记了两个版本的差别。
- [ ] `IndCoh(BG)` 的具体等价形态（是否 `≃ IndCoh(pt)^{G}`，`G` 需何条件）——本卡例子为示意，需回 §11.2 核。
- [ ] 11.2.10/11.2.11 的准确陈述（类 `smooth ⊂ flat ⊂ all` 的限制图）。
- [ ] `laft`（局部几乎有限型）与 §10 脚注提到的 `aft` 的关系（底本有四处写 `PreStk_{aft}`，实为 `laft`，见勘误）。

---
id: ag/concept/correspondence-paradigm
zh: 对应范式
en: the paradigm of correspondences
aliases: [correspondence, 对应, 2-范畴上的函子, IndCoh_corr]
layer: L2
prereqs: [ag/concept/bang-pullback, ag/concept/ind-coherent-sheaves, 2-category]
sources:
  - "Gaitsgory, Ind-Coherent Sheaves, arXiv:1105.4857v8, §5.1（范式）、§5.2（定理 5.2.2）、§6（证明）"
  - "Gaitsgory–Roques, Ind-Coherent Sheaves II（[GR] 3–6）"
status: draft
review: 未冷启动盲测
glossary_refs: [correspondence, 2-category, base change, eventually coconnective, almost of finite type]
symbols_refs: [IndCoh, corr, fat, push]
updated: 2026-12-01
---

# 对应范式（paradigm of correspondences）

## 1 一句话

当 `f^!` 不满足严格函子性时，把「概形 + 态射」升级成「对应 + 双向箭头」，在这一层上 `!`-拉回才拼成真正的函子。

## 2 为什么需要它

底本定理 5.2.2 是全书标题级的结果：作者不是「造出 `f^!`」，而是**指出正确的范畴上它自然是函子**。这是一次方法论转向：从「在点的范畴上定义函子」转向「在对应的范畴上定义函子」，后者在几何 Langlands（Hecke 对应、几何 Satake）里是常态语言。

## 3 定义

- **对应**：`S_1 ← X → S_2` 的图表（`X → S_1` 是 `!`-侧箭头，`X → S_2` 是 `*`-侧箭头），记作 `S_1 ⇐ X ⇒ S_2`。
- **对应范畴** `(DGSch)_{corr:all;aft}`：对象是 DG 概形，态射是上述对应，其中两个箭头分别满足「几乎有限型（aft）」与「任意（all）」。
- **函子**（定理 5.2.2）：存在典范函子 `IndCoh_{corr:all;aft} : (DGSch_{Noeth})_{corr:all;aft} → DGCat_cont`，在对象上取值 `S ↦ IndCoh(S)`；在对应 `S_1 ← X → S_2` 上取值 `f_* ∘ g^!`（`f : X→S_2` 直像、`g : X→S_1` 的 `!`-拉回）。

## 4 最小例子

取 `S_1 = pt`、`X = S`、`S_2 = S`：对应 `pt ← S → S` 给出 `IndCoh(pt) ← IndCoh(S) ← IndCoh(S)`，即 `f_* ∘ id = f_*`——普通的直像被自动包含进范式。

取 `X = S_1 ×_{S_3} S_2`（笛卡尔方块）：范式给出基变换同构，这正是 3.4 与 7.2.9 的推广。

## 5 关键性质

1. **函子性只在对应层成立**：单个态射 `f` 的 `f^!` 不是函子，但 `f` 作为「反向箭头 + 恒等」的对应是。
2. **`IndCoh` 是「层」的前提**：对应范式 + `!`-下降（§8）合起来说明 `IndCoh` 的值可以被覆盖拼接（11.2）。
3. **对称幺半结构**：`IndCoh_{corr}` 还带对称幺半结构（5.6.3、5.7.2），故可以谈「乘法」。
4. **两种版本**：`corr:all;aft`（本节所用）与后续 §10–§11 的 `corr:all;smooth` 等，选择哪一版据需要下降的覆盖类而定。
5. **证明是分离的**：定理 5.2.2 的证明占 §6 全节，核心是把函子性化归为一组「左/右基变换」条件（6.1.2、6.1.10）。

## 6 推导流程

- **D1**：把「`f^!` 的函子性」问题形式化为「预层 `P : (DGSch)^{op} → DGCat` 何时延拓到对应范畴」。
- **D2**：给出抽象判据（6.1.2、6.1.10）：满足左/右基变换的 `P` 可以延拓。
- **D3**：对 `P = IndCoh` 验证基变换（§3.4、§7 各情形）。
- **D4**：得到定理 5.2.2 与提升 5.5.5。
- **D5**：加对称幺半结构（5.6–5.7），供 §9 的 Serre 对偶使用。

## 7 常见误解

1. **「对应范式只是记号包装」——错。** 它改变了「函子」的定义域：`IndCoh` 不是从概形范畴出发的函子，而是从**对应范畴**出发的函子。很多东西（如 `!`-下降、Hecke 算子的复合）只有在这一层才说得通。
2. **「有对应就有函子」——错。** 函子性要求两个箭头满足特定类（这里 `all;aft`），否则基变换不成立；这正是「换一个覆盖类就换一个版本」的由来（cf. §11.2.10）。
3. **「范式和 `QCoh` 一样」——错。** `QCoh` 本身就是函子（`*`-方向），不需要对应；对应范式是 `!`-方向的专属修补。

## 8 文献坐标

| 内容 | 来源 |
|---|---|
| 范式的陈述 | 底本 §5.1（A） |
| 定理 5.2.2 与证明 | 底本 §5.2、§6（A） |
| 抽象判据 6.1.2 / 6.1.10 | 底本 §6.1（A） |
| 提升与幺半结构 | 底本 §5.5–5.7（A）；完整验证见 [GR3] |

## 9 前置与后继

- 前置：`!`-拉回、基变换、2-范畴。
- 后继：Serre 对偶（§9，用 `corr` 版本的函子图）、叠上的推广（§11.6）。

## 10 形式化接口

- `IndCoh_corr : (DGSch_{Noeth})_{corr:all;aft} → DGCat_cont`。
- 对应 `S_1 ← X → S_2` ↦ `f_* ∘ g^!`。
- 抽象判据：`P` 满足（左/右）基变换 ⇒ `P` 延拓到对应范畴。

## 11 待核清单

- [ ] `corr:all;aft` 与 `corr:all;smooth` 等版本的**精确差别**（底本 §5.1 vs §11.6），需逐条比对。
- [ ] 6.1.2 / 6.1.10 的完整陈述（本卡只记了作用，未抄全文）。
- [ ] 与 [GR] 中「对应」术语的对应关系（是否有更细的 `corr:proper` 版本）。

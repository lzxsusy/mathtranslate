# ch01–ch03 新卡清单（nLab 卡）

- 库：`C:/Users/admin/Downloads/无穷范畴参考资料/cards/`
- 工具：`tools/nlab_card.py new <slug> --why "<查卡缘由>"`（预填 title/nlab_url/idea_original/references），`definition_zh`、`key_points`、`our_term`、`used_in`、`related` 按交接书 §4 手写补齐
- 新卡：**4 张**（均 `status: reviewed`，`id: nlab/concept/<stem>`，未跑 `index`）
- 去重：建卡前比对已有 55 张 slug，4 个 stem 均无重复；建后全库 60 张，`nlab_card.py check` → **error 0，todo 0**

| # | slug | title (EN) | title_zh | used_in | related |
|---|---|---|---|---|---|
| 1 | `barr-beck-theorem` | monadicity theorem | 单子性定理（Barr–Beck 定理） | vol1 ch01 §3.7 | `monad`、`adjoint-functor` |
| 2 | `associative-algebra` | associative unital algebra | 结合代数（幺半范畴中的结合代数对象） | vol1 ch01 §3.2、§3.3 | `monoidal-infinity-1-category`、`module-over-a-monoid` |
| 3 | `algebra-over-a-monad` | algebra over a monad | 单子的代数（单子模） | vol1 ch01 §3.7、§8.4 | `monad`、`barr-beck-theorem` |
| 4 | `tensor-product-of-presentable-infinity-1-categories` | tensor product of presentable (infinity,1)-categories | 可表现 (∞,1)-范畴的张量积（Lurie 张量积） | vol1 ch01 §5.3、ch02 §0.2 | `dualizable-object`、`stable-infinity-1-category` |

## 建卡理由（why_consulted）

1. **barr-beck-theorem**：校对 DAG vol1 ch01 §3.7「单子与 Barr–Beck–Lurie」时核对定理的标准陈述与命名。经典判据用「G 保守 + 保持 G 的 F-分裂余等化子」，Lurie 的 ∞-范畴版本换成「保守 + 保持几何实现」；DAG 原文 3.7.7 正是这条，卡里记下两版差别，避免译名（单子性 / 单可性 / 单子性定理）漂移。
2. **associative-algebra**：校对 §3.2 `AssocAlg(A)`、§3.3 结合代数对象时确认标准定义。DAG 把结合代数定义为右松弛幺半函子 `A^{⊗,Δ^op} : Δ^op → A^{⊗,Δ^op}`，与「幺半范畴中的结合代数对象」是同一概念的两种写法；卡里点明 `AssocAlg` 记号保留英文。
3. **algebra-over-a-monad**：校对 §3.7.2 与 §8.4.4 的 `B-mod(C)` 记号时核对「单子的代数」定义。DAG 用 `T-mod(C)` 而非 `T-Alg`，与「A-模范畴」记号统一；这张卡是 §8.4.4 漏译段（本组 A 级第 1 条）的核心概念，补卡后该段恢复时术语有据。
4. **tensor-product-of-presentable-infinity-1-categories**：校对 §5.2–§5.4 稳定范畴的张量积与对偶时核对标准定义。`Pr^L` 中张量积即余积，`C ⊗ D` 可写成双线性函子的分类空间；ch02 §0.2 的 `QCoh(𝒴₁) ⊗_{QCoh(𝒴)} QCoh(𝒴′)` 依赖它，卡里因此也记录 `Pr^L` 保持英文。

## 校验项（每张卡均满足）

- `id` = `nlab/concept/<slug>`，`nlab_url` 为 `https://ncatlab.org/nlab/show/...`
- `definition_zh` ≥ 20 汉字（实际 200–222 字）
- `key_points` = 3 条，均落在 DAG 章节的具体记号/命题上
- `references` 英文原样（1–12 条，取自 nLab 页）
- `our_term`、`used_in`、`related`（related 指向已存在的卡）
- `status: reviewed`；卡内无本机绝对路径

# 第 4–6 章 新建 nLab 卡清单（tag: `review-ch04-06`）

位置：`C:/Users/admin/Downloads/无穷范畴参考资料/cards/`（本文件只列相对信息，卡内不含本机绝对路径）。
建卡方式：`tools/nlab_card.py new "<slug>" --why "..."` 预填标题/Idea/References，再人工补 `definition_zh`、`key_points`、`our_term`、`used_in`、`title_zh`，`status` 置 `reviewed`。
自检：`nlab_card.py check` → **68 张卡，error 0，todo 0**；未运行 `index`（按交接书要求）。

## 新卡（3 张）

| # | slug / id | 对应术语 | 用在哪节 | nLab 链接 | 建卡理由（为什么这几节需要它） |
|---|---|---|---|---|---|
| 1 | `perfect-complex`<br>`nlab/concept/perfect-complex` | 完美复形（perfect complex）；`QCoh(X)^perf` 保持英文 | vol1 ch4 §1.1–§1.2（p216–219）、§3.3（p229–230）；ch6 §3.3.6–§3.3.7（p300）、§4.3（p305） | https://ncatlab.org/nlab/show/perfect+complex | ch4 §1 用 `QCoh(X)^perf ↪ Coh(X)` 刻画 `IndCoh(X) = Ind(Coh(X))`；ch6 引理 3.3.7 只对 `QCoh(-)^perf` 断言 Υ 全忠实。译文若把「完美」与「凝聚/紧」混同，会读错这两处的主语范围。 |
| 2 | `groupoid-object`<br>`nlab/concept/groupoid-object` | 群胚对象（groupoid object）；群胚单纯对象 | vol1 ch4 §7（p244–247）；ch5 §5.1.1（p276–277）、§5.3（p279） | https://ncatlab.org/nlab/show/groupoid+object | ch5 §5.1.1 的 `R` 是**不要求可逆**的 Segal 对象（给出单子），只有 §5.3 的 `R^•` 才是群胚对象；这一区分是本章「单子 vs 群胚」的关键，容易读混。 |
| 3 | `descent`<br>`nlab/concept/descent` | 下降（descent）；h-下降、Zariski 下降、真下降、Čech 神经 | vol1 ch4 §4.2（p231–232）、§7.2（p246–247）；ch5 §3.3（p267–268） | https://ncatlab.org/nlab/show/descent | ch4 §4.2/§7.2 与 ch5 §3.3 是同一件事的三级推进（Zariski 下降 → 真下降 → h-下降），而「下降」在中文里没有固定译法，需要一张卡固定译名与「全化映射方向」。 |

## 字段完成情况

| slug | `title_zh` | `definition_zh` 汉字数 | `key_points` | `references`（nLab References 原文条数） | `our_term` | `used_in` | `status` |
|---|---|---|---|---|---|---|---|
| `perfect-complex` | 完美复形 | ≈130 | 4 | 6 | 完美复形 / 完美模 | 4 条（ch4 §1.1–1.2、§3.3；ch6 §3.3、§4.3） | reviewed |
| `groupoid-object` | 群胚对象 | ≈120 | 4 | 4 | 群胚对象 / 群胚单纯对象 | 3 条（ch4 §7；ch5 §5.1.1、§5.3） | reviewed |
| `descent` | 下降 | ≈120 | 4 | 10 | 下降 / h-下降 / 真下降 | 3 条（ch4 §4.2、§7.2；ch5 §3.3） | reviewed |

- `references` 全部来自 `nlab_card.py new` 抓取的 nLab References 原文，未手写、未编造（perfect-complex 6 条、groupoid-object 4 条、descent 10 条）。
- `key_points` 每条都覆盖三类信息之一：为什么这样定义、与相邻概念差在哪、易错点（例如 perfect-complex 卡里「perfect = compact 只对 qcqs 成立」、groupoid-object 卡里「Segal 对象 ≠ 群胚对象」）。
- `related` 只指向**已存在**的卡：`dualizable-object`、`quasicoherent-sheaves`、`ind-coherent-sheaves`、`compactly-generated-infinity-1-category`、`segal-condition`、`simplicial-category`、`monad`、`prestack`、`beck-chevalley-condition`、`category-of-correspondences`。
  - 注：原计划的 `nlab/concept/segal-object` 在目录中并不存在（只有 `segal-condition` / `segal-space` / `complete-segal-space`），已改链 `segal-condition`，`check` 因此通过。
- `why_consulted` 均写明「从哪一节查过来、要解决什么」（≥10 字符）。
- 未新增任何 `C:/Users/...` 绝对路径；未改已有 65 张卡；未运行 `index`。

## 与已有卡的边界（为什么不是重复）

- 已有 `serre-duality` 卡已覆盖 ch6 §4 的 Serre 对偶与 Υ/Ψ 对偶，故本次**没有**再建 Serre 对偶类卡；新卡的 `perfect-complex` 只取「完美复形 / `QCoh^perf`」这一侧。
- 已有 `segal-object` 主题由 `segal-condition`、`segal-space`、`complete-segal-space` 三张卡覆盖，故 `groupoid-object` 卡专写「带逆的单纯对象」，与 Segal 条件卡互补。
- 已有 `six-functor-formalism`、`ind-coherent-sheaves`、`category-of-correspondences` 卡覆盖 ch4–05 的六函子部分，故 `descent` 卡只写粘合机制本身，不重复函子性。

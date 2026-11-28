# ch10–12 新卡清单（nLab 查证留卡）

- 卡库：`C:/Users/admin/Downloads/无穷范畴参考资料/cards/`
- 生成工具：`tools/nlab_card.py new <nLab 页名>`（在该仓库根目录执行），字段按 REVIEW_HANDOFF §4 补齐
- 状态：3 张，全部 `status: reviewed`，`nlab_card.py check` 对本三张无 TODO 输出（其余既有卡的 TODO 与本组无关）
- **未**运行 `nlab_card.py index`（按交接书边界）

## 1. 新卡

| # | id | title_zh | nLab 页 | used_in | refs | def 字数 | key_points |
|---|---|---|---|---|---|---|---|
| 1 | `nlab/concept/bicategory` | 双范畴（bicategory） | https://ncatlab.org/nlab/show/bicategory | ch10 §2.4、§0.2 | 3 | 181 | 4 |
| 2 | `nlab/concept/yoneda-lemma` | Yoneda 引理 | https://ncatlab.org/nlab/show/Yoneda+lemma | ch11 §5.1、§5.2、§5.3 | 11 | 234 | 4 |
| 3 | `nlab/concept/enriched-category` | 充实范畴 | https://ncatlab.org/nlab/show/enriched+category | ch10 §0.1.4、§1.2 | 12 | 250 | 4 |

三张卡均满足 §4 硬性字段：`definition_zh` ≥ 20 汉字、`key_points` ≥ 3 条、`references` ≥ 1 条英文原样、`our_term` 与 TERMINOLOGY 对齐、`used_in` 采用 `vol1 chMM §X.Y` 形式、`rights: rewritten`、`status: reviewed`；卡内无 `C:/Users/` 路径。

## 2. 建卡理由（与本次校对发现的关联）

1. **bicategory（双范畴）** —— 校对时发现 ch10 用同一个「双范畴」译 bicategory（`src/vol1/ch10/sec-10-02.tex:131`）与 double category（`src/vol1/ch10/sec-10-05.tex:20` 起，TERMINOLOGY:44 冻结义）。卡里把这条**同名异义**写进 `key_points` 第 3 条，供后续章节统一口径时直接引用。
2. **yoneda-lemma（Yoneda 引理）** —— ch11 §5.2「2-范畴的 Yoneda 引理」与 §5.3「2-范畴的 Yoneda 嵌入」是本章主定理；卡里记下 (∞,2) 版本 `Maps_{Funct(S^op,1-Cat)}(y_s,F) ≃ F(s)` 与证明路线（推论 1.3.4 + 1-余笛卡尔纤维化），避免以后把「2-范畴 Yoneda 函子」误当成普通 Yoneda 嵌入的同义语。
3. **enriched-category（充实范畴）** —— ch10 §0.1.4 的 `enriched ideology` 是全书唯一一次用「充实」作类比的地方（`Maps_S(s0,s1)` 取值于 (∞,1)-范畴而非空间）；卡里把「意识形态」这个直译与「充实范畴的观点」的读法固定下来，同时记下 §0.1.4 明确说不发展该类比。

## 3. 校验输出（原样）

```
bicategory.json OK def=181 kp=4 refs=3 leak=False
yoneda-lemma.json OK def=234 kp=4 refs=11 leak=False
enriched-category.json OK def=250 kp=4 refs=12 leak=False
```

`nlab_card.py check` 过滤本三张 slug 后无任何行输出（无 TODO）。

## 4. 候选但我未建卡（避免重复/避免 404）

探测过 nLab 页是否存在（HTTP HEAD）：

- 404（**不要**再用这些 slug 建卡）：`biCartesian+fibration`、`quasi-invertible+1-morphism`、`localization+on+1-morphisms`、`cubical+2-category`、`2-categorical+Yoneda+lemma`。
- 200 但本范围未建（已存在同义卡或优先级低）：`Yoneda+lemma`（已建）、`coherent+nerve`、`augmented+simplicial+set`、`quasi-category`、`interval+object`。
- 已有卡覆盖、**不要重复**：`gray-tensor-product`（Gray 张量积，正是本次发现 ⊠/⊛ 问题的那张卡）、`infinity-2-category`、`straightening-functor`、`lax-functor`、`lax-natural-transformation`、`complete-segal-space`、`cartesian-fibration`、`yoneda-embedding`、`double-category`、`2-adjunction`、`biadjunction`、`localization`。

## 5. 建议后续补的卡（本组未做，留给 ch11/ch12 二轮）

1. `quasi-invertible-morphism`（拟可逆 1-态射，ch11 §A.3）——nLab 无直接页，可挂 `localization` 或 `(∞,1)-category` 的等价刻画。
2. `localization-on-1-morphisms`（ch11 §B 的 1-态射上局部化）——同上，nLab 无独立页，需自撰 definition_zh 并以 `localization` 页为 `idea_original` 来源。
3. `double-category`（双范畴，ch10 §5）——已有卡 `double-category.json`，但若 §5 的「可逆双范畴 / 逆时针可逆」要单独定名，宜在该卡内加 `key_points`，不另建。
4. `bi-cartesian-fibration`（双笛卡尔纤维化，ch11 §3.5 与 ch12 §2）——nLab 无独立页（`biCartesian+fibration` 404），建议挂 `cartesian-fibration` 页并写明本书的 `2-Cart`/`biCart` 记号差异。

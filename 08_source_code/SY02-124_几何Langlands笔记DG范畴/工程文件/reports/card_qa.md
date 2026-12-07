# 资料卡质量报告：sy02124

复核日期：2026-12-07。对象：`datasets/sy02124/` 全部 **34 张卡**（index.jsonl / verification.jsonl 各 34 行）。

## 一、机制闸门（全部通过）

| 检查 | 命令 | 结果 |
|---|---|---|
| schema（两套字段） | `python tools/card_spec_check.py --set sy02124 --strict` | `cards=34 hard_cards=0 warn_cards=0`，`hard by code {}`、`warn by code {}` |
| 引文 ↔ 底本页 | `python datasets/sy02124/tools/qa_quote_check.py` | `cards 34/34，sources 76/76（严格逐字）`，失败 0 条；明细 `datasets/sy02124/QA_quote_check.md` |
| 索引一致性 | `python datasets/sy02124/tools/gen_index.py --check` | index.jsonl / verification.jsonl 与 cards/ 一致（34/34） |
| 页 → 卡映射 | `python datasets/sy02124/tools/gen_map.py` | `MAP.md` 生成，底本 17 页全部有卡 |

字段完整性（程序审计）：`sources[*].unit_id` 34/34 卡具备；`rights=rewritten`、`status=reviewed` 34/34；`related` 共 141 条全部指向本集真实 id（`related_broken` 0）；单卡 3.6–11.1 KB（均值 6.8 KB），全部 ≤12 KB 上限；`aliases`/`provenance_note`/`quality`/`relations` 34/34 具备。

## 二、内容核验

### 2.1 锚点与引文

- `anchor` 100% 指向真实存在的 `源码/chunks/sNN.tex` 行区间，起止行号单调且不越界（程序逐条验证，0 例外）。
- 抽读 5 条锚点确认指向所论内容：`s01.tex:L262–L264`＝引理 1.4.1（「张量积的构造与每个变元中余极限的构造交换」）；`s03.tex:L15–L18`＝命题 3.1.1 证明中的单纯对象 $F(A^{\times n}(X))$；`s06.tex:L163–L166`＝6.3.1「现在假设 $\mathbf{O}$ 是刚性的」（命题 6.3.2 的引子）；`s04.tex:L41–L44`＝(∞,2)-函子恢复；`s02.tex:L1–L4`＝§2 起首的 lim/colim 记号说明。
- 76 条 `quote` 全部 ≤300 字符，且经「行末连字符拼接 → 连字归一 → NFKC → 折叠空白」后是所声明 PDF 页文本的子串（含底本原样的笔误，如 `of there exists`、`C∨endowed`、`right down`），未做正字化改写。

### 2.2 陈述一致性（抽读 9 张）

| 卡 | 判定 |
|---|---|
| `concept/dg-category` | `statement_zh` 与 `quote`（p1「Unless specified otherwise…」）语义一致：余完备、闭于极限、可读作稳定 ∞-范畴；一致 |
| `theorem/adjoints-of-continuous`（引理 1.1.1） | 右伴随 + `Functcocont` 全子范畴两句逐句对应；一致 |
| `theorem/duality-preserves-limits`（引理 2.1.6） | (1)(2) 两支与 p6 原文对应，`DGCat_cont` 内取余极限的括注源自底本「in particular, D is compact」；一致 |
| `theorem/barr-beck-lurie`（命题 3.1.1） | 保守性 + 分裂单纯对象条件两条件齐全；一致 |
| `theorem/modules-over-algebra-dualizable`（4.6.1 + 4.7.1） | 两命题分列，箭头方向、$A^{op}$、$\mathbf{O}^{op}$ 与底本一致；一致 |
| `theorem/dualizability-in-monoidal`（命题 5.2.3） | 「由左可对偶化对象生成 ⇒ 相对紧即左可对偶化」与 p14 一致；一致 |
| `theorem/hochschild-and-rigidity`（命题 6.3.2） | $\mathrm{HH}_\mathbf{O}(\mathbf{K})\simeq\mathrm{HC}_\mathbf{O}(\mathbf{K}')$、左模结构由 $\varphi$ 扭转；一致 |
| `derivation/proof-colimits-in-dgcat` | 4 步（右伴随 $G_\alpha$ → $I^{op}\to\DGCat$ → Kan 扩张 → 全忠实）与 p3–p5 顺序一致 |
| `correction/write-down-typo` | `original` 为 p3 的 `1.3.4. One can right down the functor`，`corrected` 为 `write down`；译稿作「写得更具体些」语义无碍，故只登记勘误、不改译文 |

### 2.3 编号闭环

- 卡片中出现的**本底本编号**（`X.Y.Z`）全部属于 `work/sections.json` 的 52 条编号序列（程序遍历 title/statement/summary/definition/theorems）；唯一非本地号 `5.5.3` 是底本对 `[Lu1, Sect. 5.5.3]` 的文献指路，已人工确认。
- 定理卡编号与目录一致：13 张定理卡对应引理 1.1.1/1.3.1/1.4.1/2.1.6/2.2.2/2.3.3/3.1.1/4.6.1+4.7.1/4.9.1/5.2.3/6.2.3/6.3.2 等，无错位、无重复。

### 2.4 证明状态标注

`proof_status`：`complete` 5、`sketch` 6、`cited` 4、`none` 1、`n/a` 15（概念/勘误卡不适用）。规则：底本给出完整论证 → complete；给出骨架但依赖外部结果 → sketch（必须带 `gap_note`）；仅指向文献 → cited；底本「证明略」→ none。6 张 sketch 的 `gap_note` 均写明缺哪一条（如可表现性、紧生成性、$G$ 的可及性）。

### 2.5 术语与禁词

- 34 张卡的 `summary/statement_zh/definition` 抽检禁用旧译（概式、单幂等、硬性、操作子、霍赫希尔德、栈）0 命中。
- 术语与 `work/glossary.tsv` 及 `几何Langlands术语表_v2.tsv` 一致（可对偶化、紧生成、刚性幺半范畴、Hochschild 同调/上同调、内 Hom 等）。

## 三、已知口径与限制

1. **`type` 取值**：`tools/card_spec_check.py` 的 TYPES 不含 `theorem`，故 13 张定理卡写作 `type:"concept"` + `kind:"lemma|proposition"` + `theorems[]`，目录仍是 `cards/theorem/`。这是闸门与施工单之间的唯一折衷，已在 `README.md` 与 `工程文件/reports/cards.md` 记明。
2. **`statement_en` 非逐字引文**：它是规范化英文陈述（公式转 ASCII），逐字性由 `quote` 字段承担（76/76 通过）。若下游需要逐字英文陈述，应改用 `sources[*].quote`。
3. **`unit_id` 位置**：置于 `sources[*].unit_id`（每卡至少 1 条），非卡顶层；`D/T/P/E` 段号连续覆盖 34 张。
4. **勘误卡只收 2 张**：底本自证的笔误中，只有「Hohschild」标题与 `right down` 两处既影响检索又可独立成卡；其余 12 处笔误写在译注与 `logic.md` 存疑表里，不另立卡。

## 四、结论

34 张卡在 schema、引文、页锚、编号、术语五个维度全部通过；内容抽读未见与底本不符的陈述；证明状态标注与底本实际论证深度一致。无阻断性问题。

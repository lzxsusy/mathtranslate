# kap10 · 《拓扑场论、高阶范畴及其应用》资料卡集

底本：A. Kapustin, *Topological Field Theory, Higher Categories, and Their Applications*, arXiv:1004.2307v2 [hep-th]，2010-04，**22 页**，印刷页 1–22（本 PDF 无封面偏移：第 1 页就是印刷页 1，页眉页码与 PDF 页序一致）。ICM 2010（Hyderabad）报告。

中译注本：`08_source_code/SY02-91_拓扑场论高阶范畴及其应用（Kapustin）/`（XeLaTeX；源码切片 `源码/chunks/ch-01.tex` … `ch-06.tex`；成品 `deliverable/SY02-91_拓扑场论高阶范畴及其应用_译注本.pdf`）。

本集是**单篇论文**的系统资料卡集，按 v1.0 规范（`04_playbook/23_资料卡制作规范_v1.md`）从零重做，共 **34 张卡**（27 张 `concept` + 7 张 `derivation`）。

## 30 秒入口

1. 想知道「这篇报告到底想说什么」→ `kap10/concept/extended-tft`、`kap10/concept/geometric-langlands-program`，再看 `kap10/deriv/three-categories-gl-derivation`。
2. 想知道「为什么边界条件构成范畴」→ `kap10/concept/brane-category-2d` + `kap10/deriv/half-plane-to-brane-category`。
3. 想知道「2-范畴的 1-态射从哪来、结合性为什么只能到同构」→ `kap10/concept/boundary-changing-line-operator`、`kap10/concept/pentagon-identity`、`kap10/deriv/line-operator-to-2category`。
4. 想知道「$k$-范畴、$\mathcal{D}_k$、缺陷维数」→ `kap10/concept/defect`、`kap10/concept/monoidal-k-category`、`kap10/deriv/defect-dimension-to-k-category`。
5. 想知道「Rozansky–Witten 模型怎么把 3d 算出来」→ `kap10/concept/rozansky-witten-model`、`kap10/concept/matrix-factorization`、`kap10/deriv/lagrangian-intersection-to-matrix-factorization`。
6. 想知道「$\mathcal{F}(G,t,C)$ 与几何 Langlands」→ `kap10/concept/geometric-langlands-twist-family`、`kap10/concept/mo-implies-geometric-langlands`、`kap10/deriv/montonen-olive-parameter-map`。

## 轨道表

| track | 原文节 | 印刷页 | 卡片 |
|---|---|---|---|
| `§1` | 引言 | 1–3 | 2 概念 |
| `§2.1` | 二维中的扩展 TFT | 3–5 | 3 概念 + 1 推导 |
| `§2.2` | 三维中的扩展 TFT | 5–9 | 4 概念 + 1 推导 |
| `§2.3` | $n$ 维中的扩展 TFT | 9–10 | 3 概念 + 1 推导 |
| `§3.1` | 定义与基本性质 | 10–13 | 5 概念 + 1 推导 |
| `§3.2` | 凝聚层导出范畴的幺半形变 | 13–16 | 2 概念 + 1 推导 |
| `§4.1` | 电磁对偶与拓扑规范理论 | 16–17 | 2 概念 |
| `§4.2` | 从拓扑规范理论到几何 Langlands 对偶 | 17–18 | 3 概念 + 1 推导 |
| `§5` | 开放问题 | 18–20 | 3 概念 + 1 推导 |

（`§1` 只立两张卡：Atiyah 公理与几何 Langlands 纲领；扩展 TFT 的定义性内容集中在 `§2.2` 的 `extended-tft` 卡，不重复立卡。`§4.1` 的两张卡分别管四维拓扑规范理论与 Montonen–Olive 对偶，参数映射另立 `§4.2` 的推导卡。）

## 口径

- **页码**：`pages` 取底本页眉的印刷页 1–22；本集 `pdf_pages = pages`（无封面偏移），每张卡的 `sources[]` 都带 `page_note`。中译注本 PDF 的页序与底本**不同**（前置部分占 7 页），勿混用。
- **引文**：`quote` 是英文底本逐字文本，12–200 字符，只取**单行、不跨行**的散文片段（底本抽文按行断句，跨行拼接会引入空格/连字符差异；连字符断行的长句改用短片段）。全部引文过 `tools/check_quotes.py`：空白归一化、连字（ﬁ/ﬂ/ﬀ/ﬃ/ﬄ）折叠后，必须是所声明印刷页文本的子串。
- **锚点**：`anchor` 指向中译注本 `源码/chunks/ch-0N.tex` 的行号区间（`L起-L止`），括注说明该段讲什么。**本篇的页锚会跨文件**（例如印刷页 3 起于 `ch-01.tex` 末尾、延伸到 `ch-02.tex` 的首个 `\ysrc{4}` 之前），故校验器按 chunk 顺序建全局页界表再切段，要求锚点区间完整落在其中一段内。
- **层级**：底本**全文没有编号定理**；唯一的正式陈述是 §3.2 那段用斜体排的 *Conjecture*（原文未编号），本集按行文引用，不自造「定理 3.1」之类的编号。`theorems[].name` 用描述性小标题，`proof.status` 多为 `sketch` 并带 `gap_note`，明确区分「原文说了」与「译者补的推理」。
- **状态**：全部 `status: dev`（AI 自检通过、待人类核验）；`rights: rewritten`，中文重写、公式照录、英文短引 ≤200 字符，不收原文段落。

## 与旧资料集 ggl20 的关系

`datasets/ggl20/` 是旧 GGL 流水线对**同一篇论文**留下的 **14 张卡**（10 概念 + 4 推导）。本集**不改写、不删除** ggl20，二者互为参照：

| | ggl20（旧流水线） | kap10（本集，v1.0） |
|---|---|---|
| 规模 | 14 张（10 概念 + 4 推导） | 34 张（27 概念 + 7 推导） |
| track | A/B/C 字母轨 | 原文 `§1`–`§5`（含 2.1–4.2 子节） |
| 页码 | PDF 页序 p001–p022 | 印刷页 1–22，`pdf_pages = pages` |
| 引文/锚点 | `sources[].text` ∈ A–D、`anchor` 形如 `A p.6` | 逐字英文 `quote` + 中译 chunk 行号 `anchor`，机械校验 |
| 定理 | 无 proof 分级 | `proof.status` + `steps` + `gap_note` |
| 覆盖 | 10 个概念点、4 条推导 | 全文 §1–§5 的主线，含 §2.3 缺陷、§3.1 RW 局部模型、§3.2 MC 形变、§4.1–4.2 参数映射 |

旧集 `notes.md` 里的勘误与逐页核对结果在本集重建时逐条复核过，差异写在 `NOTES.md`。

## 文件

```
kap10/
  README.md            本文件
  SCHEMA.md            字段与校验口径
  MAP.md               印刷页 → 卡片（由 tools/gen_map.py 生成）
  NOTES.md             待复核清单、与 ggl20 的口径差异、底本笔误登记
  terms.tsv            术语对照（90 条）
  cards/concepts/*.json       27 张
  cards/derivations/*.json     7 张
  index.jsonl          由 tools/gen_index.py 生成（34 行）
  tools/gen_index.py
  tools/gen_map.py
  tools/check_quotes.py        quote 子串 + anchor 页界校验（需 --pdf-text 指向底本抽文）
```

## 校验

```bash
python tools/card_spec_check.py --set kap10 --strict
python datasets/kap10/tools/gen_index.py --check
python datasets/kap10/tools/gen_map.py --check
python datasets/kap10/tools/check_quotes.py --pdf-text "08_source_code/SY02-91_拓扑场论高阶范畴及其应用（Kapustin）/工程文件/work/底本_full.txt"
```

`--strict` 要求 hard=0、legacy=0、warn=0；`index.jsonl`、`MAP.md` 必须与卡片一致；`check_quotes.py` 要求 0 failures。

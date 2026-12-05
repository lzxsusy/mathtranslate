# wit09 · 《Nahm 与 Bogomolny 方程及几何 Langlands》资料卡集

底本：E. Witten, *Geometric Langlands and the Equations of Nahm and Bogomolny*, arXiv:0905.4795v2 [hep-th]，2009-11-06，**37 页**，印刷页 1–37（本 PDF 无封面偏移：第 1 页就是印刷页 1，页眉页码与 PDF 页序一致）。原文据作者 2009 年 4 月在爱丁堡「Geometry and Physics: Atiyah 80」会议上的演讲。

中译注本：`08_source_code/SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）/`（XeLaTeX；源码切片 `源码/chunks/ch-01.tex` … `ch-07.tex`；成品 `deliverable/SY02-93_Nahm与Bogomolny方程及几何Langlands_译注本.pdf`，38 页，前置 10 页 + 正文 28 页）。

本集是**单篇论文**的系统资料卡集，按 v1.0 规范（`04_playbook/23_资料卡制作规范_v1.0.md`）从零重做，共 **36 张卡**（27 张 `concept` + 9 张 `derivation`）。

## 30 秒入口

1. 想知道「这篇论文到底想说什么」→ `wit09/concept/dual-group`、`wit09/concept/principal-sl2`，再看 `wit09/deriv/degree-grading-to-t3`。
2. 想知道「主 $\SL_2$ 凭什么冒出来」→ `wit09/concept/principal-sl2`、`wit09/concept/regular-nahm-pole`、`wit09/deriv/nahm-pole-principal-sl2`。
3. 想知道「为什么 $H^*(\bar N(\rho))$ 与 $R^\vee$ 能对上」→ `wit09/concept/physical-states-ba`、`wit09/concept/physical-states-bb`、`wit09/deriv/degree-grading-to-t3`。
4. 想知道「$x_i$ 在 $\wh B$ 侧是谁」→ `wit09/concept/descent-procedure`、`wit09/concept/dual-classes-formula`、`wit09/deriv/dual-class-formula`。
5. 想知道「三维那族新理论是怎么来的」→ `wit09/concept/three-dimensional-construction`、`wit09/concept/theta-descent`、`wit09/deriv/q2-torsion-normalization`。
6. 想知道「普遍核与 Dirichlet 的对偶」→ `wit09/concept/universal-kernel`、`wit09/concept/uniqueness-nahm`、`wit09/deriv/half-line-gluing`。

## 轨道表

| track | 原文节 | 印刷页 | 卡片 |
|---|---|---|---|
| `§1` | 引论（1.1–1.5） | 1–6 | 6 概念 + 1 推导 |
| `§2.1` | $\wh A$-与 $\wh B$-模型 | 6 | 1 概念 |
| `§2.2` | Wilson 与 't Hooft 算子 | 7 | 1 概念 |
| `§2.3` | $M$ 的选取 | 8–9 | 1 概念 |
| `§2.4` | 带奇点的 Bogomolny 方程 | 9 | 1 概念 |
| `§2.5` | 物理态空间 | 10 | 1 概念 + 1 推导 |
| `§2.6` | Nahm 方程 | 10–12 | 2 概念 + 1 推导 |
| `§2.7` | 对偶边界条件 | 12–13 | 1 概念 + 1 推导 |
| `§2.8` | $\wh B$-模型的物理态空间 | 13–14 | 2 概念 + 1 推导 |
| `§2.9` | 普遍特征类（$\wh A$ 侧） | 14–17 | 2 概念 + 1 推导 |
| `§2.10` | 一段群论插曲 | 17–18 | 1 概念 |
| `§2.11` | 余下的步骤 | 19–21 | 1 概念 + 1 推导 |
| `§2.12` | 与融合的相容性 | 21–23 | 1 概念 |
| `§3.1` | 扭化 | 23–26 | 1 概念 |
| `§3.2` | 扭化理论中的标量场 | 27–28 | 1 概念 |
| `§3.3` | 三维中更一般的构造 | 28–31 | 1 概念 + 1 推导 |
| `§3.3.1` | 某个上同调元素的消失 | 31–32 | 1 概念 |
| `§3.4` | Nahm 方程解的唯一性 | 33–34 | 1 概念 + 1 推导 |
| `§3.5` | 关于 Dirichlet 对偶的进一步讨论 | 35–36 | 1 概念 |

（`§1` 只立 7 张卡：对偶群、Hecke 修改、Schubert 胞腔、主 $\SL_2$、特征类、卷积与 OPE，外加 1 张由 (1.1) 出发的推导；$1.2$ 的例子并入 `schubert-cell` 与 `principal-sl2`，不重复立卡。`§2.4` 与 `§2.5` 分立的理由是前者管方程本身、后者管「解的空间就是那张 Schubert 闭链」。`§3.1.1` 只讲参数 $\tau$ 与 $v/u$ 的合并，属技术性讨论，未单独立卡，相关口径写在 `twisting` 的 pitfalls 里。）

## 口径

- **页码**：`pages` 取底本页眉的印刷页 1–37；本集 `pdf_pages = pages`（无封面偏移），每张卡的 `sources[]` 都带 `page_note`。中译注本 PDF 的页序与底本**不同**（前置部分占 10 页），勿混用；映射表见译注本 `README.md`。
- **引文**：`quote` 是英文底本逐字文本，12–200 字符，只取**单行、不跨行**的散文片段（底本抽文按行断句，跨行拼接会引入空格/连字符差异）。全部引文过 `tools/check_quotes.py`：空白归一化、连字（ﬁ/ﬂ/ﬀ/ﬃ/ﬄ/ﬅ/ﬆ）折叠后，必须是所声明印刷页文本的子串。
- **锚点**：`anchor` 指向中译注本 `源码/chunks/ch-0N.tex` 的行号区间（`L起-L止`），括注说明该段讲什么。**本篇的页锚会跨文件**（例如印刷页 6 起于 `ch-01.tex` 末尾、延伸到 `ch-02.tex` 的 `\ysrc{7}` 之前；印刷页 10、13、17、23、28 同理），故校验器按 chunk 顺序建全局页界表再切段，要求锚点区间完整落在其中一段内。
- **层级**：底本**全文没有编号定理**，只有两处用斜体排的 `Remark`（2.1 与 3.1–3.3）。本集按行文引用，不自造「定理 2.1」之类的编号；推导卡的 `steps` 是**译者的重构**，原文只给结论与关键一步的地方，`gaps` 里明确标注。
- **状态**：全部 `status: dev`（AI 自检通过、待人类核验）；`rights: rewritten`，中文重写、公式照录、英文短引 ≤200 字符，不收原文段落。

## 与旧资料集 ggl09 的关系

`datasets/ggl09/` 是旧 GGL 流水线对**同一篇论文**留下的 **14 张卡**（10 概念 + 4 推导）。本集**不改写、不删除** ggl09，二者互为参照：

| | ggl09（旧流水线） | wit09（本集，v1.0） |
|---|---|---|
| 规模 | 14 张（10 概念 + 4 推导） | 36 张（27 概念 + 9 推导） |
| track | A 字母轨（「四维物理与对偶」） | 原文 `§1`–`§3.5`（含 2.1–2.12 与 3.3.1 子节） |
| 页码 | `[p,p]` 两元素数组，无 `pdf_pages` | 印刷页 1–37，`pdf_pages = pages`，逐卡 `page_note` |
| 引文/锚点 | `sources[].text` + `anchor` 形如 `A p.6` | 逐字英文 `quote` + 中译 chunk 行号 `anchor`，机械校验 |
| 记号 | $bA$/$bB$、正体 $N(\rho)$ | $\wh A$/$\wh B$、$\mathcal{N}(\rho)$（照底本字形） |
| 覆盖 | 10 个概念点、4 条推导 | 全文 §1–§3.5 的主线，含 §2.10 群论插曲、§3.3 三维构造、§3.3.1 $\nu$ 的消失 |

旧集 `notes.md` 里的勘误与逐页核对结果在本集重建时逐条复核过，差异写在 `NOTES.md`。

## 文件

```
wit09/
  README.md            本文件
  SCHEMA.md            字段与校验口径
  MAP.md               印刷页 → 卡片（由 tools/gen_map.py 生成）
  NOTES.md             通读笔记、与 ggl09 的口径差异、底本笔误登记、待复核
  terms.tsv            术语对照（164 条）
  cards/concepts/*.json       27 张
  cards/derivations/*.json     9 张
  index.jsonl          由 tools/gen_index.py 生成（36 行）
  tools/_gen_common.py        卡片生成公共件（键序、sources 构造）
  tools/_gen_concepts_a.py    §1 的 9 张概念卡
  tools/_gen_concepts_b.py    §2.1–§2.9 的 9 张概念卡
  tools/_gen_concepts_c.py    §2.10–§3.5 的 9 张概念卡
  tools/_gen_derivs.py        9 张推导卡
  tools/gen_index.py
  tools/gen_map.py
  tools/check_quotes.py       quote 子串 + anchor 页界校验（需 --pdf-text 指向底本抽文）
```

## 校验

```bash
python tools/card_spec_check.py --set wit09 --strict
python datasets/wit09/tools/gen_index.py --check
python datasets/wit09/tools/gen_map.py --check
python datasets/wit09/tools/check_quotes.py --pdf-text "08_source_code/SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）/工程文件/work/底本_full.txt"
```

`--strict` 要求 hard=0、legacy=0、warn=0；`index.jsonl`、`MAP.md` 必须与卡片一致；`check_quotes.py` 要求 0 failures。

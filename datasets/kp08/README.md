# kp08 · 《量子几何朗兰兹对偶、规范理论与平坦联络模空间的量子化》资料卡集（v1.1）

> **v1.1（2026-12-17 复校）**：随译注本 v1.1 据 arXiv e-print 逐段复校，同步修正 13 张卡及生成的索引/页码地图：统一「超凯勒」「特征标格/余特征标格」「$\partial$-闭/$\partial$-联络」；改正 d.c. 膜「极大维数」、$\Re\tau=n$ 情形、$K^{1/2}$ 修正理据与 $t=0$ 时 Wilson/'t Hooft/下降算子的表述。卡数仍 30（23 概念 + 7 推导），schema 仍 v1.0；`--strict`、quote/anchor、index/MAP 校验全部通过，详见 `NOTES.md` 文末。

底本：A. Kapustin, *A Note on Quantum Geometric Langlands Duality, Gauge Theory, and Quantization of the Moduli Space of Flat Connections*, arXiv:0811.3264v1 [hep-th], 2008-11-20，**18 PDF 页**，印刷页 0–17（第 1 页是印刷页 0 的标题+摘要）。

中译注本：`08_source_code/SY02-57_量子几何朗兰兹对偶（Kapustin）/`（XeLaTeX；源码切片 `源码/chunks/ch-a1-01.tex` … `ch-a4-01.tex`；成品 `deliverable/SY02-57_量子几何朗兰兹对偶_译注本.pdf`，20 页）。

本集是**单篇论文**的系统资料卡集，按 v1.0 规范（`04_playbook/23_资料卡制作规范_v1.md`）从零重做，共 **30 张卡**（23 张 `concept` + 7 张 `derivation`）。

## 30 秒入口

1. 想知道「QGL 到底对偶了什么」→ `kp08/concept/quantum-geometric-langlands`，再看 `twisted-d-module`。
2. 想知道「为什么选 $t=0$、$q$ 为什么纯虚」→ `kp08/concept/t-zero-endpoint`、`twist-parameter-tau`、`kp08/deriv/mo-parameter-map`。
3. 想知道「四维理论怎么变成 Hitchin 模空间上的 A-模型」→ `kp08/deriv/reduction-to-hitchin`，配 `hitchin-moduli-mh`、`hyperkahler-structures`。
4. 想知道「A-膜怎么变成非交换代数、$\mathrm{Im}\,\tau$ 怎么变成 $1/\hbar$」→ `kp08/concept/distinguished-coisotropic-brane`、`boundary-observables-quantization`、`kp08/deriv/dc-brane-boundary-algebra`。
5. 想知道「$q=-i\,\mathrm{Im}\,\tau$ 从哪里来」→ `kp08/concept/twisted-cotangent-bundle`、`prequantum-k-half`、`kp08/deriv/quantize-twisted-cotangent`。
6. 想知道「$t=0$ 为什么没有 't Hooft 线算子、曲面算子怎么给出分歧 QGL」→ `kp08/deriv/no-t-hooft-line-operator`、`kp08/deriv/ramified-surface-operator-map`。

## 轨道表

| track | 原文节 | 印刷页 | 卡片 |
|---|---|---|---|
| `§1` | Introduction | 1–3 | 6 概念 + 1 推导 |
| `§2` | GL-twisted theory at $t=0$ | 4–5 | 2 概念 + 1 推导 |
| `§3` | Reduction to two dimensions | 5–6 | 2 概念 + 1 推导 |
| `§4` | From A-branes to noncommutative B-branes | 6–9 | 7 概念 + 1 推导 |
| `§5` | From noncommutative B-branes to twisted D-modules | 10–12 | 2 概念 + 1 推导 |
| `§6.1` | Line operators | 13 | 1 概念 + 1 推导 |
| `§6.2` | Surface operators | 14 | 1 概念 |
| `§6.3` | Ramified quantum geometric Langlands | 14–16 | 2 概念 + 1 推导 |

（§6.2 只有一张卡：曲面算子的四元组与 Weyl 正则性在 `surface-operators` 一张卡里讲完，推导并入 §6.3 的 `ramified-surface-operator-map`，不另立重复卡。）

## 口径

- **页码**：`pages` 取底本页眉的印刷页（封面为 0）；`pdf_pages = pages + 1`，每张卡的 `sources[]` 都带 `page_note`。中译本 PDF 的页序与底本不同，勿混用。
- **引文**：`quote` 是英文底本逐字文本，12–200 字符，只取**单行、不跨行**的散文片段（底本抽文按行断句、行内带连字符，跨行拼接会引入空格/连字符差异）。全部引文过 `tools/check_quotes.py`：空白归一化后必须是所声明印刷页文本的子串。
- **锚点**：`anchor` 指向中译注本 `源码/chunks/ch-aN-MM.tex` 的行号区间（`L起-L止`），括注说明该段讲什么；校验时要求该区间完整落在对应 `\ysrc{印刷页}` 的页界内。
- **层级**：底本**全文没有编号定理**，所有陈述都以行文方式给出。本集不自造编号：`theorems[].name` 用描述性小标题，`proof.status` 多为 `sketch` 并带 `gap_note`，明确区分「原文说了」与「译者补的推理」。
- **状态**：全部 `status: dev`（AI 自检通过、待人类核验）；`rights: rewritten`，中文重写、公式照录、英文短引 ≤200 字符，不收原文段落。

## 与旧资料集 ggl19 的关系

`datasets/ggl19/` 是 2025 年旧 GGL 流水线留下的同一篇论文的 **12 张卡**（8 概念 + 4 推导，旧 schema：`track` 用 A–E 字母、`id` 形如 `ggl19/concept/…`）。本集**不改写、不删除** ggl19，二者互为参照：

| | ggl19（旧流水线） | kp08（本集，v1.0） |
|---|---|---|
| 规模 | 12 张（8 概念 + 4 推导） | 30 张（23 概念 + 7 推导） |
| track | A–E 字母轨 | 原文 `§1`–`§6.3` |
| 页码 | PDF 页（封面记 p1） | 印刷页（封面记 0），`pdf_pages = pages + 1` |
| 引文/锚点 | `sources[].text` ∈ A–D、`anchor` 形如 `A p.3` | 逐字英文 `quote` + 中译 chunk 行号 `anchor`，机械校验 |
| 定理 | 无 proof 分级 | `proof.status` + `steps` + `gap_note` |
| 覆盖 | 8 个概念点、4 条推导 | 全文 §1–§6.3 的主线，含 §6.1 线算子、§6.2 四元组、§6.3 eq(8) |

旧卡 `notes.md` 里已梳理清楚的九条主命题（S1–S9）在本集中拆成了对应卡片，口径差异（尤其页码与「临界扭化」的记号）写在 `NOTES.md`。

## 文件

```
kp08/
  README.md            本文件
  SCHEMA.md            字段与校验口径
  MAP.md               印刷页 → 卡片（由 tools/gen_map.py 生成）
  NOTES.md             待复核清单与与 ggl19 的口径差异
  cards/concepts/*.json       23 张
  cards/derivations/*.json     7 张
  index.jsonl          由 tools/gen_index.py 生成
  tools/gen_index.py
  tools/gen_map.py
  tools/check_quotes.py        quote 子串 + anchor 页界校验（需 --pdf-text 指向底本抽文）
```

## 校验

```bash
python tools/card_spec_check.py --set kp08 --strict
python datasets/kp08/tools/gen_index.py --check
python datasets/kp08/tools/gen_map.py --check
python datasets/kp08/tools/check_quotes.py --pdf-text <底本 full.txt>
```

`--strict` 要求 hard=0、legacy=0、warn=0；`index.jsonl`、`MAP.md` 必须与卡片一致；`check_quotes.py` 要求 0 failures。

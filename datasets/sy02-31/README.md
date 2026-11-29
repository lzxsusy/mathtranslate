# sy02-31 · 《The Langlands Program II：Langlands 对应的几何化》资料卡集

底本：*The Langlands Program II: Geometrization of the Langlands Correspondence*, Proceedings of Symposia in Pure Mathematics 112.2, AMS 2025，583 PDF 页，印刷页 iii–xi、1–568。
中译注本：`08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/`（XeLaTeX，源码切片 `源码/chunks/ch-aN-MM.tex`）。

本集是一本**论文集**的资料卡集：六篇独立论文，各占一轨，共 **67 张卡**（65 张 `concept` + 2 张 `derivation`）。

## 30 秒入口

1. 想知道「Langlands 参数怎样变成一个模空间」→ 读 `sy02-31/concept/z1-parameter-space`。
2. 想知道「参数叠上的凝聚层怎样实现 $G(F)$ 的表示」→ 读 `sy02-31/concept/parameter-stack` 与 `derived-representation-space`。
3. 想知道「几何 Langlands 的范畴猜想怎么陈述」→ 读 `sy02-31/concept/categorical-geometric-langlands`。
4. 想知道「$p$-进局部 Langlands 的范畴化」→ 读 `sy02-31/concept/categorical-p-adic-langlands`。
5. 想知道「导出结构怎样进入 Langlands 对应」→ 读 `sy02-31/concept/derived-moduli-space` 与 `higher-theta-function`。

## 轨道表

| track | 论文 | 印刷页 | 卡片数 |
|---|---|---|---|
| `§1` | J.-F. Dat, *The Moduli Space of Local Langlands Parameters* | 3–37 | 9 概念 + 1 推导 |
| `§2` | X. Zhu, *Coherent Sheaves on the Stack of Langlands Parameters* | 39–123 | 11 概念 |
| `§3` | L. Fargues, P. Scholze, *Moduli Spaces of Bundles on the Curve and the Langlands Program* | 125–165 | 9 概念 |
| `§4` | M. Emerton, T. Gee, E. Hellmann, *Categorical $p$-adic Langlands* | 167–419 | 14 概念 + 1 推导 |
| `§5` | D. Ben-Zvi, H. Chen, D. Helm, D. Nadler, *Between Coherent and Constructible Local Langlands* | 421–470 | 10 概念 |
| `§6` | T. Feng, M. Harris, *Derived Structures in the Langlands Correspondence* | 471–568 | 12 概念 |

## 口径

- **页码**：`pages` 取底本页眉的印刷页；`pdf_pages = pages + 13`（英文底本 PDF 页 = 印刷页 + 13），每张卡的 `sources[]` 都带 `page_note`。中译本 PDF 的页序与底本不同，勿混用。
- **引文**：`quote` 是英文底本逐字文本，12–200 字符，取自散文句段（避开公式断行、上下标与文本层丢失的 `ℓ`）。全部引文过 `tool.py quotecheck`（归一化后必须是所声明印刷页的子串）。
- **锚点**：`anchor` 指向中译注本 `源码/chunks/ch-aN-MM.tex` 的行号区间（`L起-L止`），括注说明该段讲什么；是「这句话在译稿哪里」的机械可解析答案。
- **层级**：`theorems[].kind` 与原文的 theorem/proposition/lemma/corollary/conjecture/definition/remark 一一对应，不升不降；`proof.status` 区分 complete / sketch（必须带 `gap_note`）/ cited / none。
- **状态**：本集统一 `status: dev`——卡是对原文的译述与改写，尚未逐条做外部核验（E1/E2）。`rights: rewritten`，不复制原文成段。
- **与叙述体五件套的关系**：工程目录 `资料卡/` 下的 `00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-论证链.md`、`04-术语文献勘误.md` 是给人读的叙述体。本集是同一批内容的机器可读版，**不是**它们的逐条搬运：概念按「一个对象一张卡」重组，推导卡按证明主线重组；两者冲突时以本集卡片的 `sources` 原文页为准。

## 文件

```
sy02-31/
  README.md            本文件
  SCHEMA.md            字段与校验口径
  MAP.md               印刷页 → 卡片（由 tools/gen_map.py 生成）
  NOTES.md             待复核清单（24 条，按六轨）
  cards/concepts/*.json
  cards/derivations/*.json
  index.jsonl          由 tools/gen_index.py 生成
  tools/gen_index.py
  tools/gen_map.py
```

成品 PDF（全书 + 六篇分册）在工程侧：`08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/工程文件/deliverable/`，已入库。

## 校验

```bash
python tools/card_spec_check.py --set sy02-31 --strict
python datasets/sy02-31/tools/gen_index.py --check
python datasets/sy02-31/tools/gen_map.py --check
```

新卡或返工必须 `--strict` 且 hard=0、legacy=0；`index.jsonl`、`MAP.md` 必须与卡片一致。

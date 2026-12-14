# sy02-158 · 《The Langlands Program III：周期、L-函数与相对迹公式》资料卡集

底本：*The Langlands Program III: Periods, L-Functions, and the Relative Trace Formula*,
Proceedings of Symposia in Pure Mathematics 112.3, AMS 2025（Pierre-Henri Chaudouard, Wee Teck Gan,
Tasho Kaletha, Yiannis Sakellaridis 编），455 PDF 页，正文印刷页 1–441（其中本卷印刷页 3–441）。

对应工程：`08_source_code/SY02-158_朗兰兹纲领III_周期L函数与相对迹公式/`。

本集是一本**暑期学校论文集**的资料卡集：八篇独立讲义，各占一轨，共 **109 张卡**
（97 张 `concept` + 12 张 `derivation`）。

## 30 秒入口

1. 想知道「相对 Langlands 纲领要研究什么」→ 读 `sy02-158/concept/a1-relative-langlands-program`。
2. 想知道「球簇、周期与 $L$-函数如何对接」→ 读 `sy02-158/concept/a1-spherical-variety` 与 `sy02-158/concept/a1-sv-local-conjecture`。
3. 想知道「theta 对应与自守下降怎样构造自守形式」→ 读 `sy02-158/concept/a2-theta-setup` 与 `sy02-158/concept/a2-automorphic-descent`。
4. 想知道「相对迹公式的几何侧与谱侧」→ 读 `sy02-158/concept/a4-anisotropic-rtf` 与 `sy02-158/concept/a4-geometric-spectral-expansions`。
5. 想知道「内窥之后」→ 读 `sy02-158/concept/a6-beyond-endoscopy-program`。
6. 想知道「Gross–Zagier 与 theta 对应的算术」→ 读 `sy02-158/concept/a7-aggh-conjecture` 与 `sy02-158/concept/a8-arithmetic-inner-product`。

## 轨道表

| track | 论文 | 印刷页 | 卡片数 |
|---|---|---|---:|
| `§1` | R. Beuzart-Plessis, *Introduction to the relative Langlands program* | 3–137 | 20 |
| `§2` | W. T. Gan, *Explicit constructions of automorphic forms: theta correspondence and automorphic descent* | 139–200 | 15 |
| `§3` | D. Prasad, *Homological aspects of branching laws* | 201–233 | 11 |
| `§4` | P.-H. Chaudouard, *Introduction to the (relative) trace formula* | 235–311 | 17 |
| `§5` | N. B. Châu, *On generalized Hitchin fibrations and orbital integrals* | 313–336 | 10 |
| `§6` | Y. Sakellaridis, *Local and global questions “beyond endoscopy”* | 337–379 | 13 |
| `§7` | W. Zhang, *High dimensional Gross–Zagier formula: a survey* | 381–412 | 11 |
| `§8` | C. Li, *Geometric and arithmetic theta correspondences* | 413–441 | 12 |

## 口径

- **页码**：`pages` 取底本页眉的印刷页；`pdf_pages = pages + 13`（逐页核过页眉），每张卡的 `sources[]` 都带 `page_note`。
- **引文**：`quote` 是英文底本逐字文本，15–180 字符，取自散文句段（避开公式断行、上下标与文本层丢失的符号）；作者验收时用 `tools/validate.py` 配本地逐页抽取文本（`SY02_158_PAGES_DIR`，不随仓发布）做 NFKC 归一化 + 空白折叠的逐字子串校验，109 卡 0 error。仓库内未放原文全文；本地无页文本时校验器只检字段/页码/id/related，并标注 `quote_check=off`。
- **锚点**：`anchor` 形如 `A p.13 (PDF p.26)`，与 `pages`/`pdf_pages` 机械一致。
- **层级**：`theorems[].name` 与原文的 theorem/proposition/lemma/corollary/conjecture/definition/remark 一一对应，不升不降；`proof.status` 区分 complete / sketch（必须带 `gap_note`）/ cited / none。
- **状态**：本集统一 `status: dev`——卡是对原文的译述与改写，尚未逐条做外部核验（E1/E2）。`rights: rewritten`，不复制原文成段。
- **与叙述体五件套的关系**：工程目录 `资料卡/` 下的 `00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-论证链.md`、`04-术语文献勘误.md` 是给人读的叙述体；本集是同一批内容的机器可读版，冲突时以本集卡片的 `sources` 原文页为准。

## 文件

```
sy02-158/
  README.md            本文件
  SCHEMA.md            字段与校验口径
  MAP.md               印刷页 → 卡片（由 tools/gen_map.py 生成）
  NOTES.md             待复核清单
  cards/concepts/*.json
  cards/derivations/*.json
  index.jsonl          由 tools/gen_index.py 生成
  tools/validate.py    卡字段 + 引文 + 页码 + related 校验
  tools/gen_index.py
  tools/gen_map.py
```

## 校验

```bash
python tools/card_spec_check.py --set sy02-158 --strict
python datasets/sy02-158/tools/validate.py
# 若本地备有逐页抽取文本（不随仓发布），可做逐字 quote 复核：
#   SY02_158_PAGES_DIR=<pages目录> python datasets/sy02-158/tools/validate.py
python datasets/sy02-158/tools/gen_index.py --check
python datasets/sy02-158/tools/gen_map.py --check
```

新卡或返工必须 `--strict` 且 hard=0、legacy=0；本集另外要求 `validate.py` 0 error。

# witten09 资料卡施工单

> 只写 `datasets/witten09/cards/concepts/*.json`。不要手改 `index.jsonl`、`verification.jsonl`、`md/`；
> 这些由 `tools/build_index.py`、`tools/build_verification.py`、`tools/render_md.py` 统一生成。

## 0. 底本与页码

- 底本：Edward Witten, *Geometric Langlands From Six Dimensions*,
  arXiv:0905.2720v1 [hep-th], 17 May 2009。
- 正文 30 页；**印刷页码与 PDF 页码一致**（`p001.txt` = 印刷页 1）。
- 页面文本：`08_source_code/SY02-62_从六维看几何Langlands（Witten）/工程文件/work/pages/pNNN.txt`。
- 全文：`.../工程文件/work/fulltext.txt`；术语：`.../工程文件/work/glossary.tsv`；
  章节契约：`.../工程文件/work/contracts/chNN.md`。
- 卡里的 `sources[].pages` 与 `pdf_pages` 都填同一个页码（整数列表）。

## 1. 必填字段（concept）

```json
{
  "id": "witten09/concept/<slug>",
  "type": "concept",
  "track": "§N.M",
  "title": "中文短标题",
  "aliases": ["English name", "原文编号"],
  "summary": "1–3 句：是什么 + 为什么重要。",
  "question": "这张卡回答的具体问题？",
  "definition": {"text": "设 ……。定义 ……。", "notation": "$X$：……；$G$：……"},
  "key_points": ["可核事实一。", "可核事实二。", "可核事实三。"],
  "formulas": ["$...$"],
  "theorems": [
    {"name": "原文编号或“原文未编号”", "statement": "……",
     "proof": {"status": "cited", "gap_note": "……"},
     "source": "§N.M / 原书 p.XX"}
  ],
  "pitfalls": ["常见误读：……（依据：原书 p.XX）。"],
  "related": ["witten09/concept/<已存在 slug>"],
  "sources": [
    {"book": "Witten, Geometric Langlands From Six Dimensions (arXiv:0905.2720v1 [hep-th], 2009)",
     "section": "§N.M 小节标题", "pages": [XX], "pdf_pages": [XX],
     "quote": "逐字英文原文（只放引号内，不改写）",
     "anchor": "工程文件/work/pages/pNNN.txt:L1-L20",
     "page_note": "印刷页 XX = BOOK PAGE XX = PDF XX"}
  ],
  "rights": "rewritten",
  "status": "dev",
  "verification": {"status": "source-only", "checked_on": "2026-11-29", "checks": [],
                   "note": "仅据 arXiv 原文与工程译注核对，未做外部复核"},
  "provenance_note": "据原书 §N.M（p.XX）重写；术语按工程 glossary.tsv。"
}
```

- `key_points` ≥ 3；`pitfalls` ≥ 1；`sources` 至少 1 条，必须含 `section` + `pages` + `quote` + `anchor`。
- `related` 必须指向本集已存在的 id（`witten09/concept/<slug>`），不要写空壳。
- `theorems[].proof.status` 只用 `complete` / `sketch` / `cited` / `none`；`sketch` 必须有 `gap_note`。
- 物理“期望/猜想/应将”写进 `summary` 或 `pitfalls`，不要写成已证定理；论文没有编号就不要自造编号。
- 公式是 JSON 字符串：LaTeX 反斜杠要写成 `\\`（文件里两个字符）；不要出现裸控制字符。
- 每张卡 ≤ 12 KB；`status` 用 `dev`，不要写 `reviewed`/`published`。

## 2. 语气与术语

- 中文重写，不复制整段英文；`sources[].quote` 是唯一允许的逐字英文。
- 统一：`几何 Langlands 对应`、`电磁对偶`、`S-对偶`、`超凯勒`、`轨形`、`瞬子`、`单值`、
  `和乐`、`共形块`、`行列式线丛`、`反常`、`特征类`、`配分函数`；`gerbe`、`BPS`、`WZW`、
  `Taub-NUT`、`ALE`、`Kac–Moody` 保留英文/原拼写。
- 不要写“本文证明了几何 Langlands”；论文是物理构造与论证，不是数学证明。
- 引文必须逐字匹配页面文本：注意 `ﬁ`/`ﬂ` 连字、`´` 重音与 `−` 减号。

## 3. 本批卡片（30 张）

### A 批（摘要–§3）

| slug | 标题 | 页 | 要点 |
|---|---|---|---|
| `qft-three-layers` | QFT 的三层输出 | 1–2 | 配分函数/态空间/范畴；闭流形 vs 带边 |
| `electric-magnetic-duality` | 电磁对偶与 S-对偶 | 2–3 | (1.1)(1.2)；τ 变换；对偶群 |
| `geometric-langlands-correspondence` | 几何 Langlands 对应 | 3–4 | (1.3)；D-模 ↔ 凝聚层；Hecke 特征 |
| `defects-of-various-dimension` | 各种维数的缺陷 | 4–5 | 余维 2/3/4；算子与范畴 |
| `wilson-t-hooft-operators` | Wilson 与 't Hooft 算子 | 5–6 | (2.1)(2.2)；表示与磁荷 |
| `surface-operators` | 二维流形算子 | 6 | 余维 2；共轭类与和乐 |
| `three-dimensional-operators` | 三维流形算子 | 6 | 余维 1；两侧规范群 |
| `selfdual-gerbe` | 自对偶 gerbe | 6–7 | U(1) gerbe；联络与曲率 |
| `selfdual-threeform-qft` | 六维自对偶三形式理论 | 6–8 | (3.1)–(3.3)；H=∗H |
| `six-dimensional-theory` | 六维 (0,2) 型 G 理论 | 8–9 | 存在性；A_{k−1} 与 M5 |

### B 批（§4–§5.3）

| slug | 标题 | 页 | 要点 |
|---|---|---|---|
| `m5-reduction` | M5×S¹ 约化与五维规范理论 | 9–10 | (4.1)(4.2)；1/R |
| `conformal-blocks` | 共形块 | 11–12 | (4.6)(4.7)(4.10)(4.11) |
| `heisenberg-extension` | Heisenberg 群扩张 | 12–13 | (4.8)(4.9)；F |
| `circle-fibration` | 圆丛 | 13–14 | (5.1)(5.2)；CS |
| `allowing-singularities` | 允许奇性 | 14–16 | U(1) 作用；商空间 |
| `fixed-point-set-w` | 固定点集 W | 15–16 | 余维 4；C²/U(1)≅R³ |
| `anomaly-cancellation` | 反常抵消与 WZW | 16–17 | (5.4)(5.5)；级 1 |
| `concrete-argument` | 具体论证：U(n) 链 | 17–18 | M 理论/D4/D6 |
| `hyperkahler-compactification` | 超凯勒紧化 | 18–19 | (5.6)；BPS 与椭圆亏格 |
| `bps-states` | BPS 态 | 19–20 | H−P=0；(−1)^F |

### C 批（§5.4–§5.5）

| slug | 标题 | 页 | 要点 |
|---|---|---|---|
| `taub-nut` | Taub-NUT 空间 | 20–21 | (5.7)(5.9)；三全纯 U(1) |
| `multi-taub-nut` | 多 Taub-NUT TN_k | 20–21 | (5.10)(5.11)；ALE |
| `gamma-k` | Γ_k | 21–22 | 二阶上同调替代；(5.12) |
| `dual-cycles` | 对偶非紧 2-圈 | 21–22 | C_j；∫c₁=δ |
| `two-ways-bps` | 两种方法计算 BPS | 22–23 | (5.14)(5.15)；R/S |
| `description-i` | 描述 I：瞬子 | 23–25 | (5.16)；L² 调和形式 |
| `description-ii` | 描述 II：Kac–Moody | 25–26 | 级 1；扭子 |
| `dual-group` | 对偶群与 λ 扭化 | 26–27 | 非单链；GNO |
| `points-with-multiplicity` | 带重数的点 | 27–28 | A_{r−1} 轨形；级 r |
| `bps-algebra-isomorphism` | (5.17) 与两套计算相等 | 26–27 | 分次对应；[24,25,26] |

## 4. 交付

- 每张卡一个文件：`cards/concepts/<slug>.json`。
- 写完先自检：`python -c "import json;json.load(open(...,encoding='utf-8'))"`；
  再跑 `python tools/card_spec_check.py --set witten09 --strict`（hard 必须为 0）。

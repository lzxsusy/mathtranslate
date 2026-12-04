# ngo08 资料卡施工单（lead 版）

> 只写 `datasets/ngo08/cards/concepts/*.json`。不要改 `08_source_code/SY02-85.../` 下的译文，不要改 `index.jsonl`、`README.md`、`md/`；这些由 lead 统一生成。

## 0. 底本与页码

- 底本：Ngô Bảo Châu, *Le lemme fondamental pour les algèbres de Lie*, arXiv:0801.0446v3 [math.AG], 2008-05-02。
- 原书印刷页 1–194（正文 1–192，参考文献 193–194）。
- 页面文本：`08_source_code/SY02-85_Ngo_李代数基本引理/工程文件/work/pages/pNNN.txt`，`NNN` = 原书印刷页（p001 = 原书 p1）。
- 全文：`.../工程文件/work/fulltext.txt`；术语：`.../工程文件/work/glossary.tsv`；分块报告：`.../工程文件/work/reports/chNN.md`；译稿：`.../源码/chunks/chNN.tex`。
- 卡里的 `sources[].pages` 用**原书印刷页**；`sources[].anchor` 写 `pages/pNNN.txt:Lx-Ly`；`pdf_pages` 可省略（中译 PDF 页与原书不对应）。

## 1. 必填字段（concept）

```json
{
  "id": "ngo08/concept/<slug>",
  "type": "concept",
  "track": "§N.M",
  "title": "中文短标题",
  "aliases": ["français", "English", "原文编号"],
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
  "related": [],
  "sources": [
    {"book": "Ngô, Le lemme fondamental pour les algèbres de Lie (arXiv:0801.0446v3, 2008)",
     "section": "§N.M 小节标题", "pages": [XX],
     "quote": "逐字法文原文（只放引号内，不改写）",
     "quote_zh": "对应中文（可省略）",
     "anchor": "工程文件/work/pages/pNNN.txt:L1-L20"}
  ],
  "rights": "rewritten",
  "status": "dev",
  "verification": {"status": "source-only", "checked_on": "2026-12-03", "checks": [],
                   "note": "仅据 arXiv 法文原文与工程译注核对，未做外部复核"},
  "provenance_note": "据原书 §N.M（p.XX）重写；术语按工程 glossary.tsv。"
}
```

- `key_points` ≥ 3；`pitfalls` ≥ 1；`sources` 至少 1 条，必须含 `section` + `pages` + `anchor`。
- `quote` 必须是法文逐字，不得改写；`quote_zh` 是中文对读，可省略。不要放长段，≤ 120 词。
- `related` 先留空数组；lead 会在 30 张齐后统一加链接。不要写不存在的 id。
- `theorems[].proof.status` 只用 `complete` / `sketch` / `cited` / `none`；`sketch` 必须有 `gap_note`。
- 公式是 JSON 字符串：LaTeX 反斜杠写成 `\\`；不要出现裸控制字符；每张卡 ≤ 12 KB。
- `status` 用 `dev`，不要写 `reviewed`/`published`。

## 2. 语气与术语

- 中文重写，不复制整段法文；`sources[].quote` 是唯一允许的逐字法文。
- 统一：`基本引理`、`非标准基本引理`、`稳定共轭`、`轨道积分`、`κ-轨道积分`、`内窥数据`、`内窥群`、`转移因子`、`判别式`、`Kostant 截面`、`Chevalley 态射`、`仿射 Grassmann 形`、`仿射 Springer 纤维`、`正则中心化子`、`Hitchin 纤维化`、`cameral 覆盖`、`Néron 模型`、`δ 不变量`、`乘积公式`、`支撑定理`、`几何稳定化`、`各向异性开集`、`配对群`。
- 保留：`Hitchin`、`Néron`、`Kostant`、`Chevalley`、`Springer`、`Grassmann`、`Waldspurger`、`Langlands–Shelstad`。
- 不要把“基本引理”写成“基本定理”；不要把“稳定化”写成“稳定化过程”。

## 3. 本批卡片（每人只写自己那 10 张）

> 页码说明：下表是开工时的估读，**不是最终页码**；A/B/C 三批作者已按 `pages/pNNN.txt` 的 `BOOK PAGE` 实测校正。卡片 `sources[].pages` 以实测为准，逐卡页码对照见 `工程文件/work/reports/cards-a.md`、`cards-b.md`、`cards-c.md`。

### A 批（§1–§2，基础）

| slug | 标题 | 页码 | 要点 |
|---|---|---|---|
| `langlands-shelstad-conjecture` | Langlands–Shelstad 猜想 | 18–19 | 1.11.1；κ-轨道积分 = 稳定轨道积分 |
| `nonstandard-fundamental-lemma` | 非标准基本引理 | 20–22 | 1.12.7；根数据同源 |
| `stable-conjugacy` | 稳定共轭 | 12–16 | 1.5；几何共轭类 |
| `kappa-orbital-integral` | κ-轨道积分 | 14–15 | 1.7；加权轨道积分 |
| `endoscopic-data` | 内窥数据 | 15–16 | 1.8；\((\kappa,\rho_\kappa)\) |
| `endoscopic-group` | 内窥群 | 15–17 | 1.8；\(H\) 与 \(G\) 的关系 |
| `transfer-factor` | 转移因子 | 16–17 | 1.9；\(\Delta\) |
| `discriminant` | 判别式 | 17–18 | 1.10；\(D_G\)、\(R^G_H\) |
| `kostant-section` | Kostant 截面 | 8, 25–27 | 1.2, 2.1；正则中心化子 |
| `chevalley-morphism` | Chevalley 态射 | 7–8 | 1.1；\(\mathfrak g\to\mathfrak c\) |

### B 批（§3–§4，几何）

| slug | 标题 | 页码 | 要点 |
|---|---|---|---|
| `affine-grassmannian` | 仿射 Grassmann 形 | 33–34 | 3.1；\(G(F)/G(O)\) |
| `affine-springer-fiber` | 仿射 Springer 纤维 | 34–36 | 3.2；\(\mathfrak g_\gamma\) |
| `regular-centralizer` | 正则中心化子 | 25–28, 37–39 | 2.1, 3.5；\(J\) |
| `hitchin-fibration` | Hitchin 纤维化 | 48–52 | 4.1–4.3；\(f:\mathcal M\to\mathcal A\) |
| `cameral-cover` | cameral 覆盖 | 54–57 | 4.5；\(\widetilde X_a\) |
| `neron-model` | Néron 模型 | 41–43, 59–61 | 3.8, 4.8；局部/整体 |
| `delta-invariant` | δ 不变量 | 61–63 | 4.9；Serre 长度 |
| `product-formula` | 乘积公式 | 69–71 | 4.13.1；整体→局部 |
| `support-theorem` | 支撑定理 | 96–102, 117–119 | 7.1/7.6.6；支撑 = 层片闭包 |
| `geometric-stabilization` | 几何稳定化 | 94–96 | 6.4.3；Grothendieck 群等式 |

### C 批（§5–§8，分层与计数）

| slug | 标题 | 页码 | 要点 |
|---|---|---|---|
| `point-counting` | 点数计数 | 120–127 | 8.1–8.2；\(q\)-点数 |
| `kappa-weighted-count` | κ-加权计数 | 127–133 | 8.2；\(\kappa\)-部分 |
| `stable-orbital-integral` | 稳定轨道积分 | 121–127 | 8.1；\(SO_a\) |
| `anisotropic-open` | 各向异性开集 | 88–91 | 6.1；\(\mathcal A^{\mathrm{ani}}\) |
| `anisotropic-counting` | 各向异性 Hitchin 计数 | 137–139 | 8.4；\(\widetilde{\mathcal A}^{\mathrm{ani}}\) |
| `sl2-counting` | SL(2) 局部计算 | 134–137 | 8.3；Labesse–Langlands |
| `pairing-group` | 配对群 | 72–73 | 4.16；单位分支同源 |
| `waldspurger-conjecture` | Waldspurger 猜想 | 155 | 8.8；配对群比较 |
| `component-group` | 连通分支群 | 43–47, 85–88 | 3.9, 5.7；\(\pi_0(P)\) |
| `regular-semisimple` | 正则半单 | 11–12 | 1.4；\(\mathfrak g^{\mathrm{rs}}\) |

## 4. 交付

- 每张卡一个文件：`cards/concepts/<slug>.json`。
- 写完先自检 JSON；再跑 `python tools/card_spec_check.py --set ngo08 --strict`（只报你写的卡的问题也可）。
- 报告里列出：写了哪 10 张、页码、未解决疑点、引文是否逐字法文。

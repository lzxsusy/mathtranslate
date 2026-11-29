# gaiotto16 资料卡施工单（lead 版）

> 只写 `datasets/gaiotto16/cards/concepts/*.json`。不要改 `08_source_code/SY02-61.../` 下的译文、
> 不要把 `index.jsonl`、`README.md`、`md/` 一起改；这些由 lead 统一生成。

## 0. 底本与页码

- 底本：Davide Gaiotto, *S-duality of boundary conditions and the Geometric Langlands program*,
  arXiv:1609.09030v2 [hep-th], 8 Nov 2016。
- 正文印刷页 1–54；PDF 页 = 印刷页 + 3。
- 页面文本：`08_source_code/SY02-61_S对偶边界条件与几何Langlands（Gaiotto）/工程文件/work/pages/pNNN.txt`
  （`p001.txt` = BOOK PAGE 1/PDF 3，是目录；`p002.txt` = 印刷页 1/PDF 4；即 `pNNN` 的 NNN = 印刷页 + 1）。
- 全文：`.../工程文件/work/fulltext.txt`；术语：`.../工程文件/work/glossary.tsv`；
  章节契约：`.../工程文件/work/contracts/chNN.md`。
- 卡里的 `sources[].pages` 用**印刷页**；`pdf_pages` 用 `pages + 3`。

## 1. 必填字段（concept）

```json
{
  "id": "gaiotto16/concept/<slug>",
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
  "related": [],
  "sources": [
    {"book": "Gaiotto, S-duality of boundary conditions and the Geometric Langlands program (arXiv:1609.09030v2, 2016)",
     "section": "§N.M 小节标题", "pages": [XX], "pdf_pages": [XX+3],
     "quote": "逐字英文原文（只放引号内，不改写）",
     "anchor": "工程文件/work/pages/pNNN.txt:L1-L20（NNN = 印刷页 + 1）"}
  ],
  "rights": "rewritten",
  "status": "dev",
  "verification": {"status": "source-only", "checked_on": "2026-11-29", "checks": [],
                   "note": "仅据 arXiv 原文与工程译注核对，未做外部复核"},
  "provenance_note": "据原书 §N.M（p.XX）重写；术语按工程 glossary.tsv。"
}
```

- `key_points` ≥ 3；`pitfalls` ≥ 1；`sources` 至少 1 条，必须含 `section` + `pages` + `anchor`。
- `related` 先留空数组；lead 会在全部卡生成后统一加链接。不要写不存在的 id。
- `theorems[].proof.status` 只用 `complete` / `sketch` / `cited` / `none`；`sketch` 必须有 `gap_note`。
- 物理“期望/猜想/应将”写进 `summary` 或 `pitfalls`，不要写成已证定理；论文没有编号就不要自造编号。
- 公式是 JSON 字符串：LaTeX 反斜杠要写成 `\\`（文件里两个字符）；不要出现裸控制字符。
- 每张卡 ≤ 12 KB；`status` 用 `dev`，不要写 `reviewed`/`published`。

## 2. 语气与术语

- 中文重写，不复制整段英文；`sources[].quote` 是唯一允许的逐字英文。
- 统一：`S-对偶`、`半 BPS`、`BAA 膜`、`BBB 膜`、`Hitchin 方程`、`Hitchin 模空间`、
  `复拉格朗日子流形`、`超全纯`、`典范余各向同性膜`、`局部系统`、`D-模`、`Hecke 特征层`、
  `本征膜`、`谱曲线`、`规范群约化`；`oper` 保留英文；`N=4` 用 `$\mathcal N=4$`。
- 不要写“本文证明了几何 Langlands”；论文是物理构造/期望，不是数学证明。

## 3. 本批卡片（每人只写自己那 10 张）

### A 批（§1–§3）

| slug | 标题 | 页码 | 要点 |
|---|---|---|---|
| `s-duality-n4` | S-对偶与四维 N=4 规范理论 | 1–2 | Montonen–Olive；角色交换；本文只做半 BPS 边界 |
| `half-bps-boundary-condition` | 半 BPS 边界条件 | 1–2 | 保一半超对称；边界条件作为 S-对偶对象 |
| `twisted-compactification` | 扭化紧化 | 2–3 | 沿 C 紧化；BAA/BBB 两种扭化；2d (4,4) |
| `hitchin-equations` | Hitchin 方程 | 3 | (1.1)；F_A+[Φ,Φ̄]=0、∂̄_AΦ=0 |
| `hitchin-moduli-space` | Hitchin 模空间 | 3 | 超凯勒；复结构 I/J/K；复可积系统 |
| `complex-lagrangian` | 复拉格朗日子流形 | 4 | BAA 膜的支撑 L(C,G,B)；Hitchin 模空间内 |
| `hyperholomorphic-bundle` | 超全纯丛 | 4 | BBB 膜的支撑 V(C,G,B)；曲率 (1,1) |
| `canonical-coisotropic-brane` | 典范余各向同性膜 | 4 | 量子化 BAA 膜为 D-模的关键 |
| `baa-brane` | BAA 膜 | 4 | 三复结构下的 B/A/A；支撑为复拉格朗日 |
| `bbb-brane` | BBB 膜 | 4 | 三复结构下均为 B；支撑为超全纯丛/层 |

### B 批（§2–§8）

| slug | 标题 | 页码 | 要点 |
|---|---|---|---|
| `wilson-line` | Wilson 线 | 8–10 | 表示 R；沿闭合曲线；与局部系统的关系 |
| `thooft-line` | 't Hooft 线 | 8–10 | 磁荷；S-对偶后与 Wilson 线交换 |
| `s-duality-wilson-thooft` | S-对偶交换 Wilson 线与 't Hooft 线 | 9–10 | 角色交换的边界版本 |
| `neumann-boundary-condition` | Neumann 边界条件 | 8–10 | 法向导数为零；保留规范群 |
| `dirichlet-boundary-condition` | Dirichlet 边界条件 | 8–10 | 边界值固定；破规范群 |
| `nahm-pole` | Nahm 极点 | 10–12 | 边界处的极点；约化规范群 |
| `interface-domain-wall` | 界面与畴壁 | 12–14 | 两侧理论；S-对偶作用于界面 |
| `tri-fundamental-interface` | 三基本界面 | 25–29 | SU(2)^3；三基本表示 |
| `u1-particle-vortex` | U(1) 粒子–涡旋对偶 | 15–17 | 三维/二维例子；粒子/涡旋交换 |
| `su2-cubed-interface` | SU(2)^3 三基本界面 | 25–29 | 与 tri-fundamental 同一构造的显式例子 |

### C 批（§9–§10 + 附录）

| slug | 标题 | 页码 | 要点 |
|---|---|---|---|
| `geometric-langlands-correspondence` | 几何 Langlands 对应 | 5, 32–33 | Bun_G 上的 D-模 ↔ Loc_G 上的层；Hecke 特征 |
| `hecke-eigensheaf` | Hecke 特征层 | 32–33 | Hecke 函子作用为本征；本征值局部系统 |
| `eigenbrane` | 本征膜 | 32–33 | 物理侧对应 Hecke 特征层 |
| `spectral-curve` | 谱曲线 | 5, 18 | T*C 中的分支覆盖；谱数据 |
| `oper` | oper | 33 | 保留英文；与 Hitchin 模空间的半维子簇 |
| `b-model-brane` | B-模型膜 | 4 | B 型扭化；与 BBB 的关系 |
| `bbb-brane-category` | BBB 膜范畴 | 49 | 附录 C；范畴结构 |
| `berry-connection` | 超对称 Berry 联络 | 35–48 | 附录 B；N=4 SQM |
| `supersymmetric-quantum-mechanics` | N=4 超对称量子力学 | 35–48 | 附录 B；超荷、基态、Berry 联络 |
| `gauge-group-reduction` | 规范群约化 | 50–51 | 附录 D；Nahm 极点导致的约化 |

## 4. 交付

- 每张卡一个文件：`cards/concepts/<slug>.json`。
- 写完先自检：`python -c "import json;json.load(open(...))"`；再跑
  `python tools/card_spec_check.py --set gaiotto16 --strict`（只报你写的卡的问题也可）。
- 报告里列出：写了哪 10 张、页码、未解决疑点、引文是否逐字。

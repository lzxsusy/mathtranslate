# sy02-158 · 卡片字段规范

本集卡片遵循 `04_playbook/23_资料卡制作规范_v1.md`（v1.0）与仓库根 `tools/card_spec_check.py --strict`；本文件只写本集的补充口径。

## 底本与集内结构

- 底本：*The Langlands Program III: Periods, L-Functions, and the Relative Trace Formula*,
  Proc. Sympos. Pure Math. 112.3, AMS 2025，455 PDF 页，印刷页偏移 +13。
- 本集是**论文集**：八篇独立论文，`track` 用 `§1`–`§8` 与 `README.md` 的轨道表一一对应。

| track | 论文 | 印刷页 | PDF 页 |
|---|---|---|---|
| `§1` | R. Beuzart-Plessis, *Introduction to the relative Langlands program* | 3–137 | 16–150 |
| `§2` | W. T. Gan, *Explicit constructions of automorphic forms: theta correspondence and automorphic descent* | 139–200 | 152–213 |
| `§3` | D. Prasad, *Homological aspects of branching laws* | 201–233 | 214–246 |
| `§4` | P.-H. Chaudouard, *Introduction to the (relative) trace formula* | 235–311 | 248–324 |
| `§5` | N. B. Châu, *On generalized Hitchin fibrations and orbital integrals* | 313–336 | 326–349 |
| `§6` | Y. Sakellaridis, *Local and global questions “beyond endoscopy”* | 337–379 | 350–392 |
| `§7` | W. Zhang, *High dimensional Gross–Zagier formula: a survey* | 381–412 | 394–425 |
| `§8` | C. Li, *Geometric and arithmetic theta correspondences* | 413–441 | 426–454 |

## 文件与命名

- 路径：`cards/concepts/<slug>.json` 或 `cards/derivations/<slug>.json`。
- `id`：`sy02-158/concept/<slug>` 或 `sy02-158/deriv/<slug>`，与路径一致。
- 文件名 = slug，小写 kebab-case；**slug 以所属篇的 `aN-` 开头**（如 `a1-spherical-variety`），避免并行写卡撞名。
- 编码 UTF-8（无 BOM），2 空格缩进，单卡 ≤ 12 KB。

## 通用字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | 见上 |
| `type` | 是 | `concept` 或 `derivation` |
| `track` | 是 | `§1`…`§8` |
| `title` | 是 | 中文标题，20 字以内 |
| `aliases` | 是 | 英文原词、常用别名，非空 |
| `summary` | 是 | ≤3 句，只陈述原文有的内容 |
| `question` | 是 | 这张卡回答的问题，须能独立读懂 |
| `definition` | concept 必填 | `{text, notation}`；`notation` 写符号约定 |
| `key_points` | concept 必填 | ≥3 条，每条一个可核事实 |
| `formulas` | 推荐 | LaTeX 源码字符串数组（不带 `$`） |
| `theorems` | concept 必填（≥1） | 见下 |
| `pitfalls` | concept 必填（≥1） | 写“最容易错成什么”，须有依据 |
| `goal`/`setup`/`steps`/`result`/`gaps` | derivation 必填 | `steps` ≥2，每步 `{no,text,why}`；`gaps` 为数组 |
| `related` | 是 | 2–5 条本集卡 id；lint 会核存在性 |
| `sources` | 是 | 见下，至少 1 条 |
| `rights` | 是 | 一律 `rewritten`（译述+改写，不复制原文成段） |
| `status` | 是 | 新卡 `dev`；经逐条外核后可升 `reviewed` |
| `provenance_note` | 是 | 说明本卡与原文的对应关系、存疑处 |

## sources[]

```json
{
  "book": "Beuzart-Plessis, Introduction to the relative Langlands program, PSPM 112.3 (2025)",
  "section": "§2.1",
  "pages": [10],
  "pdf_pages": [23],
  "page_note": "英文底本 PDF 页 = 印刷页 + 13",
  "quote": "逐字英文原文，15–180 字符，不含公式断行，不含中文",
  "anchor": "A p.10 (PDF p.23)"
}
```

- **页码**：`pages` 是印刷页（底本页眉），单页优先；`pdf_pages = pages + 13`。两者不相等，必须写 `page_note`。
- **quote**：逐字英文原文，15–180 字符，必须能在底本对应页（PDF 页 = 印刷页 + 13；NFKC + 空白折叠后）逐字命中。作者验收时以本地逐页抽取文本（`SY02_158_PAGES_DIR`，不随仓发布）校验。从散文句段截取，避开公式、上下标断行与文本层丢失字符。
- **anchor**：固定 `A p.<印刷页> (PDF p.<PDF页>)`，与第一条 source 一致。
- **section**：精确到小节（`§2.1`、`§4.3.2`）；原文无小节号的，写篇内标题（如 `Introduction`、`References`）。

## theorems[]

```json
{
  "name": "Theorem 1.3",
  "statement": "中文陈述；量词、方向、适用范围与原文一致",
  "proof": {"status": "sketch", "steps": [], "gap_note": "原文证明略，见 §4"},
  "source": "p.10；译为中文概述"
}
```

- `name` 保留原文编号与类型（`Theorem 1.3` / `Proposition 2.4` / `Definition 2.1` / `Remark 2.2`），不编造编号；原文无编号就写 `Unnumbered theorem (p.10)` 之类。
- `proof.status` ∈ `complete`（原文完整证明）/`sketch`（骨架，必须带 `gap_note`）/`cited`（引用文献）/`none`（无证明）。
- 不编造定理号、页码、陈述内容；拿不准的写入 `gap_note` 或 `provenance_note`。

## 校验

```bash
python tools/card_spec_check.py --set sy02-158 --strict
python datasets/sy02-158/tools/validate.py
python datasets/sy02-158/tools/gen_index.py --check
python datasets/sy02-158/tools/gen_map.py --check
```

新卡或返工必须 `--strict` 且 hard=0、legacy=0；`validate.py` 必须 0 error。

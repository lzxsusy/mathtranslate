# sy02-31 · 卡片字段规范

本集卡片遵循 `04_playbook/23_资料卡制作规范_v1.md`（v1.0）与仓库根 `tools/card_spec_check.py --strict`；本文件只写本集的补充口径。

## 底本与集内结构

- 底本：*The Langlands Program II: Geometrization of the Langlands Correspondence*, Proc. Sympos. Pure Math. 112.2, AMS 2025，583 PDF 页，印刷页 iii–xi、1–568。
- 中译注本：`08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/`。
- 本集是**论文集**：六篇独立论文，`track` 用 `§1`–`§6` 与 `README.md` 的轨道表一一对应。

| track | 论文 | 印刷页 |
|---|---|---|
| `§1` | J.-F. Dat, *The Moduli Space of Local Langlands Parameters* | 3–37 |
| `§2` | X. Zhu, *Coherent Sheaves on the Stack of Langlands Parameters* | 39–123 |
| `§3` | L. Fargues, P. Scholze, *Moduli Spaces of Bundles on the Curve and the Langlands Program* | 125–165 |
| `§4` | M. Emerton, T. Gee, E. Hellmann, *Categorical $p$-adic Langlands* | 167–419 |
| `§5` | D. Ben-Zvi, H. Chen, D. Helm, D. Nadler, *Between Coherent and Constructible Local Langlands* | 421–470 |
| `§6` | T. Feng, M. Harris, *Derived Structures in the Langlands Correspondence* | 471–568 |

## 文件与命名

- 路径：`cards/concepts/<slug>.json` 或 `cards/derivations/<slug>.json`。
- `id`：`sy02-31/concept/<slug>` 或 `sy02-31/deriv/<slug>`，与路径一致。
- 文件名 = slug，小写 kebab-case；编码 UTF-8（无 BOM），2 空格缩进，单卡 ≤ 12 KB。
- 卡片由 `C:\Users\admin\Downloads\sy0231_work\gen_aN.py`（生成脚本）产出；手改 JSON 前先改脚本，或改后把脚本同步更新，避免下次生成覆盖。

## 通用字段

| 字段 | 必填 | 说明 |
|---|---|---|
| `id` | 是 | 见上 |
| `type` | 是 | `concept` 或 `derivation` |
| `track` | 是 | `§1`…`§6` |
| `title` | 是 | 中文标题，20 字以内 |
| `aliases` | 推荐 | 英文原词、常用别名 |
| `summary` | 是 | ≤3 句，只陈述原文有的内容 |
| `question` | 是 | 这张卡回答的问题，须能独立读懂 |
| `definition` | concept 必填 | `{text, notation}`；`notation` 写符号约定 |
| `key_points` | concept 必填 | ≥3 条，每条一个可核事实 |
| `formulas` | 推荐 | LaTeX 源码字符串数组（不带 `$`） |
| `theorems` | concept 必填（≥1） | 见下 |
| `pitfalls` | concept 必填（≥1） | 写“最容易错成什么”，须有依据 |
| `goal`/`setup`/`steps`/`result`/`gaps` | derivation 必填 | `steps` ≥2，每步 `{no,text,why}` |
| `related` | 是 | 2–5 条本集卡 id；lint 会核存在性 |
| `sources` | 是 | 见下，至少 1 条 |
| `rights` | 是 | 一律 `rewritten`（译述+改写，不复制原文成段） |
| `status` | 是 | 新卡 `dev`；经逐条外核后可升 `reviewed` |
| `provenance_note` | 推荐 | 说明本卡与原文/译文的对应关系、存疑处 |

## sources[]

```json
{
  "book": "Dat, The Moduli Space of Local Langlands Parameters, PSPM 112.2 (2025)",
  "section": "§2.1",
  "pages": [9],
  "pdf_pages": [22],
  "page_note": "英文底本 PDF 页 = 印刷页 + 13",
  "quote": "逐字英文原文，12–200 字符，不含公式断行",
  "anchor": "08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/源码/chunks/ch-a1-01.tex:L95-L103（泛函子与 Z^1 的定义）"
}
```

- **页码**：`pages` 是印刷页（底本页眉）；`pdf_pages = pages + 13`。两者不相等，必须写 `page_note`，否则 lint 报 `pages_offset_no_note`。
- **quote**：逐字英文原文，长度 12–200 字符，不含中文；必须是该 `pages` 对应英文页文本的子串（`tool.py quotecheck` 用归一化串比对）。从散文句段截取，避开公式、上下标断行与 `ℓ` 之类文本层丢失的字符。
- **anchor**：指向中译注本源码切片 `源码/chunks/ch-aN-MM.tex` 的行号区间（`L起-L止`），括注写说明；须能机械解析。
- **section**：精确到小节（`§2.1`、`§5.3`、`附录 A.8`）；原文无小节号的，写篇内标题。

## theorems[]

```json
{
  "name": "定理 2.1",
  "kind": "theorem",
  "statement": "中文陈述；量词、方向、适用范围与原文一致",
  "proof": {"status": "sketch", "steps": [], "gap_note": "原文证明略，见 §4"},
  "source": "p.9；中文锚 ch-a1-01.tex:L120-L145"
}
```

- `kind` ∈ `theorem`/`proposition`/`lemma`/`corollary`/`conjecture`/`definition`/`remark`/`example`，与原文层级一致，不升不降。
- `proof.status` ∈ `complete`（原文完整证明）/`sketch`（骨架，必须带 `gap_note`）/`cited`（引用文献）/`none`（无证明）。
- 不编造定理号、页码、陈述内容；拿不准的写入 `gap_note` 或 `provenance_note`。

## 校验

```bash
python tools/card_spec_check.py --set sy02-31 --strict
python datasets/sy02-31/tools/gen_index.py --check
```

新卡或返工必须 `--strict` 且 hard=0、legacy=0；`index.jsonl` 与卡片一致。

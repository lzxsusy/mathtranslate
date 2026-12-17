# W06 数据包 · `papers/WIT-2006-BEIJING-LANGLANDS/data/`

Witten, *Gauge Theory and Geometric Langlands*, **Strings 2006, Beijing**（48 页幻灯片 PDF）
的版式标注中英对读语料。本目录是发布用派生数据；人工编辑的暂存稿在
`../工程文件/work/{blocks,annotations}/`，最终由 `../tools/build_corpus.py` 合并到这里。

## 文件

| 文件 | 行/条 | 说明 |
|---|---:|---|
| `w06_blocks.jsonl` | 见 `stats.json` | **主表**：逐语义块的英文归一化转写、中译、原版式样式、批注反链 |
| `w06_annotations.jsonl` | 见 `stats.json` | 批注：编号、页/块锚点、类别、标题、正文、依据、置信度 |
| `w06_slides.jsonl` | 48 | 按页聚合：原文/中译拼接、块表、批注表、原版式计量 |
| `w06_blocks.tsv` / `w06_annotations.tsv` | 同上 | 与 JSONL 等价的表格视图（便于 Excel/TSV 查看） |
| `w06_glossary.tsv` | 65 | 英中术语对照、首现页与依据；主体取自仓内 SY02-37 GLOSSARY，新增 20 条 W06 冻结稿 |
| `stats.json` | — | 机器可读统计 |
| `MANIFEST.json` | — | 本目录生成物的字节数与 SHA-256 |

## `w06_blocks.jsonl` 字段

```json
{
  "block_id": "W06-S05-B01",
  "work_id": "WIT-2006-BEIJING-LANGLANDS",
  "slide": 5,
  "block": "01",
  "kind": "body",
  "style": {"color": "d71f00", "italic": false, "bold": false,
            "size_pt": 32.0, "align": "left", "flags": ["boxed"]},
  "en": "For one thing, Langlands introduced … ${}^{L}G$ …",
  "zh": "……",
  "annotation_ids": ["W06-N005"]
}
```

- `block_id` 稳定：`W06-S<底本页两位>-B<页内块两位>`；`slide` 是 **底本 PDF 页码 1–48**，不是书页码。
- `kind`：`title` / `byline` / `body` / `item` / `display_math` / `reference` / `caption` / `diagram`。
- `style.color`：原 PDF 文字色的 `#RRGGBB`（小写无 `#`），`mixed` 表示同块不可分多色。
  `style.size_pt`：原 PDF 磅值。`style.italic/bold/align` 来自字体、字符样式与行位置。
  `style.flags`：`boxed`、`image-math`、`duplicate`、`mixed-font`、`small-caption`、`dangling-rule`、`link-underline` 等。
- `en`：按页图核过的归一化原文；换行合并、多余空格归一，保留原拼写/大小写/语气；数学用 LaTeX `$…$`，
  图中文字只在 `kind=diagram` 的描述块中以方括号描述。
- `zh`：W06 中译；术语以 SY02-37（KW06 中译注本）GLOSSARY 为主。`en`/`zh` 均可在 XeLaTeX 中直接排印。
- `annotation_ids`：挂在该块的批注编号（由批注表反查写入）。

## `w06_annotations.jsonl` 字段

`id`（`W06-Nxxx`）、`slide`、`block`（`null` 表示整页级）、`anchor`（`W06-Snn` 或 `W06-Snn-Bmm`）、
`kind` ∈ {`排版`,`原文`,`术语`,`物理`,`数学`,`史实`,`关联`}、`title`、`text`、`basis`、`confidence` ∈ {high,medium,low}。

## 覆盖与回源

- 48/48 底本页都有 blocks；block 号逐页从 `01` 连续。
- 原 PDF 哈希、页图与逐 run 坐标见 `../工程文件/work/layout/source_meta.json`、`layout_runs.jsonl`；
  源 PDF、页图、嵌入位图本身**不入库**（L4）。
- 复现：`python tools/build_corpus.py` → `python tools/build_tex.py` →
  在 `源码/` 下 `xelatex main.tex` 三遍。详见工程根 `README.md`。

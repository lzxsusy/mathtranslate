# hit06 SCHEMA —— 本集字段口径

在 `04_playbook/23_资料卡制作规范_v1.md`（v1.0）之上，本集补充以下口径。两者冲突时以 playbook 为准，本文件只写「本集怎么填」。

## 1. 文件与 id

- 路径：`datasets/hit06/cards/concepts/<slug>.json`、`datasets/hit06/cards/derivations/<slug>.json`。
- `id`：概念卡 `hit06/concept/<slug>`，推导卡 `hit06/deriv/<slug>`；`<slug>` 与文件名一致，全小写、连字符分词。
- 命名偏好：优先用底本自己的术语（`spectral-curve`、`cameral-curve`、`fq-involution`），其次用「术语 + 限定」（`so-duality-theorem`、`g2-higgs-bundle-theorem`）。不用中文 slug。

## 2. 通用字段

| 字段 | 类型 | 本集填法 |
| --- | --- | --- |
| `id` | str | 见上，必填 |
| `type` | enum | 只用 `concept` 与 `derivation`（本集没有 correction/example/statement/remark/conjecture 卡） |
| `track` | str | 节号，如 `§2.1`；跨节推导写 `§6.2–6.3`。排序即按此字段的数值部分 |
| `title` | str | 中文短标题（≤20 字），专名保留原文（Prym、cameral、D₆） |
| `aliases` | list[str] | 英文原词 + 常见中文变体 + 关键记号，1–4 条 |
| `summary` | str | 2–3 句「电梯陈述」：这是什么、为什么重要、在本文哪里用 |
| `question` | str | 必须是真问题（读者会问的），不是标题改写 |
| `related` | list[str] | 2–4 条，均为本集已存在的完整 id；按语义相关，不按节机械连接 |
| `rights` | str | 一律 `rewritten` |
| `status` | str | 一律 `dev` |
| `provenance_note` | str | 一律为「底本 arXiv:math/0611524v1 … 引文为底本逐字英文，页码为底本页脚号」 |

## 3. 概念卡

| 字段 | 要求 |
| --- | --- |
| `definition.text` | 2–4 句，先给「是什么」，再给「依赖什么」，再给「在本文哪里出现」 |
| `definition.notation` | 一句话列出本文记号（`S`、`p`、`U`、`P(S,C)−` 等），分号分隔 |
| `key_points` | ≥3 条（本集实际 4 条），每条一句可独立读懂的话 |
| `formulas` | 2–3 条，`$...$` 包裹、`{`/`}` 配对、每条 ≤800 字符；用底本的编号约定（(14) 等写进 `text` 不写进公式） |
| `pitfalls` | ≥1 条（本集实际 1–2 条）。只写有依据的坑：正文脚注、上下文的限定、或公式直接对比 |

## 4. 推导卡

| 字段 | 要求 |
| --- | --- |
| `goal` | 一句话：要证/要算出什么 |
| `setup` | 列出全部记号与假设（覆盖次数、亏格、丛的秩、页上的编号） |
| `steps` | ≥2 步（本集实际 4–5 步），每步 `{no, text, why}`：`text` 是「做了什么」，`why` 是「为什么必须这样」——`why` 不是 `text` 的复述 |
| `result` | 结论句 + 关键公式，与正文编号对应 |
| `gaps` | **必填且非空**：底本没证的部分、引用的外部结果、一般性假设。本集每张推导卡都写了具体的 gap，不写「无」 |

## 5. sources

```json
{
  "section": "§2.1",
  "pages": [3],
  "quote": "On the spectral curve S we have an exact sequence (see [4])",
  "anchor": "08_source_code/SY02-92_G2谱曲线与Langlands对偶（Hitchin）/源码/chunks/ch-2.tex:L15-L19",
  "page_note": "页脚印刷页 3（= PDF 第 3 页，偏移 0）",
  "quote_note": "§2.1 正合列 (1) 与 U 的构造"
}
```

- `pages`：整数列表，取值 1–33，**是底本页脚号**（本集偏移 0，与 PDF 页号相同）。不用 `pages_zh/pages_en/pdf_pages`。
- `quote`：12–200 字符的**逐字**英文，来自该页；允许 OCR 的软连字符与断词原样（如 `K¨ahler`、`qq∨of`），因为校验按「空白归一化后的子串」比对。不翻译、不删节、不补字。
- `anchor`：`<相对路径>/源码/chunks/<chunk>.tex:L<起>-L<止>`，必须落在该页 `\ysrc{}` 页界内。页界跨文件时（第 2、5、14 页）锚可以落在相邻 chunk，`check_quotes.py` 已按页界处理。
- 每卡恰好 1 条 `sources`（本集写法）；`section` 与卡的 `track` 一致。

## 6. 索引与页表

- `index.jsonl`：每行 `{id,type,track,title,summary,pages,aliases}`，按 `(track, type, id)` 排序，行数 = 卡数 = 30。由 `tools/gen_index.py` 生成，不手改。
- `MAP.md`：「按印刷页」表（页 → 卡）+「按节」表（节 → 卡），由 `tools/gen_map.py` 从 `index.jsonl` 生成，不手改。
- `terms.tsv`：三列 `英文\t中文\t说明`，与译注本正文《术语表》同一份内容（136 条），供检索与一致性检查。

## 7. 校验命令

```bash
python tools/card_spec_check.py --set hit06 --strict
python datasets/hit06/tools/check_quotes.py --pdf-text "08_source_code/SY02-92_G2谱曲线与Langlands对偶（Hitchin）/工程文件/work/底本_full.txt"
python datasets/hit06/tools/gen_index.py --check
python datasets/hit06/tools/gen_map.py --check
```

四项都应返回 0。`card_spec_check --strict` 下 `no_provenance`、`no_aliases`、`source_no_quote`、`source_no_anchor` 等 warn 不计 hard，但本集全部填齐，warn 也是 0。

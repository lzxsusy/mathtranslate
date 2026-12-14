# sy02148 卡片字段与校验口径

字段规范沿用 `04_playbook/23_资料卡制作规范_v1.md`；本节只记本集特有的差异与校验命令。

## 通用字段

| 字段 | 必填 | 说明 |
| --- | --- | --- |
| `id` | 是 | `sy02148/<type>/<slug>`；`type ∈ {concept, theorem, derivation, correction}`，与 `datasets/` 子目录名一致 |
| `type` | 是 | 同上 |
| `track` | 是 | 四轨：`A 陈述（§1–§3）`、`B 机器（§4–§7）`、`C 收口（§8–§9）`、`D 延伸（§10–§12）`；可细到 `§4.3` |
| `title` | 是 | 中文短标题，不带句号 |
| `aliases` | 建议 | 英文名、原文编号（如 `Prop 7.4`）、常见别译 |
| `summary` | 是 | 1–3 句：是什么 + 为什么重要 |
| `question` | 是 | 这张卡回答的具体问题，能独立读懂 |
| `sources` | 是 | 见下；至少 1 条 |
| `related` | 是 | 其它卡 `id`，不得断链；0–8 条 |
| `rights` | 是 | 本集统一 `rewritten` |
| `status` | 是 | 本集统一 `dev`（机检通过、未经人工复核） |
| `provenance_note` | 建议 | 本卡相对底本的加工（重写/合并/补注/纠错） |
| `verification` | 建议 | `{status, checked_on, checks[]}`；checks 每条 `{entry, asserts, verdict}` |

## sources

```json
{"book": "Vincent Lafforgue, Shtukas for reductive groups and Langlands correspondence for function fields, arXiv:1803.03791v1 (31 pp.)",
 "section": "Def 7.3（原文 p14）",
 "pages": [14],
 "quote": "逐字英文引文（来自 source_en.tex）",
 "anchor": "源码/chunks/ch05.tex:L32-L40"}
```

- `quote` 必须是 `工程文件/work/source_en.tex` 的逐字子串；核验时先做连字归一（ﬁ ﬂ ﬀ ﬃ ﬄ）、NFKC、折叠空白。引文含公式时只截公式之外的文字，避免 LaTeX 命令差异。
- `anchor` 必须落在 `源码/chunks/<chNN>.tex` 的合法行号内（`qa_quote_check.py` 校验）。
- `pages` 只填 1–31 的 PDF 页；不用印刷页（本书 PDF 页 = 印刷页）。

## 各类型附加字段

- `concept`：`definition.text`（自足定义）、`definition.notation`（记号，可为空串）、`key_points`（≥3 条，可独立核验）、`formulas`（推荐）、`pitfalls`（≥1 条真实易错点）。
- `theorem`：`theorems[]`，每项 `{name, kind, source, statement, proof:{status, steps[], gap_note}}`；`kind ∈ {定理, 命题, 引理, 推论, 注, 定义}`；`proof.status ∈ {complete, sketch, cited, none}`，`sketch` 必须有 `gap_note`。
- `derivation`：`goal, setup, steps[{no,text,why}], result, gaps[], pitfalls[]`；每步 `why` 写引理名或条件。
- `correction`：`location, original, corrected, why, note`；`original` / `corrected` 必须能 grep 到底本或译文。

## 校验

```bash
# 引文与锚点
python 08_source_code/SY02-147_约化群的Shtukas与函数域Langlands对应/工程文件/work/qa_quote_check.py --write
# 卡片规范（仓库工具）
python tools/card_spec_check.py --set sy02148
# 索引重建
python - <<'PY'
import glob, json
rows=[]
for p in sorted(glob.glob('datasets/sy02148/cards/**/*.json', recursive=True)):
    d=json.load(open(p,encoding='utf-8'))
    rows.append({k:d[k] for k in ('id','type','track','title','summary','status')}
                | {'pages':[s.get('pages',[None])[0] for s in d.get('sources',[])],
                   'aliases':d.get('aliases',[]), 'path':p.replace('\\','/')})
open('datasets/sy02148/index.jsonl','w',encoding='utf-8').write("\n".join(json.dumps(r,ensure_ascii=False) for r in rows)+"\n")
print(len(rows),'rows')
PY
```

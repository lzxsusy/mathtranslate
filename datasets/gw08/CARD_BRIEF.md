# gw08 资料卡写作说明（worker 用）

本集 `datasets/gw08/` 是 Gaiotto–Witten 2008（arXiv:0804.2902，J. Stat. Phys. 135 (2009) 789）的**系统资料卡**，与旧流水线 `datasets/ggl21/`（13 卡）并存、互不覆盖。本集共 **64 张**：51 张 concept + 13 张 derivation，清单与页码见 `datasets/gw08/_plan.tsv`（列：id / type / track / pages / chunk）。**你只写分配给你的那些 id，不要新增、不要改名。**

## 1. 文件与命名

- concept 卡：`datasets/gw08/cards/concepts/<slug>.json`
- derivation 卡：`datasets/gw08/cards/derivations/<slug>.json`
- 文件名 = id 末段（小写 kebab-case），必须一致。
- UTF-8，2 空格缩进，`ensure_ascii=False`（中文直接写，不转 \u），单卡 ≤ 12 KB。

## 2. 页码口径（最容易错）

- `pages` = **印刷页**（论文页脚号码），`pdf_pages` = pages + 1（底本 PDF 第 1 页是 arXiv 封面）。
- 每个 source 必须写 `"page_note": "底本 PDF 页 = 印刷页 + 1"`。
- 英文页文本：`C:/Users/admin/Downloads/gw08_work/pages/pNNN.txt`，**NNN = 印刷页三位数**（p003 … p088）。
- 中文译文：`08_source_code/SY02-54_超对称边界条件（Gaiotto–Witten）/源码/chunks/ch-aN-MM.tex`。

## 3. 通用字段

```json
{
  "id": "gw08/concept/<slug>",
  "type": "concept",
  "track": "§2.1",
  "title": "中文标题（可带 $公式$）",
  "aliases": ["英文原词", "$符号$"],
  "summary": "≤3 句，讲清是什么、为什么重要、在哪出现。",
  "question": "这张卡回答的那个具体问题（一句疑问句）。",
  "definition": {"text": "定义正文，含编号（如「定义见原文 §2.1」），可用 $公式$。", "notation": "记号说明：$\\X$、$\\Y$、$B_0$ 等各自指什么。"},
  "key_points": ["3–7 条，每条 1–3 句，必须具体（含式号/页/结论），不许空话。"],
  "formulas": ["$...$ 或 $$...$$，只放本卡核心式，2–6 条"],
  "theorems": [{"kind": "theorem|proposition|lemma|claim", "name": "原文称呼或你起的短名", "statement": "陈述（中文，可带公式）", "proof": {"status": "complete|sketch|cited|none", "steps": [{"no": 1, "text": "一步", "why": "为什么这一步成立"}], "gap_note": "status=sketch 时必填：缺什么"}, "source": "原文式号或节号，如 (2.13) 或 §3.4.1"}],
  "pitfalls": ["≥1 条：最容易误解/算错/张冠李戴的点。"],
  "sources": [{"book": "D. Gaiotto, E. Witten, Supersymmetric Boundary Conditions in N=4 Super Yang-Mills Theory, arXiv:0804.2902v2 (2008); J. Stat. Phys. 135 (2009) 789", "section": "§2.1", "pages": [8], "pdf_pages": [9], "page_note": "底本 PDF 页 = 印刷页 + 1", "quote": "逐字英文 12–200 字符", "anchor": "08_source_code/SY02-54_超对称边界条件（Gaiotto–Witten）/源码/chunks/ch-a2-01.tex:L120-L127"}],
  "related": ["gw08/concept/...", "gw08/deriv/..."],
  "rights": "rewritten",
  "status": "dev",
  "provenance_note": "本卡由阶段2 系统整理，依据底本印刷页 X–Y 与中译 chunk；与 ggl21 旧卡的关系（如有）。"
}
```

### concept 卡额外必填
- `definition.text`、`definition.notation`、`key_points`（≥3）、`formulas`、`theorems`、`pitfalls`（≥1）。
- `theorems` 可以是空数组 `[]`（纯定义型概念），但若有原文定理/命题/关键断言，必须至少 1 条。

### derivation 卡必填（替代 definition/key_points）
```json
{
  "id": "gw08/deriv/<slug>", "type": "derivation", "track": "§3.1",
  "title": "...", "aliases": ["..."],
  "summary": "≤3 句：要证什么、用什么、结论是什么。",
  "question": "为什么需要这个推导？",
  "goal": "一句话目标（要得到哪个式子/哪个结论）。",
  "setup": "起点：假设、已知方程、边界条件。",
  "steps": [{"no": 1, "text": "推导步骤（可带公式）", "why": "依据：用了哪个方程/恒等式/原文式号"}],
  "result": "终点结论，与原文式号对应。",
  "gaps": ["未补全的细节或需外部引用处；没有就写「无」，但数组不能空。"],
  "formulas": ["..."], "theorems": [],
  "pitfalls": ["≥1"],
  "sources": ["..."], "related": ["..."],
  "rights": "rewritten", "status": "dev", "provenance_note": "..."
}
```

## 4. 每条 source 的三件套（缺一即 warn，strict 下不允许）

1. `quote`：从该印刷页英文文本里**逐字复制**一句话，12–200 字符。跨行断词要拼回去（`exam-` + 换行 + `ple` → `example`），不要自己改写、不要含公式碎片（文本层公式是乱的）。挑能支撑本卡论点的句子。
2. `pages` 与 `pdf_pages`：印刷页 X → PDF 页 X+1，配 `page_note`。
3. `anchor`：指向中译 chunk 里**对应段落**的行号区间，格式
   `08_source_code/SY02-54_超对称边界条件（Gaiotto–Witten）/源码/chunks/ch-a2-01.tex:L120-L127`。
   用 grep 工具在 chunk 里搜中文关键词拿行号（例如搜「矩映射」）；区间 3–15 行，必须落在该页 `\ysrc{N}` 与下一个 `\ysrc{N+1}` 之间。

自检命令（在仓库根目录）：
```
python datasets/gw08/tools/check_quotes.py
python tools/card_spec_check.py --set gw08 --strict
```
前者逐条验证 quote 是否真在该页文本里；后者管结构与枚举。

## 5. 关系与边界

- `related` 只连**本集真实存在**的 id（2–4 条为宜，上限 8）；不要连 ggl21 或 sy02-31 的 id。
- `rights` 一律 `"rewritten"`；`status` 一律 `"dev"`。
- 不要写「本文」「作者认为」式空话；每条 key_point 要有式号、页或具体结论。
- 中文术语以 `08_source_code/SY02-54_.../工程文件/work/glossary.tsv` 为准（超对称边界条件、半 BPS、矩映射、超凯勒商、Nahm 方程、Slodowy 切片、幂零轨道、域壁……）；英文术语首次出现可两侧留半角空格。
- 公式里的 LaTeX 用 `$...$`；避免 `\\` 换行与 align 环境（单卡 JSON 里保持简单），矩阵用 `\begin{pmatrix}...\end{pmatrix}`。
- 不许把原文整段英文抄进 summary/key_points；quote 字段除外。

## 6. 写完自检（必须做）

1. `python -c "import json;json.load(open(路径,encoding='utf-8'))"` 能解析（Windows 控制台会乱码，别用 print 判断内容）。
2. 卡片 id 与文件名一致、`related` 指向的 id 在本集存在。
3. `check_quotes.py` 对你的卡不报 NO-HIT。
4. `card_spec_check.py --set gw08 --strict` 对你的卡零 hard、零 warn（别人还没写完的卡报错不用管）。
5. 回报：写了哪些 id、各几张、quote 校验是否通过、存疑点。

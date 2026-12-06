# SY02-55 资料卡作业单（CARD_WORKER）

你在为 Gaitsgory《Outline of the proof of the geometric Langlands conjecture for GL(2)》（arXiv:1302.2506v3，95 页）的中译注本制作**机器可读资料卡**。

## 0. 位置

```
ROOT   = C:/Users/admin/Desktop/数译发布/wt_sy0255/08_source_code/SY02-55_几何Langlands猜想GL2证明纲要
数据集 = C:/Users/admin/Desktop/数译发布/wt_sy0255/datasets/sy0255
卡片   = 数据集/cards/<type>/<slug>.json      （type ∈ concept/derivation/correction）
规范   = 数据集/SCHEMA.md（先通读）
英文原文 = ROOT/工程文件/work/src/sNN.tex      （冻结，只读）
底本页文本 = ROOT/工程文件/work/src/pdfpage/pNNN.txt   （quote 必须从这里逐字取）
底本页面图 = ROOT/工程文件/work/pages/pNNN.png
译稿   = ROOT/源码/chunks/sNN.tex              （anchor 指向这里）
```

## 1. 每张卡的要求（与 `tools/card_spec_check.py --strict` 对齐）

- `id` = `sy0255/<type>/<slug>`，与文件路径一致；slug 用英文小写连字符。
- `track` = `§N 节名`（如 `§3 陈述`）。
- `title` 中文 ≤20 字；`aliases` 至少 1 条（英文原词/通行异名）。
- `summary` ≤160 字，只写原文有的内容，不引申。
- `question` 一句话。
- `definition.text`（概念卡）中文定义或刻画，可含 LaTeX，`$` 成对。
- `key_points` **3–6 条**，每条一个可核事实。
- `related` ≥1 条，**只能引用**：①你自己这批造的 id；②作业单里给的中心卡 id。不得引用别的译员批次里未保证存在的卡。
- `sources` ≥1 条，字段：`book`（固定写底本）、`section`（`§N …（原文 pXX）`）、`pages`/`pdf_pages`（**整数列表**，PDF 页序）、`quote`（英文原文逐字，≤300 字符，从 `pdfpage/pNNN.txt` 复制后去掉行末连字符、压缩空白）、`anchor`（`08_source_code/SY02-55_…/源码/chunks/sNN.tex:L起-L止`，指向译稿中含该句的段落，行号必须真实存在）。
- `rights` = `rewritten`；`status` = `reviewed`（quote 逐字核过 + 至少一条外核）或 `draft`（拿不准就 draft，别虚报）。
- `verification`：`{status:"checked", checked_on:"2026-12-06", checks:[≥3 条]}`
  - 第 1 条 E1：`{"entry":"底本 PDF 第 N 页","url":"https://arxiv.org/pdf/1302.2506v3#page=N","asserts":"p.N 逐字含 quote 所述…","verdict":"supports"}`
  - 第 2 条 E1：底本 TeX 源码 `https://arxiv.org/e-print/1302.2506`，asserts 写“源码第 X 行附近为…”。
  - 第 3 条 E2：文中引用的原始论文/nLab/Stacks（如 Arinkin–Gaitsgory 1201.6343、Frenkel–Gaitsgory–Vilonen、nLab `geometric Langlands correspondence`），`verdict` 如实写 `supports`/`partial`。
- 含编号结果的卡要写 `theorems[]`：`name` 照原文编号（「定理 3.1.2」「拟定理 6.7.2」），`kind` 不升不降，`statement` 中文，`proof.status` ∈ complete/sketch/cited/none，`sketch` 必填 `gap_note`，`source` 写页码与节。
- `provenance_note`：写 quote 来源与核对方式（一句话）。
- 单卡 ≤12KB。

## 2. quote 与 anchor 的取法

1. 打开对应 `pdfpage/pNNN.txt`，找到能支撑这张卡的那一句，原样复制（PDF 文本层会把公式压平，遇到公式就换一句不含公式的）。
2. 到 `源码/chunks/sNN.tex` 找对应的中文译文段落（grep 关键词），记下起止行号。译文行号会随终校微调，锚点以交卡时为准即可。
3. anchor 的文件段按仓库相对路径写：`08_source_code/SY02-55_几何Langlands猜想GL2证明纲要/源码/chunks/sNN.tex:L12-L18`。

## 3. 自检

```bash
cd C:/Users/admin/Desktop/数译发布/wt_sy0255
python tools/card_spec_check.py --set sy0255        # 只看自己文件里的 [hard]
python datasets/sy0255/tools/gen_index.py --check   # 别人没写完前会报不一致，忽略；自己卡不能有 hard
```
（`--strict` 汇总由总执行最后跑，你只要保证没有 `[hard]`；`related` 指向不存在的 id 是 hard，务必只引用本批或中心卡。）

## 4. 汇报

最终回复一段简报：卡片数（分 type）、覆盖节与页、`--set sy0255` 里自己文件的 hard 数、known gaps、报告/清单路径。不要在回复里贴卡片全文。

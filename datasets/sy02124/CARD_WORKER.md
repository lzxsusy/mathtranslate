# sy02124 资料卡作业书

工程：`08_source_code/SY02-124_几何Langlands笔记DG范畴/`（底本 Gaitsgory《Generalities on DG Categories》，2012，17 页，6 节）
卡片目录：`datasets/sy02124/cards/{concept,theorem,derivation,correction}/`

## 一、硬规矩

1. **每张卡一个 JSON 文件**，文件名 = `id` 最后一段。`id` 前缀必须是 `sy02124/<目录名>/`。
2. 字段是「两套并集」：`card_spec_check.py` 要求的那套（`type/track/...`）+ 施工单要求的那套（`kind/set/work_id/statement_zh/statement_en/proof_status/quality/relations`）。两套都必须写。
3. 十项通用字段必填：`id/type/track/title/rights/status`（检查器硬要求）与 `kind/set/work_id/statement_zh/statement_en/proof_status/quality`。
4. `rights` 只能是 `rewritten`；`status` 只能是 `draft`（复核后由主执行改 `reviewed`）。
5. `sources` 每项必填：`unit_id`（`LG-SY02-124-<类型字母>-<四位序号>`）、`book`（`SY02-124`）、`section`（如 `2.1 对偶数据`）、`pages`（整数列表，底本 PDF 页序 1–17）、`pdf_pages`（与 pages 相同）、`quote`（**英文原文逐字，≤300 字符**，从 `工程文件/work/src/pdfpage/pNN.txt` 复制，可去行末连字符与多余空白）、`anchor`（`08_source_code/SY02-124_几何Langlands笔记DG范畴/源码/chunks/sNN.tex:L起-L止`，行号必须真实覆盖对应译文）。
6. `related`：3–6 条，全部必须是本清单里真实存在的 id（不许指向清单外的 id）。
7. `aliases`、`provenance_note`、`verification` 必填（`verification.status=checked`、`checked_on=2026-12-07`、`checks` 至少 2 条，含 E1 底本页 + E2 外部链接或同页交叉核对）。
8. 卡内不得出现旧译「概式/单幂等/硬性/霍赫希尔德/操作子」。术语照 `工程文件/work/glossary.tsv`。
9. 单卡 ≤12 KB；不许出现中文全角空格以外的控制字符。
10. 写完自检：`python tools/card_spec_check.py --set sy02124 --strict`（在仓库根运行），必须 0 hard / 0 warn。

## 二、分类型必填

- `concept`（概念/定义）：`summary`、`question`、`definition.text`、`key_points`（3–6 条）、`related`、`sources`。
- `theorem` 目录里的卡，`type` 仍写 `concept`，但必须带 `kind`（`lemma`/`proposition`/`corollary`/`theorem`/`question`）与：
  - `theorem_statement`：逐条复述原文编码（编号 + 原文类型 + 陈述）；
  - `theorems`：`[{name, kind, statement, proof: {status, steps, gap_note}, source}]`，`proof.status` 取 `complete/sketch/cited/none`，`sketch` 必须写 `gap_note`；
  - `proof_status`（顶层）：`complete`/`sketch`/`cited`/`none`；
  - `key_points`（≥3）、`definition` 可省略。
- `derivation`（推导/证明）：`summary`、`question`、`goal`、`setup`、`steps`（≥2 步，带公式）、`result`、`gaps`、`sources`、`related`。
- `correction`（勘误）：`summary`、`question`、`location`（页 + 行）、`original`、`corrected`、`why`（判断依据）、`note`、`sources`、`related`。

## 三、编号与锚点

- 底本条目编号 = 小节号.序号（如 `2.1.6`），卡片 `theorem_statement.编号` 照抄，不许自创。
- `anchor` 行号：用 `grep -n`（或读文件时看行号）定位译文；范围覆盖该条目从 `\begin{...}` 到 `\end{...}`。

## 四、unit_id 编号规则

- 概念卡 `LG-SY02-124-D-xxxx`（D=definition）
- 定理卡 `LG-SY02-124-T-xxxx`（T=theorem）
- 推导卡 `LG-SY02-124-P-xxxx`（P=proof）
- 勘误卡 `LG-SY02-124-E-xxxx`（E=errata）
- xxxx 按本节内出现顺序 0001 起。

## 五、本集全部 id（related 只能指向这些）

见 `datasets/sy02124/ID_MANIFEST.md`（由主执行维护，写完不回改）。

## 六、示例

见 `datasets/sy02124/cards/concept/dualizable-category.json`（已是正式卡，可仿写字段结构与文风；`title` ≤20 字，`summary` ≤160 字，`statement_zh` 用中文陈述与译稿一致，数学符号保留 TeX）。

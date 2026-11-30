# hms_lnp757 卡片规范（SCHEMA）

本数据集是 **Springer Lecture Notes in Physics 757 (2009)《Homological Mirror Symmetry: New Developments and Perspectives》**（eds. A. Kapustin, M. Kreuzer, K.-G. Schlesinger；ESI Vienna 2006 workshop）的中文概念卡。

一卡一 JSON，UTF-8，缩进 2 空格，放在 `cards/<track 小写>/<slug>.json`。

## 0. 底本

- `book` 字段统一为：
  `A. Kapustin, M. Kreuzer, K.-G. Schlesinger (eds.), Homological Mirror Symmetry: New Developments and Perspectives, Lecture Notes in Physics 757, Springer, 2009, 281 pp.`
- 页码一律用**原书 PDF 页号**（= 印刷页码 + 8；PDF 第 257 页是 Sharpe 一文首页）。^[原书影印 PDF 与 `text` 的页锚点都以 PDF 页号为准，便于回查。]
- `anchor` 形如 `LNP 757, p.167, §2.1`。

## 1. 标识

- `id`：`hms/<type>/<slug>`，slug 小写字母、数字、连字符。
- `type`：`concept` / `theorem` / `example` / `term`。
- `track`：
  - `M` HMS 陈述、A/B 模型与镜像对应
  - `F` Fukaya 范畴、A∞ 代数/范畴、Floer 理论
  - `D` 导出范畴、相干层、非交换几何、叠
  - `P` 物理背景（D-膜、拓扑弦、规范理论、重整化群、离散挠）
  - `X` 例子与计算（五次三维体、环面 CY、轨形、K3 等）
- `title`：中文短标题，可夹数学记号。
- `aliases`：≥1 个别名（英文名或记号）。
- `summary`：≤120 字。
- `question`：本卡要回答的问题，全角 `？` 结尾。

## 2. 正文

- `definition.text` / `definition.notation`：定义与记号，行内公式用 `$...$`。
- `key_points`：≥3 条，每条一个独立事实或机制。
- `formulas`：≥1 条 LaTeX（JSON 中 `\\` 转义）。
- `theorems`：可为空数组；有条目时含 `name`/`statement`/`source`/`proof.status`（`complete`/`sketch`）/`proof.steps`/`proof.gap_note`。
- `pitfalls`：≥1 条（易错点、常见误读、记号陷阱）。
- `related`：≥2 个库内已有 `id`（先建核心卡，再让边缘卡指过去；不得指向自身）。
- `sources`：≥1 条：
  - `book`（见上）
  - `chapter`：如 `Ch. 6 (Kontsevich–Soibelman)`
  - `section`：如 `§2.3`
  - `pages` / `pdf_pages`：等长整数数组
  - `anchor`

## 3. 权利与状态

- `rights`：固定 `rewritten`。中文重写，单处引文 ≤60 字并注页码；**不貼长段原文**。
- `status`：`draft` / `reviewed` / `published`；本数据集首轮一律 `reviewed`。
- `verification.status`：`source-only`（首轮全部如此）/ `external-confirmed` / `rejected`。
- `verification.checked_on`：`YYYY-MM-DD`。
- `verification.checks`：≥1 条，含 `source`/`entry`/`url`/`asserts`/`verdict`。

## 4. 质量闸门

`tools/lint_hms.py` 检查：必填字段、id 前缀与 track 枚举、summary 长度（warn）、`question` 全角问号、`key_points`≥3、`formulas`≥1、`pitfalls`≥1、`related` 可解析且非自身、`sources.pages` 与 `pdf_pages` 等长、`status=published` 的 verification。退出码 0 才允许入库。

## 5. 生产流程

```bash
python tools/lint_hms.py        # 0 error
python tools/build_index.py     # 生成 index.jsonl
```

## 6. 版权

原书由 Springer 持有版权。本数据集只收**中文重写的摘要**与 ≤60 字的短引，不含译文长段；仓库不对外发布译文。

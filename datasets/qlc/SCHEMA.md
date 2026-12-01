# 量子朗兰兹对应 资料卡规范（qlc SCHEMA v1）

一卡一 JSON，UTF-8，缩进 2，`ensure_ascii=False`。本规范沿用 [`../glc/SCHEMA.md`](../glc/SCHEMA.md) v1 的字段与写作规则，
按本篇底本（一篇 11 页的未刊笔记）的实际情况裁剪：`type` 使用 `concept`（概念/构造卡）、`conjecture`（猜想卡）、
`correction`（校勘卡）三种；不设 `example`。

**最重要的两条底线（与 `04_playbook` 的「不投毒」要求一致）**：

1. 卡里出现的每一条**逐字引文**必须能在底本 PDF 文本层里原样命中（去空白后逐字比对），并且标出的页码就是它所在的页。
2. 底本没有的东西——arXiv 编号、出版状态、卷期、作者单位、原文没写的证明——**一律不补**。宁可留白，不许编造。

## 1. 概念卡 `concept` 必填字段

| 字段 | 类型 | 约束 |
| --- | --- | --- |
| `id` | string | `qlc/concept/<slug>`，slug 小写连字符，末段 = 文件名 |
| `type` | string | `"concept"` |
| `track` | string | 见 §4 的轨道表 |
| `title` | string | 中文标题，可含公式 |
| `aliases` | string[] | ≥1，含英文名与常见译名 |
| `summary` | string | 一句话说清「是什么 / 为什么重要」，≤120 汉字 |
| `question` | string | 以问号结尾：这张卡回答什么问题 |
| `definition.text` | string | 正文（定义 + 必要的来龙去脉）；数学用 `$...$` |
| `definition.notation` | string | 记号说明（与译本 `work/术语表.tsv` 一致） |
| `key_points` | string[] | ≥3，每条一个独立断言 |
| `formulas` | string[] | 关键公式，字符串数组 |
| `theorems` | object[] | 该卡涉及的定理/命题，结构见 §2；没有则 `[]` |
| `pitfalls` | string[] | ≥1，常见误解 |
| `related` | string[] | 指向本集其他 `id`（`--all` 校验时必须是已存在的 id） |
| `sources` | object[] | ≥1，见 §3 |
| `rights` | string | 本集一律 `"rewritten"`（改写自 Gaitsgory 笔记，不带原文正文） |
| `status` | string | `draft` / `dev` / `reviewed` / `published` |
| `verification` | object | 见 §5 |

## 2. 猜想卡 `conjecture` 与定理块

`conjecture` 卡：字段同概念卡，但 `definition.text` 写「猜想的确切陈述 + 它在原文中的位置与语境」，
`key_points` 至少有一条说明**它是猜想不是定理**（以及原文是否给出了特殊情形的已知结果）。

`theorems[]` 每项：`name`、`statement`、`proof{status, steps[], gap_note}`、`source`。
- `proof.status ∈ {complete, sketch, cited, none}`。本底本几乎不给证明，所以多用 `cited`
  （「原文只引用 [FG1] 等文献」）或 `none`；用 `sketch` 时必须写 `gap_note` 说明缺什么。
- `steps[]` 每条 `{no, text, why}`。

## 3. `sources[]`

| 字段 | 约束 |
| --- | --- |
| `book` | 文献名，本集统一写 `D. Gaitsgory, Quantum Langlands Correspondence（未刊笔记，2007-11-13，11 页）` |
| `section` | 节号或条目号，如 `§3.4（p.4）`；不得为空 |
| `pages` | **整数列表**，底本印刷页（= PDF 页，1–11） |
| `pdf_pages` | 整数列表；本集与 `pages` 相同 |
| `page_note` | `pages` 与 `pdf_pages` 不一致、或引文跨页时必填 |
| `quote` | **逐字**原文（英文，保留原 PDF 文本层的空格与连字符写法；连字 ﬁ/ﬂ 已展开为 fi/fl） |
| `anchor` | `src:p<页码>`，对应译本页边的页锚 |

引文只取一句到三句，够支撑卡内断言即可；长引文请拆成多条 `sources`。

## 4. 轨道（track）

| track | 主题 | 本集内容 |
| --- | --- | --- |
| A | 水平与范畴框架（§1） | 水平 $c$ 与对偶水平 $1/c$、被圈群作用的范畴、$\mathrm{Whit}$ 函子 |
| B | 手性范畴与局部对应（§2–§3） | 手性范畴、$\mathrm{KL}^c_G$、猜想 3.2/3.4、$M^{c,-1/c}_{G\to\check G}$ |
| C | 整体对应（§4–§6） | 猜想 4.2/4.5、分歧的 4.7 与 (12)(13)、$c=0/\infty$ 的 6.2/6.4 |
| D | 校勘 | 底本排印脱落与可疑处 |

## 5. `verification`

```json
"verification": {
  "status": "source-only",
  "checked_on": "2026-12-01",
  "checks": [
    {"source": "底本 PDF 文本层（p.4 §3.4）", "asserts": "两条刻画性质的原句", "verdict": "match"}
  ]
}
```

- `source-only`：只保证「与底本逐句一致 + 引文可机器命中页码」。**本集目前全部是这一档**：
  这是一篇未刊笔记，没有 nLab / Stacks 条目能给这些猜想做外部背书，不得声称「外部已核」。
- `external-confirmed`：至少要有一条公开页面逐字支持卡内全部数学断言，并写清「哪句支持哪条」。目前没有。
- `rejected`：与权威陈述冲突，不得入库。

## 6. 校验

```bash
python tools/card_spec_check.py --set qlc          # 硬错误 → 退出码 1
cd datasets/qlc && python tools/build_index.py     # 重建 index.jsonl
```

`card_spec_check.py` 检查：必填字段、id 前缀与文件名一致、枚举值、`key_points` 下限、
`sources[].pages` 为整数列表、`quote` 存在性、`related` 可解析、单卡体积。
本集另加一道人工闸门：**每条 `quote` 都用脚本在底本文本层里逐字命中并核对页码**（见 `README.md` 的「质量闸门」）。

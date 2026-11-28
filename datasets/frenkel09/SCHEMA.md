# 资料卡 JSON 规范（frenkel09）

本集沿用 `04_playbook/23_资料卡制作规范_v1.md`，不另立一套字段；只把“每篇一底本”的写法固定下来：

- 一卡一个 JSON，UTF-8，缩进 2 空格，`ensure_ascii=False`。
- 路径：`datasets/frenkel09/cards/<type>/<slug>.json`；文件名 = id 最后一段。
- id 前缀：`frenkel09/`；类型短名：`concept` / `deriv` / `correction` / `example` / `statement` / `remark` / `conjecture`。
- 概念卡必填：`summary`（≤120 汉字）、`question`、`definition.text`、`key_points`（≥3）、`related`（非空，完整 id）、`sources`（≥1）。
- `sources`：`text` 固定为 `F09`；`book` 写底本英文题名；`section` 必填；`pages` 为整数列表；`pdf_pages` 同页；`anchor` 用 `F09 p.12 eq (4.1)` 形式；`quote` 为逐字短引（≤120 字符）。
- `related`：同集完整 id，`--set frenkel09 --strict` 只解析本集 id；跨集阅读入口放 `see_also`（不计入 hard 校验）。
- `rights = "rewritten"`；`status` 取 `draft` / `dev` / `reviewed` / `published`。本集首卡为 `dev`，不冒充 `reviewed`。
- `theorems[].proof.status` 取 `complete` / `sketch` / `cited` / `none`；`sketch` 必须带 `gap_note`。
- 公式只用 MathJax 标准宏；避免仓库自定义宏（如 `\BunG`、`\LG`）。

## 轨道

| 轨 | 名称 | 本集用途 |
|---|---|---|
| A | 四维物理与对偶 | S-对偶、扭化、边界条件 |
| B | 扭化与拓扑 | 第三种扭化、$t\in\mathbb P^1$ |
| C | 曲线与模空间 | Hitchin 模空间、$Y({}^LG)$ |
| D | 二维膜与算子 | $A/B$-膜、Wilson/$'t$ Hooft 线 |
| E | Langlands 与翻译器 | 三角、Hecke 特征层、Arthur $\mathrm{SL}_2$ |
| O | 总览 | 首卡放 E，必要时另建 O 卡 |

## 验收

```bash
python tools/card_spec_check.py --set frenkel09 --strict
```

hard = 0、legacy = 0；`related` 必须指向已存在的完整 id。

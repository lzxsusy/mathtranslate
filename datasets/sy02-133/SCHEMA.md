# sy02-133 · 卡片字段规范

本集遵循 `04_playbook/23_资料卡制作规范_v1.md`（v1.0）与仓库根 `tools/card_spec_check.py --strict`；本文件只写本集补充口径。

## 底本与集内结构

- 底本：Xinwen Zhu, *Coherent sheaves on the stack of Langlands parameters*, arXiv:2008.02998（83 页）。
- 中译注本：`08_source_code/SY02-133_参数叠上的凝聚层（Xinwen Zhu）/`（85 页）。
- `track` 取小节号：`§2.1`–`§4.7`，与 README 轨道表一致。

## 文件与命名

- 路径：`cards/concepts/<slug>.json`；`id = sy02-133/concept/<slug>`，与路径一致。
- 文件名 = slug，小写 kebab-case；UTF-8 无 BOM，LF 换行，2 空格缩进。
- 卡片由 `tools/make_cards.py` 生成；手改 JSON 会被覆盖，改内容请改脚本。

## 补充口径

| 字段 | 本集做法 |
|---|---|
| `sources[].pages` | arXiv PDF 页序（标题页为 1） |
| `sources[].quote` | 英文逐字；脚本 `q()` 校验其在 `源码/en/chunk-*.tex` 中存在 |
| `sources[].anchor` | `…/源码/sec/chunk-NN.tex:L起-L止（说明）`，由脚本按 `\label` 定位 |
| `theorems[].proof.status` | `none`（定义/猜想/例）或 `cited`（证明见底本正文） |
| `status` | 统一 `dev`；未做逐条外核 |
| `rights` | 统一 `rewritten` |

## 已知偏移

- 底本例 2.50（`Let us consider the simplest case when Γ = Ẑ`）在中译注本中编译为例 2.51；卡片按底本编号写，并在 `theorems[].source` 中标底本页。

# sy02146 · 卡片字段规范

本集遵循 `04_playbook/23_资料卡制作规范_v1.md`（v1.0）与仓库根 `tools/card_spec_check.py --strict`；本文件只写本集补充口径。

## 底本与集内结构

- 底本：Dennis Gaitsgory, *Recent progress in geometric Langlands theory*, arXiv:1606.09462v2，22 页。
- 中译注本：`08_source_code/SY02-146_几何朗兰兹理论的近期进展（Gaitsgory）/`，19 页。
- `track` 取小节号：`§1.1`–`§4.4`，与 README 轨道表一致；校勘卡用 `摘要`、`§1–§4`。

## 文件与命名

- 路径：`cards/concepts/<slug>.json`、`cards/derivations/<slug>.json`、`cards/corrections/<slug>.json`。
- `id = sy02146/<type 短名>/<slug>`，与路径一致；文件名 = slug，小写 kebab-case。
- UTF-8 无 BOM，LF 换行，2 空格缩进。
- 卡片由生成脚本写入；本集 19 张为一次性生成，`tools/gen_index.py` 只重建索引。

## 补充口径

| 字段 | 本集做法 |
|---|---|
| `sources[].pages` | arXiv PDF 页序（标题页为 1） |
| `sources[].quote` | 英文逐字；生成时对 `工程文件/work/source/main.tex` 作空白归一化后校验 |
| `sources[].anchor` | `源码/chunks/cNN.tex:L起-L止`；摘要卡为 `源码/main.tex:L起-L止` |
| `theorems[].proof.status` | `none`（定义/注/猜想）、`cited`（证明见底本正文）、`sketch`（带 `gap_note`） |
| `derivation.gaps` | 原文明确省略的步骤；无缺口写空数组 |
| `status` | 统一 `dev`；未做逐条外核 |
| `rights` | 统一 `rewritten` |

## 已知偏移

- 卡片 `theorems[].name` 用底本编号（如 2.3.2、2.3.5、3.3.4、4.4.7）；中译注本的编号可能因环境计数略有差异，以 `main.aux` 为准。
- 本文 `\sssec{}` 空标题会推进 subsubsection 计数，故定理编号与「目测小节号」可能差一位；卡片刻意以 `main.aux` 的 `\newlabel` 为准。

# wit09 · SCHEMA

本集字段与校验口径。规范母本见 `04_playbook/23_资料卡制作规范_v1.0.md`；本文件只记录**本集**的具体取值。

## 底本与集内结构

底本：E. Witten, *Geometric Langlands and the Equations of Nahm and Bogomolny*, arXiv:0905.4795v2 [hep-th]，2009-11-06，37 页，印刷页 1–37。

36 张卡，按原文节次分为 19 个 track：

| track | 原文节 | 卡片数 |
|---|---|---|
| `§1` | 引论 1.1–1.5 | 7 |
| `§2.1` | $\wh A$-与 $\wh B$-模型 | 1 |
| `§2.2` | Wilson 与 't Hooft 算子 | 1 |
| `§2.3` | $M$ 的选取 | 1 |
| `§2.4` | 带奇点的 Bogomolny 方程 | 1 |
| `§2.5` | 物理态空间 | 2 |
| `§2.6` | Nahm 方程 | 3 |
| `§2.7` | 对偶边界条件 | 2 |
| `§2.8` | $\wh B$-模型的物理态空间 | 3 |
| `§2.9` | 普遍特征类（$\wh A$ 侧） | 3 |
| `§2.10` | 一段群论插曲 | 1 |
| `§2.11` | 余下的步骤 | 2 |
| `§2.12` | 与融合的相容性 | 1 |
| `§3.1` | 扭化 | 1 |
| `§3.2` | 扭化理论中的标量场 | 1 |
| `§3.3` | 三维中更一般的构造 | 2 |
| `§3.3.1` | 某个上同调元素的消失 | 1 |
| `§3.4` | Nahm 方程解的唯一性 | 2 |
| `§3.5` | 关于 Dirichlet 对偶的进一步讨论 | 1 |

`track` 的取值固定为上述 19 个字符串，`tools/gen_index.py` 与 `tools/gen_map.py` 的 `TRACK_ORDER` 按同一顺序硬编码。

## 文件与命名

- 一卡一文件，路径 `cards/concepts/<slug>.json` 或 `cards/derivations/<slug>.json`。
- `slug` 全小写、单词用 `-` 连接、只含 `[a-z0-9-]`；文件名必须与卡片 `id` 的第三段一致。
- `id` = `<set>/<type>/<slug>`，本集 `<set>` 为 `wit09`，`<type>` 为 `concept` 或 `derivation`。
- JSON 为 UTF-8（无 BOM）、2 空格缩进、LF 换行、键序固定为：concept `id, type, track, title, aliases, summary, question, definition, key_points, formulas, pitfalls, related, sources, rights, status, provenance_note`；derivation `id, type, track, title, aliases, summary, question, goal, setup, steps, result, gaps, related, sources, rights, status, provenance_note`。
- 生成方式：卡片由 `tools/_gen_*.py` 写成（便于批量改口径），不要手改 JSON —— 改脚本后重跑。`index.jsonl` 与 `MAP.md` 由脚本从卡片生成，也不要手改。

## 通用字段

| 字段 | 类型 | 本集取值 / 要求 |
|---|---|---|
| `id` | string | `wit09/{concept,derivation}/<slug>`，与路径一致 |
| `type` | enum | `concept` \| `derivation` |
| `track` | string | 上表 19 个之一 |
| `title` | string | 中文短标题，不超过 30 字，不以句号结尾 |
| `aliases` | array | ≤8 条，含英文原名或常用别名 |
| `summary` | string | 1–3 句，「是什么 + 为什么重要」，不写「上一节说了……」 |
| `question` | string | 一个真问题，以问号结尾，不自指代 |
| `definition` | object | 仅 concept：`{text, notation}`，`text` 给定义、`notation` 给记号约定 |
| `key_points` | array | 仅 concept：≥3 条，每条可独立核验，不重复 `summary` |
| `formulas` | array | 仅 concept：LaTeX 字符串数组，可为空 |
| `pitfalls` | array | 仅 concept：≥1 条**真实**易错点，本集每条都能在底本里指出依据 |
| `goal` / `setup` | string | 仅 derivation：要证什么、在什么设定下 |
| `steps` | array | 仅 derivation：`[{no, text, why}]`，≥2 步，`why` 写这一步为何成立（不是重述 `text`） |
| `result` | string | 仅 derivation：结论，尽量给出编号公式 |
| `gaps` | array | 仅 derivation：**必填**，无缺口也要写出假设强度；本集每条都指向底本里未展开的一步 |
| `related` | array | 0–8 条完整 id，必须已存在（`card_spec_check.py` 校验断链） |
| `sources` | array | ≥1 条，见下 |
| `rights` | enum | 全部 `rewritten` |
| `status` | enum | 全部 `dev`（AI 自检通过、待人类核验） |
| `provenance_note` | string | 说明据底本哪一节、哪些式改写；不再写「见原书」 |

## sources 口径

| 字段 | 本集取值 |
|---|---|
| `book` | `E. Witten, Geometric Langlands And The Equations Of Nahm And Bogomolny, arXiv:0905.4795v2 [hep-th], 2009, 37 pp.` |
| `section` | 形如 `§2.6 Nahm 方程`（节号 + 节名，便于人工定位） |
| `pages` | 印刷页整数列表，如 `[11, 12]` |
| `pdf_pages` | **必填**，本集恒等于 `pages`（底本无封面偏移） |
| `page_note` | 统一 `印刷页 = PDF 页（底本无封面偏移，共 37 页）` |
| `quote` | 英文逐字，12–200 字符，**单行不跨行**；见下 |
| `anchor` | `08_source_code/SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）/源码/chunks/ch-0N.tex:L起-L止（说明）` |

`quote` 的取法：底本抽文按 TeX 行断句，跨行拼接会引入空格或连字符差异，因此只取单行片段；抽文里的连字（ﬁ/ﬂ/ﬀ/ﬃ/ﬄ/ﬅ/ﬆ）与数学符号（如 `∨`）可能与邻字粘连，选片段时避开。校验器把引文与页面文本都做空白归一化 + 连字折叠后再做子串匹配。

## 页界可以跨文件

中译注本的页锚 `\ysrc{p}` 有时落在 chunk 文件边界的两侧（例如印刷页 6 起于 `ch-01.tex` 末尾、印刷页 10 起于 `ch-03.tex` 第 1 行）。`tools/check_quotes.py` 因此按文件名排序建立**全局**页界表，把跨文件的页切成多段，`anchor` 的 `L起-L止` 必须完整落在其中一段内。手工写 `anchor` 前请先跑一遍 `check_quotes.py`——失败项会直接指出是「行号越界」还是「页码不符」。

## 定理与证明

底本**没有编号定理**，两处 `Remark`（2.1、3.1–3.3）是散文式的。因此本集不设 `theorems` 字段；底本以斜体给出的正式断言（如 §1.3 的「按次数分级即主 $\SL_2$ 极大环面的作用」、§2.7 的「正则 Nahm 极 = 主嵌入」）都写进对应 concept 卡的 `key_points`，并在 derivation 卡里给出 `steps` 重构与 `gaps` 标注。原则：**原文说了的写进 key_points，译者补的推理写进 steps 并在 gaps 说明**。

## 校验

```bash
python tools/card_spec_check.py --set wit09 --strict
python datasets/wit09/tools/gen_index.py --check
python datasets/wit09/tools/gen_map.py --check
python datasets/wit09/tools/check_quotes.py --pdf-text "08_source_code/SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）/工程文件/work/底本_full.txt"
```

`--strict` 要求 hard=0、legacy=0、warn=0；`check_quotes.py` 要求 0 failures。

# SY02-89 交接单

## 成品

- 文件：`成品/SY02-89_BD-Grassmannian上的Langlands对偶.pdf`
- 页数：**106**
- 字节：**1,223,865**
- sha256 前 16 位：**99ca1932921feb4d**
- PDF 元数据：标题「Beilinson–Drinfeld Grassmann 簇上的 Langlands 对偶（中译注本）」；作者「Justin Campbell, Sam Raskin（原文）；数译（中译）」；主题 arXiv:2310.19734v2；含 1–10 章书签。
- 编译：xelatex 三遍（`tools_finalize.py`），0 error、0 Overfull、0 Missing character、0 undefined reference；14 条 Underfull（纯排版松紧，不影响版面），另有 1 条无害的 `TU/FandolSong-Regular(0)/m/sc undefined`（摘要标题 small caps 回退）。

## 底本与工艺

- 原文：Justin Campbell, Sam Raskin, *Langlands duality on the Beilinson–Drinfeld Grassmannian*, arXiv:2310.19734v2，95 页。
- 底本有完整 LaTeX 源（`source/satake.tex`，3692 行 + `satake.bbl` 48 条），**公式、编号、环境全部沿用原 TeX，未重抄、未改数学**；正文按 18 块切分（`工程文件/work/chunks.json`），块边界即节边界。
- 每块由独立子代理「就地改散文」：`$...$`、`$$...$$`、`\[...\]`、数学环境、`\label/\ref/\eqref/\cite`、`\begin/\end`、`%` 注释一律不动；仅英译中。
- 结构校验：`tools_verify.py --all` 18/18 PASS（段落数、`\begin/\end`、`$`、`\[ \]`、label/ref/eqref/cite 数与环境名序列全部一致）。
- 版式：ctex（fandol，chinese）；amsart 封面中文化；`\textup`→`\mathrm` 规避 xy 崩溃；摘要纯中文无 `$`；`\emergencystretch=3em\tolerance=5000`；页眉用短标题「BD Grassmann 簇上的 Langlands 对偶」。
- 参考文献保留英文原貌（bbl，48 条），不译。

## 质检结果

- `python 04_playbook/tools/translate_kit.py gate .`
  → `✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔`
- `python 04_playbook/tools/translate_kit.py check .`
  → `检查文件: 18 个 chunk，206,079 字符`
  → `环境数: 原文 134 个定理/定义类标记，译文 122 个`
  → `路线注: 0 条，缺页码 0 条`
  → `译注: 36 条，其中缺来源标记 0 条`
  → `术语表条目: 81，未在译文中出现的: 13`
  → `全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。`
- 关于「134 vs 122」的说明（非缺陷）：check 的 134 是对 PDF 文本层**行首** `Theorem/Definition...` 的启发式计数，含正文中行首引用（如「Theorem 6.6.1 implies」）；按 TeX 环境实数，原文正文 `\begin{theorem|lemma|...|rem}` 共 **122** 个，译文 chunks 也是 **122** 个（其中 10 个 `rem`、112 个标准环境），逐一对应。比值 0.91 在 0.6–1.6 内，未触发路线偏离。

## 术语、译注、疑点

- `工程文件/work/glossary.tsv`：81 行（含表头），**80 条术语**。
- `工程文件/work/definitions.tsv`：14 行（含表头），**13 条定义/接口**。
- `工程文件/work/疑点清单.tsv`：23 行（含表头），**22 条疑点，全部「已解」，未解 0**。
- 正文 `\zhnote`：**36 条**，每条均带 `[来源：原文 §x pN]` 或 `[译者按：...]`；各块 0–3 条。
- 资料卡五件套：`资料卡/00-速览.md`、`01-概念.tsv`（20 条）、`02-命题.tsv`（25 条）、`03-条款索引.md`（含原文页与译本页对照）、`04-术语文献勘误.md`（固定译名、6 条底本勘误、11 条关键文献）。

## 遗留问题（如实）

1. §10 对真抛物子群 $P$ 的证明依赖 Færgeman–Hayash 的在研工作（原文 Remark 1.6.1）；除 $P=B$ 与 $P=G$ 外，定理 6.12.3 在原文写作时是**条件性**的。译文照译并加译注，未补写证明。
2. 原文 3 处英文笔误（§4 标题 `acyclity`、§4.10 `are are inherited`/`is has`、§6.12 `a an object`、§2.1 公式缺右括号、§7.1 `X^I.` 多句点、`co-unital` 疑为 `unital`）均按「数学不动」原则保留原样，语义按正确拼写翻译，勘误登记在 `资料卡/04-术语文献勘误.md` 与疑点清单 Q13–Q19。
3. 术语表有 13 条未在正文出现（预备扩充/跨篇统一用），已由 check 标出，非漏译。
4. 14 条 Underfull 为长公式与中英混排断行的松紧提示，无 Overfull，未逐条处理。
5. 中译本 106 页，与原文 95 页页码不同；节页对照见 `资料卡/03-条款索引.md` 开头。

## 文件清单

- `源码/源文/satake.tex`、`satake.bbl`（只读底本）；`源码/源文/ch01–ch18.tex`（切块原文）
- `源码/chunks/ch01–ch18.tex`（译文，18 块）；`源码/main.tex`（拼装入口）；`源码/satake_bib.tex`（由 `satake.bbl` 复制改名，因为根 `.gitignore` 忽略 `*.bbl`；`main.tex` 用 `\input{satake_bib.tex}`）
- `source/2310.19734v2.pdf`、`source/satake.tex`、`source/satake.bbl`（.gitignore 不入库）
- `工程文件/BRIEF.md`、`HANDOFF.md`、`work/通读笔记.md`、`work/翻译说明.md`、`work/chunks.json`、`work/glossary.tsv`、`work/definitions.tsv`、`work/疑点清单.tsv`、`work/contracts/ch01–ch18.md`、`work/backup/`（.gitignore）
- `成品/SY02-89_BD-Grassmannian上的Langlands对偶.pdf`
- `资料卡/00-速览.md`、`01-概念.tsv`、`02-命题.tsv`、`03-条款索引.md`、`04-术语文献勘误.md`
- `版权与署名.md`、`.gitignore`、`tools_split.py`、`tools_build_main.py`、`tools_contracts.py`、`tools_verify.py`、`tools_finalize.py`
- `03_translations_meta/SY02-89/投稿信息.md`

## 未完成项

- 全译 18/18，无保留英文的正文块；编译、gate、check、成品均已完成。
- 仅剩总控台账：`RELEASE_REGISTER.csv`、统计、站点、推送（按任务书不由本会话回填）。
- 注意：成品 PDF 被根 `.gitignore` 的 `08_source_code/**/成品/*.pdf` 规则忽略，按仓库惯例走 Release 外链，不入库；若总控要入库需 `git add -f`。

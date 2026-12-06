# QA 报告：SY02-124《几何 Langlands 笔记：DG 范畴通论》

复核日期：2026-12-07　工作树：`wt_sy02124`（分支 `sy02-124`，基于 `atomgit/main` 3cbd0841）
环境：Windows 11 + MiKTeX XeLaTeX（`C:\Users\admin\AppData\Local\Programs\MiKTeX\miktex\bin\x64\xelatex.exe`）+ Python 3（DSH 运行库）

## 〇、六道闸门总表

| # | 闸门 | 命令（仓库根执行） | 结果 | 退出码 |
|---|---|---|---|---|
| 1 | 编译 | `python 08_source_code/SY02-124_…/工程文件/tools/build_book.py --passes 3 --out …/deliverable/SY02-124_…_v1.0.pdf` | **18 页 / 309,101 B / 0 error / 0 Overfull / 0 Underfull / 0 缺字** | 0 |
| 2 | 结构 | `python 08_source_code/SY02-124_…/工程文件/tools/check_sections.py` | 6 节 + refs 全部 `[OK]`，**共 0 个问题** | 0 |
| 3 | 术语 | `python 08_source_code/SY02-124_…/工程文件/tools/check_terms.py` | **术语问题 0 个**（103 条术语，禁用译法 0 命中） | 0 |
| 4 | 术语对齐 | `python 01_corpus_zh/数语规范/tools/term_align.py "08_source_code/SY02-124_…" --out …/reports/term_alignment.tsv` | 检查 103 条，**v2 冲突 0 条** | 0 |
| 5 | 资料卡 | `python tools/card_spec_check.py --set sy02124 --strict` | `cards=34 hard_cards=0 warn_cards=0` | 0 |
| 6 | 站点 | `python make_stats.py && python tools/build_site.py` | `built: 227 projects, 2908 cards, 2400 terms`，生成 `site/p/SY02-124.html` | 0 |

配套（不属于六道闸门，但验收需要）：

| 检查 | 命令 | 结果 |
|---|---|---|
| 引文逐字 | `python datasets/sy02124/tools/qa_quote_check.py` | `cards 34/34，sources 76/76`，失败 0 |
| 索引一致 | `python datasets/sy02124/tools/gen_index.py --check` | `index.jsonl` / `verification.jsonl` 各 34 行，与 cards 一致 |
| 页→卡映射 | `python datasets/sy02124/tools/gen_map.py` | `MAP.md`，底本 17 页全覆盖 |
| 发布层 | 见下文「三」 | M6 manifest 与全局 totals 已含 SY02-124 |

## 一、编译闸门细节（build_book）

```
第 1 遍：rc=0
第 2 遍：rc=0
第 3 遍：rc=0
页数 18，大小 309101 字节
错误 0 个（! 行 0），Overfull 0，Underfull 0，缺字 0
sha256 b96ae8f4e220e93e2652ac0b7f77082a7431e5c9a8e6dff1c0e5fc41b08cd62b
```

产物结构：扉页（题名/作者/底本说明/译注约定）+ 目录 28 条 + 6 节正文 + 参考文献，共 18 页；页锚 `\srcpage{1}`–`{17}` 覆盖底本全 17 页；含编号条目 52 条、行间公式 109 处、tikz-cd 交换图 3 幅。逐页观感核验（p1/p2/p12/p16/p18）见 `reports/build.md`。

## 二、结构与术语闸门细节

`check_sections.py` 逐节输出（条目 / 页锚 / 小节数）：

| 节 | 条目 | 页锚 | 小节 | 判定 |
|---|---|---|---|---|
| s01 | 11 | 5 | 5（+1 无标题引言页） | OK |
| s02 | 12 | 5 | 3 | OK |
| s03 | 3 | 2 | 2 | OK |
| s04 | 10 | 4 | 9（其中 5 个无标题用小节计） | OK |
| s05 | 4 | 2 | 2 | OK |
| s06 | 12 | 4 | 5 | OK |
| refs.tex | — | — | 参考文献 | OK（709 B） |

`check_terms.py`：glossary 103 条逐条查「英文在底本切片出现、中文须在译稿出现」；3 条语境豁免（lax / proper / D-module）记入 `work/术语豁免.tsv` 并附理由；禁用译法（概式/单幂等/硬性/操作子/霍赫希尔德/栈等 13 条）0 命中。

`term_align.py`：与 `01_corpus_zh/数语规范/几何Langlands术语表_v2.tsv` 对齐 103 条，0 冲突；输出 `reports/term_alignment.tsv`（仅表头）。

## 三、发布层与资料卡

- `datasets/langlands_release/splits/M6/manifest.json`：works 12→13、pages 363→380、statements 2139→2191、proofs 567→580、remarks 870→871、zh_paras 0→182、zh_chars 0→6731、cards 239→273，新增 SY02-124 条目（`tier=C`、`action=ready`、`split_source=taxonomy`）。
- `datasets/langlands_release/release_manifest.json`：M6 与全局 totals 同步（works 104→105、pages 4533→4550、statements 5717→5769、proofs 2079→2092、cards 2431→2465、zh_chars 682477→689208）。
- 说明：`build_release.py` 在本分支全量重跑会因 `_meta/Langlands语料盘点_2026-12.tsv` 滞后（主工作区仍有未提交的盘点更新）而**降级**其他作品（实测 SY02-55 从 M1 掉到「补充/未归入」），故未提交全量重生成结果，改为按同一口径增量写入；重建逻辑见 `工程文件/README.md`「发布层增量」。
- 资料卡 34 张：`cards=34 hard=0 warn=0`、引文 76/76 逐字、sources 覆盖 p1–p17、related 141 条无断链；质量结论见 `reports/card_qa.md`。

## 四、合规（L4 边界）

- `.gitignore` 新增：`08_source_code/SY02-124_…/工程文件/deliverable/*.pdf`、`08_source_code/SY02-124_…/工程文件/work/src/`。
- 因此**成品 PDF、底本 PDF 文字层、英文原文切片均不入库**；仓内只有译文、术语、报告与资料卡（引文为 ≤300 字符短句）。底本页图与 PDF 只留在本地。

## 五、结论

六道闸门全部 0 问题通过；资料卡三道工具闸门全部通过；L4 内容已排除出仓。无阻断性问题。遗留与体例差异见 `reports/build.md`「已知遗留」与 `reports/translations.md`「体例决定」。

# SY02-100 交接说明（HANDOFF）

## 一、当前状态

| 项 | 状态 |
| --- | --- |
| 底本 | `source/paper1.pdf`（34 页）、`source/paper2.pdf`（20 页）、`source/volume.pdf`（54 页）已就位 |
| LaTeX 源 | `source/tex_a/`（2307.07276）、`source/tex_b/`（2208.01665）已解包 |
| 前导区 | `源码/preamble/*.sty` 已本地化（见 BRIEF 的「已知坑」） |
| 主文档 | `源码/main.tex`（篇一）、`源码/main2.tex`（篇二）已能三遍编译 |
| 分块 | 15 块全部切片（`source/slices/`）、全部译出（`源码/chunks/`） |
| 契约 | `工程文件/work/contracts/c01…d06.md` 共 15 份，均已审 |
| 工作资产 | `通读笔记.md`、`疑点清单.tsv`（7 条 DI-01–DI-06、DI-08，全已解）、`glossary.tsv`（63 条）、`definitions.tsv`（8 条）、`chunks.json`（15 项） |
| 闸门 | `translate_kit.py gate`：`✓ 通过：通读笔记齐、疑点未解=0、术语与定义已登记、契约已审、通读早于落笔`；`check`：`全部通过：黑名单 0、译注来源 0 缺失、引用闭合、无残留标记。` |
| 块级自查 | `tools_check_chunk.py --all` → `summary: 15/15 PASS` |
| 成品 | `成品/SY02-100_渐近Hecke范畴的中心与K理论Soergel双模.pdf`，**59 页**，1,318,283 字节，sha256 前 16 位 `33dc1db681bef655` |
| 编译 | 篇一 `main.pdf` 38 页、篇二 `main2.pdf` 21 页；两份日志均 **0 error / 0 Overfull \hbox / 0 Overfull \vbox / 0 Missing character / 0 未定义引用** |

## 二、怎么重建（从零到成品）

```bash
cd "C:/Users/admin/Desktop/数译发布/gitee_shuyi/08_source_code/SY02-100_渐近Hecke范畴的中心与K理论Soergel双模"
python tools_prepare_sources.py     # 生成 preamble/*.sty、main.bbl、refs2.tex
python tools_split_chunks.py        # 切 15 块（会覆盖 源码/chunks，慎用）
python tools_make_workfiles.py      # glossary/definitions/疑点/contracts
python tools_make_chunks_json.py    # work/chunks.json
python tools_pagemap.py             # work/page_map.tsv
python tools_check_chunk.py --all   # 块级自查
python tools_finalize.py            # 三遍 xelatex ×2 + 回填页偏移 + 合并 + 报 sha256
python ../../04_playbook/tools/translate_kit.py gate .
python ../../04_playbook/tools/translate_kit.py check .
```

`tools_split_chunks.py` 会重写译文，**只有要重来一遍时才跑**。

## 三、动手改之前必须知道

1. **不要给两篇合并成单一 `main.tex`**。篇一用 biblatex/biber、篇二用 `thebibliography`，定理环境定义方式也不同（详见 `工程文件/BRIEF.md`）。页码连续靠 `tools_finalize.py` 把第一篇实际页数回填进 `main2.tex` 的 `\setcounter{page}{...}`，手改会被覆盖。
2. **改任何 `.sty` 都要跑一遍 `tools_check_chunk.py --all` 与三遍编译**：`ulthiel.sty`/`Pakete.sty` 里的定理名中文化、`autorefname` 都影响 `\autoref` 输出。
3. **`\zhnote` 里不要放数学**：`tools_check_chunk.py` 把数学片段做成多重集逐块比对，译注里塞 `$...$` 会直接 FAIL（确实需要符号时写纯文本，如「S-矩阵」）。
4. **`source/slices/` 是只读基准**，任何对它的改动都会让 `tools_check_chunk.py` 失去意义。
5. 本机 `mpm` 不可用（仓库未注册），缺包只能手工下载 `.sty` 到 `源码/preamble/`，或从 `\RequirePackage` 里删掉不影响内容的包。

## 四、遗留问题与已知限制

1. **`\pazocal` 字形替换**：篇二的 `\pazocal` 从 Zapf Chancery 换成 `rsfs` 手写体（本机缺 `zplmr7y.tfm`，`mpm` 装不上，CTAN 的 psnfss/urw/lw35nfss 都没有该 TFM）。字形同为 OMS 花体，不影响可读性与数学内容。
2. **篇一 §5.2 的分类表**：表体位于显示数学的 `array`/`tabular` 内，按「数学零改动」原则保留英文表头（`$c$ label (artificial)` 等）。若后续要把表头中文化，需同时改 `source/slices/` 与 `tools_check_chunk.py` 的 `(TXT)` 白名单——**会破坏与底本的可比对性，不建议**。
3. **篇二 d05 的 tikzcd 交换图**：`column sep=15pt` 的那个四节点图比版心宽 5.09pt，已把该处改成较窄列距（版式调整，不动数学）。
4. **`H_4` 的 $a=6$ 中间胞**：底本明确说未有解，译文照实保留，不补。
5. **人名体例**：全稿统一用拉丁原文（`tools_unify_names.py` 可重跑），不音译；机构名保留「中文（缩写）」。

## 五、文件地图

```
SY02-100_渐近Hecke范畴的中心与K理论Soergel双模/
├── source/                 # 底本 PDF、arXiv 源、切片、vendor 里的 .sty（不入库）
├── 源码/                    # main.tex、main2.tex、chunks/、preamble/、main.bbl、refs2.tex
├── 工程文件/                 # BRIEF.md、HANDOFF.md、work/
│   └── work/               # 通读笔记.md、疑点清单.tsv、glossary.tsv、definitions.tsv、
│                           # chunks.json、page_map.tsv、pages/pNNN.txt、contracts/*.md
├── 成品/                    # SY02-100_…pdf
├── 资料卡/                  # 00-速览.md、01-概念.tsv、02-命题.tsv、03-条款索引.md、04-术语文献勘误.md
├── 版权与署名.md
└── tools_*.py              # 施工脚本（prepare/split/pagemap/check/make_workfiles/
                            #   make_chunks_json/finalize/report/unify_names）
```

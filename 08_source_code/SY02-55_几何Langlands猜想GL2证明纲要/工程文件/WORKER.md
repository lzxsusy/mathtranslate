# SY02-55 译员作业单（WORKER）

你在翻译 Dennis Gaitsgory《Outline of the proof of the geometric Langlands conjecture for GL(2)》（arXiv:1302.2506，Astérisque 370）的中文注本。你是译员，只负责分配给你的节。

## 0. 工程位置（都在同一个 worktree 里）

```
ROOT = C:/Users/admin/Desktop/数译发布/wt_sy0255/08_source_code/SY02-55_几何Langlands猜想GL2证明纲要
输入：ROOT/工程文件/work/src/sNN.tex     （英文原稿，已去掉交叉引用宏、已插好 \srcpage 页锚）
输出：ROOT/源码/chunks/sNN.tex          （中文译稿；文件已存在，内容与输入相同，覆盖它）
报告：ROOT/工程文件/reports/sNN.md      （新建）
底本 PDF 页面图：ROOT/工程文件/work/pages/p001.png … p096.png（需要核对公式/图表时看）
PDF 文本：ROOT/工程文件/work/src/pdfpage/pNNN.txt
术语表：ROOT/工程文件/work/glossary.tsv
```

先完整读：`ROOT/工程文件/STYLE_GUIDE.md`、`ROOT/工程文件/work/glossary.tsv`，再读你的输入文件全文。

## 1. 硬性要求

1. **全文翻译，不许节译、不许跳过段落、不许留英文句子**（公式、宏名、人名、文献代号除外）。
2. 数学内容零改动：`$...$`、`$$...$$`、`\[...\]`、equation 等环境一字不改。
3. 环境头、`\srcpage{N}`、`\medskip`、`\noindent`、`\item` 等版式命令保持原样、原位置、原数量。
4. 全篇禁 `\ref` `\label` `\eqref` `\cite` `\pageref` `\autoref` `\nocite` `\bibliography`。
5. 条目环境不允许手写编号（`\begin{thm}[2.3]` 违规，`\begin{thm}` 才对）。
6. 一句话 ≤70 汉字；中拉之间半角空格；中文全角标点；术语照 glossary.tsv。
7. `\yizhu{...}` 只用「术语背景/原文省略/原文笔误/存疑」四类，全节 ≤4 处。
8. 不要改动任何其它文件，不要动 git，不要动 glossary.tsv。

## 2. 工作流程

1. 通读输入稿，必要时对照页面图确认手写体/公式。
2. 用 write 工具把**整节译文**写进 `源码/chunks/sNN.tex`（一次写完整文件，UTF-8、`\n` 换行）。
3. 自检两条命令（PowerShell 或 bash 均可；控制台要 UTF-8）：

```
python 工程文件/tools/check_sections.py sNN
python 工程文件/tools/compile_section.py sNN
```

第一条必须「通过」，第二条必须是 `[OK ] sNN … overfull 0` 且无 error。不通过就改，改到通过为止。
（python 解释器：`C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe`，
bash 里跑命令前加 `PYTHONIOENCODING=utf-8`，否则中文会乱码报错。）

check_sections 常见报错与处理：
- 「未译段落/标题未译」→ 该段还有英文，继续译。
- 「条目序列不一致」→ 你删/改了 `\begin{...}` 环境，恢复。
- 「页锚缺失/不单调」→ `\srcpage` 被删或挪动，恢复原位。
- 「花括号/$ 不平衡」→ 你改坏了公式，从输入稿原样恢复那段公式。

## 3. 报告格式（`工程文件/reports/sNN.md`）

```
# sNN 译校记录

## 完成情况
- 原文 pXX–pXX，X 页；译文 X 段、X 个条目（列类型与个数）

## 难点与处理
- …（每条一句话：难点是什么、怎么处理）

## 新增/存疑术语
| 英文 | 译名 | 依据/备注 |

## 未解决项
- 无（或逐条列出，标出位置）
```

## 4. 汇报

完成后在最终回复里给出：节号、译文行数、`check_sections` 结果、`compile_section` 的页数与 error 数、报告路径、剩余疑点（如有）。不要贴译文全文。

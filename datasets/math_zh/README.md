# math_zh —— 从 LaTeX 中译源码到可用数据集

这个目录回答一个问题：**178 部数学文献的中译 LaTeX 源码，怎么变成干净、带公式、能训练/能发布的数据？**

旧版语料 `01_corpus_zh/zh_paragraphs.jsonl` 不能直接用：历史清洗把 `\operatorname{obj}` 吞成 `\inobj`、
把 `\overset` 毁成 `\xRightarrow{\ over }`、把 `\text{若}` 毁成 `若}`（见 `01_corpus_zh/QA_REPORT.md`）。
所以这里**从源码 .tex 重新抽**，一条一条把公式当一等公民保住。

## 产出

| 文件 | 内容 |
|---|---|
| `out/units_all.jsonl` | 原始单元（全部 178 部，含私有底本） |
| `out/units_v1.jsonl` | 清洗后 + 质量分级 |
| `out/units_v1_publish.jsonl` | **可公开**子集（按权利过滤） |
| `out/_compilecheck/render_report.json` | 逐条 XeLaTeX 编译结果（未通过的 id 清单） |
| `exports/modelscope-v1.0/` | 魔搭发布包（README/license/data/*.jsonl） |

## 处理链

1. **找入口**：`main.tex` → 含 `\documentclass` 的文件 → 没有 main 的本子用前置页 + `sec*.tex` 自然序合成虚拟入口。
2. **递归内联** `\input` / `\include` / `\InputIfFileExists{...}{...}{...}`，每段前插 `%@@FILE <path> @@`
   标记，之后任何一条记录都能还原到源文件:行号。
3. **去注释**：识别「偶数个反斜杠才是注释」，注释换成等长空格（偏移不变），同时抽取 `原文 PDF 第 N 页` 页锚。
4. **宏展开**：解析 `\newcommand/\renewcommand/\providecommand/\def/\DeclareMathOperator`，
   包括别名写法（`\newcommand{\nc}{\newcommand}` 之后的 `\nc{\mc}{\mathcal}`）、正文里的定义、
   `\newcommand*`、带默认值的可选参数。**数学片段里也展开**，否则下游 KaTeX/MathJax 渲染不了。
5. **分块**：状态机跟踪花括号深度、`$`/`$$`/`\[`/`\(` 数学态、环境栈；顶层空行分块，定理类环境整体成块，
   `figure/table/tikzcd/thebibliography/titlepage` 等整段跳过并计数。
6. **编号解析**：`\label` → 节号 / 公式 `\tag` 号 / 定理「节.序」号；`\cite{key}` → `[n]`；`\eqref` → `(1.1)`；
   `\ref` → 编号。不解析的话正文里全是 `\ref{thm:main}`，读者读不懂。
7. **清洗**：先把数学片段换成 `\x00M<n>\x00` 占位符，只在「非数学片段」上清 `\textbf`/`\footnote`/`\begin{center}`
   之类的排版命令，列表转「· / 1.」，最后才删残余花括号、还原公式——这样数学里的 `{}` 不会被误删。
8. **拆译注**：`\yizhuw{...}`（行内译注）、`\ofn{...}`（原文脚注）拆成独立记录，`note_of` 指回主记录。
9. **构建**：汉字/ASCII 占比过滤、模板残留（`\#1`、`[]`、`））`）清理、精确+近重复去重、
   公式完整性（`$` 成对、`\begin/\end` 配平、花括号配平忽略转义、`\left/\right` 配对）、
   质量分级 A/B/C、按 `版权与署名.md` 的底本类型决定是否能公开。
10. **编译校验**：把每条记录单独排成 PDF（XeLaTeX + ctex + amsmath），分批并发，
    TeX 到 100 个错误就停笔（`That makes 100 errors`）→ 对半二分定位到具体记录；
    单条超时 60s 单独标记。**只有真能排版的公式才算「有公式」**。
11. **导出**：魔搭格式（README + dataset_infos.json + data/*.jsonl + stats），按 `--rights safe` 可只导 CC/公有领域。

## 质量门（进数据集前全部通过）

- 公式定界符成对、环境配平、花括号配平（忽略 `\{`）、`\left/\right` 配对
- 无未展开的排版命令（`\#1`、`\SourceParagraph`、`\hypertarget` 等）
- 汉字 ≥ 8、非纯 ASCII、非纯公式
- 精确重复、近似重复（前 300 字）剔除
- **XeLaTeX 编译通过**
- 按 `publishable` 过滤：图书/专著/出版社排版底本不进公开集

## 已知局限

- `page` 覆盖率约 34%：只有源码里带「原文 PDF 第 N 页」注释的本子才有页码。
- 表格（tabular/longtable）、图、tikzcd 图不导出（结构信息在 `datasets/` 的概念卡里）。
- 2 部作品无 `.tex`（SY02-11 只有 Markdown），8 部源码不完整（缺 main 或章节文件），未纳入。
- 译文是演绎作品：arXiv 默认许可不含再分发授权，公开范围已按许可分级（见导出包 LICENSE）。

## 复现

```bash
PY=C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe
$PY datasets/math_zh/tools/extract_tex.py --out datasets/math_zh/out/units_all.jsonl
$PY datasets/math_zh/tools/build_dataset.py
$PY datasets/math_zh/tools/compile_check.py --all --batch 300 --workers 6
$PY datasets/math_zh/tools/export_modelscope.py --render-report datasets/math_zh/out/_compilecheck/render_report.json
```

## 已发布

- 魔搭（全量可公开版）：https://www.modelscope.cn/datasets/lzxSUSY/shuyi-math-zh
  - 17,913 条 / 69 部 / 1,681,983 汉字；data/units.jsonl（正文单元）、data/structured.jsonl（定理/命题/定义/例/证明）、data/notes.jsonl（译注/要点）
  - 2026-12-02 首发；大文件走 git-lfs，改数据后 `git lfs install --local` 再提交
- 本地安全版（仅 CC / 公有领域底本 4 部 924 条）：`exports/modelscope-v1.0-safe/`，如需单独开仓库可复用同一套流程

# SY02-124 分节翻译作业书（所有译者必读）

## 工程与路径

- 工作树：`C:/Users/admin/Desktop/数译发布/wt_sy02124`（只在这里写，别碰主工作区）
- 工程根：`C:/Users/admin/Desktop/数译发布/wt_sy02124/08_source_code/SY02-124_几何Langlands笔记DG范畴`
- 你要写的文件：`源码/chunks/sNN.tex`（UTF-8 无 BOM）
- 你的报告：`工程文件/reports/sNN.md`（页数、条目清单、行间公式数、`\todo` 清单、存疑点）
- 底本文字层（公式会乱，只作辅助）：`工程文件/work/src/pdfpage/p01.txt` … `p17.txt`
- 底本页图（150dpi，公式以此为准）：`C:/Users/admin/Downloads/_tasks/sy0257_pages/p01.png` … `p17.png`
- 术语表（必须逐条采用）：`工程文件/work/glossary.tsv`
- 黑名单（禁止出现）：`工程文件/work/异译黑名单.tsv`

## 任务性质

Dennis Gaitsgory, *Notes on Geometric Langlands: Generalities on DG Categories*, 2012, 17 页。
原文无 LaTeX 源码，需要**按页图重建 LaTeX 并逐句翻译**。数学正确性第一，中文其次。

## 铁律

1. **首行**必须是 `\section{中文标题}`（s01 例外：先 `\section*{引言}` 写完引言，再 `\section{DG 范畴}`）。
2. 每页正文开头打 `\srcpage{页码}`（PDF 页码 1–17），页锚只许递增、不得重复。
3. **编号全部由计数器生成**，绝不手写：
   - 小节：`\subsection{中文标题}` → 自动 1.1、1.2…
   - 定理类：`\begin{lem}…\end{lem}`、`thm/prop/cor/defn/quest/claim/rem` → 自动 x.y.z
   - 编号普通段落：`\begin{nitem}…\end{nitem}` → 自动 x.y.z，正文紧接编号
   - 无编号「注」：`\begin{rem*}…\end{rem*}`
   - 禁止 `\begin{lem}[1.3.3]` 这类手写编号。
   - 条目的编号必须与底本逐个一致；底本是什么号，计数器就走到什么号（该占位的 nitem 不能省）。
4. **禁用命令**：`\label \ref \eqref \cite \pageref \autoref \nocite \bibliography`。
   交叉引用写文字，如「引理 1.3.3」「第 2.1 节」「见下文 (2.1.3)」。
5. **公式**：行内 `$...$`，行间 `\[...\]`；交换图用 `tikz-cd`。符号一个都不许改：
   上标下标、`\mathcal/\mathbf/\mathrm`、`\otimes`、`\simeq`、`\to`、`\hookrightarrow`、
   `\twoheadrightarrow`、`\cong`、`\leftrightarrow`、`\Rightarrow`、`\mapsto` 等按页图。
   每个行间公式都要对照 PNG 逐符号核。页图实在看不清，写 `\todo{说明}` 并列入报告，**不许猜**。
6. **术语**：`glossary.tsv` 有的必须用表里的中文；首现用 `\term{中文}{English}`（如
   `\term{DG 范畴}{DG category}`），其后只用中文。人名、专名首现保留英文（如 `Lurie`、`Drinfeld`）。
7. **译注**：`\yizhu{术语背景：…}` / `\yizhu{原文省略：…}` / `\yizhu{原文笔误：…}` / `\yizhu{存疑：…}`。
   每条注必须有依据（原书其他处、作者他文、nLab/Stacks 等），无依据只能写「译者按（无外部依据）」。
   每节 2–6 条，宁少勿滥。
8. **不许英文整段残留**（文献条目、术语首现括注除外）；正文 CJK 占比 ≥ 0.45（check_chunk 会算）。
9. **不增删论证**：原文每句都要有对应译文；原文省略的证明不补写，用译注说明。
10. 段落、列表、强调照原文；`(1)(2)(3)` 用 `enumerate` 或手写 `(1)` 均可，但要与原文一致。

## 完成自检（必须跑）

```
cd "C:/Users/admin/Desktop/数译发布/wt_sy02124/08_source_code/SY02-124_几何Langlands笔记DG范畴"
"C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe" 工程文件/tools/check_chunk.py sNN --pages 5,6,7
```

必须「全绿」。报错就改到全绿再交。

## 报告格式（reports/sNN.md）

```
# sNN 译稿报告
- 覆盖页：5–8
- 小节：2.1 对偶数据；2.2 对偶函子；2.3 紧生成范畴
- 条目：引理 2.1.6；命题 2.3.1；引理 2.3.3；nitem 2.1.1–2.1.5、2.2.1–2.2.3、2.3.1–2.3.2
- 行间公式：12 处，全部对照页图核对
- \todo：0（或逐条列出）
- 存疑/译注要点：…
```

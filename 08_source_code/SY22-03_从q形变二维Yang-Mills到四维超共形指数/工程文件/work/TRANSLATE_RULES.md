# 分块翻译规则（译手必读，SY22-03）

> 本工程为单篇 5 页快报，按源 tex 切 8 块（`chunks.json`）。因委派深度限制未启用独立译手子代理；本文件仍作为 Lead 自译与复核的统一口径留档。

## 一、开工前读什么

1. `工程文件/work/通读笔记.md`（主旨／论证／体裁／阅读顺序／块页映射）；
2. 自己的 `工程文件/work/contracts/chNN.md`（块范围、断言清单、译注计划、明确不做）；
3. `工程文件/work/glossary.tsv`（术语已冻结，不改词）；
4. `工程文件/work/疑点清单.tsv`（已登记的笔误／省略，照此办理）；
5. `工程文件/work/src_chunks/chNN_src.tex`（本块原文，逐行读完再动笔）。

## 二、只写哪里

- 译稿：`源码/chunks/chNN.tex`（只此一个文件）。
- 交接：`工程文件/work/handoff/chNN.md`（≤200 字：范围、译注位置、存疑、自检结果）。
- 不得改 `main.tex`／`refs.tex`／`figures/`／`glossary.tsv`／`definitions.tsv`／`疑点清单.tsv`／别的块；不做任何 git 操作；不跑 xelatex（由 Lead 统一装配）。
- 新发现的疑点写进自己的 handoff，由 Lead 回填共享清单。

## 三、硬规则

1. **数学零改动**：从源块复制全部 `$...$`、`\be...\ee` 及其中每个字符（含 `\nonumber`、`\\`、上下标、括号）。数学零改动不是「意思对就行」，是机器比对的多重集逐项相等。
2. **行内数学一一对应**：源块中每个 `$...$` 片段在译文中恰好出现一次（检查脚本按去空白字符串排序比对）。不要新增原文没有的行内数学（如把普通文本 `(2,0)` 写成 `$(2,0)$` 会失败）。
3. **`\label/\ref/\cite` 原样**：参数不改、不增删；`\cite` 多 key 时的空格也保留。译注里不写 `\cite`。
4. **环境同数**：eqnarray 个数、`\begin{figure}` 及各环境配对数与源块一致；`\begin{center}` 可省；`equation/align/...` 原文未用，译文也不得新造。
5. **要译的人话**：节标题、正文、图注、致谢、`{\it ...}`/`{\bf ...}` 修饰的词、`\includegraphics` 外的排版参数保持，文件名按契约改 `youngsu2emb.pdf`。
6. **不要译的**：数学、`\cite` 键、`\label` 名、图内 EPS 标签（图是图片，不改内容）。
7. **译注**：每块恰好 3 条 `\zhnote{[来源：…] …}` 或 `\zhnote{[译者按：…] …}`，按契约的译注计划放在相应句子处；每条 40–160 字；不得放在 `\be...\ee` 内；不得含未配对花括号。
8. **标点文风**：全角标点；中文之间不得半角 `,;:!?`；英文术语与汉字间的半角空格；术语按 glossary；不得写 `TODO`/`待补`/`待核`/`XXX`/`???` 等残留标记。
9. **语气**：保留 conjecture / checked / evidence 的强度；不补证明、不增删论证、不美化原文。

## 四、收尾自检（必须真实跑）

```bash
python 工程文件/work/tools_checkchunks.py chNN
```

结果写入 `工程文件/work/handoff/chNN.md`：PASS/FAIL、汉字数、译注数、发现的问题与修正。PASS 才收块。Lead 再跑：

```bash
python 工程文件/work/tools_checkchunks.py
python 工程文件/work/tools_matheq.py
python 工程文件/work/tools_langcheck.py
```

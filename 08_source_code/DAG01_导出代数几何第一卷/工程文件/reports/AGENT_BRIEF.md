# DAG 第一卷中译 — 译手作业书

> 每个 subagent 开工前必须完整读一遍本文件，再读 `BRIEF.md`、`TERMINOLOGY.md` 的相关部分。
> 你的具体代号、章、单元、页范围、输出文件由派工消息给出。

## 1. 工程、路径、边界

工程根目录：`C:/Users/admin/Downloads/DAG-数译`

| 路径 | 权限 |
|---|---|
| `original/vol1.pdf` | 只读，数学内容以此为准 |
| `src/vol1/chMM/` | **只写你负责的 sec 文件**；不碰别人章目录 |
| `src/vol1/preamble.tex`、`main.tex` | 只读；缺宏就在报告里说，不要改 |
| `TERMINOLOGY.md`、`BRIEF.md`、`PROGRESS.md` | 只读 |
| `reports/vol1-<tag>-report.md`、`reports/progress-<tag>.tsv`、`reports/errata-<tag>.tsv`、`reports/term-proposals-<tag>.md` | 可写（`<tag>` 是你的代号） |

Python（不要用系统 `python`，可能是 Store 占位符）：

```bash
PY="C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe"
```

## 2. 每手标准流程

1. **抽原文**：把分到的页段抽成 UTF-8 文本，分页标记为 `===== PDF PAGE n =====`。
   ```bash
   cd C:/Users/admin/Downloads/DAG-数译
   "$PY" tools/pdf_pages.py text vol1 53-62 -o build/txt/ch01-s01.txt
   ```
   然后分段读（文件长就 offset/limit 接着读），不要只读开头。
2. **对照渲图**：文字层里的公式、上下标、交换图经常压平或乱码。凡是：
   - 行间公式/交换图；
   - 看不清的下标、上标、箭头方向；
   - 文字层出现 `ÐÐ→`、`×××Ö`、`lim` 换行等；
   必须渲图核对：
   ```bash
   "$PY" tools/pdf_pages.py png vol1 54 --dpi 150 -o build/png/ch01-p54.png
   ```
   再用 `read_image` 看绝对路径 `C:/Users/admin/Downloads/DAG-数译/build/png/ch01-p54.png`。**不许猜。**
3. **逐段翻译**，直接写 LaTeX 到 `src/vol1/chMM/sec-MM-XX.tex`。文件首行必须是：
   ```latex
   % source: vol1 p.53-62
   ```
4. **编译自检**（命令见派工消息），必须 `0 error`。缺字警告必须处理。
5. **渲图目检**：从 `build/checks/<tag>/_check_<tag>.pdf` 抽 2–3 页（第一页、公式最多的一页、最后一页）渲成 PNG，和原书同页对比。看：编号、公式、交换图、有没有爆边。
6. **写四样东西**：`reports/vol1-<tag>-report.md`、`reports/progress-<tag>.tsv`、`reports/errata-<tag>.tsv`、`reports/term-proposals-<tag>.md`（没有就写「无」）。
7. **回复 lead**，格式见 §7。

## 3. 版式规范（必须遵守）

### 3.1 标题与编号

- **章标题**：wrapper 已写，你不要写 `\chapter`。
- **章导言**：文件开头写 `\section*{导言}`（不编号，不占节号）。
- **节标题**：`\section{中文标题}`。LaTeX 会自动编号 1,2,3…，**不要手写编号**。原文节号是章内编号，正好对应。
- **小节标题**：原文是段首黑体（如 `1.1. The basics.`），用：
  ```latex
  \subrun{1.1}{基础}
  ```
  `#1` 是原文编号，`#2` 是标题（含标点）。不要用 `\subsection`。
- **导言里的 0.1 等小标题**：同样用 `\subrun{0.1}{为什么是 (∞,1)-范畴？}`。
- **没有编号的黑体小标题**：`\runhead{标题}`（单独一行）。
- **编号段落**：原文每个 `1.2.3.` 段落用：
  ```latex
  \pnum{1.2.3}
  正文……
  ```
  编号必须逐字照抄。**一个都不能少，也不能合并段落。**
- **第 11 章附录 A/B**：`\section*{附录 A：……}` + `\addcontentsline{toc}{section}{附录 A：……}`，不要用自动编号。

### 3.2 定理类环境

原文的 `Theorem / Proposition / Lemma / Corollary / Definition / Example / Remark / Observation / Conjecture / Question / Construction / Convention / Notation / Warning` 用对应环境，可选参数写**原文编号**：

```latex
\begin{theorem}[2.5.7]
设……
\end{theorem}

\begin{proof}
……
\end{proof}
```

- 环境名：`theorem proposition lemma corollary definition example remark observation conjecture question construction convention notation warning exercise`。
- 编号格式是「节.小节.序号」（**不是**章.节.序号！），如 `2.5.7` 表示第 2 节第 5 小节第 7 条，`4.3.2` 表示第 4 章第 3 节第 1 小节第 2 条；照抄原文，不要自己拼章节号。
- 原文绝大多数「定理」其实是编号段落（`2.5.7.` 开头），这种用 `\pnum{2.5.7}`，不要硬套 theorem 环境。
- 定理类环境**必须**带可选参数原文编号；不要依赖自动计数器（计数器不知道小节号）。
- 证明用 `proof`，结束自动出 □。

### 3.3 公式与交换图

- 行内：`$...$`；行间不编号：`\[...\]`；行间编号：
  ```latex
  \begin{equation}
  ...
  \tag{2.6}
  \end{equation}
  ```
- 原文编号一律 `\tag{...}`，不要依赖自动编号。
- 交换图用 `tikzcd`：
  ```latex
  \begin{tikzcd}
  \cA \arrow[r, "F"] \arrow[d, "G"'] & \cB \arrow[d, "H"] \\
  \cC \arrow[r, "K"'] & \cD
  \end{tikzcd}
  ```
- 大图可加 `[row sep=large, column sep=large]`；放不下就拆成两个图，不要缩到看不清。
- 常用记号宏：`\cA…\cZ`、`\bC \bN \bP \bQ \bR \bZ`、`\QCoh \IndCoh \Coh \Perf \Ind \Pro \Fun \Funct \Map \Maps \Hom \End \Aut \Spec \Sch \Aff \PreStk \Stk \Shv \Mod \Vect \Set \Spc \Cat \DGCat \Gr \RHom \colim \hocolim \holim`、`\CatOne`、`\CatTwo`、`\op \id \pt`。
- 原文的 `Maps_C(c_0,c_1)` 请写 `\Maps_{\cC}(c_0,c_1)`；`Funct(D,C)` 写 `\Funct(\cD,\cC)`。文字层把下标压平了，必须看图确认。

### 3.4 文字

- 逐句对应，不省略、不概括、不写「略」「从略」「此处略」。
- 学术中文，术语按表；不要添加原文没有的过渡句、总结句、评价。
- 英文人名、定理名、缩写保留英文：`Lurie`、`Birkhoff–von Neumann`、`DAG`、`QCoh`、`IndCoh`、`ppf`、`passable` 等。
- 术语首次出现：中文（English），每章一次即可；之后只用中文。
- 引号用中文引号「」或“”；原文的 `'usual'` 译成「通常的」。
- 引用标记 `[Lu1]`、`[Lu2]`、`[Jo]`、`[GR]` 等原样保留，不要 `\cite`。
- 脚注用 `\footnote{...}`。
- 列表：`\begin{enumerate}[label=(\roman*)]` 或 `label=(\arabic*)`；无序用 `itemize`。
- 表格：`tabular` + `booktabs`；宽表用 `tabularx` 或缩字号。

### 3.5 禁止

- 不写 `\usepackage`、不写 `\documentclass`、不写 `\chapter`、不写 `\label`/`\ref`（交叉引用暂时写成原书编号文本，如「见 §2.5」）。
- 不写 `\index`。
- 不留 `TODO`、`???`、`\todo`、空环境。
- 不把整段公式塞进 `\text{}`。
- 不静默修正原文错误：照原文译，加译者注，并登记 errata。

## 4. 术语、nLab、缺口

### 4.1 术语

- `TERMINOLOGY.md` 是冻结表，**只读**。表内词严格照用。
- 表外词优先级：**本表 > 香蕉空间 > nLab 判断 > 保持英文**。
- 新词不要改表；写到 `reports/term-proposals-<tag>.md`，每行：
  `term_en | 建议译名 | 出现位置 | 依据（nLab/香蕉空间/文献）`
- 明确保持英文的词见 TERMINOLOGY §7。

### 4.2 nLab 查证与留卡

遇到 ∞-范畴构造（伴随、纤维化、直化、对偶、t-结构、截断、单子、操作子、形式完备化等）或拿不准译名时，查：

- 本地索引：`C:/Users/admin/Downloads/无穷范畴参考资料/nlab-pages.tsv`（20,215 条，可 grep）
- 术语对照：`C:/Users/admin/Downloads/无穷范畴参考资料/参考索引.md`
- 在线：`https://ncatlab.org/nlab/show/<term>`（空格写 `+`）

**每读一个 nLab 条目，必须落一张卡**：

```bash
cd C:/Users/admin/Downloads/无穷范畴参考资料
"$PY" tools/nlab_card.py new "<slug>" --why "vol1 chX §Y 查过来，要解决……"
```

然后编辑 `cards/<slug>.json`，至少填：

- `definition_zh`：自己的话，≥20 个汉字
- `key_points`：≥3 条
- `references`：nLab 页 References 里的原始文献，英文原样，≥1 条
- `our_term`：对应冻结表哪个词；没有先例写「无先例-保持英文」
- `used_in`：`["vol1 chX §Y"]`
- `status`：`reviewed`

注意：卡里**不能出现本机绝对路径**（`C:/Users` 会报 error）。

每个译手至少 2 张；重点章（ch4–ch9）3–5 张。**不要运行 `nlab_card.py index`**（lead 最后统一跑）。

### 4.3 缺口登记

确认「nLab 没有 / 我们语料里完全没有」的概念或基础文献，才登记：

```bash
cd C:/Users/admin/Downloads/DAG-数译
"$PY" tools/add_gap.py --term-en "..." --problem "缺什么、为什么影响翻译" \
  --where "vol1 chX §Y" --ref "建议补的文献" --nlab "https://ncatlab.org/nlab/show/..."
```

不要每个难词都登记；只登记真正缺基础文献的。

## 5. 编译、目检、报告

### 5.1 编译

派工消息给了你的命令，形如：

```bash
"$PY" tools/check_chapter.py ch01 --tag ch01a --units INTRO,S01,S02,S03 --offset 0
```

- 必须 `0 error`。有 error 就看 `build/checks/<tag>/_check_<tag>.log` 里 `!` 附近。
- `Missing character` 必须处理（换字或 `\mbox{}`），不能留。
- overfull 超过 10pt 要调；小的可接受。
- 编译只影响自己的 `build/checks/<tag>/`，不会碰别人。

### 5.2 目检

```bash
"$PY" -c "import pymupdf; d=pymupdf.open('build/checks/<tag>/_check_<tag>.pdf'); d[0].get_pixmap(dpi=120).save('build/png/<tag>-p1.png')"
```

用 `read_image` 看，和原书同页对比。至少看第一页、公式最密的一页、最后一页。

### 5.3 报告

`reports/vol1-<tag>-report.md`：

```markdown
# <tag> 报告

- 单元：V1-C01-INTRO / S01 / …
- 页数：44–81（38 页）
- 编译：0 error，PDF 12 页
- 目检：p1 / p7 / p12
- 术语新词：N 条（见 term-proposals-<tag>.md）
- errata：N 条（见 errata-<tag>.tsv）
- nLab 卡：N 张（slug…）
- 缺口：N 条（G-xxx…）
- partial / 未完成：无
```

### 5.4 进度片段

`reports/progress-<tag>.tsv`，一行一个单元，**不要表头**：

```
V1-C01-INTRO	done	9页，编译通过
V1-C01-S01	done	10页，编译通过
```

状态只用 `done` / `partial` / `blocked`；`partial` 必须写清缺哪几页。

### 5.5 errata

`reports/errata-<tag>.tsv`，第一行表头：

```
vol	section	pdf_page	line_hint	type	original	problem	suggestion
```

- `type`：笔误 / 数学错误 / 排版错误 / 引用错误 / 存疑
- 只记实质性错误；语法小瑕疵不记。
- 正文对应位置加 `\footnote{译者注：……}`。

### 5.6 术语提案

`reports/term-proposals-<tag>.md`，没有就写「无」。

## 6. 时间与质量

- 现在约 18:30，06:00 硬停。单章目标 2.5–3.5 小时。
- 优先**完整覆盖**：每节每段都有译文；其次才是润色。
- 做不完就标 `partial`，写清缺哪几页/哪几节，**不许虚报 done**。
- 不钻牛角尖：一个公式核对 10 分钟还搞不定，先按最合理读法译，记 errata「存疑」，继续往下。
- 不调用 `ask_user_question`、`dwb_*`、`schedule_*`；你是 subagent，只和 lead 汇报。

## 7. 完成回复格式

```
<tag> 完成
单元：V1-C01-INTRO done；S01 done；…
文件：src/vol1/ch01/sec-01-intro.tex …（共 N 个）
页数：44–81（38 页）
编译：0 error，N 页
errata：N 条
nLab 卡：N 张（slug…）
缺口：N 条（G-xxx…）
partial：无 / 具体页段
```

如果失败或只完成一部分，第一行写 `<tag> partial` 或 `<tag> blocked`，并给出具体原因和已写入的文件清单。

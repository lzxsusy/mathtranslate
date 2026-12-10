# SPEC：手写页 → 英文转写 + 中译（逐块对齐）

本文件是给执行翻译/转写的 agent 的**唯一作业说明**。先读完再动手。

## 0. 你在做什么

底本是 Gregory W. Moore 2008 年 3 月在 Trieste（SISSA/ICTP 讲座）**手写**的讲义第一讲，
共 34 页扫描图，无文字层。你要做的是：**看着手写页图，把页面上的英文原样转写成文本
（公式写成 LaTeX），再逐块译成中文**，输出一个 JSONL 片段。

- 页图（唯一真值）：`_local/pages/p01.png … p34.png`（150 dpi）
- 同内容的**排版版**讲义（只用来查术语/补全看不清的符号，**不得照抄句子**）：
  `C:\Users\admin\Downloads\gmoore\01_lecture_notes\TriesteLectures_March28_2008.pdf`
  读法：`python -c "import fitz;d=fitz.open(r'...');print(d[N-1].get_text())"`
  （排版版 §1–§2.5 与本讲手写页大致对应；手写页上的话常常就是排版版某句的草稿。）
- 术语表：`工程文件/work/glossary.tsv`（**必须遵守**，出现表里的词一律用给定中文）

## 1. 转写规则（英文侧）

1. **只写字面上的东西**：手写页上的英文、公式、符号、图注、箭头标注都要转写；
   作者划掉的字不写；页眉页码（如 `-4-`）不写。
2. **公式一律 LaTeX**，行内 `$...$`。多行推导合成一句时用 `\begin{aligned}...\end{aligned}`，
   但**优先拆成多个块**（一个公式块一个块），不要硬塞。
3. **看不清**：该处写 `〔?〕`；能猜出但没把握，写 `〔?猜〕`，并在该块的 `notes` 里说明。
   一个块里 `〔?〕` 太多（超过 2 处）就把 `confidence` 降为 `low`。
4. **不要补全**作者没写的内容：不补推导步骤、不补定义、不补文献。
5. **不合并跨页**：每页的块只写本页内容。
6. **图**（如 keyhole region、Siegel 上半平面、基本域示意）：用一行文字描述代替，
   `kind` 记 `figure`，形如 `[figure: keyhole region] 上半平面中 |τ|>1、|Re τ|<1/2 的阴影区域，并标出 −1/2、1/2、i`。
7. 顺序＝从上到下、从左到右；页内的标题/编号（`2.`、`a.)`、`Remark:`）单独成块时 `kind` 用 `heading`。

## 2. 分块（block）粒度

- 一个块 = 一个完整意思：一句话、一条公式（连同它的引导语）、一个小标题、一个图注。
- 单块 `en` 不超过 **600 字符**；超了按逻辑拆开（仍须各自成句，不许半句）。
- 页内块从 `b01` 起顺序编号。

## 3. 中译规则

1. **书面语**：不用「咱们」「说白了」「其实吧」；数学写作的 `we` 译「我们」。
2. **逻辑连接词必须各自译出**：`Thus/Hence/Therefore/In particular/Consequently/It follows that/
   Conversely/On the other hand/Nevertheless` → 因此/从而/所以/特别地/于是/由此可得/反之/另一方面/尽管如此。
3. **不替作者下判断**：`we expect` 译「我们预期」，不译「可以证明」；`clearly` 译「显然」，不删。
4. **术语**：先查 `glossary.tsv`；表里没有的，按库内惯例（模形式、配分函数、BPS 态、谱流…）
   给一个译名并写进该块 `terms` 字段，同一术语全篇只用一个译名。
5. **人名、定理名、软件名不译**（`Narain`、`Siegel`、`Dedekind`、`Jacobi`、`Eisenstein`、`Rademacher`）。
6. **公式保持 LaTeX 原样**，中文里不译公式内部符号；公式与中文之间不加空格，但公式作主语时后加空格。
7. **标点全角**（`，。；：`），公式内部用半角。
8. 直译优先，读不顺再调语序；**不许增删信息**，原文一句中文也一句（可拆句，但要能对上）。
9. 手写页有些地方是电报体（`GOAL`、`UV→IR`、`Current state of the art:`），中文也保持简省，
   不要扩写成完整论文句。

## 4. 输出格式（JSONL，UTF-8，一行一个对象）

```json
{"id":"SY04-07.p02.b01","page":2,"para":1,"kind":"prose","section":"1","en":"...","zh":"...","terms":["modular form"],"notes":"","confidence":"high"}
```

| 字段 | 说明 |
|---|---|
| `id` | `SY04-07.pNN.bMM`，页两位、块两位 |
| `page` | 手写页页码（1–35，PDF 页序） |
| `para` | 该页内的块序，从 1 起（与 id 的 bMM 一致） |
| `kind` | `title` / `heading` / `prose` / `equation` / `definition` / `remark` / `example` / `figure` / `note` |
| `section` | 手写页上能看出的节号（`1`,`2`,`3`…）；看不出就沿用上一页并写 `notes` |
| `en` | 英文转写（可含 `$...$`） |
| `zh` | 中译 |
| `terms` | 本块用到的**术语英文原形**数组，没有就 `[]` |
| `notes` | 转写存疑处、术语选择、与排版版的差异；无则 `""` |
| `confidence` | `high` / `medium` / `low` |

只输出**你负责的页**，一行一块，不要表头、不要注释、不要 markdown 代码块围栏。

## 5. 自检（交回前必做）

- `python -c "import json;[json.loads(l) for l in open('frag.jsonl',encoding='utf-8')]"` 全行能解析；
- 每页块数 ≥ 3（空白页除外），块序 id 连续；
- 抽查：把 `en` 里的 `$...$` 去掉后，句子读得通；`zh` 里没有半角逗号句号；
- 每页至少回看一次原图，确认没有漏掉页脚的小字注（手写页底部常有旁注）。

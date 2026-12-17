# W06 · Witten《Gauge Theory and Geometric Langlands》（Strings 2006, Beijing）版式标注·中英对读语料

> 工作代号：**W06**　工程根：`D:\数译发布\gitee_shuyi\papers\WIT-2006-BEIJING-LANGLANDS`
> 版本：2026-12-17 v1　组长：lead

## 0. 这是什么任务

底本是 Witten 在 Strings 2006（Beijing）的报告幻灯片 PDF，共 **48 页**（842 × 595 pt，4:3），
页眉/页脚无页码，末页 p.48 重复首页标题。PDF 元数据自称 `witten.ppt`，创建于 2006-06-26。
**注意：不是 2009 年。** 底本 PDF 与页面位图是 L4 证据，只留本机：
- 原 PDF：`C:\Users\admin\xwechat_files\wxid_x0ix6rgox7aq22_4797\business\favorite\temp\Witten_Gauge_Theory_Geometric_Langlands_Strings2006_Beijing.pdf`
- 只读工作副本 / 页图：`C:\Users\admin\Downloads\witten_beijing_2006_work\source.pdf`、`...\pages\pNNN.png`（120 dpi，1404×992）
- 原始版式 run 表（已由 lead 生成）：`工程文件/work/layout/layout_runs.jsonl`、`layout_slides.jsonl`、`source_meta.json`
- 抽取脚本：`tools/extract_layout.py`（PyMuPDF 1.24.10）

“制作成语料”不是把 PDF 转成一坨 txt。本工程的交付是：

1. **可回源的逐块英中对照语料**：每条含页、块、原文（含 LaTeX 公式）、中译、版式属性（颜色/斜体/粗体/字号/对齐/flags）。
2. **版式与学术批注**：重点记录原 PDF 排版层面的现象（颜色承担语义、字体混排、公式是位图、细线残片、说明文字过小、重复页等），兼及原文疑点、术语与技术背景。每条批注有编号、锚点（页/块）、类别、依据。
3. **可读的排印成品**：由上述单一真值生成的 `deliverables/WIT-2006-BEIJING-LANGLANDS_中英对读校注本_v1.0.pdf`（XeLaTeX，A4），并附机器可读 JSONL/TSV。
4. 术语表、底本说明、QA 报告、交付报告、可复现构建脚本。

**不做什么**：不重译整篇 KW06 长文（仓内 SY02-37 已有 176 页译注本，直接引用）；不把底本 PDF/页图/嵌入位图原样入仓；不改动本工程以外的仓内文件（登记/README 由 lead 处理）。

## 1. 仓内先行材料（先查再写，批注要有据）

- `08_source_code/SY02-37_电磁对偶与几何Langlands纲领（Kapustin–Witten）/`：同一篇 KW06 的完整中译注本。**首选**。
  - `README.md`、`工程文件/GLOSSARY.tsv`（111 条术语，列：组/英文/中文/一句话定义/首现/易混淆点）
  - `思路导读/思路导读.tex`（6 页导读；如 $\Psi$ 特殊值表、三种 twist、eigenbrane 等）
  - `注疏/译注汇编.md`（例如含 $\Psi={\rm Re}\,\tau+i\,{\rm Im}\,\tau\cdot\frac{t-t^{-1}}{t+t^{-1}}$ 的推导，约第 517 行）
  - `翻译源码/`（分章 tex；引用时给相对路径+行号或节号即可）
- `papers/WIT-2021-ATIYAH-LANG/`：Witten 2021 INI 演讲中英译注本（版式/译名/批注先例）。
- `datasets/kw06/`：KW06 的 67 张资料卡（`cards/`、`MAP.md`、`README.md`）。
- 其他 Witten 相关：`08_source_code/SY02-108_镜对称希钦方程与Langlands对偶（Witten）/`、`SY02-51_规范理论与朗兰兹对偶/`、`SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）/`、`SY02-62_从六维看几何朗兹（Witten）`、`SY03-20_规范理论与几何Langlands续谈/`、`SY05-25_镜像对称、Hitchin 方程与朗兹对偶/`。
- 规范：`01_corpus_zh/数语规范/README.md`（一术语一译名、首次出现给原文、记号登记）、`01_corpus_zh/数语规范/TERMS.tsv`、`04_playbook/01_数学文献翻译纪律.md`、`51_优质语料采集与再加工_2026-12.md`。
- 相关公开文献（用于史实核注；引用要写清）：Goddard–Nuyts–Olive 1976/1977；Montonen–Olive 1977；Vafa–Witten 1994（hep-th/9408074）；Kapustin–Orlov 2001（hep-th/0109098）；Strominger–Yau–Zaslow 1996（hep-th/9606040）；Kapustin–Witten 2006（hep-th/0604151）。**不确定的细节宁可不写，不许编造页码/结论。**

> 引用仓内依据的写法示例：`SY02-37 工程文件/GLOSSARY.tsv 第11行`、`SY02-37 注疏/译注汇编.md 第517行`、`SY02-37 思路导读/思路导读.tex 第209行`、`datasets/kw06/README.md`。引用底本版式依据写 `底本 p.N 页图` 或 `layout_runs.jsonl W06-SNN-RNN`。

## 2. 底本观察（lead 已核实，可直接用，也可自行复核）

- 48 页；文本 run 511 个（去纯空白）；内嵌位图共 8 个，分布在 p.29(1)、p.35(1)、p.37(3)、p.38(1)、p.40(2)；其余为文字/矢量线。
- **大量数学符号是位图或上下标 run**：例如 p.37 的 `${}^{L}G_{\mathbb C}$`、`(A,\phi)`，p.38 的 `${}^{L}G$` 在文字层中缺失；pdftotext 会把 ∞ 抽成 `1`（p.21）。一律以页图为准。正文里形如 `${}^{L}G$` 是左上标 L。
- p.1 与 p.48 同为标题页（重复，可作收束页）；p.1 标题红色 44 pt、青色细框；p.48 同。
- 全片颜色不是装饰而是**语义配色**：六点提纲与其后逐点展开用同色呼应；多处整段斜体复述六点原文（p.16, p.22, p.25, p.32, p.42, p.43）。
- 排版瑕疵/特征候选（请在本页批注里落实到具体页）：
  - p.12 的参考文献是超链接样式（青色下划线词），标点空格不匀（`Caltech) ,`、`) .`）；书目正文大小 24 pt 与正文 32 pt 不同。
  - p.16 写 `N=4 SYM is SU(4)`，漏了下标 R；p.18 同页则写 `SU(4)_R`。
  - p.15 的(5)(6)有浅蓝细框；p.10 正文块也有浅橙细框；p.34 文字引用了 solid/dashed line，但画面右侧只有两根 0.6/2.6 pt 的竖线残片，疑似复合膜示意图丢失/错位（**不是正常图例**，需批注）。
  - p.21 行内公式用 Arial 拼写且 `+4π i/e²` 前缺空格；同页 `Ψ` 大小写混用（`ψ`/`Ψ`）；∞ 被文字层错抽。p.20/21 的公式字体与 p.29/35 的 Computer Modern 位图公式不统一。
  - p.23/24/44 `hyper-Kahler` 无变音符号（Kähler）；p.37 `zerobrane` 连写，p.36 等 `eigenbrane` 连写。保留原文并在批注说明。
  - p.40 说明文字仅 18 pt，较正文小近一半；图中 `I × C` 写作 `I times C`；图标签 C/P 为位图/对象。
  - 多个 `-` 兼作连字符/减号，`--` 与 en dash 混用；弯引号 `‘t Hooft` 与直/弯不一。
- 这些只是线索，不是上限。欢迎补充你负责页里的新发现；**每条必须能回页图/坐标核对**。

## 3. 单一真值文件与格式（所有角色都只写这些路径）

工作分三段（每段 16 页），由三位对读译注员并行完成。每段两份 TSV：

### 3.1 `工程文件/work/blocks/sNN-sMM.tsv`（逐块对照，UTF-8，无 BOM，TAB 分隔，首行表头）

列（11 列，顺序固定）：

| 列 | 说明 |
|---|---|
| `slide` | 1–48，整数，递增 |
| `block` | 该页内块号，两位字符串 `01`,`02`,…，按阅读顺序连续 |
| `kind` | `title`（封面/标题，仅 p1、p48）、`byline`（作者/会议）、`body`（正文段）、`item`（编号提纲项，如六点里的(1)…(6)）、`display_math`（独立公式行）、`reference`（书目）、`caption`（图说明/图注）、`diagram`（纯图示的描述性占位块） |
| `color` | 主色，6 位小写 hex（无 `#`），取自 `layout_runs.jsonl` 的 `color`；同段多色时优先按颜色/语气拆块；确实不可拆填 `mixed` |
| `italic` | `y` / `n`；整块为斜体才 `y`；块内个别词斜体用 `\emph{…}` 写在 `en`/`zh` 里，此列填 `n` |
| `bold` | `y` / `n`；同上，块内个别加粗用 `\textbf{…}` |
| `size_pt` | 主字号，数字（32、36、44、40、28、24、18 等）；同段两种字号拆块或取主字号 |
| `align` | `left` / `center` / `right` |
| `flags` | 分号分隔的小写标签，可为空：`boxed`（有边框）、`image-math`（公式是位图）、`duplicate`（p48）、`mixed-font`（同句混字体）、`small-caption`、`dangling-rule`、`link-underline` 等；无则空 |
| `en` | **英文原文归一化转写**（见 §4） |
| `zh` | **中文译文**（见 §4） |

要求：
- 48 页一页不漏、一页不多。每页至少 1 块。语义完整：不要把一句话无故腰斩，也不要一段合成超大块。原页上的每个段落/编号项/独立公式/图注都要覆盖。空行分段、缩进不单独成块。
- 块内不得有实际换行或 TAB；如需分段请拆成两块。LaTeX 命令允许，但不要写 `%` 注释；字面 `%` 用 `\%`，`&` 用 `\&`，`#` 用 `\#`，`_` 在文本模式用 `\_`。
- `en`/`zh` 中不要用 Markdown 的 `**` 或 `*`；强调用 `\emph{}`/`\textbf{}`。
- 图示：非文字对象不硬塞进前后正文；用一个 `kind=diagram` 块，`en` 写客观英文描述（方括号形式，如 `[Hand-drawn loop labelled $S$ …]`），`zh` 写对应中文描述。图上若只有标签，也在描述里写出。纯图无数值公式则不编造公式。

### 3.2 `工程文件/work/annotations/sNN-sMM.tsv`（批注，UTF-8，TAB，首行表头）

列（8 列）：

| 列 | 说明 |
|---|---|
| `id` | `W06-N000` 三位递增；编号范围见任务分派，不得重号 |
| `slide` | 主锚点页 1–48；跨页批注只挂主锚点，正文里可写“另见 p.N” |
| `block` | 该页块号（两位数字）；若为整页级批注填 `00` |
| `kind` | `排版` / `原文` / `术语` / `物理` / `数学` / `史实` / `关联` |
| `title` | 简短中文标题，≤30 字 |
| `text` | 中文批注正文 1–4 句，具体信息，可含行内 `$...$`；禁用空话（“很重要”“值得注意”）；禁 TAB/换行 |
| `basis` | 依据：页码图/run id/仓内文件+行号/文献编号。不得写“常识”“网上”。每条必须有可核查依据 |
| `confidence` | `high` / `medium` / `low` |

批注要求：**少而硬**，宁缺毋滥。每段 16 页建议 14–22 条（全片 45–65 条），其中 **≥1/3 是 `排版` 类**（用户明确要求对排版很多东西做批注），其余覆盖原文疑点、关键术语、物理/数学解释、与仓内材料的关联。每条锚到具体页/块；跨页现象选主锚点并在正文写“另见”。同一现象不要换页重复计数；若六点提纲在 p.13–15 与展开页重复出现，可由各处负责人在相应页批注其“颜色/斜体回指”，但不要复述同一长段。
**严禁**把猜测写成断言：不确定的原文用词/排版读法写“疑为…，待核”，confidence=medium/low。

### 3.3 `工程文件/work/qa/translator_A.md` 等（可选但建议）

写完自检：列出漏页/疑点/自检计数。不要写成长报告。

## 4. 转写与翻译规则（硬要求）

### 4.1 英文 `en`
- 与 `pages/pNNN.png`（及 `layout_runs.jsonl`）逐句核对；**行末断行删除并并回段，行中连字符若原词本身有则保留**（`four-dimensional`、`zero-\nbranes`→`zerobranes` 按原词；`N=4 super Yang-\nMills`→`N=4 super Yang-Mills`；`non-\ntrivial`→`non-trivial`）。多个空格归一为一个（标题/公式居中所需缩进不保留）。
- 保留原文拼写、大小写、语气、省略号、所有限定词；不润色、不补词、不改错。原文里的 `Kahler`、`zerobrane`、`SU(4)`（p16 无 R）照写。引号可保留原弯引号 `“ ” ‘ ’`。`‘t Hooft` 的 `‘t` 按原文。
- 行内数学写成 LaTeX：变量、上下标、公式、群名等；普通英文仍为英文。例如：
  - p.5 `simple Lie group $G$ and a “dual” group often called ${}^{L}G$`
  - p.5 `pairs $SU(N)$ with $SU(N)/\mathbb{Z}_N$, $E_8$ with itself, $SO(2n+1)$ with $Sp(n)$`
  - p.11 `level $k=-h$`
  - p.13 `$\mathcal{N}=4$ super Yang-Mills`？——**不**：底本显示为普通 Arial 的 `N=4`，用 `$N=4$`；`TQFT’s` 保留撇号；`$\mathbb{CP}^1$`
  - p.17 `$Q^2=0$`, `$Q$`, `$T$`
  - p.18 `$SU(4)_R$`（仅本页原文有下标 R）, `$N=4$`
  - p.20/21 `$Q=uQ_1+vQ_2$`、`$t=v/u$`、`$\tau=\theta/2\pi+4\pi i/e^2$`、`$\psi$`、`$\Psi\to(a\Psi+b)/(c\Psi+d)$`、`$\Psi=0$`、`$\Psi=\infty$`
  - p.22 `$M_4$`, `$\Sigma$`, `$\sigma$-model`
  - p.23 etc `$M_H$`（H 下标）、`$(4,4)$`
  - p.30–31 `${}^{L}G$`、`${}^{L}R$`、`$U(1)$`、`$G$`
  - p.37 `${}^{L}G_{\mathbb{C}}$`、`${}^{L}G$`、`$(A,\phi)$`；p.38 `${}^{L}G$`
  - p.41 `$G$-bundle $E$`；p.29 `$F=\star d\left(\frac{1}{|\vec{x}|}\right)$`；p.35 `$LB=B\otimes V$`；p.40 `$I\times C$`、`$C$`、`$P$`
- 公式细节以图为准：p.29 是 `F = \star d(1/|\vec{x}|)`（x 上有箭头）；p.35 是 `LB = B\otimes V`；p.21 的无穷是 `\infty`。不要照抄 pdftotext 的错字（∞ 被抽成 1）。
- 源页无标题的正文页不要擅加标题。`kind=body` 即可。

### 4.2 中文 `zh`
- 信、达、雅兼顾的学术口语翻译：Witten 是在讲报告，保留 “roughly speaking”“I will call…”“There actually is one further trick”等语气，不变成干巴巴的定义堆砌；但不得增删论证、把猜想译成定理、把 should 说成 is。
- 学术术语优先用 SY02-37 GLOSSARY 与 `01_corpus_zh/数语规范/TERMS.tsv`（**SY02-37 GLOSSARY 已有条目一律以它为准**）：geometric Langlands = 几何 Langlands；Langlands dual group = Langlands 对偶群；GNO 双群；gauge group = 规范群；gauge theory = 规范理论（或规范场论视上下文，本工程统一“规范理论”）；flat connection = 平坦联络；automorphic representation = 自守表示；conformal blocks = 共形块；current algebra = 流代数；twist/twisting = 扭化；TQFT/topological field theory = 拓扑场论（不写“拓扑量子场论”）；$N=4$ supersymmetric Yang–Mills = $N=4$ 超对称杨–米尔斯理论；S-duality = S-对偶；sigma model = $\sigma$ 模型；Hitchin moduli space = Hitchin 模空间；stable Higgs bundle = 稳定 Higgs 丛；hyper-Kähler manifold = 超凯勒流形；mirror symmetry = 镜像对称；Wilson operator/loop = Wilson 算子/圈；'t Hooft operator = 't Hooft 算子；line operator = 线算子；disorder operator = 无序算子；eigenbrane = 特征膜；electric/magnetic eigenbrane = 电/磁特征膜；zerobrane = 零膜；A-brane/B-brane = A-膜/B-膜；coisotropic = 余各向同性；coisotropic A-brane = 余各向同性 A-膜；canonical coisotropic brane = 典范余各向同性 A-膜；D-module = D-模；Hecke operator = Hecke 算子；Hecke modification = Hecke 修正（Witten 幻灯片写 Hecke transformation，正文可译“Hecke 变换（Hecke 修正）”，首次在批注说明）；Hecke eigensheaf = Hecke 特征层；fundamental group = 基本群；supercharge = 超荷；R-symmetry = R-对称；B-field = B-场。与 SY02-37 不一致时以它为准，并在批注或 QA 里记录。
- 专名保持原文/通行写法：Langlands、Goddard–Nuyts–Olive（GNO）、Montonen–Olive、Wilson、't Hooft、Hitchin、Calabi–Yau、Kapustin–Orlov、Strominger–Yau–Zaslow（SYZ）、Beilinson、Drinfeld、Frenkel、Gaitsgory、Nekrasov? 等。
- 中文标点全角；数学公式与英文词之间按仓库习惯留一个半角空格（如 `$G$-丛`、`Hitchin 模空间`、`S-对偶`）。引用原文编号如 (1) 保留半角括号形式可作 `（1）` 或 `(1)`，同一文件统一即可（建议中文全角括号）。
- 对原文表面笔误/含糊处：**译文照原意，不悄悄修正**；加批注。

### 4.3 批注的“排版”类写什么（本工程特色）
记录可观察的版式事实及其阅读后果/风险，例如：颜色同义复用与阅读顺序、整段斜体的回指功能、字号层级不统一、行内公式用文字 run 拼 vs 位图公式、上下标错位/间距、嵌图与正文基线不一致、边框/下划线/超链接色、极小图注、孤立竖线残片、页末重复、标点间距、字形无变音、英文断词连字符与减号混淆。每条说清“在哪 + 原 PDF 是什么样 + 对读者/抽取/复排有什么影响”，必要时给 `layout_runs.jsonl` 的 run_id 或坐标。

## 5. 产出目录

```
papers/WIT-2006-BEIJING-LANGLANDS/
  README.md                          lead 终稿
  工程文件/BRIEF.md                  本文件
  工程文件/work/layout/…             lead 生成的原始版式层
  工程文件/work/blocks/sNN-sMM.tsv   对读译注员（3 文件）
  工程文件/work/annotations/…        各角色批注
  工程文件/work/qa/…                 自检
  工程文件/reports/…                 审校/编译/验收报告
  工程文件/底本说明.md 等            lead/测绘员
  data/…                             最终 JSONL/TSV（lead/语料员生成）
  源码/main.tex, preamble.tex, blocks/*.tex（由 TSV 生成或手写）+ 成品
  deliverables/WIT-2006-BEIJING-LANGLANDS_中英对读校注本_v1.0.pdf
  tools/…                            extract_layout.py, build_corpus.py, build_tex.py, validate.py
```

## 6. 三条红线

1. **不造**：不编原文、不编译文、不编依据；公式回页图；拿不准标疑。
2. **不越界**：只写 `papers/WIT-2006-BEIJING-LANGLANDS/` 下文件；不动别人 `git status` 里的脏文件、不动仓根 README/RELEASE_REGISTER/datasets/01_corpus_zh（由 lead 决定并统一收口）。不把底本 PDF、页图、嵌入位图原样拷入仓。
3. **交付即自检**：每个角色交回前自己读回文件（列数、TAB、页覆盖、编号连续、LaTeX 花括号/美元符平衡）。报「完成」时给：页/块/批注计数、疑点、文件路径。

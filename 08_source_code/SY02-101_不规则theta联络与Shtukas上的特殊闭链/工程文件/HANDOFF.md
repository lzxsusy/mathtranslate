# SY02-101 交接说明（HANDOFF）

> 工程：`08_source_code/SY02-101_不规则theta联络与Shtukas上的特殊闭链/`
> 成品：`成品/SY02-101_不规则theta联络与Shtukas上的特殊闭链.pdf`（112 页）
> 交付日：2026-12-05

## 1. 这一卷是什么

同一主题下的两篇合译，底本均为 arXiv 预印本，页码按卷合排（原书 A 1–29、B 30–90）：

| 篇 | 题名 | 作者 | arXiv | 原始页数 | 成品页 |
| --- | --- | --- | --- | --- | --- |
| 一 | Geometric Langlands for Irregular Theta Connections and Epipelagic Representations | Tsao-Hsien Chen（陈子祥）, Lingfei Yi（易凌飞） | 2407.20593v3 | 29 | 1–32 |
| 二 | Special Cycle on Shtukas and Categorical Trace | Zeyu Wang（王志宇） | 2509.05526v1 | 61 | 33–112 |

**主题线索**：篇一用 epipelagic 表示刻画「$0$ 处单值刚性」的 $\theta$-联络，证明对应的几何 Langlands 自动性，并给出 oper 侧（斜率以 $1/m$ 为界）的整体刻画；篇二在 Shtukas 上把「几何迹」与「范畴迹」等同，构造伪特殊闭链类，算出高阶 Rankin–Selberg 情形下的相交数。两篇共用「Hecke 特征层 + 谱分解 + 迹」这套语言，故合卷。

## 2. 目录结构

```
SY02-101_.../
├── 成品/            成品 PDF（唯一对外文件）
├── 源码/
│   ├── main.tex     装配文件（前导区 + 卷首 + 目录 + 两篇 + 参考文献）
│   ├── chunks/      a00–a09、b00–b21 共 32 块；a09 只有 .src.txt（参考文献不译）
│   ├── macros_A.tex 篇一宏块（原导言区抽出，定理名中文化）
│   ├── macros_B.tex 篇二宏块（mathfyz + mathzyw + envi 合并）
│   ├── refs_A.tex   ＝ chunks/a09.src.txt（amsrefs，33 条，不译）
│   ├── refs_B.tex   由 main.bbl 转来的 thebibliography
│   └── 源文/        arXiv e-print 原始 LaTeX（paperA.tex / paperB.tex / 三个 .sty / Bibliography.bib / main.bbl）
├── 工程文件/
│   ├── BRIEF.md     开工前的需求与版式约定
│   ├── HANDOFF.md   本文件
│   └── work/        通读笔记、疑点清单、glossary、definitions、chunks.json、contracts/、翻译规范.md
├── 资料卡/          00-速览、01-概念、02-命题、03-条款索引、04-术语文献勘误
├── 版权与署名.md
└── tools_*.py       生成与质检脚本（见下）
```

## 3. 怎么重编

```bat
cd 08_source_code\SY02-101_不规则theta联络与Shtukas上的特殊闭链
set PATH=C:\Users\admin\AppData\Local\Programs\MiKTeX\miktex\bin\x64;%PATH%
python tools_build_main.py trans          :: 由 chunks/*.tex 生成 源码/main.tex
cd 源码
xelatex main.tex && xelatex main.tex && xelatex main.tex
```

三遍都要跑（目录、交叉引用、`\ref` 编号在第二遍才定稿；`\zhnote` 的脚注编号在第三遍稳定）。

其它脚本：

| 脚本 | 作用 |
| --- | --- |
| `tools_build_main.py` | 生成 main.tex；`trans`（默认）用 `chunks/*.tex`，`src` 用 `chunks/*.src.txt` 做结构验证；第二个参数 `a`/`b` 只装配单篇 |
| `tools_check_chunk.py <id>\|all` | 逐块质检：数学片段多重集、`\begin/\end` 序列、label/ref/cite 多重集、汉字数、全角标点、`\zhnote` 条数 |
| `tools_make_chunks.py` | halo：从 `body_*.tex` 重切块（通常不必再跑） |
| `tools_make_macros.py` | 由原导言区重新生成 `macros_A.tex` / `macros_B.tex` |
| `tools_make_contracts.py` | 生成 `工程文件/work/contracts/<id>.md` |
| `tools_make_index.py` | 由 `main.toc`/`main.aux` 重新生成 `资料卡/03-条款索引.md` |

## 4. 关键工程决定（改之前请先读）

1. **字体固定用 `fontset=windows`（SimSun/SimHei/KaiTi）**：`\usepackage[UTF8,fontset=windows,scheme=chinese]{ctex}`。
   **机制澄清（2026-12-05 复核，先前结论有误）**：用 fandol 生成的 PDF 本身是好的——CJK 以 `CIDFontType0 + FontFile3(CFF)` 子集嵌入，mupdf / Adobe / Chrome 都能正常显示与抽取。问题出在**本机 poppler**（`pdftoppm/pdftotext/pdffonts`）缺 `poppler-data` 的 Adobe-GB1 语言包：遇到这类的 OTF/CFF 子集就报 `Syntax Error: Missing language pack for 'Adobe-GB1' mapping` 与 `No font in show/space`，随后**静默丢弃 CJK 字形**（预览出图变空白、`pdffonts` 也列不出这些字体，容易误判成"没嵌入"）。
   之所以仍固定用系统 TrueType（SimSun 走 `CIDFontType2` 子集），是为了让本机质检链（`pdftotext` 抽取、`pdftoppm` 出图、`pdffonts` 核对）在 poppler 与 mupdf 两种引擎下都可靠。若将来换机器或装上 poppler-data，fandol 也可用，但改字体前必须重新核对「poppler 与 mupdf 双引擎都能出中文」。
2. **两篇宏块各自分组**：`\begingroup \input{macros_A} … \endgroup`，因为两篇有 20 个同名冲突宏（`\cB`、`\cK`、`\tr`、`\wt` 等）。`\newtheorem` 是全局定义、分组压不住，故篇二的 `thm/prop/cor/conj` 改名为 `bthm/bprop/bcor/bconj`（共享计数器，显示编号不变）。
3. **`\DeclareMathOperator` 不能出现在正文**，篇二 125 处已改写为 `\newcommand{\x}{\operatorname{y}}`。
4. **超宽显示公式用 `{\small … }` 包住**（在 `\[` 前、`\]` 后，不动内部一个字符），不要为了排版改公式。
5. `\uppercasenonmath` 置空、中文定理名、`\contentsname` 等全部写在 `\makeatletter \AtBeginDocument{…} \makeatother` 里；`\@empty` 不能在正文 catcode 下写。
6. 题名与 `\part` 题名里的「θ」用 Unicode 字符 + `\newunicodechar{θ}{\ensuremath{\theta}}`，避免 `Missing character: There is no θ in font`。
7. `\vfuzz=3pt`、`\allowdisplaybreaks[2]`、`\emergencystretch=6em` 是为了压掉 1–2pt 级的 Overfull vbox 与断行不足；改小会重新出现 1–2pt 级别的报错。
8. 分篇扉页：amsart 原生 `\part` 只排一行小字，此处用 `\renewcommand{\part}` 改成居中扉页（`第\chinese{part}部分` + `\LARGE\bfseries` 题名 + 细横线），并手工写 `\addcontentsline{toc}{part}{\protect\tocpart{…}}` 保证目录仍有该行；改这段时注意 `\tocpart` 是 amsart 的目录格式命令。
9. 成品 PDF：112 页、1,008,927 字节、sha256 前 16 位 `a43504f31b314215`。

## 5. 质检现状（2026-12-05）

- 编译：3 遍 xelatex，**0 error、0 Overfull \hbox、0 Overfull \vbox、0 Missing character、0 未定义引用**，112 页。
- 逐块：`python tools_check_chunk.py all` → 31 块全部 PASS。
- 契约：`工程文件/work/contracts/` 32 份，全部 `状态: 已审`（审阅：lead 2026-12-05）。
- 疑点：`工程文件/work/疑点清单.tsv` 27 条，全部「已决」，无「未解」。
- `python ../../04_playbook/tools/translate_kit.py gate .` 与 `… check .` 结论见 `03_translations_meta/SY02-101/投稿信息.md`。

## 6. 遗留与风险

1. **成品页数与原文页数不可比**：ctex 的 11pt 中文正文 `\baselineskip` 比原刊大，篇一 29 页排成 32 页、篇二 61 页排成 80 页；这是版式选择，不是内容缺失（总 PDF 112 页含卷首 4 页 + 目录）。
2. 篇一直按**全局顺序编号**（`Lemma 3` 不按节），篇二**按节编号**（`Theorem 2.1`）；这是两篇原稿各自的体例，没有统一。
3. `\zhnote` 里一律不写数学：质检器按「数学片段多重集相等」判卷，译注里出现数学会造成假失败。
4. 原文笔误（`the later`、`Combing`、`adjoint irreducibility` 等）一律照录并在译注点明，未擅改；清单见 `资料卡/04-术语文献勘误.md`。
5. 参考文献未译（篇一 amsrefs、篇二 thebibliography），与体例一致。

## 7. 下一步（若继续）

- 若要把篇一也做成按节编号，只需改 `macros_A.tex` 里 `\newtheorem` 的 `[section]` 参数，但会与原文编号不一致，不建议。
- 若要在网页端发布，成品 PDF 可直接上传；资料卡五件套可作为「读前须知」页面。

## 七、单篇版补充

### 7. 单篇版的坑（与合卷版不同）

- 同时写 `\usepackage{xy}` 与 `\usepackage[all]{xy}` 会 `! LaTeX Error: Option clash for package xy.`，只留后者。
- A 篇 `refs_A.tex` 由 `源码/chunks/a09.src.txt` 原样复制而来（amsrefs 的 `bibdiv/biblist`），**不要**用 `\input{a09.tex}`——a09 不译。
- 定理/公式全篇顺序编号（Lemma 3、Theorem 5），这是原书体例，模板里没有 `\numberwithin`，不要加。
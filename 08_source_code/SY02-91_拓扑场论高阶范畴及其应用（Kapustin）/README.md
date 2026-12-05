# SY02-91 · 拓扑场论、高阶范畴及其应用（Kapustin 2010）译注本

## 一、这是什么

Anton Kapustin 在 2010 年国际数学家大会（Hyderabad）上的报告
*Topological Field Theory, Higher Categories, and Their Applications*
（arXiv:1004.2307v2 [hep-th]，22 页）的中文译注本，附导读与译者说明，
XeLaTeX 编译，成品 23 页（正文 15 页）。

- 底本：`arXiv:1004.2307v2`，2010-04，Anton Kapustin（California Institute of Technology）。
- 成品：`deliverable/SY02-91_拓扑场论高阶范畴及其应用_译注本.pdf`（23 页）。
- 资料卡：`datasets/kap10/`（34 张，v1.0 规范：概念 27 + 推导 7，与本工程同批）。
- 编号：由本批任务指派 **SY02-91**；`08_source_code/` 已有 SY02-37/57 两篇 Kapustin 的几何 Langlands 系列译本，本篇与它们互补（见导读第三节）。

## 二、开工前的查重结论

1. **同一篇已有旧资料集**：`datasets/ggl20/`（第三方 GGL 合集 #20 的旧流水线卡，14 张，旧 schema：`track` A–C、`anchor` 形如 `A p.6`、页码用 PDF 页）。本次**不改写、不删除**；`datasets/kap10/` 是按 v1.0 规范重做的新集，两集 README 互链，口径差异写在 `datasets/kap10/NOTES.md`。
2. **没有中文译本**：在 `08_source_code/` 的 205 个工程中检索题名与 arXiv 号 `1004.2307`，只命中本工程；`datasets/` 下除 `ggl20`（旧卡）与 `_audit`（第三方清点）外无同篇物件。
3. **本次增量**：底本 22 页全文的中文译注（含 9 幅 TikZ 重画图、公式 (1)–(6) 照原文编号），外加一套 34 张系统资料卡。

## 三、为什么这样组织

- **按节切块**：`源码/chunks/ch-01…ch-06`，对应 §1 引言、§2 扩展拓扑场论（2.1/2.2/2.3）、§3 Rozansky–Witten 模型（3.1/3.2）、§4 四维拓扑规范理论与几何 Langlands（4.1/4.2）、§5 开放问题 + 致谢 + 参考文献。§3 篇幅最长，单独一块；§2.3 与 §3 交界处（印刷页 10）按页界切，保证页锚不跨文件。
- **页锚 `\ysrc{印刷页}`**：底本无封面偏移，**印刷页 = PDF 页 = 1–22**；页锚排在切口侧页边、5.5pt 灰字，供资料卡 `anchor` 机械定位；同一页可能有两个页锚（跨节/跨文件处），也可能落在句子中间。本译本正文页脚编号 1–15 与印刷页不是同一序列。
- **不伪造编号**：底本没有编号定理，唯一的正式陈述是 §3.2 那段**未编号**的 Conjecture（本译本用 `\begin{quote}\textbf{猜想.}` 排印，不加编号）；行文式断言不套 `\begin{thm}`。
- **脚注分两类**：原文 10 条脚注以「原注：」起首（`\yz`），译者补注 7 条以「译者注：」起首（`\tn`），同一序列连续编号，不按页重排。
- **公式编号照原文**：(1)–(6) 与底本一一对应——(1) 在 §2.2（变界线算子融合），(2)–(5) 在 §3.2（Maurer–Cartan 方程及其形变），(6) 在 §4.2 末（`F(G,i,S¹) ≃ F(^LG,1,S¹)`）。无编号展示公式（作用量、`ω=∫_C κ(δA∧δφ)` 等）照录不加号。
- **图全部重画**：图 1–9 用 TikZ 复现底本示意结构（半圆盘、融合、圆盘分区、半平面三元坐标、缺陷配边四件套），不省略；图题手写编号，避免 book 类产生「图 2.1」式编号。
- **术语冻结在前**：`工程文件/work/术语表.tsv`（95 条）先冻结再动笔，正文与术语表不一致即返工；`lint.py` 再机械核对禁用译法（如「相干层」「派生范畴」「模栈」）。

## 四、目录

```
SY02-91_拓扑场论高阶范畴及其应用（Kapustin）/
├── README.md                    本文件
├── 版权与署名.md                 底本层与生成层署名、引用格式
├── 源码/
│   ├── main.tex                 主文件（扉页、frontmatter、六块正文）
│   ├── preamble.tex             ctexbook + 定理环境 + \ysrc 页锚宏 + 本工程宏
│   ├── front/preface.tex        导读（为什么译、五步主线、与 SY02-37/57 及 SY05-25 的衔接、读法）
│   ├── front/translator.tex     译者说明（底本、页锚、术语、公式、疑点索引、体例、生成与校验）
│   └── chunks/
│       ├── ch-01.tex            印1–3：标题、摘要、§1 引言
│       ├── ch-02.tex            印3–5：§2 与 2.1 二维扩展 TFT，图 1–3
│       ├── ch-03.tex            印5–10：2.2 三维（图 4–7）、2.3 n 维（图 8）
│       ├── ch-04.tex            印10–16：§3 RW 模型、3.1 定义、3.2 幺半形变（式 2–5）
│       ├── ch-05.tex            印16–18：§4 四维拓扑规范理论、4.1 扭化、4.2 GL 对偶（式 6）
│       └── ch-06.tex            印18–22：§5 开放问题（图 9）、致谢、参考文献 [1]–[39]
├── 工程文件/
│   ├── BRIEF.md                 工程规格
│   ├── STATUS.md                状态与校验记录
│   ├── build.bat                编译脚本（三遍 xelatex + 复制成品）
│   ├── lint.py                  译稿 lint（禁用句式、术语、环境配平、页锚覆盖）
│   ├── work/                    底本、通读笔记、疑点清单、术语表
│   └── reports/                 编译报告、lint 报告
└── deliverable/
    └── SY02-91_拓扑场论高阶范畴及其应用_译注本.pdf
```

## 五、编译

```bat
cd 源码
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

或直接跑 `工程文件\build.bat`。引擎：MiKTeX XeLaTeX
（`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe`）。

## 六、校验状态

| 项 | 结果 |
|---|---|
| 编译 | 三遍 exit=0，**0 error / 0 Overfull / 0 缺字 / 0 undefined**，23 页 |
| lint | `python 工程文件/lint.py` → **0 issues**，22 个页锚，1–22 无缺页、无重复、递增 |
| 术语表 | 95 条（`工程文件/work/术语表.tsv`） |
| 疑点清单 | 26 条，**未解 0**（`工程文件/work/疑点清单.tsv`） |
| 资料卡 | `datasets/kap10/` 34 张，`card_spec_check.py --set kap10 --strict` → hard=0 / warn=0；`check_quotes.py` → 34 条引文 0 失败 |

详见 `工程文件/reports/` 与 `工程文件/STATUS.md`。

## 七、与其他译本的衔接

- **SY02-37《电磁对偶与几何 Langlands 纲领》**（Kapustin–Witten, 2006）：本篇 §4–§5 反复引用的那个猜想的原始出处，本篇是它的「范畴化」版本。
- **SY02-57《量子几何 Langlands 对偶》**（Kapustin, 2008）：把对偶推广到量子情形（参数 `t` 离开特殊值 `t=i`），本篇 §4.2 的 `F(G,t,C)` 正是其出发点。
- **SY05-25《镜像对称、Hitchin 方程与朗兰兹对偶》**：从镜像对称一侧进入同一对象；本篇 §4.2 的 `t=i`→B-模型、`t=1`→A-模型的说法与之互为表里。

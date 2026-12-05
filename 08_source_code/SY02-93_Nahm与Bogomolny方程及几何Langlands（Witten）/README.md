# SY02-93 · Nahm 与 Bogomolny 方程及几何 Langlands（Witten 2009）译注本

## 一、这是什么

Edward Witten 在 2009 年爱丁堡「Geometry and Physics: Atiyah 80」会议上的报告
*Geometric Langlands And The Equations Of Nahm And Bogomolny*
（arXiv:0905.4795v2 [hep-th]，37 页）的中文译注本，附导读与译者说明，
XeLaTeX 编译，成品 38 页（正文 28 页）。

- 底本：`arXiv:0905.4795v2`，2009-11-06，Edward Witten（CERN / Institute for Advanced Study）。
- 成品：`deliverable/SY02-93_Nahm与Bogomolny方程及几何Langlands_译注本.pdf`（38 页）。
- 资料卡：`datasets/wit09/`（36 张，v1.0 规范：概念 27 + 推导 9，与本工程同批）。
- 编号：由本批任务指派 **SY02-93**；`08_source_code/` 已有 SY02-37、SY02-57 两篇几何 Langlands 系列译本，本篇是同一主题的「为什么会有主 SL₂」这一支（见导读第三节）。

## 二、开工前的查重结论

1. **同一篇已有旧资料集**：`datasets/ggl09/`（第三方 GGL 合集 #09 的旧流水线卡，14 张，旧 schema：`track` A–C、`pages` 用 `[p,p]` 两元素数组、`anchor` 只到 PDF 页、记号写作 `$bA$/$bB$` 与正体 `N(\rho)`）。本次**不改写、不删除**；`datasets/wit09/` 是按 v1.0 规范重做的新集，两集 README 互链，口径差异写在 `datasets/wit09/NOTES.md`。
2. **没有中文译本**：在 `08_source_code/` 的工程中检索题名与 arXiv 号 `0905.4795`，只命中本工程；`datasets/` 下除 `ggl09`（旧卡）外无同篇物件。
3. **本次增量**：底本 37 页全文的中文译注（含 6 幅 TikZ 重画图、45 条照原文分节编号的公式、10 条原注），外加一套 36 张系统资料卡。

## 三、为什么这样组织

- **按节切块**：`源码/chunks/ch-01…ch-07`，对应摘要 + §1 引论（1.1–1.5）、§2 规范理论前半（2.1–2.4）、§2 后半（2.5–2.7.1）、§2.8–2.9、§2.10–2.12、§3 引论与 3.1–3.2、§3.3–3.5 与致谢、参考文献。切块点都选在页界上，保证页锚不跨文件。
- **页锚 `\ysrc{印刷页}`**：底本无封面偏移，**印刷页 = PDF 页 = 1–37**；页锚排在切口侧页边，供资料卡 `anchor` 机械定位；同一页不重复出现页锚，但页锚常落在句子中间（中文一句常跨底本两页）。本译本正文页脚编号 1–28 与印刷页不是同一序列。
- **不伪造编号**：底本没有定理、引理、证明环境，全部断言以散文给出；本译本因此不设 `thm` 环境，行文式断言不套 `\begin{thm}`。
- **脚注分两类**：原文 10 条脚注以「原注：」起首（`\yz`），译者补注 4 条以「译者注：」起首（`\tn`），同一序列连续编号，不按页重排。
- **公式编号照原文**：45 条编号公式与底本一一对应——(1.1)–(1.8) 在 §1，(2.1)–(2.20) 在 §2，(3.1)–(3.17) 在 §3，按节编号而非全篇连续；另有两条行内展示式（$(\Sym^{d_i}\mathfrak g)^G=\Theta^{d_i}\otimes(\Sym^{d_i}\mathfrak g^\vee)^{G^\vee}$ 与 $(d+\{Q,\cdot\})\widehat{\mathcal P}^{\vee}_i=0$）照录不加号。
- **图全部重画**：图 1–6 用 TikZ 复现底本示意结构（带边界的圆柱 $S^2\times I$、时间方向的线算子与小二维面、多标记点与融合），不省略；图题手写编号，避免 book 类产生「图 2.1」式编号。
- **术语冻结在前**：`工程文件/work/术语表.tsv`（164 条）先冻结再动笔；`lint.py` 再机械核对禁用译法（如「相干层」「派生范畴」「模栈」）。

## 四、目录

```
SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）/
├── README.md                    本文件
├── 版权与署名.md                 底本层与生成层署名、引用格式
├── 源码/
│   ├── main.tex                 主文件（扉页、frontmatter、七块正文）
│   ├── preamble.tex             ctexbook + \ysrc 页锚宏 + 本工程宏
│   ├── front/preface.tex        导读（为什么译、六步主线、与 SY02-37/57 的衔接、读法）
│   ├── front/translator.tex     译者说明（底本、页锚、术语、公式、疑点索引、体例、生成与校验）
│   └── chunks/
│       ├── ch-01.tex            印1–6：标题、摘要、§1 引论与 1.1–1.5
│       ├── ch-02.tex            印6–9：§2 与 2.1–2.3、图 1
│       ├── ch-03.tex            印10–13：2.4–2.7、2.7.1、图 2
│       ├── ch-04.tex            印13–17：2.8–2.9、图 3
│       ├── ch-05.tex            印17–23：2.10–2.12、图 4–6
│       ├── ch-06.tex            印23–28：§3 引论、3.1、3.1.1、3.2
│       └── ch-07.tex            印28–37：3.3、3.3.1、3.4、3.5、致谢、参考文献 [1]–[26]
├── 工程文件/
│   ├── BRIEF.md                 工程规格
│   ├── STATUS.md                状态与校验记录
│   ├── build.bat                编译脚本（三遍 xelatex + 复制成品）
│   ├── lint.py                  译稿 lint（禁用句式、术语、环境配平、页锚覆盖）
│   ├── work/                    底本、通读笔记、疑点清单、术语表
│   └── reports/                 编译报告、lint 报告
└── deliverable/
    └── SY02-93_Nahm与Bogomolny方程及几何Langlands_译注本.pdf
```

## 五、页数映射（底本印刷页 → 成品 PDF 页）

成品 38 页 = 前置 10 页（扉页 1、扉页背面 1、目录 1、导读 3、译者说明 4）+ 正文 28 页（成品 11–38）。
下表由 PDF 的 `src:印刷页` 命名目的地机械导出，不是估算。中文比英文紧凑，故**多个印刷页可以落在同一成品页**（例如印刷页 1 与 2 都起于成品页 11），一页对一页的情形只是多数。

| 底本印刷页 | 成品页 | 底本印刷页 | 成品页 |
|---|---|---|---|
| 1–2 | 11 | 19 | 24 |
| 3 | 12 | 20 | 25 |
| 4 | 13 | 21–22 | 26 |
| 5–6 | 14 | 23 | 27 |
| 7 | 15 | 24–25 | 28 |
| 8 | 16 | 26 | 29 |
| 9–10 | 17 | 27 | 30 |
| 11 | 18 | 28–29 | 31 |
| 12 | 19 | 30 | 32 |
| 13–14 | 20 | 31 | 33 |
| 15 | 21 | 32–33 | 34 |
| 16–17 | 22 | 34 | 35 |
| 18 | 23 | 35 | 36 |
| | | 36–37 | 37 |

底本末页（印刷页 37）的译文起于成品页 37、收尾伸进成品页 38；成品页 38 只承载参考文献 [9]–[26] 与作者地址，没有页锚落在其上。页锚只标「该印刷页的起点」，故末页之后不再有锚是正常的。

## 六、编译

```bat
cd 源码
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

或直接跑 `工程文件\build.bat`。引擎：MiKTeX XeLaTeX
（`C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe`）。

## 七、校验状态

| 项 | 结果 |
|---|---|
| 编译 | 三遍 exit=0，**0 error / 0 Overfull / 0 缺字 / 0 undefined**，38 页 |
| lint | `python 工程文件/lint.py` → **0 issues**，37 个页锚，1–37 无缺页、无重复、递增 |
| 术语表 | 164 条（`工程文件/work/术语表.tsv`） |
| 疑点清单 | 35 条，**未解 0、待复核 0**（`工程文件/work/疑点清单.tsv`，全部「已解」） |
| 资料卡 | `datasets/wit09/` 36 张，`card_spec_check.py --set wit09 --strict` → hard=0 / warn=0；`check_quotes.py` → 36 条引文 0 失败 |

详见 `工程文件/reports/` 与 `工程文件/STATUS.md`。

## 八、与其他译本的衔接

- **SY02-37《电磁对偶与几何 Langlands 纲领》**（Kapustin–Witten, 2006）：本篇通篇引的 [1] 就是它；本篇的 Â/B̂ 模型、Wilson 与 't Hooft 算子、带奇点的 Bogomolny 方程全部取自该文，本篇新增的是「算子的对偶」这一层。
- **SY02-57《量子几何 Langlands 对偶》**（Kapustin, 2008）：本篇 3.3 节在 $\CP^1$ 参数族的「generic 点」处得到的正是量子几何 Langlands。
- **SY02-91《拓扑场论、高阶范畴及其应用》**（Kapustin, 2010）：扭化与上同调的机制相同，可对读 3.1–3.2 节。

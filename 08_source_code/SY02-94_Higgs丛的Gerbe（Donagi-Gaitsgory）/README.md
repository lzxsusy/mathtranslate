# SY02-94《Higgs 丛的 Gerbe》中文译注本

## 一、这是什么

| 项 | 内容 |
| --- | --- |
| 底本 | R. Y. Donagi, D. Gaitsgory, *The Gerbe of Higgs Bundles*, arXiv:math/0005132v3 [math.AG]，2002-04-04，48 页 |
| 成品 | `deliverable/SY02-94_Higgs丛的Gerbe_译注本.pdf`，46 页（前置 9 页 + 正文 37 页） |
| 源码 | `源码/main.tex` + `源码/preamble.tex` + `源码/front/{preface,translator}.tex` + `源码/chunks/ch-01.tex` … `ch-20.tex` |
| 资料卡 | `datasets/dg02/`，62 张（52 概念 + 10 推导），引文 62 条全部逐字校验通过 |
| 工具 | `工程文件/build.bat`（三遍 xelatex）、`工程文件/lint.py`（页锚/术语/禁用句式/环境配平） |
| 规模 | 正文 20 个 chunk，对应底本 §0–§18 与参考文献；48 个 `\ysrc` 页锚覆盖印刷页 1–48 |

底本 48 页，中译本成品 46 页：底本每页文字较密、字号 10pt，中译本 11pt 且中文更紧凑，两者的页数接近是巧合而非逐页对应——**页锚 `\ysrc{n}` 才是唯一可靠的对位**。

## 二、开工前的查重结论

- 在 `datasets/` 下检索 arXiv 号 `0005132`、题名 `The Gerbe of Higgs Bundles`（含中译名），除本集 `dg02/` 之外**没有同篇旧资料卡集**；`datasets/_audit/third_party_2026-11-26/tmp/` 里的命中是别的论文参考文献中的引用，不是卡片。
- `08_source_code/` 下没有同篇的旧译本或旧源码（本目录在开工时只有 `工程文件/BRIEF.md`、`工程文件/work/底本.pdf`、`底本_full.txt`、48 页 PNG 与一个抄自其他工程的空 `preamble.tex`）。
- 因此本译本、本卡片集都是从零做的，没有「旧集 vs 新集」的口径对照问题；与相邻工作（`kap10`、`sy02-*`）只在**体例**上对齐，内容不互抄。

## 三、为什么这样组织

1. **按节切块**：`ch-01` 是 §0 引言（底本 p2–8），`ch-02` 收 §0.3–§0.5（p5–9），`ch-03` 起每节一块（`\ypart` 与该 Part 的首节同块）。这样任何一段译文都能定位到「哪一节、哪几页」，卡片 `anchor` 直接指到 chunk 的行号。
2. **页锚**：每页起点插 `\ysrc{n}`（n = 印刷页号，本例印刷页 = PDF 页）。48 个锚、严格递增、无缺无重；`lint.py` 会把缺页、重复、非递增、以及前言区误用页锚都报错。
3. **不伪造编号**：底本的节号、定理号、段号共用「节.序号」序列（2.2 是定义、2.3 是范畴、2.9 是命题），译本**保留原编号**而不重排；展示公式只有一处带编号，即 §5 的式 (1)，另有条件 $(\ast)$、$(\ast\ast)$ 用 `\tag*` 原样排出。任务书原提「按 (1.1) 式编号」与底本不符，已在 `源码/front/translator.tex` §四 记录。
4. **脚注两类**：底本**没有脚注**（文字层与字号双重核对，48 页零条），所以译本没有「原注：」，只有 5 条译者注 `\tn{}`（`\yz` 保留在宏里备用）。
5. **图用 TikZ 重画**：底本 4 幅交换图（§6 的短正合列图、§11.9、§11.10、§12.6 的方块、§16.1 的自同构方块），全部用 `tikzcd` 重排，不设图号（底本无图号）。
6. **术语冻结**：`工程文件/work/术语表.tsv` 155 条，先冻结后动笔；`lint.py` 的 `TERM_MAP` 会拦截「坎默拉尔」「盖尔贝」「托尔索」这类音译。
7. **分部照底本**：底本有**五个** Part（p9/20/24/35/41），与 BRIEF §二 写的「三部分」不同；译本照底本排五个 `\ypart`，正文与目录都体现，偏差记录在 `工程文件/work/通读笔记.md` 与 `工程文件/STATUS.md`。

## 四、目录树

```
SY02-94_Higgs丛的Gerbe（Donagi-Gaitsgory）/
├── README.md                     ← 本文件
├── 版权与署名.md
├── deliverable/
│   └── SY02-94_Higgs丛的Gerbe_译注本.pdf    46 页
├── 工程文件/
│   ├── BRIEF.md                  ← 项目规格（权威）
│   ├── STATUS.md                 ← 状态与偏差
│   ├── build.bat                 ← 三遍 xelatex → deliverable
│   ├── lint.py                   ← 页锚/术语/禁用句式/环境配平
│   ├── reports/
│   │   ├── 编译报告.md
│   │   └── lint.md
│   └── work/
│       ├── 底本.pdf / 底本_full.txt / png/   ← L4，不进交付
│       ├── 通读笔记.md
│       ├── 疑点清单.tsv           30 条，未解 0
│       ├── 术语表.tsv             155 条
│       └── （渲染核对、页锚脚本等临时文件）
└── 源码/
    ├── main.tex
    ├── preamble.tex
    ├── front/{preface,translator}.tex
    └── chunks/ch-01.tex … ch-20.tex
```

## 五、编译

```bat
cd 工程文件
build.bat
```

`build.bat` 会 `cd ..\源码`，跑三遍 `xelatex -interaction=nonstopmode -halt-on-error main.tex`，再把 `main.pdf` 复制为 `..\deliverable\SY02-94_Higgs丛的Gerbe_译注本.pdf`。需要 MiKTeX（xelatex + ctex + tikz-cd + amsmath 等）；本机路径见 `工程文件/build.bat` 顶部注释，也可直接用 `C:\Users\admin\AppData\Local\Programs\MiKTeX\miktex\bin\x64\xelatex.exe`。

## 六、校验状态

| 检查 | 结果 | 证据 |
| --- | --- | --- |
| 编译 | 三遍 EXIT=0 | `工程文件/reports/编译报告.md` |
| error | 0 | 日志 `^!` 计数 0 |
| Overfull \hbox | 0 | 日志计数 0（Underfull 3 条，均为长行断行，不影响版面） |
| 缺字 | 0 | `Missing character` 计数 0 |
| undefined | 0 | 计数 0（三遍编译后交叉引用与目录全定） |
| 页数 | 46 页 | 底本 48 页，差 2 页，在 ±5 内 |
| 页锚 | 48 个，覆盖 1–48 | `lint.py`：`48 ysrc anchors, 0 missing pages` |
| 页锚单调 | 严格递增、无重复 | 同上 |
| 术语 | 155 条，全篇一致 | `工程文件/work/术语表.tsv` |
| 疑点 | 30 条，未解 0（已解 25、存疑已注 5） | `工程文件/work/疑点清单.tsv` |
| 资料卡 | 62 张 | `python tools/card_spec_check.py --set dg02 --strict` → `hard_cards=0 warn_cards=0` |
| 引文 | 62 条逐字匹配 | `check_quotes.py` → `failures=0` |
| 索引 | 与卡片一致 | `gen_index.py --check` → `OK：62 张卡` |

## 七、页数映射

- 前置：PDF 第 1–9 页（扉页无页码、目录 i–ii、导读 iii–v、译者说明 vi–ix，以页脚罗马数字为准）。
- 正文：PDF 第 10–46 页 = 正文页 1–37；底本印刷页 n 的起点由 `\ysrc{n}` 标出。
- 节级对应（正文页，取自目录）：

| 节 | 底本印刷页 | 正文页 |
| --- | --- | --- |
| §0 引言 | 2–8 | 1 |
| 第一部分 / §1 正则中心化子 | 9–10 | 6 |
| §2 Higgs 丛与 cameral 覆盖 | 10–12 | 8 |
| §3 Gerbe | 13–15 | 9 |
| §4 $\Higgs_{\wt X}$ 是一个 gerbe | 15–16 | 11 |
| §5 分歧 | 16–18 | 12 |
| §6 主结果 | 18–19 | 14 |
| 第二部分 / §7 普遍例子 | 20 | 16 |
| §8 几个简单情形 | 21–22 | 16 |
| §9 $GL(n)$ 的谱覆盖与 cameral 覆盖 | 22–24 | 17 |
| 第三部分 / §10 $G/N$ 的结构 | 24–27 | 19 |
| §11 中心化子的群概形 | 27–30 | 21 |
| §12 定理 11.6 的证明 | 30–33 | 24 |
| §13 定理 11.8 的证明 | 33–35 | 26 |
| 第四部分 / §14 定理 4.4 的证明 | 35 | 27 |
| §15 定理 7.3 的证明 | 36 | 28 |
| §16 定理 6.4 的证明 | 37–40 | 29 |
| 第五部分 / §17 取值于线丛的 Higgs 丛 | 41–43 | 32 |
| §18 椭圆纤维化 | 43–46 | 34 |
| 参考文献 | 47–48 | 36 |

## 八、与其他译本的衔接

- SY02-85《Ngô 基本引理》：本文是它的技术前身（cameral 覆盖、正则中心化子、$\ol G$ 的普遍对象）。
- SY02-66《Neitzke：壁与边界条件》与 SY02-34《Hitchin 系统》：§17–18 的 Hitchin 纤维与椭圆纤维化在那两本里有更初等的处理。
- SY02-92《$G_2$ 的谱曲线》：非本原余根在例外群上的形态，可对照 §8.3 的 $PGL(2)$。

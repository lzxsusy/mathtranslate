# BRIEF —— SY02-91《拓扑场论、高阶范畴及其应用》

## 一、项目身份

| 项 | 内容 |
|---|---|
| 编号 | SY02-91（主题域 SY02 几何朗兰兹；2010 ICM 大会报告） |
| 原名 | *Topological Field Theory, Higher Categories, and Their Applications* |
| 作者 | Anton Kapustin（California Institute of Technology） |
| 底本 | arXiv:1004.2307v2 [math.QA]，2010-04-22；Proceedings of the International Congress of Mathematicians, Hyderabad, India, 2010；**22 PDF 页**，印刷页 = PDF 页（1–22） |
| 中译名 | 《拓扑场论、高阶范畴及其应用》 |
| 权利状态 | arXiv 预印本（作者自存）＋ ICM 会议论文集；本库发布源码、工程文件与资料卡，成品 PDF 入库 `deliverable/` |
| 语言 | 英文 → 简体中文 |

## 二、这篇报告讲什么

ICM 2010 的大会报告，用物理学家（作者本人）的口吻解释：为什么 **扩展拓扑场论（extended TFT）** 天然要用 $n$-范畴来表述，以及这套语言能落成什么具体数学。

主线五步：

1. **§1 引论**：泛函积分无法严格定义 → 退而求公理化（Atiyah 的 TFT 公理：$F:\mathrm{Bord}_n\to\mathrm{Vect}$）。要沿低维子流形拼接，就必须把 $F$ 扩展到 $n-2,n-3,\dots$ 维流形上，得到 $n$-范畴结构；但弱 $n$-范畴缺乏公认定义，于是回到物理。
2. **§2 从物理看扩展 TFT**：2 维 TFT 的边界条件（膜）构成 $C$-线性范畴（Douglas）；3 维的边界条件构成 2-范畴；一般地，$n$ 维 TFT 把闭定向 $n-k$ 维流形映为 $C$-线性 $(k-1)$-范畴。
3. **§3 Rozansky–Witten 模型**：3 维 TFT 的几何例子，靶为超 Kähler 靶 $X$；它给出 $\mathrm{Coh}(X)$ 的 **monoidal deformation**（以 $X$ 的复辛结构/全纯形式为参数），并与 $X$ 上的 Hodge 结构、$\bar\partial$-算子变形相关。这一节是"高阶范畴真能落到几何上"的样板。
4. **§4 四维拓扑规范理论与几何 Langlands**：从 Kapustin–Witten 的 4 维 $N=4$ 超杨–Mills 出发，Wilson/'t Hooft 算子的本征值给出 $B$ 模型侧；膜、Hecke 本征层、几何 Langlands 对偶在 3 维 TFT（$M_H(G)\leftrightarrow M_H({}^LG)$）层面的表述。
5. **§5 未决问题**：扩展 TFT 的严格定义、monoidal deformation 的分类、几何 Langlands 的范畴化等。

**这篇的价值**：它是本库"物理侧 GL"系列的**范畴论地基**——把 SY02-37（Kapustin–Witten）、SY02-57（量子 GL）、SY05-25（镜像对称与 Hitchin）串起来的那根线，正是"扩展 TFT + 高阶范畴"。翻译它，是为了给整个 KW 路线补一份"为什么是范畴"的说明书。

## 三、体例硬要求（与 SY02-57 一致，破例须在 STATUS.md 写明）

1. **节号沿用原文**：`\section` 对应 1–5，`\subsection` 对应 2.1–2.3、3.1–3.2、4.1–4.2。标题里保留原文编号。
2. **公式编号沿用原文**：文中编号 (1),(2),… 一律原样；未编号公式不加号。
3. **页锚**：每页原文至少一个 `\ysrc{印刷页}`（印刷页 = PDF 页，1–22），供资料卡 `sources.anchor` 机械定位。页锚放在该页正文开始处。
4. **脚注**：原文脚注 3 条以上，一律以「原注：」起首；译者补注以「译者注：」起首，用 `\tn{}`。
5. **定理类**：底本几乎不用定理环境，凡作者以斜体或独立段落陈述的"命题/断言"，用 `\begin{claim}{编号}`，编号照原文（无编号则写"未编号"）。
6. **术语冻结**：先建 `工程文件/work/术语表.tsv`（英文 / 中文 / 说明，≥60 条），冻结后再落笔；此后正文与术语表不一致即返工。
7. **参考文献**：照录英文原题，编号 [1]–[37] 与原文一致；不译标题。
8. **图**：原文 Figure 1（边界改变算子）、Figure 2 等，用 `tikz` 重画或 `\includegraphics` 引 `figures/`；不得省略图。

## 四、开工顺序（纪律 §1.0，缺一步不许开译）

1. 通读 `工程文件/work/底本_full.txt` 全文（22 页，1 遍，一句不跳）。
2. 产出 `工程文件/work/通读笔记.md`（三句话主旨 / 论证地图 / 体裁与引用 / 阅读顺序）。
3. 产出 `工程文件/work/疑点清单.tsv`（六类：概念/术语/记号/跳步/笔误/歧义；状态：未解/已解/待核）。**未解 = 0 才开译**。
4. 建 `工程文件/work/术语表.tsv` 并冻结。
5. 先译 §1–§2 作样板，编译通过后再译 §3–§5。
6. 卡片在正文定稿后做（见 §六）。

## 五、目录与产物

```
SY02-91_拓扑场论高阶范畴及其应用（Kapustin）/
├── README.md                 工程说明（底本、页映射、编译、校验）
├── 版权与署名.md
├── 源码/
│   ├── main.tex              扉页 + 目录 + \input
│   ├── preamble.tex          已给（改页眉与标题即可）
│   ├── front/preface.tex     导读（为什么译这篇、五步主线、读法）
│   ├── front/translator.tex  译者说明（底本、页锚、术语、公式、疑点索引）
│   └── chunks/ch-*.tex       正文分块（按节）
├── 工程文件/
│   ├── BRIEF.md              本文件
│   ├── STATUS.md             状态与校验记录
│   ├── build.bat             三遍 xelatex
│   ├── lint.py               译稿 lint（可抄 SY02-57 的）
│   ├── work/{通读笔记.md,疑点清单.tsv,术语表.tsv,底本_full.txt,底本.pdf}
│   └── reports/{lint.md,编译报告.md}
└── deliverable/SY02-91_拓扑场论高阶范畴及其应用_译注本.pdf
```

## 六、资料卡（`datasets/kap10/`，规范见 `04_playbook/23_资料卡制作规范_v1.md`）

- 目录：`datasets/kap10/`，卡放 `cards/concepts/` 与 `cards/derivations/`，外加 `index.jsonl`、`terms.tsv`、`README.md`、`MAP.md`。
- 数量：**≥26 张**（概念 ≥20、推导 ≥6）。优先覆盖：扩展 TFT 公理、$n$-范畴/$(k-1)$-范畴、2 维边界条件范畴、3 维 2-范畴、RW 模型与 $\mathrm{Coh}(X)$ 的 monoidal deformation、4 维拓扑规范理论、Wilson/'t Hooft 本征值、Hecke 本征层与 GL 对偶、开放问题。
- 每张卡必须：`sources` 给印刷页（1–22）+ 逐字英文引文 + `anchor` 指向 `源码/chunks/xxx.tex:L行号`；`status` 用 `draft`（未复核）或 `reviewed`；`rights: rewritten`。
- 交付前跑：`python tools/card_spec_check.py --set kap10 --strict`，**0 hard error**。

## 七、验收标准（全过才算完成）

1. `xelatex` 三遍：**0 error / 0 undefined reference / 0 缺字**；无 Overfull > 3pt（记录到 `工程文件/reports/编译报告.md`）。
2. 成品页数与原文 22 页相符（±3 页，译注本允许增页，须在 README 记明映射）。
3. `工程文件/lint.py`：0 条禁用句式、0 条术语冲突、环境配平、`\ysrc` 覆盖 1–22 每页至少一次。
4. 术语表 ≥60 条；疑点清单未解 = 0（剩余待核项必须降级为「译者按（上下文推断，无外部依据）」）。
5. `datasets/kap10` 通过 `--strict` 检查；`index.jsonl` 行数 = 卡数。
6. 不修改 `RELEASE_REGISTER.csv`（由 Lead 统一登记），不动其他工程目录。

## 八、禁止

- 禁止看/引/缓存知乎、百度百科等黑名单来源（纪律 §2.5.9）；nLab / Stacks Project / ProofWiki 可作 B 级依据，须与 A 级交叉。
- 禁止"边读边译、读一段译一段"；通读笔记与疑点清单必须先落盘。
- 禁止意译式压缩、禁止把作者没说的话写进正文（补白只能进译注）。
- 禁止把底本 PDF 提交入库（`工程文件/work/底本.pdf` 只作工作文件）。

# BRIEF —— SY02-92《G2 谱曲线与 Langlands 对偶》

## 一、项目身份

| 项 | 内容 |
|---|---|
| 编号 | SY02-92（主题域 SY02 几何朗兰兹；Hitchin 系统 ↔ 对偶） |
| 原名 | *Langlands Duality and G₂ Spectral Curves* |
| 作者 | Nigel Hitchin（牛津大学数学研究所） |
| 底本 | arXiv:math/0611524（33 PDF 页，页脚编号 1–33；作者版，重排日期 2024-11-26）。正式刊载信息（期刊卷页）待核，核不到就在 `工程文件/STATUS.md` 记「待核」，不得编造 |
| 中译名 | 《G2 谱曲线与 Langlands 对偶》 |
| 权利状态 | arXiv 预印本（作者自存）；本库发布源码、工程文件与资料卡，成品 PDF 入库 `deliverable/` |
| 语言 | 英文 → 简体中文 |

## 二、这篇论文讲什么

这是 Hitchin 把**谱曲线技术**推进到例外群 G2 的奠基之作：几何 Langlands 对偶在 Hitchin 系统上的具体形态，就是"$G$ 的 Hitchin 纤维（阿贝尔簇）对偶于 ${}^LG$ 的 Hitchin 纤维"；而对 $G_2$ 而言 ${}^LG_2\cong G_2$，对偶表现为**底空间上的一个对合**，把一点上的纤维送到另一点上的对偶纤维。

结构（六节）：

1. **§1 引论**：回顾 Hausel–Thaddeus 与 Donagi–Pantev 的全局结果；陈述主定理——$G_2$ 底空间由次数 2 与 6 的微分 $(f,q)$ 构成，对合
   $$(f,q)\mapsto\bigl(f,\ \tfrac1{54}f^3-q\bigr)$$
   把纤维送到对偶纤维，且**保持底空间上的自然三次形式**；说明用七维三形式稳定子描述 $G_2$ 的技术路线（两条谱曲线 + 公共二重覆盖 + 两个 Prym 簇之交），并指出副产物：修正原论文 [16] 中 Thaddeus 指出的疏漏，顺带给出 $Sp(2m)$ 与 $SO(2m+1)$ 的一般对偶。
2. **§2 一般线性群**：Higgs 场、谱曲线 $S\subset K$（`det(x−Φ)=0`）、基本正合列 (1)、$E=p_*U$、$\deg U=\deg E+(n-n^2)(1-g)$、纤维=Jacobian；对偶原则（§2.2 Prym 簇）——Jacobian 自对偶，与 GL(n) 自对偶一致；对偶正合列 (2)。
3. **§3 $Sp(2m)$**：辛群的谱曲线与 Prym 描述（$2m$ 维表示）。
4. **§4 $SO(2m+1)$**：谱曲线（4.1）、重构丛（4.2）、对偶（4.3）——$SO(2m+1)$ 的谱曲线比 $Sp(2m)$ 多一条自由分支，对偶体现为 Prym 簇之间的同构。
5. **§5 $G_2$**：5.1 七维三形式的几何；5.2 李代数；5.3 谱曲线；5.4 中间曲线；5.5 重构丛；5.6 阿贝尔簇 = 两个 Prym 之交。
6. **§6 $G_2$ 的对偶**：6.1 对偶簇；6.2 cameral 曲线；6.3 对偶曲线；6.4 $D_6$ 作用；6.5 三次形式的不变性。

**这篇的价值**：它是 SY02 里"对偶 = 阿贝尔簇纤维的对偶"这句话的**可算版本**——所有对象都能写成谱曲线的 Jacobian/Prym，是本库 G2/例外群路线的起点（SY02-36 卡集里 G2 谱曲线一族即由此而来）。

## 三、体例硬要求（与 SY02-57 一致，破例须在 STATUS.md 写明）

1. **节号沿用原文**：`\section` 对应 1–6，`\subsection` 对应 2.1–2.2、4.1–4.3、5.1–5.6、6.1–6.5。标题保留原文编号。
2. **公式编号沿用原文**：(1),(2),… 一律原样；未编号公式不加号。
3. **页锚**：每页至少一个 `\ysrc{印刷页}`（页脚号 1–33，与 PDF 页一致），供资料卡 `sources.anchor` 机械定位。
4. **脚注**：原文脚注以「原注：」起首；译者补注「译者注：」起首，用 `\tn{}`。
5. **定理类**：底本几乎不用定理环境，正文中的"Proposition/Theorem"以斜体段落出现，用 `\begin{claim}{n}`，编号照原文。
6. **术语冻结**：`工程文件/work/术语表.tsv` ≥70 条（这篇术语密度高：spectral curve / Prym / cameral curve / Higgs bundle / integrable system / cubic form / 三形式稳定子 …）。冻结后再落笔。
7. **参考文献**：照录英文原题，编号与原文一致；不译标题。
8. **图**：原文有谱曲线示意图，用 `tikz` 重画（保持相对位置与标签），不得省略。
9. **人名与专名**：Langlands / Hitchin / Thaddeus / Donagi / Pantev / Hausel / Kapustin / Witten 用通行中译或保留原文，全文一致（术语表记）。

## 四、开工顺序（纪律 §1.0，缺一步不许开译）

1. 通读 `工程文件/work/底本_full.txt` 全文（33 页，**必须一句不跳读满**）。
2. `工程文件/work/通读笔记.md`（三句话主旨 / 论证地图（六节怎么串）/ 体裁与引用 / 阅读顺序）。
3. `工程文件/work/疑点清单.tsv`（六类：概念/术语/记号/跳步/笔误/歧义；状态：未解/已解/待核）。**未解 = 0 才开译**。
4. 建 `工程文件/work/术语表.tsv` 并冻结。
5. 先译 §1–§2（含 GL(n) 全套机制）作样板，编译通过后再推进 §3–§6。
6. 卡片在正文定稿后做（见 §六）。

## 五、目录与产物

```
SY02-92_G2谱曲线与Langlands对偶（Hitchin）/
├── README.md                 工程说明（底本、页映射、编译、校验）
├── 版权与署名.md
├── 源码/
│   ├── main.tex              扉页 + 目录 + \input
│   ├── preamble.tex          已给（改页眉与标题即可）
│   ├── front/preface.tex     导读（为什么译这篇、六节主线、与 SY02-36/57 的衔接、读法）
│   ├── front/translator.tex  译者说明（底本、页锚、术语、公式、疑点索引）
│   └── chunks/ch-*.tex       正文分块（§1/§2/§3/§4/§5/§6 各一块，长节可再拆）
├── 工程文件/
│   ├── BRIEF.md              本文件
│   ├── STATUS.md             状态与校验记录
│   ├── build.bat             三遍 xelatex
│   ├── lint.py               译稿 lint（可抄 SY02-57 的）
│   ├── work/{通读笔记.md,疑点清单.tsv,术语表.tsv,底本_full.txt,底本.pdf}
│   └── reports/{lint.md,编译报告.md}
└── deliverable/SY02-92_G2谱曲线与Langlands对偶_译注本.pdf
```

## 六、资料卡（`datasets/hit06/`，规范见 `04_playbook/23_资料卡制作规范_v1.md`）

- 目录：`datasets/hit06/`，卡放 `cards/concepts/` 与 `cards/derivations/`，外加 `index.jsonl`、`terms.tsv`、`README.md`、`MAP.md`。
- 数量：**≥28 张**（概念 ≥22、推导 ≥6）。优先覆盖：Higgs 丛与 Hitchin 系统、谱曲线构造、正合列 (1) 与 $E=p_*U$、$\deg U$ 公式、Prym 簇、Jacobian 自对偶、$Sp(2m)$ 与 $SO(2m+1)$ 的谱曲线、$SO(2m+1)$ 的对偶陈述、$G_2$ 三形式稳定子、中间曲线、两个 Prym 之交、对合 $(f,q)\mapsto(f,\frac1{54}f^3-q)$、cameral 曲线、$D_6$ 作用、三次形式不变性。
- 每卡必须：`sources` 给页脚页码（1–33）+ 逐字英文引文 + `anchor` 指向 `源码/chunks/xxx.tex:L行号`；`status` 用 `draft` 或 `reviewed`；`rights: rewritten`。
- 交付前跑：`python tools/card_spec_check.py --set hit06 --strict`，**0 hard error**。

## 七、验收标准（全过才算完成）

1. `xelatex` 三遍：**0 error / 0 undefined reference / 0 缺字**；无 Overfull > 3pt（记录到 `工程文件/reports/编译报告.md`）。
2. 成品页数与原文 33 页相符（±4 页，译注本允许增页，须在 README 记明映射）。
3. `工程文件/lint.py`：0 条禁用句式、0 条术语冲突、环境配平、`\ysrc` 覆盖 1–33 每页至少一次。
4. 术语表 ≥70 条；疑点清单未解 = 0。
5. `datasets/hit06` 通过 `--strict`；`index.jsonl` 行数 = 卡数。
6. 不改 `RELEASE_REGISTER.csv`，不动其他工程目录。

## 八、禁止

- 禁止黑名单来源（知乎、百度百科等，纪律 §2.5.9）；nLab / Stacks Project / ProofWiki 可作 B 级依据，须与 A 级交叉。
- 禁止边读边译；通读笔记与疑点清单必须先落盘。
- 禁止意译压缩、禁止把作者没说的话写进正文（补白只能进译注）。
- 禁止编造期刊信息（刊载信息待核就写待核）。

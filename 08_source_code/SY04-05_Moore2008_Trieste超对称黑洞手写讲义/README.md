# SY04-05　Moore 2008 Trieste 手写讲义·第 1 讲：2D CFT 中的模性

**一句话**：Gregory Moore 2008 年在 Trieste 讲“超对称黑洞的数学”时留下的 **35 页手写讲稿**，第 1 讲从 BPS 态计数讲到 2D CFT 配分函数为什么是模形式、模形式空间为什么是 $\mathbb{C}[E_4,E_6]$；这里把它做成**逐页（英文转写）＋逐块（中译）的双语对照语料**，并附术语表、疑点清单和 Moore 随手给的习题摘编。

> 原文版权归 Gregory W. Moore。本包是学习性转写与中译；扫描件（页图）不入仓，只留带 `p.NN` 页锚的文字。
> 「手写」是底本的形态，不是内容体裁——这 35 页是**课堂讲稿**，Moore 在其中夹了几道 `EXERCISE`，单独抽在 `成品/SY04-05_习题摘编.md`。

---

## 给没时间读的人

- 底本是**扫描 PDF、没有文字层**，公开检索不到任何一个字的全文；本包是它第一次以可检索文本存在。
- 语料 `source/SY04-05_alignment.jsonl` 一行一块：`id / page / para / kind / section / en / zh / terms / notes / confidence`，共 **261 块**、35 页全覆盖。
- 每个公式都是从页图重敲的 LaTeX；**对不出的地方写 `〔?〕`，不猜**（全卷 2 处），或对不齐排版版的地方进 `工程文件/work/疑点清单.tsv`。
- 两条自查命令就能复现：`python tools/build.py --check`（结构/覆盖/标点）、`python tools/check_terms.py`（术语闸门）。

---

## 一、这是什么

| 项 | 值 |
|---|---|
| 编号 | SY04-05（08_source_code 译注工程） |
| 题名 | *Trieste Lectures on Mathematical Aspects of Supersymmetric Black Holes*（第 1 讲） |
| 作者 | Gregory W. Moore（Rutgers） |
| 场合 | Trieste，2008 年 3 月，共 4 讲；本卷＝**第 1 讲** |
| 底本 | 手写扫描件 `LectureI_ToPost.pdf`，35 页，612×792 pt，**文字层 0 字符** |
| 对校本 | 同期**排版版** `TriesteLectures_March28_2008.pdf`（52 页，9.8 万字符）——只用来核对术语、节号与个别字迹，不作为底本 |
| 本包形态 | 逐页英文转写 + 逐块中译 + JSONL 语料 + 术语表 + 疑点清单 + 习题摘编 |
| 权利 | 原文权利归作者；扫描件不入仓；成品随仓公开（L2，可撤下） |
| 质量等级 | **B**（逐页完整，公式全部回页图核对，未做双人逐字校验） |

### 目录里有什么

```
SY04-05_Moore2008_Trieste超对称黑洞手写讲义/
├── README.md                     ← 本文件
├── 工程文件/
│   ├── BRIEF.md                  项目书：目标、结构、关键决定、验收
│   ├── SPEC_转写与对译_给执行者.md   转写/翻译规则（谁来做都得照这个）
│   └── work/
│       ├── frag_p*.jsonl         逐页分片（执行者原始产物，一行一块）
│       ├── glossary.tsv          冻结术语（只增不改）
│       └── 疑点清单.tsv          看不清/对不齐的每一处
├── 成品/                         人读的两个文件
│   ├── SY04-05_双语对照.md       逐页：英文一行、中文一行
│   └── SY04-05_习题摘编.md        Moore 在手稿里给的 EXERCISE
├── 源码/SY04-05_en.md             只有英文的转写（想拿它做别的语料加工就用这个）
├── source/
│   ├── SY04-05_alignment.jsonl   语料本体（机器读）
│   ├── terms.tsv                 本卷实际用到的术语
│   └── pageinfo.json             35 页的尺寸/哈希/文字层字符数
└── tools/                        render_pages.py / build.py / check_terms.py
    └── _local/                   ← 页图（gitignore，不入仓）
```

---

## 二、怎么用

**想读**：`成品/SY04-05_双语对照.md`。左边英文是手稿字面，下一行是中文；`p.NN` 是原稿页码，`§` 是节号，`[kind]` 是块类型，`high/medium/low` 是转写置信度。

**想当语料**：`source/SY04-05_alignment.jsonl`，一行一块。字段：

| 字段 | 含义 |
|---|---|
| `id` | `SY04-05.p07.b06`＝第 7 页第 6 块（稳定锚，写卡/引用都用它） |
| `page` / `para` | 页码 / 页内块序 |
| `kind` | `title/heading/prose/equation/definition/remark/example/figure/note` |
| `section` | 依排版版补的节号（`1`、`2`、`2.3`、`2.4`、`2.5`） |
| `en` / `zh` | 字面转写 / 中译（单块均 ≤600 字符） |
| `terms` | 本块命中的英文术语（对应 `glossary.tsv`） |
| `notes` | 译者注：看不清、跨页续句、与排版版的出入 |
| `confidence` | `high` 字迹清楚／`medium` 有判断／`low` 含 `〔?〕` |

**想只要英文**：`源码/SY04-05_en.md`。

**想查术语**：`source/terms.tsv`（只列本卷用到的，带出现块数）与 `工程文件/work/glossary.tsv`（冻结表，只增不改）。

---

## 三、这一讲讲了什么

**§1 引言与动机（p01–p09）**。全四讲的主题是 **BPS 态计数**——一维超对称量子力学里的指标 $\mathrm{Tr}(-1)^F$、二维 CFT 的椭圆亏格。Moore 用一张“为什么现在做这件事”的图起头：1996 年 Strominger–Vafa 用 D-膜微态数出 5 维极端黑洞的熵 $S=A/4G$，由此打开了“用 D-膜微态解释超对称黑洞熵”的纲领；随后 OSV 猜想把 4 维黑洞配分函数与拓扑弦联系起来。这一讲要反复强调的是：**BPS 态的指标会随背景场变化（墙穿越），但它受模性约束**，所以仍能说出接近 OSV 猜想的话。p04 画出 S-V 范式（D1 缠 $\mathbb{R}_t\times S^1$、D5 缠 $\mathbb{R}_t\times S^1\times K3$，故 $Q_1Q_5=n_{\rm KK}$），p06 给四讲的分工（第 1–2 讲基础、第 3–4 讲应用到 CY 三维流形上的 D-膜束缚态），并列出“哪些背景可控、哪些我们还不会算”。

**§2 环面上的 2D CFT（p10–p16）**。$Z(\tau,\bar\tau)$ 是 CFT 在环面 $E_\tau=\mathbb{C}/(\mathbb{Z}\oplus\tau\mathbb{Z})$ 上的配分函数；换一个环面的描述（模变换）不该改变物理，于是 $Z$ 是 **模群 $\Gamma=SL(2,\mathbb{Z})$ 的（可能是投影、辛的）表示**。p12–p14 给出模群的三条事实：$S,T$ 生成且满足 $(ST)^3=1,\ S^2=1$（投影情形差一个相位）、**锁孔区域**是标准基本域、三个特殊点 $i,\rho,i\infty$ 的稳定化子。p15 进 §2.3 **手征分裂**：手征（全纯）与反手征两部分可以分开、只差一个整体因子，$Z=\sum_{i,j}\chi_i(\tau)M_{ij}\chi_j(\bar\tau)$——这是把指数写成“模形式×矩阵”的起点。

**§2.4 实例（p17–p24）**。用高斯模型/手征标量在 $S^1_R$ 上的配分函数热身：$\Lambda_R=\{ne+mf\mid n,m\in\mathbb{Z}\}$ 是 Narain 格，$\Theta_\Lambda/\eta\bar\eta$ 是模不变量，$R\to R'\equiv 1/R$（T-对偶）来自自对偶格。然后过渡到椭圆亏格、弱 Jacobi 形式与 $\mathrm{Vir}_L\oplus\widetilde{\mathrm{Vir}}_R$ 上的谱流。

**§2.5 模形式基本结果（p25–p35）**。定义 $j(\gamma,\tau):=c\tau+d$ 与权 $w$ 的向量值近全纯模形式 $f_\mu(\gamma\tau)=j(\gamma,\tau)^w M(\gamma)_{\mu\nu}f_\nu(\tau)$；用 $(ST)^3=1$ 与多值函数的单值性得到**极部分$\Rightarrow$零点计数**的恒等式 $(\ast)$，进而证明 $M_*(\Gamma)=\mathbb{C}[E_4,E_6]$，并说明**负权**时 $M_w=0$（除非允许极项）：若 $f,\tilde f$ 有相同的极部分，则 $f-\tilde f$ 全纯、权为负、$v_\infty=0$，故必须为零。

---

## 四、教你读一行

`成品/SY04-05_双语对照.md` 里像是这样：

```
**[b01·heading·high]** 5. Modular Forms

5. 模形式
```

- `b01` 页内块号；`heading` 说这是标题；`high` 说字迹清楚没猜。
- 英文是**字面**：Moore 大写就大写（他常在黑板/纸上全大写强调），拼写照原样（`susy's`、`chirals`），不替他改语法。
- 中文按 `01_corpus_zh/数语规范/STYLE_NL.md` 的语体：Thus/Hence/Therefore/In particular 逐一译出，公式原样，人名不译，不替作者下判断。

---

## 五、质量与限制

1. **等级 B，不是 A**。A 级要求双人逐字校验；本卷是单人转写 + 抽查（p02/p08/p25/p30 逐字对过页图）。公式全部回页图核对，但**没有**逐块二次校对。
2. **`〔?〕` 只标“真的看不清”**（全卷 2 处，列在 `疑点清单.tsv`）。另一类问题——字迹清楚但与排版版不一致（如 p06 的 `16/8 REAL SUSY'S` 对应排版版 $N=8/N=4$）——**照手写写，notes 并存两说**，不擅自统一。
3. **节号是补的**。手写页多数没有节号；`section` 依排版版补，并在各页首块的 `notes` 注明“补”。这解释了为什么 p10 的 `2.` 是作者自己写的，而 p25 的 `5.` 是内部编号、被映射到 `2.5`。
4. **图不重绘**。手稿里的锁孔区域、环面格、S-V 表格都用一行 `[figure: …]` 文字描述，正文里不插图；要看原图请拿底本按 `p.NN` 翻。
5. **页码是手写页序**（p01–p35），不是 PDF 阅读器页序，也不是排版版页码。两者对照见 `source/pageinfo.json`。
6. **没做**：不重排中文 LaTeX 单行本、不补全作者没写完的式子、不把 `EXERCISE` 做成带解答的习题册。
7. **已知小瑕**：个别页把 Moore 写错的主谓一致照录（如 `consistency conditions includes`），译文按原意译但不改原文；少数缩写（`w.s.`、`cancell.`）在 `notes` 里展开。

---

## 六、复现

```bash
# 1. 渲染页图（需要底本 PDF，页图不入仓）
SY0405_PDF=/path/to/LectureI_ToPost.pdf python tools/render_pages.py

# 2. 合并分片 → 语料 / 英文稿 / 双语稿 / 术语表 / 习题摘编
python tools/build.py            # 先 --check 再写文件，check 不过不写

# 3. 两条闸门
python tools/build.py --check    # id 格式、页码覆盖、单块长度、半角标点、para 连续
python tools/check_terms.py      # terms 里声明的术语，译文必须用 glossary 的写法
```

`tools/build.py` 是唯一写 `source/`、`源码/`、`成品/` 的地方；改稿请改 `工程文件/work/frag_*.jsonl` 后重跑，别手改生成物。

---

## 七、权利

- 原文（含手写扫描件与排版版讲义）版权归 **Gregory W. Moore**；本包不附原文、不附页图、不给原 PDF 直链。
- 本包的转写与中译是演绎作品，供研究与学习使用；权利状态见仓库 `RELEASE_REGISTER.csv` 的 SY04-05 行（L2 公开·受限，作者或权利人要求即撤下）。
- 引用请引原文页码：`Moore, Trieste Lectures (2008), Lecture 1, p.NN`。

---

## 八、台账与统计（提交前必做）

本包**未**改仓库全局文件（`RELEASE_REGISTER.csv`、`00_README.md` 统计、`_meta/`），因为当前工作区里 `00_README.md` 还有未解决的合并冲突块，不宜在其上再叠改动。提交时按顺序做：

1. 在 `RELEASE_REGISTER.csv` 追加 SY04-05 行（草稿见 `工程文件/BRIEF.md` §8）。
2. 解决 `00_README.md` 的冲突块后，重跑仓库的统计生成，让 08_source_code 的工程数与本行一致。
3. `python tools/check_compliance.py` 应仍为“通过”。

---

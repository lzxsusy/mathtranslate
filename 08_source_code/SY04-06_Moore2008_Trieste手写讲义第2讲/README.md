# SY04-06　Moore 2008 Trieste 手写讲义·第 2 讲：$\mathcal{N}=2$ 与椭圆亏格

**一句话**：Moore 第 1 讲把 2D CFT 的配分函数化归为模形式，第 2 讲把**扩展超对称**并进来——在 $\mathcal{N}=(2,2)$ 理论里，椭圆亏格是一个**零权弱 Jacobi 形式**，于是“模性 + 谱流”足以把整条配分函数的谱都定下来；本卷把这 27 页手写讲稿做成**逐页英文转写 + 逐块中译的双语对照语料**。

> 原文版权归 Gregory W. Moore。本包是学习性转写与中译；扫描件（页图）不入仓，只留带 `p.NN` 页锚的文字。

---

## 给没时间读的人

- 底本是**扫描 PDF、没有文字层**（27 页，文字层 0 字符），公开检索不到全文；本包是它第一次以可检索文本存在。
- 语料 `source/SY04-06_alignment.jsonl` 一行一块：**201 块**、27 页全覆盖，`high 183 / medium 18 / low 0`。
- 每个公式都从页图重敲 LaTeX；**`〔?〕` 0 处**——本讲字迹比第 1 讲清楚，看不清的问题都以 `confidence:medium` + `notes` 记录（19 条进 `疑点清单.tsv`）。
- 两条自查：`python tools/build.py --check`、`python tools/check_terms.py`，均通过。

---

## 一、这是什么

| 项 | 值 |
|---|---|
| 编号 | SY04-06（08_source_code 译注工程） |
| 题名 | *Trieste Lectures on Mathematical Aspects of Supersymmetric Black Holes*（第 2 讲） |
| 作者 | Gregory W. Moore（Rutgers） |
| 场合 | Trieste，2008 年 3 月，共 4 讲；本卷＝**第 2 讲** |
| 底本 | 手写扫描件 `LectureII_ToPost.pdf`，27 页，612×792 pt，**文字层 0 字符** |
| 对校本 | 同期排版版 `TriesteLectures_March28_2008.pdf`（52 页）的 §3–§4——只用来核对术语与个别字迹 |
| 本包形态 | 逐页英文转写 + 逐块中译 + JSONL 语料 + 术语表 + 疑点清单 + 习题摘编 |
| 权利 | 原文权利归作者；扫描件不入仓；成品随仓公开（L2，可撤下） |
| 质量等级 | **B**（逐页完整，公式回页图核对，未做双人逐字校验） |

### 目录里有什么

```
SY04-06_Moore2008_Trieste手写讲义第2讲/
├── README.md                     ← 本文件
├── 工程文件/
│   ├── SPEC_转写与对译_给执行者.md   转写/翻译规则（逐条照做）
│   └── work/
│       ├── frag_p*.jsonl         逐页分片（执行者原始产物）
│       ├── meta.json             包元信息（本卷唯一的可变元信息）
│       ├── glossary.tsv          冻结术语（只增不改，137 条）
│       └── 疑点清单.tsv          19 条：medium 的判断与全卷记法归一
├── 成品/
│   ├── SY04-06_双语对照.md        逐页：英文一行、中文一行
│   └── SY04-06_习题摘编.md        手稿里的 EXERCISE / “standard exercise”
├── 源码/SY04-06_en.md             只有英文的转写
├── source/
│   ├── SY04-06_alignment.jsonl   语料本体（机器读，201 块）
│   ├── terms.tsv                 本卷实际用到的术语（带块数）
│   └── pageinfo.json             27 页尺寸/哈希/文字层字符数
└── tools/                        render_pages.py / build.py / check_terms.py
    └── _local/                   ← 页图（gitignore，不入仓）
```

---

## 二、怎么用

**想读**：`成品/SY04-06_双语对照.md`（`p.NN` 手写页序、`§` 原文节号、`[kind]` 块类型、`high/medium/low` 置信度）。

**想当语料**：`source/SY04-06_alignment.jsonl`，字段与第 1 讲完全一致：
`id / page / para / kind / section / en / zh / terms / notes / confidence`；`id` 形如 `SY04-06.p07.b06`（稳定锚）。

**想只要英文**：`源码/SY04-06_en.md`。**想查术语**：`source/terms.tsv` 与 `工程文件/work/glossary.tsv`。

---

## 三、这一讲讲了什么

**§1 $\mathcal{N}=2$ 超共形对称（p02–p05）**。从 $T,J,G^\pm$ 与主关系立起 $\mathcal{N}=2$ 代数，$c=3\hat c=6m$ 把中心荷与“$m$”绑在一起；$(2,2)$ 超对称 $\sigma$-模型作为可算的例子。然后是幺正性：NS 扇区里 $\|G^\pm_0|h,q\rangle\|^2\ge 0$ 给出 $h\ge |q|/2$ 的 **BPS 界**，等号态叫手征初级态；**谱流同构** $a\to a+\theta$ 把 NS/R 两个扇区对上，而它恰好把手征初级态送到 **Ramond 基态**——这就是“BPS 态”的由来。

**§2 配分函数（p06）**。$Z_{RR}=A\,\mathrm{tr}(-1)^F q^{L_0-c/24}\bar q^{\bar L_0-c/24}$ 的两种写法、$E_\tau$、以及“$Z$ 在模变换下只差一个全纯因子”的性质——全纯性是下一节椭圆亏格存在的理由。

**§3 椭圆亏格（p07–p08）**。把 $\bar z=0$、取 Witten 指标的分段迹 $\mathrm{tr}_{R,R}(-1)^F$：这既约掉了非 BPS 对，又保住模性；定义 $(2,2)$ 椭圆亏格 $\chi(\tau,z)$。

**§4 Jacobi 形式（p09–p13）**。$\chi$ 的模变换律与 Fourier 展开 $c(n,\ell)$，权 $0$ 与椭圆参数 $m$；**弱 Jacobi 形式**正是 $4mn-\ell^2\ge -m^2$ 的极点条件所刻画的东西；再用 $\Theta_{\mu,m}/\eta$ 与 $h_\mu$ 把 $\chi$ 拆成向量值模形式 ——“分块”的语言在这里落地。

**§5 物理诠释（p14–p15）**。$\oplus$-分解的物理含义：$(2,2)$ 理论落在 $\tilde J_{0,m}$ 里；$U(1)$ 流与谱流把分量互相搬运，$\chi$ 是这些分量的“谱流不变组合”。

**§6 椭圆亏格的极态（p16–p18）**。“极态”就是 $4mn-\ell^2<0$ 的态；独立极简并度的个数是格点 $P$ 的点数，Moore 用一张 $(n,\ell)$ 图把极区画成两条抛物线之间的带，并问：显式公式是什么？

**§7 显式重构公式（p18–p20）**。先给“朴素猜测”，再说清它为什么不够，然后用 Poincaré 级数把**全部**亏格从**有限的**极部分重建出来（三个应用：计数、存在性、模不变性检验）。

**§8 Rademacher（p21–p24）**。重构公式的收敛性与主项：Rademacher 展开、Bessel 函数 $I_\nu$、Kloosterman 和；对幺正理论 $\Delta=+c/24$，$\log\hat f$ 的渐近给出 Cardy 型增长；最后落在 DeBoer 的观察上。

**§9 $AdS_3/CFT_2$ 与 Fareytail（p25–p27）**。$Z_{CFT}=Z_{STRING}$：把 $\chi$ 的解释从“谱”换成“引力配分函数”——Poincaré 级数就是**双曲几何里的 BTZ 态**（$\mathbb{H}_3/\mathbb{Z}$）之和；于是 $4mn-\ell^2=4mM-J^2$ 与**宇宙监督界**对上，非极项/极项各自对应引力侧的哪一类解，最后以 Witten 的观察收束。

---

## 四、教你读一行

```
**[b05 · definition · high]**  DEF: AN $\mathcal{N}=(2,2)$ EXTREMAL CFT IS ...

**定义**：一个 $\mathcal{N}=(2,2)$ 极值共形场论是……
```

- 英文是**字面**：Moore 用全大写就照录全大写（`SOLN'S`、`S.F.`、`E.G.`），缩写不展开，语法错误不改。
- 中文按仓库语体：Thus/Hence/Therefore/In particular 逐一译出，公式原样，人名不译。
- **记法归一**：手写 $\mathcal{N}$ 与 $W$ 形近，全卷按排版版与上下文统一记 $\mathcal{N}=2$（`疑点清单.tsv` 末行有记）。

---

## 五、质量与限制

1. **等级 B**：单人转写 + 抽查（p05/p18/p20/p24 等逐字对过页图）；公式全部回页图核对，未做逐块二次校对。
2. **`〔?〕` 0 处**：本讲字迹清楚；真正的含糊进 `疑点清单.tsv`（19 条），例如 $\delta$ 下标、$E_\tau$ vs $\epsilon$、$\bar z$ vs $\bar\tau$。
3. **与排版版不一致处按手写照录**：$c_\nu(p)$ 手写作 $\mu$；求和条件手写 `mod 2m` 而排版版 `mod 4m`；Rademacher 式手写以 $n$ 为输出指标——都在 `notes` 里说明，不擅自统一。
4. **图不重绘**：13 张示意图（R/NS 扇区、格点带、环面、BTZ）一律 `[figure: …]` 文字描述，要看原图按 `p.NN` 翻底本。
5. **节号用手稿自己的 1–9**（首页提纲逐条对应），与排版版 §3.1–§4.5 的对应见 §三；第 1 讲用的是排版版节号，两讲口径不同，读时以 `§` + 页锚为准。

---

## 六、与前作的关系

- **第 1 讲**（`SY04-05`）：模形式、手征分裂、极部分与负权——本讲的“极态”与“重构公式”直接建在它上面。
- **第 3 讲**（`SY04-07`）：把这里的一切推到 **extremal CFT** 与 2+1 维量子引力，并给出未发表的结果。
- 三讲共用同一份 `glossary.tsv` 的底表（本卷追加 41 条：椭圆亏格、弱 Jacobi 形式、Bessel、Kloosterman 和、宇宙监督界、极简并度、极性……）。

---

## 七、出处与建议引用

Gregory W. Moore, *Trieste Lectures on Mathematical Aspects of Supersymmetric Black Holes*, lectures given at Trieste, March 2008（手写第 2 讲，27 页）。本包为学习性转写与中译；引用原文请引作者讲义，引用转写/对齐请注明本仓 `SY04-06` 与 `p.NN`。

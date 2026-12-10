# SY04-07　Moore 2008 Trieste 手写讲义·第 3 讲：极端 $\mathcal{N}=2$ CFT

**一句话**：第 2 讲把椭圆亏格写成弱 Jacobi 形式、用极态把它钉死；第 3 讲把这套机器推到极限——如果存在一个“**极端**”的 $\mathcal{N}=2$ 共形场论，它的整条谱都由真空特征标与有限个极态决定，而这恰好与 2+1 维纯引力的 BTZ 谱对得上；Moore 用计算机搜到 $m\le 36$，只在一个散在集合里找到解，最后留给听众两个未解问题。**§3–§7 是他与 Gaberdiel、Keller、Gukov、Ooguri、Vafa 的未发表结果**（首页绿笔注明）。

> 原文版权归 Gregory W. Moore。本包是学习性转写与中译；扫描件（页图）不入仓，只留带 `p.NN` 页锚的文字。

---

## 给没时间读的人

- 底本**扫描 PDF、无文字层**（34 页，文字层 0 字符）；本包是它第一次以可检索文本存在。
- 语料 `source/SY04-07_alignment.jsonl`：**202 块**、34 页全覆盖，`high 188 / medium 14 / low 0`。
- 公式全部回页图重敲；**`〔?〕` 0 处**，14 条判断进 `疑点清单.tsv`。
- 两条自查（`build.py --check`、`check_terms.py`）均通过。

---

## 一、这是什么

| 项 | 值 |
|---|---|
| 编号 | SY04-07（08_source_code 译注工程） |
| 题名 | *Trieste Lectures on Mathematical Aspects of Supersymmetric Black Holes*（第 3 讲） |
| 作者 | Gregory W. Moore（Rutgers）；§3–§7 的合作者见首页绿笔 |
| 场合 | Trieste，2008 年 3 月，共 4 讲；本卷＝**第 3 讲** |
| 底本 | 手写扫描件 `LectureIII_ToPost.pdf`，34 页，612×792 pt，**文字层 0 字符** |
| 对校本 | 同期排版版 §4.4/§5（宇宙监督界、极多项式计数）——只用来核对符号与术语 |
| 本包形态 | 逐页英文转写 + 逐块中译 + JSONL 语料 + 术语表 + 疑点清单 |
| 权利 | 原文权利归作者；扫描件不入仓；成品随仓公开（L2，可撤下） |
| 质量等级 | **B**（逐页完整，公式回页图核对，未做双人逐字校验） |

### 目录里有什么

```
SY04-07_Moore2008_Trieste手写讲义第3讲/
├── README.md                     ← 本文件
├── 工程文件/
│   ├── SPEC_转写与对译_给执行者.md
│   └── work/
│       ├── frag_p*.jsonl         逐页分片（执行者原始产物）
│       ├── meta.json             包元信息
│       ├── glossary.tsv          冻结术语（166 条，与第 2 讲共底表）
│       └── 疑点清单.tsv          15 条判断
├── 成品/
│   ├── SY04-07_双语对照.md
│   └── SY04-07_习题摘编.md        （本讲无 EXERCISE，文件为空表头）
├── 源码/SY04-07_en.md
├── source/{SY04-07_alignment.jsonl, terms.tsv, pageinfo.json}
└── tools/{render_pages.py, build.py, check_terms.py}
    └── _local/                   ← 页图（gitignore）
```

---

## 二、怎么用

**想读**：`成品/SY04-07_双语对照.md`。**想当语料**：`source/SY04-07_alignment.jsonl`，字段同前两讲（`id/page/para/kind/section/en/zh/terms/notes/confidence`）。

---

## 三、这一讲讲了什么

**§1 前两讲要点（p02–p03）**。重述“模性 + 手征分裂 + 极态”三件事：$P=4mn-\ell^2<0$ 定义极区；谱流把 $(\ell,n)\in P$ 的态搬来搬去；真空特征标 $\chi_{\rm vac}$ 与 BTZ 只贡献非极部分——这是后面“极端性”判据的起点。

**§2 2+1 维量子引力（p04–p09）**。Witten 的旧提议：$\Lambda<0$ 的三维引力配分函数应等于某个 CFT 的配分函数。写出作用量（爱因斯坦–希尔伯特 + 两个 Chern-Simons 项）、$k_\pm$ 与 $A^\pm$、$Z(\tau,\bar\tau)=Z_{k_+}\overline{Z_{k_-}}$；Chern-Simons 无局域自由度，故三维引力只有边界自由度；Brown–Henneaux 给 $c_L,c_R$，于是 $Z_k$ 应当“尽量接近”$\chi_{\rm vac}$——但截断的真空特征标显然不模变，得靠添加非极项来补，这就引出“极端 CFT”的定义问题。

**§3 定义极端 $\mathcal{N}=2$ CFT（p10–p13）**。$\mathcal{N}=2$ 谱流不变性要求 $\chi$ 是弱 Jacobi 形式；**极端**的定义是：除真空外没有别的极项贡献（把“极简并度最小化”写成一个精确要求）。于是整条谱被 $\chi$ 的极部分唯一决定——如果能证明这种理论存在，它的椭圆亏格就完全可算。

**§4 数极多项式（p14–p17）**。极多项式的个数是格点计数 $j(m)$；用类数、锯齿函数把它算成 $m$ 的函数，并说明“阻碍空间”为何是有限维的；附一个（时间允许才讲的）证明。

**§5 数弱 Jacobi 形式（p18–p20）**。同样的计数放到弱 Jacobi 形式空间 $\tilde J_{0,m}$ 上，给出维数与基（$\tilde\phi_{-2,1},\tilde\phi_{0,1},E_4,E_6$）。

**§6 搜索极端椭圆亏格（p21–p25）**。把“存在 $x_i$ 使极多项式线性组合为给定 $\chi$”化成线性方程组，用计算机搜 $1\le m\le 36$：**解只在 $1\le m\le 5,7,8,11,13$ 存在**，$m=6,9,10,12$ 与 $14\le m\le 36$ 无解；并且在有解处 $c(n,\ell)$ 似为整数（$m=2$ 的例子给出 $\frac16\phi^2_{0,1}+\frac56\phi^2_{-2,1}E_4$）。最后给出解析论证：**对充分大的 $m$ 无解**，故极端理论至多存在于一个有限的散在集合。

**§7 近极端 $\mathcal{N}=2$ CFT（p26–p33）**。放松定义：允许一个 $\beta$-截断，问是否存在 $\beta_*(m)\ge m/2+O(m^{1/2})$ 使 $\chi$ 与 $\chi_{\rm vac}$ 相符；提出猜想（$h^{NS}>m/4+\cdots$ 的界）；再转到通量紧化（Kachru、McAllister 的工作）：$AdS_3\times K$ 的全息对偶 $c=3\ell/2G\gg1$、KK 标度 $\sim c$，其谱**看起来像**极端 CFT，但只是“看起来像”——这是把数学结论接到物理期望上的地方。

**§8 结论：两个未解问题（p34）**。其一，证明 $h^{NS}$ 的那个界；其二，该界对 $AdS_3$ 通量紧化是否给出有意义的约束。

---

## 四、教你读一行

```
**[b02 · prose · high]**  THUS WE FORMULATE THE CONJECTURE:

**因此我们提出如下猜想**：
```

- 英文照录全大写与缩写（`SF`、`E.G.`、`c.f.`、`BRST`），意大利语旁注（p29 的 *Qui in Italia…*）也照录并注明。
- 中文不替作者补全论证；跨页断句按原页切开（如 p31 的“只有来自……的后代”）。
- 记法统一：手写 $\mathcal{N}$ 与 $W$ 形近，全卷记 $\mathcal{N}=2$。

---

## 五、质量与限制

1. **等级 B**：单人转写 + 抽查（p24/p31/p05 等逐字对过页图）。
2. **`〔?〕` 0 处**；14 条判断进 `疑点清单.tsv`（如 p30 的 $-\ell^2$ vs $-J^2$、p31 的 $\widetilde{BRS}$、$N$ vs $\mathcal{N}$）。
3. **与排版版不一致按手写照录**：p30 手写 $-\ell^2$ 而排版版作 $-J_0^2$；p33 手写 `K` 形似 `R`；均在 `notes` 说明。
4. **图不重绘**：6 张示意图（格点、$\mathcal{P}_\beta$ 区域、环面）用 `[figure: …]` 描述。
5. **节号用手稿自己的 1–8**（首页提纲）；p01 标题块记 §0。

---

## 六、与前后两讲的关系

- **第 1 讲**（`SY04-05`）给模形式与极部分；**第 2 讲**（`SY04-06`）给椭圆亏格与重构公式；**本讲**把它们合成“极端 CFT 存在性”这一个问题，并给出未发表的搜索结果。
- 三讲共用同一份术语底表（本卷 166 条，含 `beta-extremal`、`obstruction space`、`sawtooth function`、`vacuum character` 等）。

---

## 七、出处与建议引用

Gregory W. Moore, *Trieste Lectures on Mathematical Aspects of Supersymmetric Black Holes*, Trieste, March 2008（手写第 3 讲，34 页；§3–§7 未发表，合作者 M. Gaberdiel, C. Keller, S. Gukov, H. Ooguri, C. Vafa）。引用原文请引作者讲义；引用转写/对齐请注明本仓 `SY04-07` 与 `p.NN`。

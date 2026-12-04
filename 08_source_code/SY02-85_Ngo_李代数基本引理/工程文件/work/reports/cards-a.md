# ngo08 A 批资料卡报告（§1–§2 基础）

作者：ngo-card-a　日期：2026-12-03　范围：A 批 10 张，`datasets/ngo08/cards/concepts/`

## 1. 清单

| # | slug | 标题 | track | 原书印刷页 | 文件大小 |
|---|---|---|---|---|---|
| 1 | `chevalley-morphism` | Chevalley 态射 | §1.1 | 9–10 | 6012 B |
| 2 | `kostant-section` | Kostant 截面 | §1.2, §2.1 | 10–12, 32 | 6366 B |
| 3 | `stable-conjugacy` | 稳定共轭 | §1.5 | 14–16 | 6843 B |
| 4 | `kappa-orbital-integral` | κ-轨道积分 | §1.7 | 17–18 | 5906 B |
| 5 | `endoscopic-data` | 内窥数据 | §1.8 | 18–19 | 6998 B |
| 6 | `endoscopic-group` | 内窥群 | §1.8–§1.9 | 18–20 | 5737 B |
| 7 | `transfer-factor` | 转移因子 | §1.9–§1.11 | 22–24 | 5426 B |
| 8 | `discriminant` | 判别式 | §1.10 | 21–22 | 5279 B |
| 9 | `langlands-shelstad-conjecture` | Langlands–Shelstad 猜想 | §1.11 | 22–24，证明 p.185 | 6412 B |
| 10 | `nonstandard-fundamental-lemma` | 非标准基本引理 | §1.12 | 24–27，证明 p.186–187 | 5879 B |

自检：10 个文件 `python -m json.tool` 全部通过；单卡 5.3–7.0 KB（上限 12 KB）；
`tools/card_spec_check.py --set ngo08` 0 条 `[warn]`，仅有 `related` 为空导致的
`[hard] type_required: concept 缺 related`——按 lead 要求留空，等统一补链接。

## 2. 页码：施工单 A 表与底本不一致（需要 lead 知悉）

SCHEMA §3 A 表的页码整体偏早（越往后偏得越多），与实际 `pages/pNNN.txt` 对不上：

| slug | A 表 | 实际印刷页 |
|---|---|---|
| langlands-shelstad-conjecture | 18–19 | 22–24（1.11.1 在 p.23） |
| nonstandard-fundamental-lemma | 20–22 | 24–27（1.12.7 在 p.27） |
| stable-conjugacy | 12–16 | 14–16 |
| kappa-orbital-integral | 14–15 | 17–18 |
| endoscopic-data | 15–16 | 18–19 |
| endoscopic-group | 15–17 | 18–20 |
| transfer-factor | 16–17 | 22–24（1.11.3 在 p.24） |
| discriminant | 17–18 | 21–22 |
| kostant-section | 8, 25–27 | 10–12, 32（§2.1 在 p.32） |
| chevalley-morphism | 7–8 | 9–10（Théorème 1.1.1 在 p.9） |

处理：卡片一律采用 `pages/pNNN.txt` 的真实印刷页，`anchor` 的行号由抽取脚本从
文本直接算出（与 quote 严格对应）。若 lead 要以 A 表为准，只能改表，不能改卡。

## 3. 引文：逐字法文，程序化抽取

- 做法：读 `工程文件/work/pages/pNNN.txt` → NFC 规范化 → 把连续空白压成单空格
  → 在该串上用「起始短语/结束短语」切片。quote 就是文件自身的字符，不经手抄，
  因此**逐字**（未改写、未删节、未加省略号）。`quote_zh` 为对读译文。
- 长度：最长 54 词（Définition 1.8.1），其余 12–45 词，均 ≤120 词。
- 每条 `sources[]` 都有 `section` + `pages`（整数列表，原书印刷页）+ `anchor`
  （`工程文件/work/pages/pNNN.txt:Lx-Ly`，行号与 quote 一致）。

### 已知抽取伪影（未修补，逐字保留）

1. 上下标被文本层压平：`g(Fv )`、`Ja (Fv )`、`χ−1 (a)`、`H1 (F, Iγ0 )`、
   `k[g]G`、`π0 (κ)` 等。回 PDF 可读作 g(F_v)、J_a(F_v)、χ^{-1}(a) 等。
2. 数学字体字形丢失：p.18 的 `𝔾`、`𝔠` 在 txt 里显示为普通 `G` 或空白
   （如 Déf. 1.8.1 的「forme quasi-déployée de G sur X」实为 `𝔾`）。
3. 个别字符：p.14 的 `coı̈ncide` 用 U+0131 + 组合分音符（原文排版如此），
   不是 `coïncide`；p.27 原文作 `Cet égalité`（应为 `Cette`），照录。
4. 行末连字符断词：凡跨行处已在选句时避开（如 p.23 的 `com-pliqué`、
   p.27 的 `orbi-tales`、p.24 的 `Wald-spurger`），故引文中无 `- ` 断词。

## 4. 未解决疑点 / 留给后续

1. **p.9 记号笔误**：原文「on notera `t = Spec(k[t])` l'algèbre de Lie de T」，
   与同页 `𝔱 = Lie T` 冲突。卡里按 `𝔱 = Lie T` 理解，并在
   `chevalley-morphism.pitfalls` 注明，未改原文。
2. **SO 的精确定义**：1.11.1 右边用到稳定轨道积分，原书在 §8（p.180 附近 8.2.5）
   才给计数形式。本批只在 LS 卡里描述为「对稳定类整体取」，精确式子留给 C 批
   `stable-orbital-integral`。
3. **Lemme 1.9.1** 原书称「immédiat」，未写细节；**Lemme 1.10.2** 的唯一性验证从略
   ——两处 proof.status 标 `cited` 并在 gap_note 说明，未替原作者补证明。
4. **1.12 好素数条件**：p.26 的整数条件（`|X_*(T_1)/(X_*(T_1)∩X_*(T_2))|` 之类）
   卡里只作定性描述（「不整除指数差」），未逐字抄公式；C 批 `pairing-group`
   若写细则，请以那里为准并回填本卡 `related`。
5. **1.11.3 的 Δ 引文**（p.24 L18）是公式行，文本层把 `a^*` 的星号吞掉，
   quote 作 `q −deg(a DG )/2`；语义以卡中 `formulas`（带 `a^{*}D_G`）为准。
6. 1.11.1 的证明标 `complete` 但不在 §1.11：p.185 明言证毕于 §8（几何稳定化 +
   点数计数）。gap_note 已指明位置，未展开证明。

## 5. 术语

按 SCHEMA §2：基本引理 / 非标准基本引理 / 稳定共轭 / 轨道积分 / κ-轨道积分 /
内窥数据 / 内窥群 / 转移因子 / 判别式 / Kostant 截面 / Chevalley 态射 /
正则中心化子 / cameral 覆盖；保留 Kostant、Chevalley、Langlands–Shelstad、
Waldspurger。全文未出现「基本定理」。

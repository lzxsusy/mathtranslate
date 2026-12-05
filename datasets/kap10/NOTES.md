# kap10 · 通读与核验笔记

## 0 底本与页码

| 项 | 内容 |
| --- | --- |
| 中文题名 | 拓扑场论、高阶范畴及其应用 |
| 英文题名 | Topological Field Theory, Higher Categories, and Their Applications |
| 作者 | Anton Kapustin（California Institute of Technology） |
| 出处 | ICM 2010（Hyderabad）报告；arXiv:1004.2307v2 [hep-th]，2010-04 |
| 规模 | 22 页，9 幅图，10 条原注，编号公式 (1)–(6)，参考文献 39 条 |
| 分类 | MSC 81T45（主）、18D05（次） |
| 数据集前缀 | `kap10/` |
| 交付 | 概念卡 27、推导卡 7、terms 90 条 |

**页码约定**：本 PDF 无封面偏移，页眉页码 = PDF 页序 = 印刷页 1–22，故 `pages` 与 `pdf_pages` 相同。中译本 PDF 的页序与之不同（前置部分占 7 页），卡片一律以印刷页为准。

**公式约定**：编号沿用原文 (1)–(6)。原文另有若干无编号的展示公式（$S=Q(V)+S_0$、$S_0$ 与 $S_{CS}$ 的积分式、$D_{12}=D_2-(-1)^{|\phi|}\phi D_1$、$Q=uQ_\ell+vQ_r$、$\omega=\int_C\kappa(\delta A\wedge\delta\varphi)$ 等），卡片引用时直接写公式，不编号。

## 1 一句话

$n$ 维 TFT 应按余维分层成取值在 $k$-范畴里的扩展函子；2d 与 3d 的物理讨论给出膜范畴与变界线 2-范畴这两个可操作的层次；Rozansky–Witten 模型把 3d 情形算出来，其边界条件使 $D_{\Z_2}(\Coh(Y))$ 的幺半形变由 Maurer–Cartan 方程控制；四维 GL 扭化理论则把几何 Langlands 等价实现为 Montonen–Olive 对偶在 $\CP^1$ 参数族上一个特殊点（$t=i\leftrightarrow t=1$）的推论。

## 2 与 ggl20 的口径差异

`datasets/ggl20/` 是旧 GGL 流水线对同一篇论文留下的 14 张卡（10 概念 + 4 推导），本集**不改写、不删除**，仅在 `README.md` 与本节登记差异：

| 维度 | ggl20（旧） | kap10（本集） |
| --- | --- | --- |
| 卡量 | 14（10 概念 + 4 推导） | 34（27 概念 + 7 推导） |
| `id` | `ggl20/concept/<slug>` | `kap10/concept/<slug>`、`kap10/deriv/<slug>` |
| track | `A`/`B`/`C` 字母轨（A=四维物理与对偶 等） | 原文节号 `§1`、`§2.1`–`§2.3`、`§3.1`–`§3.2`、`§4.1`–`§4.2`、`§5` |
| 页码基准 | PDF 页序 `p001`–`p022` | 印刷页 1–22（与页眉一致），`pdf_pages = pages` |
| 引文 | `sources[].text` 取值 A–D（段落级摘要，不逐字） | 英文逐字 `quote`（12–200 字符、单行），机械校验子串命中 |
| 锚点 | `anchor` 形如 `A p.6`（轨 + 页） | `源码/chunks/ch-0N.tex:L起-L止`，受该印刷页 `\ysrc{p}` 页界约束 |
| 定理 | 无 proof 分级 | `theorems[].proof.status` + `steps` + `gap_note` |
| 术语 | `terms.tsv` 31 条 | `terms.tsv` 90 条（与中译本 `工程文件/work/术语表.tsv` 同源） |

同题重叠的 4 张（内容可交叉参照，不互相引用以免断链）：`ggl20/concept/boundary-changing-line-2category` ≈ `kap10/concept/two-category-of-boundary-conditions` + `kap10/concept/boundary-changing-line-operator`；`ggl20/concept/matrix-factorization-intersection` ≈ `kap10/concept/matrix-factorization` + `kap10/deriv/lagrangian-intersection-to-matrix-factorization`；`ggl20/concept/defect-k-category` ≈ `kap10/concept/defect` + `kap10/deriv/defect-dimension-to-k-category`；`ggl20/concept/glc-from-extended-tft` ≈ `kap10/concept/mo-implies-geometric-langlands`。

ggl20 的九条旧主命题（`notes.md` 的 S1–S16 自编号）本集**不沿用**：底本没有编号定理，本集也不制造编号，S 号只在旧集内有效。

## 3 底本笔误与可疑之处（译注已处理，卡内不重复）

| 位置 | 底本原文 | 处理 |
| --- | --- | --- |
| 摘要 p1 | "Topological Field Theory, Higher Categories, and **two application**" | 应为 applications；译文按复数处理 |
| §1 p2 | "**writiing** down" | 据上下文作 writing |
| §2.1 p4 | `'fusion product”`（前单引号、后双引号） | 引号不配对，译文用中文直角引号统一 |
| §2.2 p5 | "is supposed to **assigns**" | 主谓不一致，译文从简 |
| §2.2 p8 | "says **that that** two triple products" | 重复 that，译文去重 |
| §2.2 p8、§2.3 p10 | "Kaluza-**Klien**" | 应为 Klein |
| §2.3 p10 | "a canonical bordims from $S^{n-k-1}\times S^{n-k-1}$ **and** $S^{n-k-1}$" | bordism 拼写错；`and` 应为 `to`（配边的源与靶） |
| §3.1 p13 | "**holomoprhic**" | 应为 holomorphic |
| §3.1 p13 | "**Dar-boux**"（断词） | 应为 Darboux |
| §3.2 p14 | "**Schouten-Nijenjuis**" | 应为 Schouten–Nijenhuis |
| §3.2 p15 | "module category over $\mathcal{C}$, **.i.e.**" | 标点重复 |
| §3.2 原注 5（p15 脚注） | "given by equation **(5)**" | 按上下文应指方程 **(3)**；中译本以「译者注」说明（见 `源码/chunks/ch-04.tex`） |

另有若干可疑但未改动的表述，卡片 `pitfalls` 已提示：§3.1 的常数 $c_1,c_2$ 未说明几何来源；§3.2 只用「惊人地相似」联系式 (3) 与式 (5)；§5 的「四构件生成 2 维配边范畴」未给引用。

## 4 待人类复核（`status: dev`）

1. **引文片段**：为保证机械校验通过，部分 `quote` 取句中片段（无句首大写、无句末句号），语义上不完整但逐字。建议人类抽查 5 条即可，其余由 `check_quotes.py` 兜底。
2. **术语取舍**：`defect` 译「缺陷」、`plumbing fixture` 直译「水管接头」、`state-operator correspondence` 译「态—算子对应」（用一字线，不译「态算子对应」）——三处是本集定名，见 `terms.tsv`；如与后续集冲突需统一。
3. **`§5` 的 3-范畴**：底本对 3-范畴只说「边界条件的 3-范畴」，未定义 3-范畴的模型；`kap10/concept/three-categories-gl` 的 `pitfalls` 已注明，不可据此卡断言等价的确切含义。
4. **`§3.1` 的 $D_{12}$**：底本写 $D_{12}^2=(c_2-c_1)\mathrm{id}$，未解释 $c_1,c_2$；卡片按「局部常数」处理，若后续有人核出几何来源，需更新 `kap10/deriv/lagrangian-intersection-to-matrix-factorization` 的 `gaps`。

## 5 复现

```bash
cd <仓库根>
python datasets/kap10/tools/gen_index.py
python datasets/kap10/tools/gen_map.py
python tools/card_spec_check.py --set kap10 --strict
python datasets/kap10/tools/check_quotes.py --pdf-text "08_source_code/SY02-91_拓扑场论高阶范畴及其应用（Kapustin）/工程文件/work/底本_full.txt"
```

当前结果：34 张卡 / `index.jsonl` 34 行 / hard=0 warn=0 / quote 34 条 0 failures / anchor 34 条全部落在页界内。

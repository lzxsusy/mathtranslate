# ngo08 B 批资料卡报告（§3–§4 几何）

作者：ngo-card-b　日期：2026-12-04　范围：B 批 10 张，`datasets/ngo08/cards/concepts/`

## 1. 清单

| # | slug | 标题 | track | 原书印刷页 | 文件大小 |
|---|---|---|---|---|---|
| 1 | `affine-grassmannian` | 仿射 Grassmann 形 | §3.1 | 42–43 | 5,839 B |
| 2 | `affine-springer-fiber` | 仿射 Springer 纤维 | §3.2 | 43–44 | 6,738 B |
| 3 | `regular-centralizer` | 正则中心化子 | §2.1 | 32 | 6,914 B |
| 4 | `hitchin-fibration` | Hitchin 纤维化 | §4.1–§4.3 | 62–63 | 6,923 B |
| 5 | `cameral-cover` | cameral 覆盖 | §4.5 | 67–68 | 9,219 B |
| 6 | `neron-model` | Néron 模型 | §3.8, §4.8 | 52, 73 | 9,186 B |
| 7 | `delta-invariant` | δ 不变量 | §3.6, §4.9, §7.1 | 76, 123 | 8,979 B |
| 8 | `product-formula` | 乘积公式 | §4.13 | 86 | 7,396 B |
| 9 | `support-theorem` | 支撑定理 | §7.1, §7.6 | 122–123, 153 | 9,447 B |
| 10 | `geometric-stabilization` | 几何稳定化 | §6.4, §6.3 | 117, 120 | 7,993 B |

- 「原书印刷页」是 `工程文件/work/pages/pNNN.txt` 的 BOOK PAGE，即卡片 `sources[].pages` 与 `anchor` 实际指向的页（相邻页合并写成区间）；不是 SCHEMA §3 B 表那套编页（见 §2）。
- 单卡 5.8–9.4 KB，均在 12 KB 以内。
- 字段：`type=concept`、`status=dev`、`rights=rewritten`、`verification.status=source-only`（`checked_on=2026-12-03`）、`related=[]`（按 lead 要求留空，未填任何推测性链接）。
- `proof.status` 分布（共 22 条定理/命题）：`cited` 5 条、`sketch` 16 条（均带 `gap_note`）、`none` 1 条（δ 的纯定义性陈述）；无 `complete`（本批没有可在卡内完整复述的短证明）。

## 2. 页码：施工单 B 表与底本不一致（需要 lead 知悉）

SCHEMA §3 B 表的页码整体偏早，且各条偏移量不一致，与 `pages/pNNN.txt` 的 BOOK PAGE 对不上：

| slug | B 表 | 实际印刷页 |
|---|---|---|
| `affine-grassmannian` | 33–34 | 42–43（§3.1） |
| `affine-springer-fiber` | 34–36 | 43–44（§3.2） |
| `regular-centralizer` | 25–28, 37–39 | 32（§2.1）；§3.5 在 47–49 |
| `hitchin-fibration` | 48–52 | 62–63（§4.2–§4.3） |
| `cameral-cover` | 54–57 | 67–68（§4.5） |
| `neron-model` | 41–43, 59–61 | 52–53（§3.8）、73（§4.8） |
| `delta-invariant` | 61–63 | 76–77（§4.9）、123（§7.1 局部 δ） |
| `product-formula` | 69–71 | 86（§4.13） |
| `support-theorem` | 96–102, 117–119 | 122–123（§7.1）、129、153（§7.6.6） |
| `geometric-stabilization` | 94–96 | 117（§6.3.7）、120（§6.4.3） |

处理：卡片一律采用 `pages/pNNN.txt` 的真实印刷页，`anchor` 的行号由抽取脚本从页面文本直接算出（与 `quote` 严格对应），每卡 `provenance_note` 均注明「页码取 pages 文件的 BOOK PAGE，与 SCHEMA §3 B 表所列 N 属不同版次编页」。若 lead 要以 B 表为准，只能改表，不能改卡——否则 quote 在原页上找不到。

## 3. 引文：逐字法文，程序化抽取

- 23 条 `sources[].quote` 全部为**逐字法文**，逐条用脚本与 `pages/pNNN.txt` 比对通过（空白折叠、行末连字符还原、NFC 归一后做子串匹配），无一条超过 120 词（最长 59 词，最短 14 词）。
- 抽取方式：先在页面文本里定位起止标记，再截取，不手打，避免拼写与重音漂移；`anchor` 由同一次定位给出 `工程文件/work/pages/pNNN.txt:Lx-Ly`。
- 底本纯文本中上标/下标会塌缩（如 $G_v$ 写成 `Gv`、$\delta_s$ 写成 `δs`、$\widetilde{\mathcal A}_H$ 写成 `ÃH`、$\bar X_{\bar v}$ 写成 `X̄v̄`）。`quote` 与页面文本逐字一致，故保留塌缩形态；`quote_zh` 为对译，不含这些塌缩。
- 每卡最多引 3 处，尽量覆盖「定义 + 定理陈述」两个层次；`sources[].section` 写明所在小节与用途（如「§3.2 仿射 Springer 纤维的定义」）。

## 4. 未解决疑点

1. **页码口径**（§2）：B 表与底本差 9–30 页不等，成因应是底本 PDF 与出版版页眉编号不同；卡片以 pages 文件为准，需 lead 决定是否同时修 SCHEMA 表。
2. **`related` 与校验器冲突**：`related=[]` 时 `tools/card_spec_check.py` 报 `[hard] type_required: concept 缺 related`（其 `need()` 把空列表当缺失）。这是全 set 30 张共有的现象，不是 B 批缺陷；等 lead 统一用 `apply_related.py` 补链即可。
3. **LaTeX 反斜杠口径**：本批按 SCHEMA「双写」，JSON 源文件里是 `\\mathfrak`（解码后单反斜杠）；部分 A/C 批卡在文件里是四反斜杠（解码后两个）。两者渲染效果不同，建议 lead 统一后再跑一次渲染，本批不做静默改动。
4. **证明细节**：7.1.5（支撑定理）、6.4.3（几何稳定化）、4.13.1（乘积公式）的证明都很长，卡内只给 `sketch` + 路线（纯性、分解定理、δ 的上半连续性、Fulton–Hansen 等），未逐行核对证明，`gap_note` 已说明省略部分。
5. **[55] 未核原文**：乘积公式「$\zeta$ 在 $\bar k$-点范畴上是等价」转述自 p86 正文对 [55, th. 4.6] 的引用，未取 [55] 原书逐字比对。
6. **7.6.6 引文的排版流**：p153 为双栏排版，纯文本把两栏交错压平（如 `M H (f∗ Qℓ )κ` 一段），故 7.6.6 只截取干净的两句（「Supposons que le support de K … Alors il est égal à ÃH .」），未引被压坏的中段。
7. **`regular-centralizer` 只引 §2.1**：§3.5 的 $\mathcal P_v(J_a)$ 与 $J_a=h_a^*J$ 材料放在 `affine-springer-fiber` 与 `neron-model` 里，该卡未重复引 p47–49；若要求每卡独立覆盖 §3.5，可再加一条 source。

---
id: gmw-prereading
zh: GMW 开工前读什么
en: GMW pre-reading order
updated: 2026-11-28
status: draft
---

# GMW 开工前读什么

> 目的：为 `04_共享/地基文献/` 的 **29 篇 PDF** 给一个最小读序，供将来重启 L4（GMW1/GMW2）时用。
>
> **一句话**：先读 **8 篇**——CFIV → CV → 1204.4824 → GMN2 → KS → BTL → GMN3 → TBA；前四篇建 GMW1 §1–§2 的 2d/谱网络图像，后四篇建 §3 的穿墙代数与范畴化。
>
> **边界**：GMW1 是 2d (2,2) 的 web 形式化，不是 GMN 的续篇。下面标「主题接口」的，是**读法上的对应**，不是 GMW1 原文引用；标「GMW1 引用」的，才是原文书目里有的。GMW1 未直接引 GMN1–3（只引了 1204.4824），所以 GMN2/GMN3 的对应按主题判断。

## 0. 先看目标文本

- **GMW1** `1506.04086v2.pdf`（51 页）：先通读 §1（Background）与 §2（Web Formalism），不要一上来读 §3。
- **GMW2** `1506.04087v1.pdf`（430 页）：GMW1 的详细版；**读完 GMW1 再碰**，不要并行。

GMW1 的节号（本文件按此对应）：

| 节 | 内容 |
|---|---|
| §1.3 | LG models / SQM / Morse theory / solitons（§1.3.3 solitons on the real line） |
| §1.4 | LG models on a half-plane and the strip |
| §1.5 | A physicist's view of the Fukaya–Seidel category |
| §2.1 | Boosted solitons and $\zeta$-webs |
| §2.2 | The web formalism on the plane（planar webs / convolution identity） |
| §2.3 | The web formalism on the half-plane |
| §2.4 | Categorification of the 2D spectrum generator |
| §2.5 | $A_\infty$-categories of thimbles and branes |
| §2.6 | Relation to the FS category |
| §2.7 | Local operators |
| §3.1 | Motivation: interfaces in LG models |
| §3.2 | Flat parallel transport of brane categories |
| §3.3 | Interface webs and composite webs（$A_\infty$ 2-category） |
| §3.4 | An example of categorical transport（§3.4.1 categorified S-wall-crossing） |
| §3.5 | Categorified wall-crossing for 2d solitons |
| §3.6 | Potential application to knot homology |

## 1. 八篇必读（按顺序）

| # | 文献 | 先读哪几节 | 对应 GMW1 | 读它是为了什么 | 与 GMW1 的关系 |
|---|---|---|---|---|---|
| 1 | **CFIV**, *A new supersymmetric index*，[hep-th/9204102](https://arxiv.org/abs/hep-th/9204102)，51 页 | §1–§3（2d N=2 谱、BPS soliton、指数） | §1.3.3、§2.4 | 2d BPS soliton 的物理设定；${\rm Tr}(-1)^F$ 型指数的原始用法 | **GMW1 引用**（BPS soliton degeneracies） |
| 2 | **CV**, *On classification of N=2 supersymmetric theories*，[hep-th/9211097](https://arxiv.org/abs/hep-th/9211097)，101 页 | §1–§3（2d WCF、tt*、TBA） | §1.3.3、§2.2、§3.5 | 2d 穿墙公式与「谱生成元」；GMW1 §3.5 范畴化的对象 | **GMW1 引用** |
| 3 | **GMN**, *Spectral networks*，[1204.4824](https://arxiv.org/abs/1204.4824)，87 页 | §2–§5（谱网络、walls、joints、BPS 态） | §2.1、§3.4.1 | 谱网络 = web 的 4d/2d 原型；wall/joint 的组合语言 | **GMW1 引用**（§3.4.1 明说 spectral networks） |
| 4 | **GMN2**, *Wall-crossing, Hitchin systems, and the WKB approximation*，[0907.3987](https://arxiv.org/abs/0907.3987)，180 页 | §1、§6–§7（WKB 曲线、三角剖分、$X^\vartheta_\gamma$、KS 辛同胚） | §2.1、§3.4（主题接口） | 把「谱网络/墙」写成 Hitchin 系统的 WKB 三角剖分；GMW 的 web 是它的 2d 类比 | 主题接口（GMW1 未直接引） |
| 5 | **KS**, *Stability structures, motivic DT invariants and cluster transformations*，[0811.2435](https://arxiv.org/abs/0811.2435)，148 页 | §1–§2（稳定性、motivic WCF、量子双对数） | §3.4.1、§3.5 | 穿墙公式的代数原型；GMW1 的「categorified WCF」在 $K_0$ 上的影子 | **GMW1 引用** |
| 6 | **BTL**, *Stability conditions and Stokes factors*，[0801.3974](https://arxiv.org/abs/0801.3974)，30 页 | §2–§4（Stokes 因子、BPS 射线、WCF） | §3.5 | 把 WCF 解释为「Stokes 因子按射线有序相乘」；GMW1 §3.5 的解析侧 | 主题接口（GMW1 未直接引） |
| 7 | **GMN3**, *Framed BPS states*，[1006.0146](https://arxiv.org/abs/1006.0146)，124 页 | §1–§3、§5–§6（带框 BPS、PSC、带框穿墙、簇代数、迹公式） | §3.4.1、§3.5、§2.7（主题接口） | 「带框/线缺陷」版 WCF；GMW1 的界面/边界条件范畴化与它同型 | 主题接口（GMW1 未直接引） |
| 8 | **van Tongeren**, *Introduction to the thermodynamic Bethe ansatz*，[1606.02951](https://arxiv.org/abs/1606.02951)，46 页 | §1–§3（TBA 方程、$Y$-系统、2d 可积） | §2.2、§3.5 | TBA 是 2d 可积侧的「穿墙/谱」语言；GMW1 的 convolution 与 TBA 的积分方程是同一类结构 | 主题接口（GMW1 未直接引） |

**为什么是这 8 篇，而不是别的：**

- **CFIV + CV** 是 GMW1 §1.3/§3.5 的直接物理来源（GMW1 原文引用）；不读它们，§3.5 的「2d soliton WCF」只是矩阵恒等式。
- **1204.4824 + GMN2** 是 §2 的几何原型；GMW1 §3.4.1 自己说 spectral networks 是主要动机之一。
- **KS + BTL** 是 §3.4–§3.5 的代数/解析机器；GMW1 的「categorified WCF」是把这两者再升一维。
- **GMN3** 是「带框」版本；GMW1 的界面/边界条件与 framed BPS 是同一类「挂在缺陷上的谱」。
- **TBA** 是唯一一篇 2d 可积综述；它把 GMW1 的「web/convolution」与「积分方程/热力学」接起来，也是 GMN1 附录 E 的入口。

## 2. 分阶段读法（与 GMW1 穿插）

不要「先读完 8 篇再读 GMW1」；正确做法是**边读 GMW1 边补地基**：

**第 0 阶段：GMW1 §1（约 1 天）**
- 读 GMW1 §1.1–§1.5；重点：2d (2,2) 的 LG 模型、soliton、half-plane/strip、FS 范畴。
- 旁读：CFIV §1–§2（只读 BPS soliton/指数的定义，不追计算）。
- 检查点：能说清「2d BPS soliton 是什么、指数 $\mu_{ij}$ 是什么」。

**第 1 阶段：GMW1 §2.1–§2.4 + 谱网络（约 2–3 天）**
- 读 GMW1 §2.1–§2.4；重点：boosted soliton、$\zeta$-web、planar web 的 convolution、2D spectrum generator 的范畴化。
- 旁读：1204.4824 §2–§4；GMN2 §6–§7（WKB 曲线/三角剖分）。
- 检查点：能画出「web 的边/顶点/面」与「WKB 曲线/转向点/胞腔」的对应。

**第 2 阶段：GMW1 §3.1–§3.4 + 穿墙代数（约 2–3 天）**
- 读 GMW1 §3.1–§3.4；重点：interface、flat parallel transport、$A_\infty$ 2-category、categorified S-wall-crossing。
- 旁读：KS §1–§2（只读 WCF 与量子双对数）；BTL §2–§4（Stokes 因子）。
- 检查点：能说清「categorified WCF 在 $K_0$ 上退回哪个 WCF」。

**第 3 阶段：GMW1 §3.5–§3.6 + 带框/2d 对照（约 2 天）**
- 读 GMW1 §3.5–§3.6；重点：2d soliton 的范畴化穿墙、knot homology 的应用前景。
- 旁读：GMN3 §3/§5/§6（带框穿墙、簇代数、迹公式）；CV §1–§3（2d WCF 原版）；TBA §1–§3（积分方程）。
- 检查点：能说清「GMW 的 2d WCF」与「GMN3 的带框 WCF」哪里同型、哪里不同。

**第 4 阶段：GMW2**
- 只在 GMW1 读完后开始；GMW2 是 430 页的完整版，按 GMW1 的节号跳读，不逐页。

## 3. 其余 21 篇怎么处理

29 篇里除上述 8 篇外的 21 篇，**不是必读**，按需查：

| 组 | 篇目 | 什么时候查 |
|---|---|---|
| 4d N=2 / SW | hep-th/9407087、9408099、9411149、9607163、9608086 | 只在需要「4d 侧」背景时查；GMW 是 2d，不需要先读 |
| Denef / 多中心 | hep-th/0005049、0010222、0702146 | 只在读到 GMN1 §7 的 split state / halo 时查；GMW 不直接用 |
| 超凯勒 / 扭量 | Hitchin 1987（仅书目）、HKLR 1987（仅书目）、0807.1366、hep-th/0701214 | 只在读 GMN1 §2.4/§3 时查；GMW 不直接用 |
| Hitchin / FG / 簇 | Hitchin 1987（仅书目）、math/0311149 | 只在读 GMN2 §5/§7 或 GMW §3.4 的 cluster 侧时查 |
| 稳定性 / DT | math/0212237、hep-th/0607039、math/0406564 | 只在读 KS 的稳定性侧时查；BTL 已覆盖 Stokes 侧 |
| TBA / 可积 | Zamolodchikov 1989（仅书目）、hep-th/9310070、0901.4748 | Zamolodchikov 是 TBA 原始文献（无 arXiv）；Faddeev–Kashaev 读量子双对数时查；NS 读 4d/可积接口时查 |
| 综述 / 构造 | 1312.2684、hep-th/9611190、hep-th/9703166、hep-th/9604034 | 兜底背景；不先读 |

> 4 条「仅书目」（CV 1991 tt*、Zamolodchikov TBA 1989、Hitchin 1987、HKLR 1987）不在 29 篇内；其中 Zamolodchikov 1989 若要做 TBA 原始方程，需走图书馆/期刊，不强求。

## 4. 开工前的三个检查点

1. **术语**：GMW 的「web / wall / joint / interface / brane / thimble」与 GMN 的「谱网络 / 墙 / 转向点 / 线算子 / 带框态」不是一一对应；开工前先在 `glossary_master.tsv` 补 GMW 术语组，避免译者各写各的。
2. **记号**：GMW1 的 $\zeta$（boost 参数）与 GMN 的 $\zeta$（$\mathbb{CP}^1$ 坐标）同名不同义；GMW1 的「wall」是 web 的边/界面，不是 GMN 的边缘稳定墙。开工前写一页「GMW–GMN 记号对照」，放在 `04_共享/术语/`。
3. **范围**：GMW1 是导读，GMW2 是 430 页完整版；不要同时开译。先 GMW1 全译 + 资料卡，再决定 GMW2 是节译还是全译。

## 5. 一句话总结

**先 CFIV/CV 建立 2d BPS 与穿墙，再 1204.4824/GMN2 建立谱网络几何，再 KS/BTL 建立穿墙代数，最后 GMN3/TBA 接带框与可积；GMW1 的 §1–§2 与前三篇同步，§3 与后四篇同步，GMW2 最后。**

---

*读序版本：2026-11-28 v0.1。GMW 尚未开译；对应关系中标「主题接口」的，开工时须用 GMW1 原文复核。*

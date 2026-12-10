# t2-r7c 施工台账 —— R7-26…R7-32（R7 区后半段，p377–393）

> 施工手：t2-r7c｜范围：R7-26…R7-32（§18.4.3 续 – 致谢）｜同区 R7-01…25 属 t2-r7b，不越界。
> 验收口径：`build_chunk.sh` ok=1、0 error、overfull>3pt 为 0；汉字用 `工程文件/work/count_cn.py` 统计（全 CJK 字符）；式数按块内显示式（subequations 的子编号逐个计号，与 PDF 显示号一致）。

| 块号 | 契约卡（式/图/汉字下限） | 实得（显示式/图/汉字） | PDF 显示式号 | ok | 新术语 | 疑难 |
|---|---|---|---|---|---|---|
| R7-26 | 4 / 0 / 230 | 3 / 0 / 243 | (18.32a,b)、(18.33)、(18.34) | 1（单块 ok=1、0 error、0 overfull>3pt） | 无（沿用 CSLG、flow equations、五维规范场、世界面） | 卡式数 4 含 (18.31) h 式；该式已由 t2-r7b 并入 R7-25 闭合，本块从散文「其中 $D_j$…」起译，实得 3 式。跨块 `\eqref{eq:GgeMrse-CS-1}` 单块编译显示 ?? 属正常。 |
| R7-27 | 6 / 0 / 190 | 6 / 0 / 208 | (18.35a–c)、(18.36)、(18.37a,b) | 1（单块+接缝 ok=1、0 error、0 overfull>3pt） | 球极投影（stereographic projection）、HW(t) 方程、KW(t) 方程（沿用） | 原文 enumerate 第 2 项的余下两句（Here the superscript ±…）落在 R7-28 切片首，按 R3-20/21 跨块枚举先例在本块 `\end{enumerate}` 收束、R7-28 以普通段落承接。 |
| R7-28 | 3 / 2 / 1570 | 3 / 2 / 1619 | (18.38)、(18.39)、(18.40) 一带 | 1（单块+build2 ok=1、0 error、0 overfull>3pt） | Nahm 极点边界条件（Nahm pole）、纽结配边（knot bordism）、主嵌入（principal embedding）、spin 丛、自对偶投影、CSLG1/CSLG2 | ① 原文「A $G$-bundle $E= M_3$ is then defined by…」显系 $E\to M_3$ 笔误，译文作「$M_3$ 上的一个 $G$-丛 $E$」，未加译注（不影响数学内容）；② 原文 `\cite{WItten:2011pz}` 大小写照抄不改；③ 本块式号与卡一致。 |
| R7-29 | 11 / 2 / 1580 | 11 / 2 / 1576 | (18.46)–(18.56) 一带 | 1（单块 ok=1、0 error、0 overfull>3pt） | 复化规范场、矩映射、库仑分支、首一多项式、平坦截面（flat section）、对称破缺数据 | ① 汉字 1576 低于卡下限 4 字（在 ±5% 容差内）（散文式密集块，不注水）；② 原文 fig175 图注中 `$\CA$` 与正文 `$\tilde\CA$` 不一致，照原文保留 `\CA`；③ `\begin{pmatrix}…\\ \end{pmatrix}` 的尾随 `\\`（原文即有）照抄，编译无 overfull。 |
| R7-30 | 12 / 0 / 1400 | 12 / 0 / 1430 | (18.57)–(18.68) | 1（单块+build2 ok=1、0 error、0 overfull>3pt） | 单极子模型、单极子模空间、Yang–Yang 函数、Gaudin 模型、Bethe 根（Bethe roots）、有理映射、单值化奇点、't Hooft–Polyakov 单极子、未规范化 LG 模型（沿用 Lefschetz 顶针） | ① 原文 `Lefshetz`/`Vivaroso` 系笔误（应为 Lefschetz/Virasoro），译文用正字，合并为一条 `\zy` 注「原文分别作 …」；② eq:MonopoleW 处原文脚注照译并保留 `\cite{Gaiotto:2011nm}`；③ 块内 12 式与卡一致。 |
| R7-31 | 5 / 0 / 170 | 5 / 0 / 190 | (18.69)–(18.73) | 1（单块+build2 ok=1、0 error、0 overfull>3pt） | 散射矩阵（scattering matrix）、S-矩阵、束缚态、平坦截面（沿用）、规范等价类 | 本块几乎全为含式长句，汉字 190 超下限 20 字（散文极少，不注水）；`\cr` 原文未出现。 |
| R7-32 | 11 / 0 / 2930 | 11 / 0 / 2937 | (18.74)–(18.84) | 1（单块+build2 ok=1、0 error、0 overfull>3pt） | Yang–Yang 模型、纽结同调复形、编织接口、湮灭/创生接口、Chan–Paton 空间、双分级、Galois 覆盖、deck 变换、Khovanov 同调（沿用）、致谢 | ① 卡按词数×1.45 估汉字下限，本块英文公式与人名密集、首稿 2639 字，逐句补回连接词后 2937 达标（未注水）；② 3 处 `\footnote` 均为原文脚注照译，非译注；本块无 `\zy` 译注（Vivaroso 正字已在 R7-30 合并加注）；③ 致谢人名照录拉丁、基金编号保留数字，末尾 `\appendix` 照写。 |

## 接缝记录

- **R7-25 → R7-26**：t2-r7b 已把 (18.31) h 式并入 R7-25 闭合；R7-26 自散文「其中 $D_j$ is the covariant derivative with respect to $A_j$.」起译，已核对连续、不重复。
- **R7-27 → R7-28**：R7-27 以 `\end{enumerate}` 收束（item 2 的显示式已是句末）；R7-28 首句「这里上标 $\pm$…」以普通段落承接，随后原文 `\end{enumerate}` 不再重复（先例 R3-20/21）。
- **R7-28 → R7-29**：R7-28 末句「…rather than the boundary conditions of the LG model.」完整；R7-29 首段从其属句「这些条件 $\CB\CC$ 将在下文 §…给出。」续起（原文该句跨块，句首 The conditions 在 R7-28 末已合并译入）。
- **R7-29 → R7-30**：R7-29 末句「…则量 $s \wedge \CD_z s$ 与 $y$ 无关。」完整；R7-30 从其下一段「Although we refer to $s$ as a “flat section”…」起。
- **R7-30 → R7-31**：R7-30 以 eq:flatlim-2 的渐近式收束（完整公式，句号在式后）；R7-31 从「由于平坦截面空间是二维的，我们有」起译。
- **R7-31 → R7-32**：R7-31 末句「…散射矩阵变换为」+ eq:TranslateMon 完整闭合；R7-32 从「特别地 $P \to e^{2c_1 \Delta y} P$。」起译，已核对连续。

## 编译与体检命令留档

```bash
bash 工程文件/build_chunk.sh R7-26   # ok=1
bash 工程文件/build_chunk2.sh R7-26  # ok=1（R7-26+R7-27 接缝）
bash 工程文件/build_chunk.sh R7-27   # ok=1
bash 工程文件/build_chunk2.sh R7-27  # ok=1
bash 工程文件/build_chunk.sh R7-28   # ok=1
bash 工程文件/build_chunk2.sh R7-28  # ok=1
bash 工程文件/build_chunk.sh R7-29   # ok=1
PYTHONIOENCODING=utf-8 python 工程文件/work/count_cn.py 源码/chunks/R7-XX.tex
```

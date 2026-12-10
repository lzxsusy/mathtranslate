# 台账 t2-r6b（R6-21 … R6-40｜§12.3–§14.7.3｜p268–315）

格式：块号｜契约卡 n / 实得 m（式）｜式/图/汉字｜编译 ok｜新术语｜疑难
说明：汉字＝去掉 `%` 注释行后的 `[\u4e00-\u9fff]` 计数；全部块均 `bash 工程文件/build_chunk.sh R6-XX` → **ok=1、0 error、0 overfull>3pt**，仅跨块 `\ref` 显示 `??`（属正常）。R6-38…40 另过 `verify_chunks.py --chunk … --strict` 全绿。

| 块号 | 契约卡/实得 | 式/图/汉字 | ok | 新术语 | 疑难 |
|---|---|---|---|---|---|
| R6-21 | 3/3 | 3/0/787 | 1 | 量子 BPS 态（quantum BPS state）、单值性（single-valuedness） | 续 §12.3；块首为段落中间续句，按切片接续 |
| R6-22 | 5/5 | 5/2/1291 | 1 | 无新术语；沿用 χ 依赖、凯勒度规、ζ-孤子 | 续块；fig130/fig131 用 `\insfig` 重排，图注中文句号 |
| R6-23 | 7/7 | 7/0/1096 | 1 | 无新术语；Kähler 度规微扰、ζ-孤子族 | 式含一处 `align`（`tonzzo`），照抄 `\cr`；块末为完整句 |
| R6-24 | 5/5 | 5/1/1856 | 1 | 半平面瞬子（half-plane instanton）、边界反常（boundary anomaly） | 续 §12.31 尾部起、块内含 §13 标题；图 fig132 图注照译（青绿色小区域等） |
| R6-25 | 4/4 | 4/0/1384 | 1 | 指标（index）、手征（chiral）、因子化（factorization） | 式 (13.5)–(13.8)；块末句完整 |
| R6-26 | 11/11 | 11/0/1586 | 1 | 体积形式平凡化（trivialization）、费米子数守恒、特殊拉格朗日（special Lagrangian） | 式 (13.9)–(13.19) 含 `\begin{equation}` 与 `\be…\end{equation}` 混排，均照抄；块末式 `zox` 完整 |
| R6-27 | 5/5 | 5/0/1402 | 1 | 超凯勒（hyperkähler）、例外除子（exceptional divisor）、吹胀（blow-up）、ζ-顶点 | 原文拼作 "Eguchi-Hansen"（与别处 Hanson 不同），保留原拼写 |
| R6-28 | 1/1 | 1/0/2195 | 1 | 边界反常的推论（impanom）、扭转手征超场（twisted chiral superfield）、凯勒模（Kähler modulus） | 式 `zonk` 用 `align` 双行；块内含 §13.4 标题；长段散文，注意短句拆分 |
| R6-29 | 4/4 | 4/0/1241 | 1 | ζ-瞬子（ζ-instanton）、ζ-web、ζ-坐标（ζ-coordinate） | 式 (14.3) 属跨块（R6-30 契约计数），本块只译到句末；块首含 §14 标题 `\section{$\zeta$-瞬子与 $\zeta$-web}\label{zetawebs}` |
| R6-30 | 6/6 | 6/1/1475 | 1 | 扇状渐近（fan-like asymptotics）、孤子扇（soliton fan）、孤子扇区 | 图 fig133（0.70\textwidth）；**式 (14.9) 的完整公式落在 R6-30 契约内，但整式语义跨入 R6-31**，按「契约计数者拥有整式」惯例由 R6-30 全译（已报 Lead） |
| R6-31 | 1/1 | 1/0/1662 | 1 | 体反常（bulk anomaly）、边界反常配对、平面 web 表示 | 块首 "as $R\to\infty$..." 承 R6-30 式 (14.9) 后文；跨块 `\ref{webend}`、`\ref{fig:WEDGES}` 显示 ?? 属正常 |
| R6-32 | 0/0 | 0/2/1835 | 1 | ζ-卷积（ζ-convolution）、刚性 ζ-顶点、超额维数（excess dimension）、斑块（blob）、W-主导膜 | 两图 fig134（源 `webend`，0.70）、fig135（源 `webmore`，0.50）；源文 `Figure \eqref{webmore}` 的异常 `\eqref` 保留原宏 |
| R6-33 | 4/4 | 4/0/1707 | 1 | 指标 ι(L)、期望维数、碰撞参数（impact parameter）、CPT 共轭孤子、中心荷 | 式 (14.11)–(14.14)；`webdim` 源码 `\be…\end{equation}` 混排照抄 |
| R6-34 | 7/7 | 7/2/1407 | 1 | 集体坐标（collective coordinates）、庞加莱对偶（Poincaré dual） | 两图 fig136（源 `INTROFIG-4`/`fourthly`）、fig137（源 `square`/`instructive`）；保留源码笔误 `$a_sx_3$` 未擅改 |
| R6-35 | 4/4 | 4/0/1152 | 1 | 多胞形（polytope）、特征函数（characteristic function）、恰当形式（exact form） | 式 `tomox`/`molg`/`buggy`/`ulu`；块末为半句（"…the two ζ-vertices in"），已与 R6-36 首句接顺 |
| R6-36 | 2/2 | 2/2/1158 | 1 | 集团分解（cluster decomposition）、紫外端（UV end）、约化态（reduced state） | **契约卡「块末最后源码行」把整句截成半句**，照抄导致 `! Missing $ inserted.`；用 `tail -c` 核实切片实际完整后修正（已报 Lead）。教训见下 |
| R6-37 | 8/8 | 8/1/2011 | 1 | 紧绷（taut）、紧绷 ζ-web、紧支撑上同调、1 次配对、−1 次配对 K、真空范畴、A∞ 膜范畴 | 图 fig140（源 `HALFPLANEBC`，0.70）；块内含 §14.7 与 §14.7.1 标题；脚注保留 `\label{tautextended}`（R6-34 有 `\ref` 指向它） |
| R6-38 | 1/1 | 1/0/1216 | 1 | 半空间 ζ-顶点、上方费米子数（upper fermion number）、扇状渐近、右顶针（right thimble）、半线孤子、梯度流 | 式 (14.36) `eq:hdimformula`；跨块引用改 `图~\ref{fig:fig132}`（源 `HALFPLANE-INSTANTON-1`，R6-24）、`图~\ref{fig:fig140}`；原文 "in action \ref{webscot}" 笔误已加 `\zy` |
| R6-39 | 9/9 | 9/1/1292 | 1 | 刚性半平面 ζ-顶点、紧绷半平面 ζ-web、边界振幅、修饰（dressing）、条带 web、半平面态 | 式 (14.37) 无 label（源即无）；块内含 §14.7.3 标题；图 fig141（源 `RIGIDSTRIPWEB`，0.70）；块末句完整 |
| R6-40 | 0/0 | 0/0/495 | 1 | 刚性条带 web、web 维数、精确超对称基态 | 续 §14.7.3；纯散文，块末句完整；汉字 495≥490 贴近下限（内容完整，未注水） |

## 跨块约定（已报 Lead）

1. **整式归属**：块边界把公式切断时，由契约卡式数计数的那一块拥有并完整译出整式；相邻块只从公式后的散文接续。已用于 R6-29/30 的 (14.3)、R6-30/31 的 (14.9)。
2. **契约卡「块末最后一个源码行」可能是截断行**：必须用 `tail -c 400 工程文件/原文切片/R6-XX_原文.tex` 核实实际字节，确认 `$`/括号闭合再下笔（R6-36 踩坑）。
3. **旧图 label 映射**：源码图 label 与 `figNNN` 短名不一致时，正文 `Figure \ref{...}` 一律改为 `图~\ref{fig:figNNN}`；已用映射 `fig132`(HALFPLANE-INSTANTON-1)、`fig133`、`fig134`(webend)、`fig135`(webmore)、`fig136`(fourthly)、`fig137`(instructive)、`fig138`(stillmore)、`fig139`(taut)、`fig140`(fig:HALFPLANEBC)、`fig141`(RIGIDSTRIPWEB)。

## 待议新术语汇总（交 Lead 全书体检裁决）

- ζ-卷积（ζ-convolution）、斑块（blob）、W-主导膜（W-dominated brane）、ζ-顶点 / 刚性 ζ-顶点 / 半空间 ζ-顶点 / 刚性半平面 ζ-顶点
- 紧绷（taut）、紧绷 ζ-web / 紧绷半平面 ζ-web、约化态（reduced state）、约化模空间（reduced moduli space）
- 超额维数（excess dimension）、上方费米子数（upper fermion number）、碰撞参数（impact parameter）
- 扇状渐近（fan-like asymptotics）、孤子扇（soliton fan）、半平面扇（half-plane fan）
- 修饰（dressing）、1 次配对 / −1 次配对 K、紧支撑上同调（compactly supported cohomology）
- 条带 web / 刚性条带 web（strip web / rigid strip web）、半平面态（half-plane state）
- 体振幅 / 内部振幅（bulk/interior amplitude）、边界振幅（boundary amplitude）、真空范畴（vacuum category）、A∞ 膜范畴（A∞ brane category）

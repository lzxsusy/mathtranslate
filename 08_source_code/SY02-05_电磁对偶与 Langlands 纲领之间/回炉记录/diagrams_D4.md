# diagrams_D4.md — SY02-05 回炉机械组 D4 台账（ch11–ch13）

角色：机械组 D4（`diag-4`）。范围：只改 `回炉工程\源码\chapters\ch11.tex`、`ch12.tex`、`ch13.tex`。
本台账页码凡称“原 PDF 页”均为**实际物理页**（对作者 2021 PDF 直接 `pdftoppm -f N` / `pdftotext -f N` 得到的页序号），不是印刷页脚数字；章起页按 lead 校正后的物理页：ch11 179–206，ch12 207–221，ch13 222–241。“成品页”指私有编译区最终 `main.pdf` 的 PDF 页序号。

## 0. 结论摘要

| 项目 | ch11 | ch12 | ch13 | 合计 |
|---|---:|---:|---:|---:|
| 原 `array` 总数 | 25 | 15 | 5 | 45 |
| 保留的普通等式对齐 array | 0 | 1（12.3） | 0 | 1 |
| 由 array 改写为 TikZ 的对象 | 25（tikzcd 23 + tikzpicture 2） | 14（tikzcd 14） | 5（tikzcd 5） | 44（tikzcd 42 + tikzpicture 2） |
| 其他由位图改为 TikZ | 0（另修复截断插画 Figure 11.5：+1 tikzpicture，见 §5） | 1（diageq 12.18 弦图→tikzpicture） | 0 | 1（必改弦图）+1（额外修复插画） |
| 最终 `tikzcd` 环境数 | 23 | 14 | 5 | 42 |
| 最终 `tikzpicture` 环境数 | 3 | 1 | 0 | 4 |
| 最终 `array` 环境数 | 0 | 1 | 0 | 1 |
| 最终 `\diageq` / `\diagram` | 2 / 0 | 0 / 0 | 0 / 0 | 2 / 0 |
| 最终 `\includegraphics`（不含 `\diageq` 宏内部） | 4 | 1 | 2 | 7 |

**已重绘对象数（最终写入的 TikZ 环境）＝46**：42 个 `tikzcd` + 4 个 `tikzpicture`。分解为：44 个来自 45 个 array 中的 44 个（另一个 array 12.3 保留）；1 个来自 `\diageq{12.18}`（p209_d4 弦图）；1 个为额外修复的 Figure 11.5 截断位图（非交换图，本可保留，见 §5）。
**仍残留的位图对象共 9 个**（`\diageq` 2 个 = p182_d1、p183_d1；`\includegraphics` 7 个 = figure11-1～11-4、table12-1、p238_d1、p238_d2）。逐个的“非图/非交换图/普通表”理由见 §6，分配章内**没有任何交换图/箭头图/弦图仍用位图**。

**私有编译（最终）**：`cd 回炉工程\回炉记录\build_D4`，执行规程指定命令
`latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex`
→ **退出码 0**（`EXIT=0`），最终 `main.pdf` **318 页**，`Overfull \hbox` **2 条**（全在 `appendix_notes.tex` 行 313–314、381–382，属附录、非 D4 所改三章；D4 三章贡献 **0 条**）。另：`Underfull \hbox` 10 条（非本次图表引入的硬错误），`Missing character` 0，`Undefined control sequence` 0，未定义引用/文献 0。日志与成品在 `回炉工程\回炉记录\build_D4\main.log`、`main.pdf`、`build_final_stdout.txt`。

**回写共享源码的最终 SHA-256**（只写了这三个文件）：
- `ch11.tex` `04B5379A8097A7DD3AC9BBE62297BFC0861716E15FEE2BF7737BC7876F7664FB`
- `ch12.tex` `CE57E2D6F646B852ED4F990E529807B8632C3716FC358CD07E6435ADE7C74829`
- `ch13.tex` `EBA049669BB41A67D03A7F850E1E35E66426DF854B88EEB21703F8FCB2879F57`

> **并发合并说明**：开工快照里的 ch13.tex 在 D4 工作期间被审读组并发修订（新增/校改多处正文、2 个 `reforgenote`、并把 (13.111) 左下角的 `\Rep(T)` 校正为 `\Rep(T^\vee)`）。回写前 D4 重新取最新共享 ch13 作为底稿（备份在 `build_D4\incoming\ch13.tex`），只把 5 个 array 替换成 TikZ；审读组的全部改动保留（包括 (13.111) 图中的 `\Rep(T^\vee)`）。最终共享 ch13 与私有成品一致，审读修订未丢失。ch11、ch12 回写前确认仍为基线原文。未改 preamble、main、其他章、任何图片资产。

## 1. 判定原则与核对方法

- 逐页看原 PDF 渲染页（`build_D4\origpages\p-179.png`…`p-241.png`，130 dpi），复杂之处另以 300 dpi 裁图逐像素核对（`build_D4\orig_hr\`），并与旧 `figures\inline\pNNN_dK.png` 对照；`pdftotext -layout` 用来定位式号/原页。
- `array` 中出现“对象 + 箭头/态射”，或自环、弯箭头、单箭头关系者，一律按交换图/箭头关系图重绘为 `tikzcd`；tikzcd 无法自然表达的环、U 形钩箭头、弦图、彩色示意画用 `tikzpicture`。普通矩阵或纯等式对齐保留。
- **旧 `array` 有不少并不忠于原文**（漏节点、把边标签误当对象、箭头指向错、画法简化、颜色/虚线/双箭头丢失）。按规程“回看原文、核对对象方向标签”以原 PDF 为准重绘；所有这类纠正逐条列在 §2–§4，并在 §7 汇总提请 lead/审读组知悉。未凭空添加原文没有的对象；线条/颜色/节点位置按原图目测或用原图裁件像素定位（figure11.5、12.18、p183/p184 彩图）。
- 式号一律保留原 `\tag{...}`；未改公式编号/章节次序/正文文字。唯一一处正文层面的移动：旧 array 把译者说明“（指定点处的纤维为环面 T）”塞成图示第三行；重绘 (11.129) 后该括号按原文的散文位置移到公式后独立成段（字句未改，原 `[Tutor Note: ...]` 注释完整保留）。

## 2. ch11.tex（原 PDF 物理页 179–206）

| # | 式号/对象 | 原PDF页 | 旧形式 | 新形式（最终源码行） | 核对说明/理由 |
|---:|---|---:|---|---|---|
| 1 | (11.1) | 179 | `array{ccc}`：`X/K` 与 `K\backslash G/K` 同行，中间用 `\circlearrowleft` 字符充自环，下行 `\searrow\swarrow` 汇到 `pt/K` | `tikzcd` L17：`X/K \arrow[loop right] \arrow[dr]`，`K\backslash G/K \arrow[dl]`，底行 `pt/K` | 群胚作用图；自环改为真正环箭头，方向向下汇聚。 |
| 2 | (11.2) | 179 | `array{ccc}` 菱形三节点 | `tikzcd` L24：`Hecke` 在顶，两箭头分别 `dl/dr` 到两个 `X/K` | Hecke 对应；方向与旧稿同，已矢量。 |
| 3 | (11.4) | 179 | `array{ccc}` 同上，顶 `\operatorname{Hecke}_x`，底 `\Bun_G(C)` | `tikzcd` L45 | 同上；两箭头向左右 Bun。 |
| 4 | (11.15) | 180 | `array{ccccc}` 五列“菱形”：顶 `Hecke_x`，中层两个 `\Bun_G`，底层另设 `\Gr` 节点，箭头从 Bun 转向 Gr | `tikzcd` L85：三节点，顶 `\operatorname{Hecke}_x`，两箭头 `dl/dr` 到两个 `\Bun_G`，**两条箭头各标 `\mathrm{Gr}`** | **旧稿误**：原图只有三节点；两个 `Gr` 是箭头上的标签（左箭头标签在下、右箭头标签在上），不是底层对象。已按原图改正，不保留虚构的底层 `\Gr` 与箭头。 |
| 5 | (11.16) | 181 | `array{ccc}`：顶 `O`→两个 `\Bun_G` | `tikzcd` L94：顶 `\mathcal{O}`，两箭头到两个 `\Bun_G` | 结构方向同原图；轨道字母原图为花体 O，旧稿排成普通斜体 O，重绘取 `\mathcal O` 以合原符号。 |
| 6 | (11.17) | 181 | `array{ccccc}` 五列菱形：顶 `Hecke_x^k`，底另设 `\Gr_k^n` 节点，箭头是 Bun→Gr | `tikzcd` L104：三节点，顶 `\operatorname{Hecke}_x^{k}`，两箭头到两个 `\Bun_n(C)`，**两条箭头各标 `\Gr_k^n`** | **旧稿误**：原 p181 只有三节点；两个 `\Gr_k^n` 是边标签（左在下、右在上）。已改正，去掉虚构的底层 Gr 节点。 |
| 7 | 无编号（接在 (11.37) 后；“题外话 5”） | 原图分两处：p183 下部＋p184 下部 | `equation*` 内 `array{ccc}`，以 `\overset{f_1}{\bullet}`、`\simeq` 排成三行“f1 点 ≃ f2 点／≃／f2 点 f1 点” | `equation*` 内 `tikzpicture` L205–229：两行彩色示意画（见下） | **旧稿误/不成图**：原图不是三点阵，而是两张连续示意图。第一行（p183 下）：灰矩形中分 `f1|f2` ≃ 粉红区域（`red!30`，即原图 RGB 255,178,178）内含两个灰圆盘 `f1`,`f2`；第二行（p184 Figure 11.1 下方）：≃ 粉红区域灰圆盘 `f2`,`f1` ≃ 灰矩形中分 `f2|f1`。颜色、灰底（black!15≈RGB217）按原裁件采样；补回了旧稿完全缺失的 p184 下半行。属于 array 位置的忠实还原。 |
| 8 | (11.77) | 189 | `array{ccc}` 单列竖排 `\Gr_{G,C^n}`、`\downarrow`、`C^n` | `tikzcd` L479：`\Gr_{G,C^{n}} \arrow[d]` 下行 `C^{n}` | 竖直丛映射箭头图，改真正向下箭头。 |
| 9 | (11.78) | 190 | 同类单列 `array{ccc}` | `tikzcd` L486：`\Gr_{G,C} \arrow[d]` / `C` | 同上。 |
| 10 | (11.79) | 190 | 同类 | `tikzcd` L495：`\Gr_{G,C^{2}} \arrow[d]` / `C^{2}` | 同上。 |
| 11 | (11.103) | 193 | `array{ccc}`：顶 `\Gr_B`→`\Gr_G,\Gr_T` | `tikzcd` L628 同对象同方向 | 交换三角/抛物限制图，矢量化。 |
| 12 | (11.105) | 193 | `array{ccc}`：顶中 `\sph`，两箭头 `\swarrow/\searrow` 到 `\Rep(T^\vee)`（左）与 `\Vect_k`（右），再横箭头 `\Rep(T^\vee)\xrightarrow{Forget}\Vect_k` | `tikzcd` L642：上排 `\sph \arrow[rr]`→`\Rep(T^\vee)`；`\sph\arrow[dr]`→底中 `\Vect_k`；`\Rep(T^\vee)\arrow[dl,"Forget"]`→`\Vect_k` | **旧稿布局/箭头关系误**：原 p193 是一个三角：上边 `\sph→\Rep(T^\vee)` 无标签；左斜边 `\sph→\Vect_k`；右斜边 `\Rep(T^\vee)→\Vect_k` 旁标 `Forget`。旧稿把 Sph 放顶端中央、Forget 放错成底边。已按原图改正。 |
| 13 | (11.110) | 194 | `array{ccc}`：顶 `pt/B`→`pt/G`、`pt/T` | `tikzcd` L686 | 对应图，矢量化。 |
| 14 | (11.112) | 194 | `array{ccc}` 2×2 小方块：`pt/N→pt/B`，下行 `pt→pt/T` | `tikzcd` L697（`column sep=1.6cm`）**六节点**：顶 `pt/N`；第二行 `pt/B`（左）、`pt`（右）；底行 `pt/G`（左）、`pt/T`（中偏右）。箭头：pt/N→pt/B、pt/N→pt、pt/B→pt/G、pt/B→pt/T、pt→pt/T | **旧稿严重漏项**：原 p194 的纤维积图为六节点五箭头（不是 2×2 方块）。已按原图恢复全部对象/方向。 |
| 15 | (11.116) | 195 | `array{ccc}` 2×2 方块：顶 `B\backslash G/B`→右侧 `pt/B`；左列 `B\backslash G/B→pt/B`，底 `pt/B→pt/G` | `tikzcd` L729 **六节点**：顶 `B\backslash G/B`；第二行两个 `pt/B`；底行 `pt/T`、`pt/G`、`pt/T`。六箭头：顶到两 pt/B；左 pt/B→pt/T 与 pt/G；右 pt/B→pt/G 与 pt/T | **旧稿严重漏项/位置错**：原 p195 为六节点六箭头图，旧稿只留四节点方块并错置。已恢复原图。 |
| 16 | (11.117) | 195 | `array{ccc}`：顶 `\Gr_B`，第二行 `p\swarrow` 与 `\searrow q`，底 `\Gr_G`、`\Gr_T\simeq\Lambda` | `tikzcd` L749：`\Gr_B\arrow[dl,"p"]\arrow[dr,"q"]`，底左右 `\Gr_G`、`\Gr_T\simeq\Lambda` | 两箭头带真实标签 p,q（左 p 在下、右 q 在上，与原图一致）。 |
| 17 | (11.122) | 196 | `array{ccc}` 2×2：上 `pt/N→pt/B`，左列 `pt/N↓pt`，底 `pt→pt/T`（对象位置错） | `tikzcd` L787：上排 `pt/N \arrow[r] \arrow[d]`→`pt`；下排 `pt/B \arrow[r]`→`pt/T`，右列 `pt\arrow[d]` | **旧稿方向/对象错**：原 p196 是 `pt/N→pt` 在上、`pt/B→pt/T` 在下，两竖箭头向下。已按原图完全改正。 |
| 18 | (11.127) | 198 | `array{ccc}`：顶 `SL_2(\R)/(\pm1)`→`SL_2\R/SO_2`、`SL_2\R/N` | `tikzcd` L869 同对象同方向 | 极限圆对应，矢量化。 |
| 19 | (11.129) | 199 | `array{c}` 单列：`SL_2(\R)/N\simeq\R^2\setminus\{0\}`，`\Big\downarrow\;T`，`\R\PP^1=SL_2(\R)/B`，末行把译者注排放为数组行 | `tikzcd[row sep=0.8cm]` L888–891：上节点→下节点，向下箭头标签 `T` 在右；图后独立段落“（指定点处的纤维为环面 $T$）”（原文为散文说明） | 竖直映射图；旧稿用字符 ↓ 和 `\Big` 拼图，现为真箭头。译者括号移出图外，字句未改，`[Tutor Note: ...]` 保留。 |
| 20 | (11.140) | 201 | `array{ccc}`：顶 `Hecke_x`→两 `\Bun_G` | `tikzcd` L1014 | 积分变换对应，矢量化。 |
| 21 | (11.144) | 202 | `array{ccc}` 简化三角：`⊗'\Rep→\Shv(\Bun_G(C))` 顶边、`⊗'→∫_C\Rep` 斜边、`∫→\Shv` 上斜箭头；顶左还带下标 | `tikzcd[row sep=2.2cm,column sep=2.8cm]` L1047：左上 `\bigotimes'\Rep(G^\vee)`；右上 `\Shv` 带 `loop left` 与 `loop below` 两个自环箭头；`⊗'\Rep\arrow[dr]` 单头斜箭头到底部 `\int_C\Rep(G^\vee)` | **旧稿误**：原 p202 图只有一条节点间箭头（⊗'Rep 斜下到积分），Shv 上是左侧开口环＋下方 U 形环两个自环箭头，并没有 ∫→Shv 的直箭头，也没有 ⊗→Shv 的直箭头。原图左上无下标、右上只写 Shv，故重绘按原图；`\Shv` 用源宏。 |
| 22 | (11.150) | 203 | `array{ccc}` 与上同一简化三角；顶左带 `x\in C` 下标 | `tikzcd[row sep=2.2cm,column sep=2.8cm]` L1073：左上 `\bigotimes'\Rep(G^\vee)`；右上 `\Shv(\Bun_G(C))` 带左环＋下 U 环；斜向下箭头 `\arrow[dr,two heads]` 到底 `\QC(\Loc_{G^\vee}(C))` | **旧稿误**：原 p203 与 (11.144) 同型（一条斜箭头＋Shv 上两自环），且斜箭头端点为**双箭头头**（300 dpi 放大确认两枚人字，不是印刷毛边）。已用 `two heads` 实现。 |
| 23 | (11.156) | 204 | `array{ccc}`：顶 `\Loc_{P^\vee}`→两 `\Loc_{G^\vee}` | `tikzcd` L1147 同 | 抛物诱导对应，矢量化。 |
| 24 | (11.157) | 205 | `array{ccc}`：顶 `\Bun_P`→`\Bun_G`、`\Bun_L` | `tikzcd` L1156 同 | 尖点抛物限制，矢量化。 |
| 25 | (11.171) | 206 | `array{ccc}` 上 `Shv(Bun_G)→QC(Loc)`、中排两个 `\uparrow`、下 `Sph→Rep` | `tikzpicture` L1229–1239：四节点两行 + 上下两枚 `\simeq` 关系号 + 左右两枚向上 U 形弯钩箭头（自下节点上方绕下再上扬入上节点下方） | 原 p206 的“相容作用”方块：两条上行箭头不是直竖线而是开口向上的 U 型弯箭；用 `tikzpicture` 保留外形。旧代码底行第二枚 `\simeq` 在 `Rep` 右侧，重绘放在 Sph 与 Rep 之间（与原图一致）。 |

### ch11 其余图片命令（逐个检查）

| 对象 | 原PDF页 | 源码位置/旧形式 | 处置 | 核对理由 |
|---|---:|---|---|---|
| (11.25) `\diageq{11.25}{0.14\textwidth}{p182_d1.png}` | 182 | ch11 L144；灰度圆柱面上嵌一个小球（有阴影的二维曲面示意） | **保留原 `\diageq` 位图**（retained non-diagram） | 原 p182 在“插入 O 于某点 x、某时刻 t”后的示意图，是圆柱/球面的物理图景插画；没有任何箭头、对象-态射边、弦线标记或配边态射，不属交换/箭头/弦图。旧 PNG 与原文一致。 |
| (11.33) `\diageq{11.33}{0.16\textwidth}{p183_d1.png}` | 183 | ch11 L176；大圆盘内有若干小圆盘与省略点的灰度插画 | **保留原 `\diageq` 位图**（retained non-diagram） | 小 2-圆盘 operad 构型 Conf_k(D) 的普通示意画（非箭头图）；旧 PNG 与原 p183 相同。 |
| Figure 11.1 `figure11-1.png` | 184 | ch11 L191–196 figure env，宽0.42\textwidth | **保留位图**（retained non-diagram） | 圆盘嵌套复合示意画（2重与3重复合成5重），不是交换图；旧 PNG 与原图一致。 |
| Figure 11.2 `figure11-2.png` | 188 | ch11 L413–418，宽0.5\textwidth | **保留位图**（retained non-diagram） | Bun_{GL2}(P1) 中各 stratum 的嵌套椭圆示意（含 O⊕O 等标记），是分层/轨道包络图，无箭头/态射；按规程可保留。旧 PNG 完整。 |
| Figure 11.3 `figure11-3.png` | 198 | ch11 L845–848，宽0.42\textwidth | **保留位图**（retained non-diagram） | Poincaré 圆盘几何插画（边界、水平线、极限圆），非交换图。与原文一致。 |
| Figure 11.4 `figure11-4.png` | 199 | ch11 L879–882，宽0.42\textwidth | **保留位图**（retained non-diagram） | 双曲面/光锥几何示意；非交换图。与原文一致。 |
| Figure 11.5（旧 `figure11-5.png`） | 200 | ch11 原 L909 `\includegraphics[width=0.5\textwidth]{figure11-5.png}`；新 L911 `tikzpicture` | **额外改写为矢量图**（原因：旧位图被截断，属资产缺陷修复；不是交换图必须改） | 旧 `figures\figure11-5.png` 仅 1718×288 px，最底一行仍有非白像素，缺原图下半部（底行红/绿/黑顶点、水平底边、两点列省略号）；`_prev.png` 同样缺。原 p200 是 3-正则树公寓示意（非交换图）：顶三黑点、第二行六色点、底行红绿黑三点，竖线/横线/三条斜线/底横线、黑红绿三色顶点、五处三点省略号。以 300 dpi 原页裁件量取坐标（`orig_hr\crop_p200_fig115.png` 854×323 px）按 0.00847 cm/px 重绘，保留 figure 环境/caption/label，旧 PNG 未删。 |

## 3. ch12.tex（原 PDF 物理页 207–221）

| # | 式号/对象 | 原PDF页 | 旧形式 | 新形式（最终源码行） | 核对说明/理由 |
|---:|---|---:|---|---|---|
| 1 | (12.3) | 208 | `array{rcl}` 三行：`Z(\varnothing)&=&\C`、`Z(\bullet^+)&=&V`、`Z(\bullet^-)&=&V^\vee` | **原样保留 array**（ch12 L65–69） | 纯等式对齐（对象取值列表），没有对象间箭头/态射，不是交换图；按规程保留原貌。 |
| 2 | (12.9) | 209 | `array{ccc}` 三角：顶 `V\otimes V^\vee`，底 `\C\xrightarrow{\dim(V)}\C`，左右斜箭头标 `\mathrm{coev}`、`\mathrm{ev}` | `tikzcd` L93：上排 `1\arrow[r]`→`V\otimes V^\vee\arrow[r]`→`1`；从首个 `1` 另有 `\arrow[rr,bend right,"\dim(V)"']` 下弯长箭头到最右 `1` | **旧稿不忠于原图**：原 p209 (12.9) 是链 `1→V⊗V∨→1`，底下一根下弯长箭头标 `dim(V)`；旧稿把端点写成 `\C`、把底弧拉直成横向箭头并添加 coev/ev 边标签。重绘按原图（端点 `1`、底弧 `dim(V)`）。若审读组希望保留旧稿显式的 coev/ev 解释标签，可再议；本次以原 PDF 为准。 |
| 12.18 | (12.18) `\diageq{12.18}{0.30\textwidth}{p209_d4.png}` | 209 | 源码 ch12 原 L134 一行 `\diageq`；PNG 为 Mark of Zorro 弦图：左半 zig-zag 带五个标记点，`=`，右半一段有两个端点的直线 | 改为 `\begin{equation}\tag{12.18}`＋`tikzpicture` L133–153：粗 0.55pt 的线/平滑 Bézier 曲线；左：上横线带黑点↘右弯曲线到 `V^\vee` 中点↘左弯曲线到底点，再下横线；右：`=` 与短横线两端点；共 7 个黑点（旧 PNG 位点），端点/拐点标签 `V,V,V^\vee,V,V` 与右侧横线两端的 `V,V`；坐标按旧裁件 1245×536 px 取 x=0.0052 cm/px | **规程明列“弦图必须改为 tikzpicture 矢量源码”**。旧 PNG 经逐像素对照与原 p209 相符，重绘保留线的走向、端点/中间标记点、所有 V/V∨ 标签位置与等号。旧 PNG 资产保留未删。 |
| 3 | (12.26) | 210 | `array{ccc}` 2×2 方块：上 `V⊗V^*\xrightarrow{ev}\C`，下 `\C\xrightarrow{id}\End(V)`，左竖 `\uparrow^{\sum_i e_i\otimes e^i}`（C→V⊗V^*），右竖 `\uparrow^{\operatorname{Tr}}`（End(V)→C），无颜色无长弧 | `tikzcd[row sep=1.75cm,column sep=2.1cm]` L201–204（2×3）：顶中 `V\otimes V^*`→顶右 `\C` 标 ev；底左 `\C`→底中 `\End(V)` 标 id；`\End(V)\arrow[u,double]` 双线向上到 `V⊗V^*`；红色斜箭头 `\C\arrow[ur,red]`→V⊗V^* 标红 `\sum_i e_i\otimes e^i`；红色斜箭头 `\End(V)\arrow[ur,red]`→顶右 C 标红 `\operatorname{Tr}`；黑色底部长弧 `\C` 绕到顶右 C（`bend right=55`）标 `\operatorname{Tr}(\mathrm{id})=\dim(V)` | **旧稿严重简化和错标**：原 p210 是完整交换示意图，含两条红色“非平凡映射”（Σ 与 Tr），而旧稿把 Σ/Tr 错放在两条竖直黑箭头上；原图中央是双线向上箭头（同构 End≅V⊗V*），另有从底左 C 绕过底部到顶右 C 的长弧标 Tr(id)=dim(V)。重绘恢复红黑配色、双线箭头、两斜箭头、底弧；经放大检查无标签碰撞。 |
| 4 | (12.31) | 211 | `array{ccc}`：A→HH_*(A) 标 τ；A 斜向 M 标 τ′；HH_*(A) 向下 `\downarrow` 到 M（实线） | `tikzcd` L247：`A\arrow[r,"\tau"]\arrow[dr,"\tau'"]`；`\HH_*(A)\arrow[d,dashed]`；底右 `M` | 原 p211 HH_*(A)→M 的箭头是**虚线**，旧稿丢掉虚线。已补 `dashed`，τ/τ′ 位置保持。 |
| 5 | (12.35) | 212 | `array{ccc}` 错位三角：上 `A⊗A^{op}-mod\xrightarrow{\simeq}\End(A-mod)`；对角 `Tr`；右竖 `\downarrow ev` 到 `1` | `tikzcd` L289：左节点 `A\otimes A^{\mathrm{op}}\text{-}\mathrm{mod}`；顶 `\arrow[r,"ev"]` 到右上 `1`；`\arrow[d,"\simeq"]` 到左下 `\End(A-\mathrm{mod})`；`\End(...)\arrow[ur,"\operatorname{Tr}"]` 到右上 `1` | **旧稿对象/箭头错配**：原 p212 顶部是 `A⊗A^{op}-mod --ev--> 1`，左边竖直向下是等价 `\simeq` 到 End(A-mod)，End 再沿斜向上箭头 `Tr` 到 1。旧稿把 ≃ 横放、ev 竖放、Tr 斜边方向对象也改了。按原图改正，标签在内侧。 |
| 6 | (12.47) | 213 | `array{ccc}` 三角：上 `\Bord_n\xrightarrow{Z}\cC`；左下斜 `\searrow场` 到底 `Corr`；右上斜 `\nearrow线性化`；箭头实际为 Bord→C 顶边、Bord→Corr、Corr→C | `tikzcd` L367：上排 `\Bord_n\arrow[r,"\text{场}"]`→`\mathrm{Corr}\arrow[r,"\text{线性化}"]`→`\cC`；另 `\Bord_n` 下弯长箭头到 `\cC` 标 `Z` | **旧稿误**：原 p213 是链 `Bord_n --fields→ Corr --linearize→ C`，底下一根大弧标 `Z`，不是三角。重绘恢复原布局；保留旧译的标签文字“场”“线性化”。 |
| 7 | (12.48) | 214 | `array{ccc}` 菱形：顶 `Z`→`X,Y` | `tikzcd` L384 | 对应范畴态射定义，矢量化。 |
| 8 | (12.49) 左 | 214 | `array{ccc}` 左三角：顶 X，左下→pt，右下→X×X 标 Δ | `tikzcd` L391 第一个：`X\arrow[dl]\arrow[dr,"\Delta"]`，底 `pt`、`X\times X` | 左半对偶数据；结构同原图，矢量。 |
| 9 | (12.49) 右 | 214 | 同式内第二个 `array{ccc}`：顶 X，左下→X×X 标 Δ，右下→pt | `tikzcd` L396 第二个：`X\arrow[dl,"\Delta"']\arrow[dr]`，底 `X\times X`、`pt`；两图间保留 `\qquad\qquad`，同属 (12.49) | 右半对偶数据；两三角并排、方向与 Δ 所在边均与原图一致，矢量。 |
| 10 | (12.50) | 214 | `array{ccc}` 2×2 小方块：顶 `X×_{X×X}X→X`，下行 `↓`，底 `X→X×X`（标 Δ） | `tikzcd` L405 **六节点**：顶 `X\times_{X\times X}X`；第二行左右两 `X`；底行 `pt`、`X\times X`、`pt`。六箭头：顶→两 X；左 X→pt 与带 Δ 到 X×X；右 X→带 Δ 到 X×X 与 pt | **旧稿严重漏项**：原 p214 为纤维积的六节点图（两条内侧箭头标 Δ、两条外侧到 pt）。已恢复全图。 |
| 11 | (12.60) | 215 | `array{ccc}`：顶 `Z\simeq X`→两 `X`，左斜标 id、右斜标 f | `tikzcd` L447：`Z\simeq X\arrow[dl,"\mathrm{id}"]\arrow[dr,"f"]`，底两 `X` | 旧稿标签用 `id\swarrow` 拼，重绘为真箭头标签；按原 p215 id 在左箭头内下侧、f 在右箭头内上侧，已调到与原图一致。 |
| 12 | (12.65) | 216 | `array{ccc}`：顶 Z，左箭头 p，右箭头 q，底 X,Y | `tikzcd` L484：`Z\arrow[dl,"p"]\arrow[dr,"q"]`，底 `X`、`Y` | 对应态射图；核对原 p216 两标签均在两箭头内侧（p 左下内侧、q 右上内侧），方向对象无误。 |
| 13 | (12.82) | 218 | `array{ccc}`：上 `{X(F_q)上的函数}→#→\R` 等；实际旧：左上函数集 `\xrightarrow{\#}\R`，下 `Shv∋E\xrightarrow{H_c^*}Vect∋V`，两竖 `\uparrow^{Tr(F)}` | `tikzcd` L585：上排 `\{X(\F_q)\text{ 上的函数}\}\arrow[r,"f"]`→`\#`；下排 `\Shv\ni\cE \arrow[r,"H_c^*"]`→`V\odot F`；两列 `\arrow[u,"\operatorname{Tr}(F)"]` 自下而上；标签在左 | **旧稿多处错/漏**：原 p218 上右边是 `#`（不是 R）、上横箭头标 `f`；下左是 `Shv∋E`（花体 E），下右是 `V\odot F`（不是 `\Vect∋V`）；左右两竖为向上箭头，标签 Tr(F) 在箭线左侧。重绘逐项改正；左上保留旧译中文函数说明的写法。 |
| 14 | (12.94) | 220 | `array{ccc}` 单行横排：`\mathcal{S}ph \xleftarrow{\operatorname{Tr}(F)} \sph` | `tikzcd` L669：上行 `\mathcal{S}\mathrm{ph}`，下行 `\sph`，`\sph\arrow[u,"\operatorname{Tr}(F)"]`（标签左） | 原 p220 是竖排：下为粗体 Sph、上为斜体 Sph，中间向上箭头，Tr(F) 在箭头左侧。旧稿横放且方向视觉相反；已改回竖直向上。 |
| 15 | (12.99) | 221 | `array{ccc}` 2行：上 `\mathcal{S}ph\xrightarrow{\sim}\lvert\Rep(G^\vee)\rvert=\mathcal{O}(G^\vee/G^\vee)`；下 `\sph\xrightarrow{\sim}\Rep(G^\vee)`；两竖 `\uparrow^{Tr(F)}`、`\uparrow^{Tr(F)=\dim}` | `tikzcd` L692：四节点两行，两横箭头标 `\sim`（源旧用 \sim）；底两节点各 `\arrow[u]` 标 `\operatorname{Tr}(F)` 与 `\operatorname{Tr}(F)=\dim`，标签在左；右上整体用花括号保护避免 tikzcd 把 `|` 误读 | 原 p221 结构同旧稿（方块的上下行、向上竖箭头、左侧标签）；旧稿仅用上标符号排竖箭头，重绘为真箭头并核对标签在左。右上分数/\mathcal O 用源写法。 |
| 表 12.1 | `table12-1.png`（非 array） | 216 | ch12 `table` 环境 L461–466 `\includegraphics[width=0.68\textwidth]{table12-1.png}`，caption“表 12.1 …原文表以图像保留” | **保留位图普通表**（retained ordinary table） | 原 p216 Table 12.1 是普通三行四列表（Category/Tr/dim=Tr(id) × Bord/Corr/C 三列），是表格不是交换图，按规程“普通表保留”登记。旧 PNG 与原表一致。 |

**关于“figure12-1”**：`ch12.tex` 无任何 `\begin{figure}`、无 `figure12-*` 引用；`源码\figures` 资产中也没有 figure12 文件；对原 PDF 全文检索 Figure 12.x 无匹配（原第 12 章只出现 Table 12.1）。故本范围不存在可改的 figure12-1；唯一位图是普通表 table12-1，已登记保留。旧稿正文 (12.4)/(12.6) 等用 `\smile/\frown/\bigcirc` 字符重排的配边符号属正文数学，不在 45 array/图片命令范围，本次未动。

## 4. ch13.tex（原 PDF 物理页 222–241；以并发修订后的最新底稿合并）

| # | 式号/对象 | 原PDF页 | 旧形式 | 新形式（最终源码行） | 核对说明/理由 |
|---:|---|---:|---|---|---|
| 1 | (13.18) | 224 | `array{ccc}` 两行：上 `\mathrm{Aut}_C`、空、`\cO(\Loc_{G^\vee}(C))`；下 `&\nwarrow\ \bigotimes'_{x\in C}\lvert\Rep\rvert\ \nearrow&`（两条斜箭头暗示 tensor 指向上左 Aut 与上右 O） | `tikzcd[row sep=2.0cm,column sep=3.2cm]` L115：左上 `\mathrm{Aut}_C` 带 `\arrow[loop right,dashed]`（右侧虚线椭圆环）与 `\arrow[loop below]`（正下方实线 U 形环，箭头回指 Aut）；右上 `\cO(\Loc_{G^\vee}(C))`；左下 `\bigotimes'_{x\in C}\lvert\Rep(G^\vee)\rvert \arrow[ur]` 单头斜箭头指向右上 O | **旧稿误**：原 p224 中 tensor 只有一条实线斜箭头到右上 O；Aut_C 上没有来自 tensor 的直箭头，而是右侧虚线自环和下方实线小环两个自环箭头。已按原图重画，虚线/实线区分保留。 |
| 2 | (13.30) | 227 | `array{ccc}` 同型简化：上 `\mathrm{Aut}_{C,S}` 与 `\cO(\Loc_{G^\vee}(C\setminus S))`；下 `&\nwarrow\ \bigotimes_{x\notin S}\lvert\Rep\rvert\ \nearrow&` | `tikzcd[row sep=2.0cm,column sep=3.2cm]` L216：`\mathrm{Aut}_{C,S}` 带 `loop right,dashed` 与 `loop below`；右上 `\cO(\Loc_{G^\vee}(C\setminus S))`；下 `\bigotimes_{x\notin S}\lvert\Rep(G^\vee)\rvert \arrow[ur,two heads]` | 同 (13.18) 修正自环/单箭头；另此式原 p227 斜箭头端点为**双箭头头**（300 dpi 放大见两枚平行人字），与 13.18/13.37 的单头不同，故用 `two heads`；未给 ∐ 加 prime（与源共享稿及原图同）。 |
| 3 | (13.36) | 228 | `array{c}` 单列三行文本，行间夹 `\uparrow` 字符：自守形式 ↑ 代数自守形式 ↑ 上同调自守形式 | `tikzcd` L261：三行 `\text{自守形式}`；`\text{代数自守形式}\arrow[u]`；`\text{上同调自守形式}\arrow[u]` | 三层包含关系的竖直箭头链；字符箭头换真 TikZ 向上箭头，文字与次序未改。 |
| 4 | (13.37) | 228 | `array{ccc}` 同简化：上 `\mathrm{Aut}^{\mathrm{alg}}_{F,S}` 与 `\cO(\{\Gal_F\to G^\vee\}/G^\vee)`；下 `&\nwarrow\ \bigotimes'_{\mathfrak p\notin S}\lvert\Rep\rvert\ \nearrow&` | `tikzcd[row sep=2.0cm,column sep=3.2cm]` L277：`\mathrm{Aut}^{\mathrm{alg}}_{F,S}` 带 `loop right,dashed` 与 `loop below`；右上 `\cO(\{\Gal_F\to G^\vee\}/G^\vee)`；下 `\bigotimes'_{\mathfrak p\notin S}\lvert\Rep(G^\vee)\rvert\arrow[ur]` 单头 | 同 (13.18) 修正；按原 p228 斜箭头为单头。保留源下标 `\mathfrak p\notin S` 及 prime。 |
| 5 | (13.111) | 240 | `array{ccc}` 两行三列：上 `\Lambda\text{-}\mathbf{mod}&\simeq&\QC(T^\vee)`；中左/右 `\downarrow`；下 `\Lambda\text{-}\mathbf{mod}\otimes\Rep(T)&\simeq&\QC(\Loc^{\mathrm{unram}}_{T^\vee}=T^\vee/T^\vee)` | `tikzcd[column sep=1.2cm]` L733–734：同样两行三列，把 `\simeq` 作中间列的普通关系符号（不是长箭头），第一列/第三列分别 `\arrow[d]` 向下；左下采用共享最新审读稿的 **`\Rep(T^\vee)`** | 原 p240 上下两行是独立 `\simeq` 关系号，两条竖箭头向下；tensor 积是普通 `\otimes` 不是交换箭头。旧稿结构已对，仅矢量重排。审读组并发把左下 `\Rep(T)` 校正为 `\Rep(T^\vee)`，D4 合并时保留该校正，未回退。 |

### ch13 位图命令逐个检查

| 对象 | 原PDF页 | 旧/新形式 | 处置与理由 |
|---|---:|---|---|
| (13.100) `p238_d1.png` | 238 | ch13 L655 `\includegraphics[width=0.10\textwidth]{p238_d1.png}`，与 `\quad=\quad`、`p238_d2.png` 同在 equation | **保留行内位图**（retained non-diagram）：左件是带虚线赤道的灰球 S² 手绘示意，普通拓扑插画。 |
| (13.100) `p238_d2.png` | 238 | 同行 `\includegraphics[width=0.22\textwidth]{p238_d2.png}`，右件为两个灰色半球，中间手写 `⊔_{S^1}` | **保留行内位图**（retained non-diagram）：表示 S² 由两个半球沿 S¹ 粘合；是曲面分解示意画，没有箭头/态射/弦线标记，不属交换/箭头/弦图。旧 PNG 资产与原 p238 相符；源码已有译者说明“原文此处为示意图…”，未改。 |

**关于“figure13 图”**：`ch13.tex` 无 `\begin{figure}`、无 `figure13-*` 引用；`源码\figures` 无 figure13 资产；原 PDF 全文检索无 Figure 13.x 图题。第 13 章 D4 分配章节内的位图命令仅 (13.100) 的两枚 `p238_d1/d2` 行内拓扑示意（`p238_d3/d4.png` 在资产中存在但未被章节引用，不在本次命令范围）。故其余数组中的环、箭头等已全部按 §4 表重绘。

## 5. 关于额外修复的 Figure 11.5（非交换图插画，透明计入）

- 旧 `源码\figures\figure11-5.png`：尺寸 1718×288；用 Pillow 检查最末行 y=287 仍有 43 个非白像素、x∈708..1076（右半斜线/顶点被硬切）；`figure11-5_prev.png` 亦截断。旧增量显示时该图只有上半部，底部红/绿/黑点、底横线与底部省略号缺失——属位图裁件缺陷。
- 原 p200 Figure 11.5 完整图（300 dpi 裁件 854×323 px）经像素分析得到：顶行黑点 (185,43),(362.5,43),(539.5,43)；第二行黑点 (67,161.5),(185,161.5),(244,161.5),(362.5,161.5)、红点 (421,161.5)、绿点 (539.5,161.5)；底行红点 (303,279.5)、绿点 (480,279.5)、黑点 (657,279.5)；竖线 x=185,362.5,539.5，第二行横线三段，斜线三条连向底行三点，底横线 y≈279.5 从 x=245 到716；上部三组及底左右两组三点省略号；原色为纯 red (255,0,0)、green (0,255,0)、black。
- 新 `tikzpicture`（ch11 L911–941，仍在原 `figure` 环境、caption“图 11.5…”和 `\label{fig:11-5}` 不动）按 0.00847 cm/px 坐标直接重绘全部顶点/线段/省略号。成品页 192 渲染确认完整闭合、颜色可辨、图题/编号正常。此项不属“交换图必须重绘”，是为修复截断位图额外做的矢量插画；若验收仅按“非图插画可保留位图”也可把此项视作可选改进，但旧位图确实不完整，故建议保留本次修复。

## 6. 保留未改的位图 / 普通矩阵与表一览（逐对象登记）

| 类别 | 对象 | 原PDF页 | 成品页 | 为什么不是本次必须重绘的交换/箭头/弦图 |
|---|---|---:|---:|---|
| `\diageq` 位图 | p182_d1.png（式11.25） | 182 | 176 | 圆柱面上插入小球的灰度物理图景示意，无箭头/态射/弦标记 |
| `\diageq` 位图 | p183_d1.png（式11.33） | 183 | 177 | 大圆盘内小圆盘构型的普通示意画（operad 构型空间） |
| figure 位图 | figure11-1.png | 184 | 177 | 圆盘嵌套复合示意画 |
| figure 位图 | figure11-2.png | 188 | 181 | Bun_{GL2}(P1) 分层嵌套椭圆示意（stratum 包络图），无箭头 |
| figure 位图 | figure11-3.png | 198 | 190 | Poincaré 圆盘几何图 |
| figure 位图 | figure11-4.png | 199 | 191 | 双曲面/光锥几何图 |
| 普通 table 位图 | table12-1.png（表12.1） | 216 | 207 | 普通三行四列的表（Category/Tr/dim 对 Bord/Corr/C），非图 |
| 行内位图 ×2 | p238_d1.png、p238_d2.png（式13.100） | 238 | 227 | 球面/两半球沿 S¹ 粘合的曲面拓扑示意，无箭头/弦/配边态射 |
| 保留 array | ch12 (12.3) 的 `array{rcl}` | 208 | 200 | 纯等式对齐 `Z(∅)=C, Z(•⁺)=V, Z(•⁻)=V∨`，非关系图 |

合计保留位图对象 **9** 个；保留普通 array **1** 个。所有旧 PNG 资产仍在 `源码\figures`、`figures\inline`，未删、未覆盖（仅未再被章节引用者如 figure11-5.png、p209_d4.png 成为留档旧件）。

## 7. 需 lead / 审读组知悉的纠正与未决事项

1. **重绘不是简单换排版**：旧 `array` 有 20 余处与原文对象/方向/标签/连线不一致（详见 §2–§4 各行加粗说明）。最需复核的是：
   - ch11：(11.15)(11.17) 原图只有三节点，`Gr`/`Gr_k^n` 是边标签，旧稿虚构底层节点；(11.105) 三角方向/标签全改；(11.112) 4→6 节点；(11.116) 4→6 节点；(11.122) 方块对象/方向纠正；(11.144)(11.150) 原图是“一条斜箭头＋Shv 上两自环”，且 11.150 斜箭头双头；(11.171) 上行 U 形钩箭头。
   - ch12：(12.9) 原图端点为 `1`、底线为标 dim(V) 的弯弧（旧稿 `\C` 与直箭头、coev/ev 标签是旧稿自加，重绘按原图未印这些边标签）；(12.26) 红箭头/双线箭头/底弧补全；(12.35)(12.47) 布局改正；(12.50) 4→6 节点；(12.82) 上下右端对象、箭头标签纠正；(12.94) 横向改纵向。
   - ch13：(13.18)(13.30)(13.37) 原图 tensor 只有一条斜箭头到右侧 O，左侧 Aut 上是虚线右环＋实线下方小环；13.30 斜箭头双头、13.18/13.37 单头（均经 300→放大复核）。
   这些均依据原 PDF 实际墨迹，不是为了“好看”擅改；若审读组认为旧稿某处是旧译有意改写而非误，请以原文为仲裁并告知，D4 可再调。
2. **涉及图中数学记号的按原文校正**：(11.16) 轨道 `O`→`\mathcal O`（原花体）；(11.144)/(11.150) 原图左上 `⊗'\Rep` 无 `x∈C` 下标，且 11.144 右上只写 `\Shv` 无参数→按原图，正文未动；(12.9) 端点 `\C`→`1`、去掉旧稿 coev/ev 边标签；(12.26) 把红 Σ、Tr 放回原图两条红斜箭头，竖直黑箭头改无标签双线；(12.35) 调整对象/箭头关系；(12.82) 下右 `\Vect\ni V`→`V\odot F`、上右 `\R`→`\#`、上横加标签 `f`、下左 `E`→`\cE`（原花体）；(12.94) 改为竖排；(13.111) 采用审读组新校正 `\Rep(T^\vee)`。这些都会改变旧版 `array` 的可见符号/排布，但均未改图外正文公式；请高智能组在最终审读时知悉。
3. **旧稿自加/漏印的边标签**：(12.9) 原式未在图上印 coev/ev，重绘遵从原图；若教学讨论版希望把 coev/ev 显式加回作提示，可作为批注/可选标注，D4 未擅加。其余各图边标签均按原图核对（Gr、Gr_k^n、Forget、p、q、T、Δ、τ、τ′、id、f、Tr(F)、Tr(F)=dim、f、H_c^*、ev、id 等）。
4. **保留的非图位图**：p182_d1、p183_d1、figure11-1～11-4、table12-1、p238_d1/d2 均按规程“普通表/几何示意/非图插画可保留”登记为 retained non-diagram（见 §6）。其中 p182_d1 是阴影圆柱面内嵌小球、p238_d1/d2 是球面两半球示意；若验收组采用更严格口径把它们视作“曲面/配边示意”也需矢量化，则本次未改（留作未决，可由 lead 指派补 TikZ）；从“箭头/交换/弦/对象-态射”的判定看不属必改。p238_d1/d2 仍保留旧基线行内图片的基线与宽度（成品页 227 的 (13.100) 外观与回炉前一致），未改其视觉排版。
5. **无 figure12-1 / figure13**：经源码、资产与原文全文核对，这两编号在原译/原书均不存在；对应位置分别是普通表 Table 12.1（保留位图）和 (13.100) 行内球面示意图（保留位图）。已在 §3、§4 记录，不是漏查。
6. **编译状态**：最终私有编译退出码 0，318 页，总 Overfull 2（均在 `appendix_notes.tex`，非 D4 章；D4 三章 0 条）。旧位图与源宏 `\diageq` 仍保留所以宏本身未删；最终分配章残留 `\diageq` 仅 11 章两条且均为证过的非图插画，`\diagram` 0，其余 `\includegraphics` 7 处均为上表非交换图位图。
7. **私有文件/证据**：`build_D4\orig_ch\`（D4 开工时 ch11–13 备份）、`build_D4\incoming\ch13.tex`（合并前最新共享 ch13 备份）、`build_D4\origpages\`（原页渲染）、`build_D4\orig_hr\`（原图 300 dpi 裁件）、`build_D4\make_D4.py`（可重复生成脚本：ch11/12 从 orig_ch，ch13 从 incoming 叠加，所有替换可审计）、`build_D4\chapters\`（最终三章）、`build_D4\main.pdf`、`build_D4\main.log`、`build_D4\outpages\`（成品页渲染）。原工程 `<发布仓>旧版工程` 未触碰；共享 `源码` 只写回 ch11/ch12/ch13 三个文件。

（台账完）

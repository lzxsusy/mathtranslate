# diagrams_D1.md ── SY02-05 回炉机械组 D1 台账

- 角色：机械组 D1（diag-1）；范围：`回炉工程\源码\chapters\ch01.tex`–`ch04.tex`。
- 私有编译区：`回炉工程\回炉记录\build_D1\`（先复制整份源码，再只在副本中编译；最后把通过检查的章节写回共享 `源码\chapters`）。
- 原 PDF 页编号一律指 `langlands_author_2021.pdf` 的 PDF 页序号，用 `pdftotext -f N -l N` / `pdftoppm -f N -l N` 实测；对照件保存在 `build_D1\_origpng\`、`build_D1\_origtext\`，新渲染件保存在 `build_D1\_render\`。

## 0. 结论摘要（先看这里）

| 项目 | 数量 / 结果 |
|---|---:|
| 修改的共享章节 | `ch02.tex`、`ch03.tex`、`ch04.tex`；`ch01.tex` 逐对象核对后无需改动，原样保留 |
| 重绘为 `tikzcd` 的编号对象（displays） | **17**（ch02：2；ch03：9；ch04：6） |
| 其中旧形式为 `array` 的对象 | 16 个 display（共含 **18** 个 `\begin{array}` 环境；4.47、4.50 各含一个嵌套内层 array） |
| 其中旧形式为 `aligned` 的对象 | 1 个：式 (2.17)（附加重绘；不在“149 个 array”计数内） |
| 新用 `tikzpicture` | 0（全部箭头图均适合 `tikzcd`） |
| 保留的 `\begin{array}` | 3 个：(1.22)、(3.2)、(3.26)（理由见 §3） |
| 保留的其它 array-like 环境（有效源码） | `aligned` 1 个 (1.8)；`pmatrix` 3 个（1.15 一个、1.16 两个；另有 1 个只出现在 `%` 注释里）；`cases` 6 个；`tabular` 5 个 |
| `\includegraphics` 保留位图 | 6 个（figure1-1、figure1-2、figure1-3、table1-3、figure4-1、figure4-2），全部为 retained non-diagram，无需重绘 |
| 分配章内 `\diageq` / `\diagram` / 行内 `pNNN_dK.png` | 改前 0 / 0 / 0；改后 0 / 0 / 0 |
| 私有编译（最终） | 退出码 **0**；`main.pdf` **314** 页；Overfull **2**（均为基线已有的 `appendix_notes.tex` 行 313–314、381–382，不在分配章内，数值与基线完全相同）；Undefined control sequence 0；Missing character 0；未解析引用 0 |

### 0.1 关于“149 个 array 中属于你的 31 个”的口径说明

对共享源码快照做逐章正则扫描：全书 17 章的 `\begin{array}` 总计确为 **149**；其中 D1 四章为 **21** 个（ch01：1；ch02：1；ch03：11；ch04：8），不是 31。任务信里的“31”可能是把别的 array-like 环境或别章计入了，但 D1 没有漏检：除 21 个 `array` 外，又把四章中所有 `tabular`（5）、`pmatrix`（源码字符串 4 处，其中 1 处在注释内、有效 3）、`aligned`（2）、`cases`（6）全部逐对象打开核对；并把 6 处 `\includegraphics` 逐幅看图、对原文页。有效 array-like 环境共 37 个（21+5+3+2+6）。因此本台账覆盖 D1 范围内的全部对象，而非只覆盖字面上的 21/31 个。

---

## 1. 重绘对象逐项台账（17 个编号 display，全部为 `tikzcd`）

说明：“旧形式”指回炉前共享源码中的写法；“核验”均对照了原 PDF 对应页的渲染图（及旧译文逐个节点/箭头/标签）。标签一律沿用旧译源里的数学符号与中文译名，没有改数学内容。

| # | 章/式号 | 原PDF页 | 旧形式 | 新形式 | 核验要点与重绘理由 |
|---:|---|---:|---|---|---|
| 1 | (2.8) | 22 | `array{ccc}` 三行三列，把 `\longrightarrow`、`\uparrow`、`\swarrow_{\Spec}` 当节点摆放 | `tikzcd` 三节点三角图 | 原文：局部环空间 `→` cRing；仿射概形向上 `↑` 到局部环空间；cRing 向左下斜箭到仿射概形，旁标 `Spec`。旧 array 把箭头的列位置排得错位（`\swarrow` 落在箭头列而非 cRing 列）；新图用真实边 `\arrow[r]`、`\arrow[dl,"\Spec"]`、`\arrow[u]`，方向与原文一致。 |
| 2 | (2.17) | 24 | `aligned` 两行定义，中间 `&\ \ \uparrow` | `tikzcd` 二行三列，`:=` 单列，左列对象上加 `\arrow[u]` | 原文是 `QCoh(X=Spec R) := R-mod` 在上、`Coh(X) := R-mod_{f.g.}` 在下，中间一支从 Coh 指向 QCoh 的上升包含箭头。旧 aligned 把箭头塞在右列；新图恢复为从下对象到上对象的边。属“箭头关系图”，且是 `aligned` 不是 `array`，作为附加重绘登记。 |
| 3 | (3.6) | 30 | `array{ccc}` 两行：第一行 `G & \longrightarrow & \Aut\,V\ \subset\ \End(V)`，第二行 `& \searrow\llap{\scriptsize 幺半群映射} &` | `tikzcd`：`G \arrow[r]`、`G \arrow[rr,bend right=28,"\text{\scriptsize 幺半群映射}"']`；中间 `Aut V` 经 phantom 箭头标签 `\subset` 接 `End(V)` | 原文：`G —→ Aut V ⊂ End(V)` 下方另有一条从 G 弯到 End(V) 的弧箭，标签 “monoid map”。旧 array 用直 `\searrow` 且 `\llap` 挤标签，既非曲线也容易压字；新图恢复弧箭与端点。中文标签“幺半群映射”沿用旧译；`⊂` 仍照原文作为包含符号（未改成 hook arrow）。 |
| 4 | (3.16) | 31 | `array{ccc}` 三行：`G×G \xrightarrow{\mu} G`，`\swarrow_{\pi_1}`，`\searrow^{\pi_2}`，下行 G,G | `tikzcd`：中上 `G×G`，右上 `G`，左下 `G`，右下 `G`；`\arrow[r,"\mu"]`、`\arrow[dl,"\pi_1"]`、`\arrow[dr,"\pi_2"]` | 原文 μ 在顶横箭上方；π₁ 在左下斜箭的下/右侧，π₂ 在右下斜箭的上/右侧。最终渲染逐项核对：π₁ 位于左下箭头下方一侧、π₂ 位于右下箭头上方一侧，与原文 p31 裁图一致。 |
| 5 | (3.27) | 32 | `array{ccc}` 三行：`G×G^\vee` 居中，左下到 G 标 π₁，右下到 G^∨ 标 π₂ | `tikzcd`：`G×G^\vee` 居中顶节点，两条斜出箭头 `\arrow[dl,"\pi_1"]`、`\arrow[dr,"\pi_2"]` 到 G 与 G^∨ | 原文两支投影的方向、标签位置同 (3.16)（π₁ 在下/右侧，π₂ 在上/右侧）；已对原 p32 与最终渲染核对。旧 array 用 \swarrow/\searrow 符号，方向正确但非可编辑边。 |
| 6 | (3.28) | 32 | `array{c}`：`χ(-,-)`，`\downarrow`，`G×G^\vee`，带负间距 | `tikzcd`：`\chi(-,-) \arrow[d]` 到 `G×G^\vee` | 原文为竖直一支箭，χ(-,-) 在上、G×G∨ 在下；是“对象+态射”的箭头关系图，故重绘。旧式尾逗号保留为 `\end{tikzcd},`。 |
| 7 | (3.42) | 34 | `array{ccc}` 五行：居中 χ、↓、G×G∨，再两支斜箭 π₁,π₂ 到 G,G^∨ | `tikzcd` 三行：第一行 χ `\arrow[d]`；第二行 G×G∨ `\arrow[dl,"\pi_1"]\arrow[dr,"\pi_2"]`；第三行 G 与 G^∨ | 原文 p34：χ 在最上，向下一支箭到 G×G∨，再由 G×G∨ 向左下/右下各一箭到 G/G^∨，左标 π₁（在下/右侧）、右标 π₂（在上/右侧）。旧 array 把 χ 与 G×G∨ 居中在第二列尚可，但斜箭放第一/三列时起点脱离中心；新图恢复全部端点与标签。尾句点保留。 |
| 8 | (3.48) | 34 | `array{ccc}` 三行：U(1)×Z 居中，左下到 U(1)，右下到 Z（无标签） | `tikzcd`：`\mathrm{U}(1)\times\Z \arrow[dl] \arrow[dr]` 到 `\mathrm{U}(1)`、`\Z` | 原文两支无标签投影；方向、无标签均照原文。旧式尾句点保留。 |
| 9 | (3.65) | 36 | `array{ccc}` 两行：`\text{$M$ 上的函数} & \longrightarrow & \mathrm{Diff}(M)`；`TM & \nearrow &` | `tikzcd` 三行三列：左上 `M 上的函数` `\arrow[dr]`；中右 `\mathrm{Diff}(M)`；左下 `TM` `\arrow[ur]` | 原文 p36：左上 “f'ns on M” 斜向右下汇入 Diff(M)，左下 TM 斜向右上汇入 Diff(M)。旧 array 把第一条画成水平 `→`、第二条画成 `↗` 符号，方向虽都“指向 Diff(M)”但几何形状与原图不同；新图用两支真实斜箭。中文标签沿用旧译，尾逗号保留。 |
| 10 | (3.72) | 37 | `array{ccc}` 三行：`cRing \longrightarrow Set`；第二行 `\searrow & \uparrow`；`Grp` 在下中 | `tikzcd`：`cRing \arrow[r]\arrow[dr,dashed]`；`Set` 右上；`Grp \arrow[u]` | 原文 p37：cRing `→` Set 为实线横箭；Set 下方 Grp 向上 `↑` 到 Set 为实线；cRing 到 Grp 是**虚线**斜箭。旧 array 把 cRing→Grp 写成实线 `\searrow`，丢失了虚线的“提升/选定”含义；新图用 `dashed` 恢复原貌。这是唯一一处需要修正旧版线型的图。尾逗号保留。 |
| 11 | (3.83) | 38 | `array{ccc}` 两行：`G×G \xrightarrow{\mu} G`；`\cO(G) \xrightarrow{\Delta:=\mu^{*}} \cO(G)\otimes\cO(G)` | `tikzcd` 两行两列，`\arrow[r,"\mu"]` 与 `\arrow[r,"\Delta:=\mu^{*}"]`，不加任何竖箭 | 原文 p38 是同一编号下上下两行“对象+态射”的关系图：乘法映射 G×G→G 诱导对偶映射 O(G)→O(G)⊗O(G)。两行之间原文没有竖箭，新图也未擅自增加；仅把伪 array 改为真实箭头。尾句点保留。 |
| 12 | (4.27) | 48 | `array{ccccccc}` 三行七列；两行把末尾 `\longrightarrow 0` 塞在同一格；中间行用 `\Big\uparrow` | `tikzcd` 二行五列（`column sep=1cm`）：上排 `0→Ω¹(M)/Ω¹_Z(M)→C(M)→^{c1}H²(M,Z)→0`；下排 `0→C_flat(M)→C(M)→^{F}Ω²_Z(M)→0`；`\cC_{\mathrm{flat}}(M)\arrow[u]` 与 `\Omega^{2}_{\Z}(M)\arrow[u]` | 原文 p48：两条短正合列上下叠放，竖箭为从下排 `C_flat(M)` 向上到 `Ω¹(M)/Ω¹_Z(M)`、从下排 `Ω²_Z(M)` 向上到 `H²(M,Z)`，共两支上箭。竖直箭头方向（都是向上）、c₁/F 两个标签、所有 0 端点/映射均按原文核对；上排 c₁ 在 C(M)→H² 上，下排 F 在 C(M)→Ω²_Z 上。二行五列比旧七列更清楚地保持列对齐，且实测不 Overfull。 |
| 13 | (4.35) | 50 | `array{cc}` 三行，首行 `\multicolumn{2}{c}{\cF(M)}`，第二行 `\swarrow & \searrow`，下行两个边界场 | `tikzcd` 三列二行：`\cF(M)` 居中顶节点，`\arrow[dl]\arrow[dr]` 到 `\cF(\partial M_{\mathrm{in}})`、`\cF(\partial M_{\mathrm{out}})` | 原文 p50：F(M) 在上，两支斜箭分别指向 F(∂M_in)（左下）、F(∂M_out)（右下），无标签。旧 array 用 multicolumn 伪造居中，今改为真正的 span 图；方向与两边界顺序照原文（左 in、右 out）。 |
| 14 | (4.47) | 53 | **外层** `array{c}` 包 **内层** `array{ccc}`，再 `\\[10pt]` 放 `\cH\xrightarrow{...}\cH`；旧计 2 个 array 环境 | 一个三行 `tikzcd[row sep=1.1cm,column sep=1.2cm]`：顶行 `C(M×I\setminus γ)_{c1=1}`，`\arrow[dl,"\pi_in"]`、`\arrow[dr,"\pi_out"]`；第二行 `C(M_in³)`、`C(M_out³)`；第三行 `\cH\arrow[rr,"\pi_{out*}(e^{-S(φ)/ħ}Dφ\,π_in^*(-))"]\cH` | 原文 p53 上半：顶空间 C(M×I\γ)_{c1=1} 再经 π_in 到 C(M_in³)、经 π_out 到 C(M_out³)；下半同一编号内还有一支 H→H 的水平算符线，标签 π_{out*}(e^{-S(φ)/ħ}𝒟φ π_in^*(-)) 在箭上方。核对：π_in 标签在左下斜箭下/右侧、π_out 在上/右侧；H 箭方向由左到右、标签逐符号照抄旧源码（未改公式）。旧式外层/内层 array 全部由这一个矢量图取代。 |
| 15 | (4.50) | 53 | 同 (4.47) 的嵌套结构；旧计 2 个 array 环境；被积核是 W_γ | 一个三行 `tikzcd`：顶行 `C(M×I)`（无 c₁=1 下标），π_in/π_out 斜箭到 `C(M_in³)`、`C(M_out³)`；底行 `H→H` 标签 `\pi_{out*}(W_\gamma π_in^*(-))` | 原文 p53 下半（原书与前式同页）：Wilson 环路版，顶空间为 C(M×I)、两支投影标签 π_in/π_out；底行 H→H 核为 W_γ。与 (4.47) 逐项核对，未误抄 `c1=1`，标签照旧源码。 |
| 16 | (4.74) | 58 | `array{ccc}` 三行：顶 `π₁(M) \to C^\times`；第二行 `\searrow & & \uparrow`；第三行中 `H₁(M)` | `tikzcd` 三列二行：`\pi_1(M)\arrow[rr]\arrow[dr]`，右上 `\C^\times`；下中 `H_1(M)\arrow[ur]` | 原文 p58：π₁(M) 沿上横箭到 C^×；另有 π₁(M) 斜向右下到 H₁(M)、H₁(M) 再斜向右上到 C^×，组成三角关系；无标签。旧 array 的 `\searrow`/`\uparrow` 是符号且 `↑` 放第三列会脱离 H₁；新图三支真实边方向一致。注：第一次编译时此图顶横箭误写 `\arrow[r]`（中间列无节点），已修为 `\arrow[rr]` 并重编通过；最终源码为此修正版。 |
| 17 | (4.80) | 59 | `array{c}`：`Loc_{C×}(M,x)\\[2pt] \downarrow\;{\scriptstyle C^\times}\\[2pt] Loc_{C^\times}(M)` | `tikzcd[row sep=small]`：`\Loc_{\C^\times}(M,x)\arrow[d,"\C^\times"]` 到 `\Loc_{\C^\times}(M)` | 原文 p59：Loc_{C×}(M,x) 在顶、Loc_{C×}(M) 在底，中间一支向下箭，纤维标签 C^× 印在箭的**右**侧。旧 array 把标签跟 `\downarrow` 写在同一格；新图用边标签，最终渲染核对标签在箭右侧。 |

**重绘对象清单（便于机器核对，17 个式号）**：
`2.8, 2.17, 3.6, 3.16, 3.27, 3.28, 3.42, 3.48, 3.65, 3.72, 3.83, 4.27, 4.35, 4.47, 4.50, 4.74, 4.80`。

---

## 2. `\includegraphics` 与全部位图资产逐项台账（6 处调用，均保留）

逐幅打开了 `源码\figures\` 下旧 PNG，并渲染原 PDF 对应页对照：六幅均**不是**交换图/箭头关系图，按规程 §2“普通示意画、几何图、表格图不算交换图，可保留位图并登记 retained non-diagram”处理，未删旧 PNG、未换包法伪称矢量。

| # | 文件（旧=新） | 所在章/标签 | 原PDF页 | 旧图内容核对 | 新处置与理由 |
|---:|---|---|---:|---|---|
| 1 | `figure1-1.png` | ch01 `figure`，`\label{fig:1-1}`，(原文 Figure 1.1) | 10 | SL₂(Z) 在 H 上作用的基本域示意：灰色区域为生成元/基本区域，黑色测地线与虚线边界，无箭头、无交换关系、无对象态射 | **retained non-diagram**：几何/示意插画，非交换图。 |
| 2 | `figure1-2.png` | ch01 `figure`，`\label{fig:1-2}`，Figure 1.2 | 13 | 同一基本域的灰色图，多出红色水平线、蓝色竖直线（用来积分定义 period），无箭头 | **retained non-diagram**：几何示意插画；红线/蓝线是积分路径，不是态射。 |
| 3 | `figure1-3.png` | ch01 `figure`，`\label{fig:1-3}`，Figure 1.3 | 14 | “棱镜”隐喻图：三角形棱镜，左边一束入射光线及文字 “automorphic forms / 𝒜-side”，右边多条出射光线及 “Galois representations / ℬ-side”；是插画，光线不是带对象/态射的交换图 | **retained non-diagram**：非箭头图，保留位图。 |
| 4 | `table1-3.png` | ch01 `table`，`\label{tab:1-3}`，Table 1.3 | 18 | 普通多维汇总表（Dimension × Number/Functions fields/Geometry；含合并单元格），与原文 p18 的 Table 1.3 完全相同，是表格图而非交换图 | **retained non-diagram（ordinary table）**：普通表按规程保留原貌；本机械任务不把普通表改成 tabular，故仍为位图，登记为遗留的可编辑性改进项。 |
| 5 | `figure4-1.png` | ch04 `figure`，`\label{fig:4-1}`，Figure 4.1 | 50 | 灰色“双裤衩”(pair of pants) 曲面示意：两个 S¹ 的无交并到一个 S¹ 的配边曲面，图上无箭头、无标签（说明在 caption） | **retained non-diagram**：几何配边曲面插画，非配边箭头图/弦图；保留位图。 |
| 6 | `figure4-2.png` | ch04 `figure`，`\label{fig:4-2}`，Figure 4.2 | 52 | 圆柱体 M³×I 示意图：左端虚线椭圆、右端灰色椭圆，内部有三叶结式闭曲线 γ，图上印有 M³×I、M³、γ、t=1/2；没有箭头/态射，是时空与结的几何示意 | **retained non-diagram**：几何插画；γ 的线不是交换图箭头，保留位图。 |

注：`figures\` 中另有 `table1-1.png、table1-2.png、table3-1.png、table4-1.png` 等位图，但 D1 四章源码的 `\includegraphics` 调用只有上表 6 处（1.1、1.2 与 3.1、4.1 表在源码中已用 `tabular` 重排，不调用这些 PNG）；未引用的资产不在“全部 \includegraphics”范围内，未删除、未改动。

---

## 3. 保留的 array-like 非交换图逐对象台账（有效源码 18 个环境）

### 3.1 保留的 `\begin{array}`（3 个）

| 章/式号 | 原PDF页 | 旧=新形式 | 内容（按源码） | 保留理由 |
|---|---:|---|---|---|
| (1.22) | 14 | `array{ccc}` 三行 | 第一行 `\mathcal{A}_G & \simeq & \mathcal{B}_{G^{\vee}}`；第二、三行是等号两侧的说明文字：自守 automorphic / 谱 spectral；磁 magnetic / 电 electric | 原文 p14 就是 `A_G ≃ B_G∨` 带三行双语注解的纯对齐，没有箭头、没有对象-态射边；`\simeq` 是等价符号不是箭头图。按规程纯等式对齐/注解不属于交换图，保留原貌。 |
| (3.2) | 29 | `array{ccc}` 两行 | 第一行 `G \longrightarrow \Aut(X)\ \subset\ \End(V)`；第二行 `g \longmapsto T_g` | 这是表示/群同态的**映射定义**（把元素 g 送到算子 T_g），不是交换图或交换方块。按规程“分段映射/纯映射定义不属于交换图”保留。原印刷及旧译的 `\Aut(X)` 疑似 `\Aut(V)` 笔误已有旧 Tutor Note 标明，机械组不改正文数学，列入 §5 未决交审读组。 |
| (3.26) | 32 | `array{ccc}` 两行 | 第一行 `G \xrightarrow{\sim} G^{\vee\vee}`（首格 G，中格箭，右格 G^{∨∨}）；第二行 `g \longmapsto \{\chi\mapsto\chi(g)\}` | 重言映射的具体定义：第一行是双射的记号，第二行逐元素给规则；没有第二个对象间的交换条件，不是交换图。同 (3.2) 类，保留 array；若仅按“出现箭头就改”会与规程允许保留映射定义的口径冲突，故据实登记。 |

### 3.2 保留的 `aligned`（1 个）与 `pmatrix`（有效 3 个）

| 章/式号 | 原PDF页 | 旧=新形式 | 内容 | 保留理由 |
|---|---:|---|---|---|
| (1.8) | 11 | `aligned`（嵌于 equation） | `\Q \rightsquigarrow F`；`\Z \rightsquigarrow \mathcal{O}_F` 两行 | 只是两条对应关系的列表（纯等式/对应式对齐），不是交换图或对象+态射的图；`\rightsquigarrow` 是“对应”记号不是图边。保留。 |
| (1.15) | 12 | `pmatrix` 一个 2×2 | `\begin{pmatrix}a&b\\c&d\end{pmatrix}` 定义 Γ(N) 的矩阵元 | 矩阵，保留。 |
| (1.16) | 12 | `pmatrix` 两个 | 第一个 `\begin{pmatrix}a&b\\c&d\end{pmatrix}`，第二个 `\begin{pmatrix}*&*\\0&*\end{pmatrix}`，定义 Γ₀(N) | 矩阵，保留。 |
| —（注释内） | — | `pmatrix` 一个（仅 `% [Tutor Note: ...]` 文本） | 主题注释 (1.16) 里复述的 `\begin{pmatrix}a&b\\c&d\end{pmatrix}` | 位于 `%` 注释中，不参与编译，不计有效对象；未改动。 |

### 3.3 保留的 `cases`（6 个，全部在 ch04）

| 式号 | 原PDF页 | 旧=新形式 | 内容摘要（方程组） | 保留理由 |
|---|---:|---|---|---|
| (4.2) | 45 | `cases` 2 行 | `du=0`；`d\star u=0`（Maxwell 方程组的 u 形式） | 分段方程组，非交换图；保留 `cases`。 |
| (4.3) | 45 | `cases` 2 行 | 同上（对偶表述处） | 分段方程组，保留。 |
| (4.5) | 46 | `cases` 2 行 | `dF=0`；`d\star F=0` | 分段方程组，保留。 |
| (4.7) | 46 | `cases` 2 行 | `dF=0`；`d\star F=0` | 分段方程组，保留。 |
| (4.11) | 46 | `cases` 2 行 | `dF=j_B`；`d\star F=j_E` | 分段方程组（带源），保留。 |
| (4.39) | 51 | `cases` 2 行 | `dF=0`；`d\star F=0` | 分段方程组，保留。 |

（原 PDF 页说明：实际 `pdftotext -f N` 显示第 4 章章首落在 PDF 页 45，故 (4.2)(4.3) 在 p45、(4.5)(4.7)(4.11) 在 p46；任务书写的“ch04：46–60”从正文页起算，未把章首页计入。其余 D1 对照页与任务书范围相符。）

### 3.4 保留的 `tabular`（5 个，全部为普通表）

| 章/位置（表号） | 原PDF页 | 旧=新形式 | 内容 | 保留理由 |
|---|---:|---|---|---|
| ch01，Table 1.1（`\label{tab:1-1}`） | 15 | `tabular{c|l}` + booktabs，5 数据行 | 维数 4,3,2,1,0 对应四维 TFT 的输出（z∈C、（微分分次）向量空间/范畴、(∞,2)-范畴、(∞,3)-范畴？） | 普通数据表，无箭头无态射；保留原 `tabular`。 |
| ch01，Weil 罗塞塔石碑原始三列小表（无编号，`center` 内） | 15 | `tabular{lll}` + booktabs，4 行 | “曲线/点/圆盘/去心圆盘” 对 Spec F_q[t]/Spec Z、Spec F_p、Spec F_q[[t]]/Spec Z_p、Spec F_q((t))/Spec Q_p | 普通对照表，保留。 |
| ch01，Table 1.2（`\label{tab:1-2}`） | 16 | `tabular{lll}` + booktabs，3 数据行 | 数域 / 函数域 / Riemann 面对照（F/Q、F_q(C)、C(Σ) 等） | 普通对照表，保留。 |
| ch03，Table 3.1（源码位于 eq (3.131) 附近但实际是 `table` 环境，表号 3.1） | 44 | `tabular{c c c}` + booktabs，5 数据行 | Pontrjagin–Poincaré 对偶在各维数（1,2,2,3,3）的 A-侧/B-侧例子汇总 | 普通汇总表，非箭头图；保留 `tabular`。 |
| ch04，Table 4.1（源码位于 eq (4.76) 附近但实际是 `table` 环境，表号 4.1） | 59 | `tabular{ll}` + booktabs，多行 | 超 Maxwell 理论的拓扑 A/B 扭转汇总（Pic/Loc、't Hooft/Wilson 等） | 普通汇总表，保留 `tabular`。 |

### 3.5 其它已扫描但不属于 array-like 的非图对象

- ch03 的 `align` 两处（式 (3.13)–(3.15) 的卷积展开、文末一行展开）及 ch04 的 `align`/`equation*` 等纯等式对齐：不含 array/tabular 伪装图，未改动。
- ch01 中 (1.22) 的 `array` 已列于 §3.1；正文数学、标点、编号、标签、preamble 均未改。

---

## 4. 编辑方式与写回核对

1. 先把 `回炉工程\源码\` 完整复制到 `回炉工程\回炉记录\build_D1\`，仅在副本中编辑/编译；共享 `源码` 目录未跑过 xelatex/latexmk。
2. 修改仅发生在 `build_D1\chapters\ch02.tex`、`ch03.tex`、`ch04.tex`；每处只替换对应的 equation 内容（旧 `array`/`aligned` → 新 `tikzcd`），`\tag{...}`、`\label`、正文、Tutor Note 注释、`preamble.tex`、`main.tex`、其它章、图片文件均未动。
3. 写回前核对并写回：共享/私有 SHA-256 逐文件一致（ch01 未复制，保持原样；ch02、ch03、ch04 写回后哈希相等）。共享 ch01 最终长度 33231 bytes，ch02 23515，ch03 46114，ch04 54107。

### 4.1 私有编译记录

命令（在 `build_D1` 目录）：

```text
latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex
```

| 轮次 | 日志 | 退出码 | PDF 页数 | Overfull 数 | 说明 |
|---|---|---:|---:|---:|---|
| 改前基线 | `build_D1_baseline.log` | 0 | 314 | 2 | 基线：`main.pdf` A4，314 页；2 条 Overfull 在 `appendix_notes.tex`；Undefined control sequence 0、Missing character 0、未解析引用 0 |
| 改后第 1 次 | `build_D1_after1.log` | 12 | —（失败） | — | `chapters/ch04.tex:898` pgf Error: No shape named `tikz@f@16-1-2`；定位为 (4.74) `\arrow[r]` 指向空中间列，属本次新写代码错误，立即修为 `\arrow[rr]`；不是原模板/旧稿问题 |
| 改后第 2 次 | `build_D1_after2.log` | 0 | 314 | 2 | 全部编译通过；渲染检查发现若干 π_in/π₁ 的边标签落在斜箭上侧而非原文的下/右侧，以及 (4.80) C× 在箭左而非右，属标签侧别问题，随后只调整标签 `'` 位置（不改任何数学/标签内容） |
| 改后第 3 次（最终） | `build_D1_after3.log` | **0** | **314** | **2** | `main.log`：Overfull 2 条均为 `appendix_notes.tex` 行 313–314、381–382（10.19789pt / 15.83754pt too wide），与基线逐字相同，不在 D1 分配章内；Undefined control sequence 0；Missing character 0；LaTeX Warning: Reference 0。最终渲染逐图复核标签侧别通过 |

最终 PDF：`回炉工程\回炉记录\build_D1\main.pdf`，**314 页**（与基线 314 页相同），退出码 **0**。最终日志中 `Package hyperref Warning` 58 条为模板既有书签类警告，不是未定义控制序列/丢图。

---

## 5. 数学核对结论、遗留与未决（交审读组/lead）

1. **未改动正文数学**：所有节点、上下标、标签文本（含 `\pi_{\mathrm{in}}`/`\pi_{\mathrm{out}}`/`\pi_1`/`\pi_2`/`c_1`/`F`/`\Delta:=\mu^{*}`/核 `\pi_{\mathrm{out}*}(e^{-S(\varphi)/\hbar}\mathcal{D}\varphi\,\pi_{\mathrm{in}}^{*}(-))` 与 `\pi_{\mathrm{out}*}(W_{\gamma}\,\pi_{\mathrm{in}}^{*}(-))`）逐字来自旧源码；仅改变排版载体（边、节点、弯/虚/斜线型）及必要的位置参数。`\tag` 编号全部原样保留；`\label` 本段无新增/删除。
2. **发现并修正的旧排版偏差（不是数学改写）**：
   - (3.72)：旧 array 把原文本应为虚线的 cRing→Grp 写成实线 `\searrow`；新图恢复 `dashed`。这一项建议高智能组复核原文 p37 图意（点函子提升到 Grp 是“选定提升”，虚线合理）。
   - (3.65)：旧 array 用水平 `→` + `↗` 符号，原图是两支斜箭头汇入 Diff(M)；新图按原图恢复斜向汇聚，方向/对象不变。
   - (3.6)：旧 array 用直 `\searrow`，原图是 G 到 End(V) 的弯箭并标 monoid map；新图恢复曲线。
3. **未决数学疑点（不改，登记）**：
   - (3.2)（保留的 array）原印/旧译作 `\Aut(X)\subset\End(V)`，但按上下文及右侧应为 `\Aut(V)`；旧稿已有 `% [Tutor Note: ...]` 标出。机械组不猜改，交审读 R1 判定，若需改请在高智能组统一修订并同步更新此台账。
   - (1.16) 原印 Γ₀(N) 第二行左端缺 `0` 只有 `*`，旧稿已有 Tutor Note；本项目只保留矩阵未动。
   - 其余重绘对象对照原页未发现顶点/箭头/标签的新数学疑点；旧译个别标点（式后逗号/句点放在 tikzcd 外）位置由外部标点落到包围盒右侧，原文本身也把标点排在显示式右侧附近，不影响语义；如 future 做版式精修可把标点纳入末节点，但这会改正文标点归属，D1 未做。
4. **保留位图的遗留**：figure1-1/1-2/1-3、figure4-1/4-2、table1-3 共 6 幅仍为栅格 PNG（规程允许 retained non-diagram）。它们不可检索、不可矢量编辑；其中 table1-3 是普通表，如后续要求“所有表格也矢量化”，需另立任务把它重排为 tabular（本次按规程普通表保留，未做）。这不影响“分配章内残留 \diageq/\diagram/行内裁剪图=0”的验收结论，因为这 6 处均为编号图/表位图的明确保留项，不是隐藏的交换图裁剪件。
5. **注释残留（仅文字层）**：旧稿个别 `% [Tutor Note: ...]` 里仍写着“这里用 \texttt{array} 重排”（如 (4.35)、(4.47) 附近），是回炉前历史注释，D1 为不动旧注未改写其文字；实际源码已全部换为 `tikzcd`，以本台账为准。若 lead 要求注释与源码同步，可另加 D1 小注而不改旧注内容。
6. **无 `\diageq`/`\diagram`/行内 `pNNN_dK.png`**：四章旧源本来就不用这些宏/裁剪件（用 array/tabular/aligned 重排）；改后仍为 0 / 0 / 0（`\begin{tikzcd}` 17 个全在 equation/数学模式中，非图环境无新增）。

---

## 6. 最终计数（可直接复核）

在共享 `源码\chapters\ch01.tex`–`ch04.tex`（与 `build_D1\chapters` 同一内容）上正则计数：

| 记号 | ch01 | ch02 | ch03 | ch04 | 合计 | 说明 |
|---|---:|---:|---:|---:|---:|---|
| `\begin{array}` 旧→新 | 1→1 | 1→0 | 11→2 | 8→0 | 21→3 | 保留的 3 个：(1.22)、(3.2)、(3.26) |
| `\begin{aligned}` 旧→新 | 1→1 | 1→0 | 0→0 | 0→0 | 2→1 | 保留 (1.8)；重绘 (2.17) |
| `\begin{pmatrix}` 有效 | 3→3 | 0 | 0 | 0 | 3→3 | 另有 1 个仅在注释中，不计 |
| `\begin{cases}` | 0 | 0 | 0 | 6→6 | 6→6 | 全部保留 |
| `\begin{tabular}` | 3→3 | 0 | 1→1 | 1→1 | 5→5 | 全部保留 |
| `\begin{tikzcd}` | 0 | 0→2 | 0→9 | 0→6 | 0→17 | 新矢量交换/箭头图 |
| `\begin{tikzpicture}` | 0 | 0 | 0 | 0 | 0 | 未用（全部 tikzcd 足够） |
| `\diageq` / `\diagram` | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 改前改后均 0 |
| 行内 `pNNN_dK.png` | 0 | 0 | 0 | 0 | 0 | 改前改后均 0 |
| `\includegraphics` | 4→4 | 0 | 0 | 2→2 | 6→6 | 全部 retained non-diagram（见图表 §2） |

- **已重绘对象数（编号 display）**：17。
- **旧 array-like 环境被替换数**：19（18 个 `array` + 1 个 `aligned`）→ 组成 17 个 `tikzcd` display。
- **仍残留的 `\diageq`/`\diagram`/行内裁剪图**：分配章内 0 / 0 / 0。
- **`array` 保留数**：3，理由为 (1.22) 纯等价+注解对齐、(3.2)/(3.26) 映射定义非交换图（详见 §3.1）。
- **私有编译**：退出码 0；页数 314；Overfull 2（基线既有，均 `appendix_notes.tex`，不在本组章内）。

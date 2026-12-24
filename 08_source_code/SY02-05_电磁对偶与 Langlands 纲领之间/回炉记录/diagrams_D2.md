# diagrams_D2.md — SY02-05 回炉机械组 D2 图示重绘台账

- 角色：机械组 D2。范围：仅 `回炉工程\源码\chapters\ch05.tex`–`ch09.tex` 五章。
- 私有编译区：`回炉工程\回炉记录\build_D2\`；参考原页渲染与原图核对件在其 `_ref\`，成品页渲染在 `_out\`，原标题备份在 `_orig\`。**未改动原工程，未改动 `preamble.tex`、正文数学、章节次序或其他章。**
- 页码约定：下表“原 PDF 页”均为**原 PDF 物理页序号（阅读器页）**，由 `pdftotext -f N -l N`、`pdftoppm -f N -l N` 实际渲染并对照原图核出；页脚印刷页码通常比它小 1。已采用 lead 校正后的范围：ch5 61–74、ch6 75–88、ch7 89–94、ch8 95–114、ch9 115–132。“新 PDF 页”是私有最终编译 `build_D2\main.pdf`（318 页）的物理页序号，仅供验收定位。
- 核对方法：逐对象渲染原 PDF 对应物理页（150 dpi 全页；细小标签与弧线另用 300/400 dpi 放大核读），并对照旧 PNG/旧 `array` 的编译效果。旧位图资产一律保留未删。

## 1. 计数汇总

| 章 | `array` 总数 | `array`→矢量重绘 | `array` 普通排版保留 | `\diageq`→`tikzcd` 重绘 | 编号图重绘 | 编号图保留非图位图 | 残留 `\diageq`/`\diagram`/行内裁件 |
|---|---:|---:|---:|---:|---:|---:|---:|
| ch05 | 5 | 4 | 1（5.21） | 0 | 0 | 1（figure5-1） | 0 |
| ch06 | 5 | 5 | 0 | 1（6.23） | 1（figure6-3） | 2（figure6-1/6-2） | 0 |
| ch07 | 5 | 4 | 1（7.13） | 0 | 0 | 0 | 0 |
| ch08 | 8 | 6 | 2（8.67、8.120） | 1（8.4） | 0 | 0 | 0 |
| ch09 | 12 | 12 | 0 | 0 | 0 | 2（figure9-1/9-2） | 0 |
| **合计** | **35** | **31** | **4** | **2** | **1** | **5** | **0** |

- **已重绘对象共 34 个**：31 个 `array` 图示 + 2 个 `\diageq` + 1 个编号图（figure6-3）。新形式为 32 个 `tikzcd`（30 个原 `array` + 2 个原 `\diageq`）与 2 个 `tikzpicture`（7.32、figure6-3）。
- 分配五章内 `\diageq` 残留 **0**、`\diagram` 残留 **0**、行内 `\includegraphics{pNNN_dK.png}` 残留 **0**。剩余 `\includegraphics` 只有 5 个已登记为 retained non-diagram 的编号插画。
- 保留 `array` 共 **4** 个，均为普通映射表/对应表/纯算式对齐，不是对象—态射关系图（理由见 §3）。
- 说明：任务口述“共 31 个 array”，实际逐行扫描五章为 **35 个** `\begin{array}`；其中恰好 **31 个**属于应重绘的箭头/交换/三角/纤维积/群胚关系图，另 4 个为普通排版。计数以此逐对象实核为准。

## 2. 逐对象台账

### 2.1 第 5 章（原 PDF p61–74）

| 对象/式号 | 原 PDF 页 | 新 PDF 页 | 旧形式 | 新形式 | 核对要点与理由 |
|---|---:|---:|---|---|---|
| (5.21) | 64 | 67 | `array{ccc}` | **保留 `array`（未改）** | 普通映射定义的两行排版：上排 `Pic --deg--> Z`，下排 `Σ n_x x ↦ Σ n_x`。是“映射及元素像”的公式，不是多对象交换图/关系图；按规程普通映射排版保留原貌。 |
| (5.24) | 64 | 68 | `array{ccc}`（`\uparrow` 两枝） | `tikzcd` | 原 p64：左上 `π_1^{ét}` → 右上 `\widehat{\Z}`；左下 `W_C^{ur}` → 右下 `\Z`；左右两竖箭头均**自下而上**。新图四支箭头方向一致，无标签。 |
| (5.34) | 65 | 69 | `array{ccc}`（`\swarrow,\searrow`） | `tikzcd` | 原 p65：`Pic×Pic` 在上方居中，向右上 `Pic` 标 `μ`；另两支斜箭头从其下方分别向**左下** `Pic`、**右下** `Pic`，标 `π_1`、`π_2`。旧 array 将顶节点对齐在左下节点上方，今按原图恢复 V 形三条箭头及标签位置。 |
| (5.94) | 73 | 76 | `array{ccc}`（基线实际渲染为悬空箭头） | `tikzcd` | 原 p73 实为三角/锥形关系：顶 `\mathrm{GL}_1(\text{unit}\,F)\backslash\mathrm{GL}_1(\bA_C)`；三支箭头为 **顶→左下 `Pic=\mathrm{GL}_1(F^\times)\backslash\mathrm{GL}_1(\bA_C)/\mathrm{GL}_1(\cO_{\bA})`（竖直向下）**、**顶→右中 `Pic(C,S)`（右下斜）**、**`Pic(C,S)`→左下 `Pic`（左下斜）**。已逐支核对并重绘；原样保留“unit F”。旧 Tutor Note 的数学说明保留，并在其后追加 D2 渲染说明更新。 |
| (5.99) | 73 | 76 | `array{ccc}` | `tikzcd` | 原 p73：上排 `π_1^{ét}D^\times \longrightarrow Γ`；从左上再有一支斜右下箭头到 `\text{交换群}`，同时 `Γ` 正向下到 `\text{交换群}`，构成两条路径的三角图。三支箭头方向、标签照原。 |

**第 5 章保留的编号插画**

| 编号 | 原 PDF 页 | 新 PDF 页 | 旧形式 | 处理 | 理由 |
|---|---:|---:|---|---|---|
| figure5-1 | 62 | 66 | `\includegraphics[width=0.72\textwidth]{figure5-1.png}` | **retained non-diagram** | 原 p62 为分歧示意图：上层 `Spec O_E` 的曲线在红点处分歧，下层 `Spec O_F` 两红点/绿点；中间仅一个指示“到基”的小箭头。主体是分歧覆盖的几何示意画，不是交换图/箭头关系图；按规程普通示意画可保留位图。原位图未改动。 |

### 2.2 第 6 章（原 PDF p75–88）

| 对象/式号 | 原 PDF 页 | 新 PDF 页 | 旧形式 | 新形式 | 核对要点与理由 |
|---|---:|---:|---|---|---|
| (6.18) | 77 | 81 | `array{ccc}` | `tikzcd` | 原 p77 是纤维积方形：左上角**原书只印出一个空心方框占位符 `\square`**；顶左→顶右 `\operatorname{Map}(M,K(\Z,2))`，顶左→左下 `\mathrm{pt}`，顶右→右下 `\operatorname{Maps}(M,K(\Z,2))`，左下→右下。新图保留 `\square` 及原书 `Map`/`Maps` 拼写差异，不猜造左上对象。 |
| (6.23) | 78 | 82 | `\diageq{6.23}{0.42\textwidth}{p078_d3.png}` | `tikzcd`（弧箭头 `bend left`） | 原 p78 完整等式为 `Z(\emptyset)=\C \longrightarrow Z(M)\longrightarrow \C=Z(\emptyset).`，上方一条从左侧 `\C` 跨到右侧 `\C` 的弧箭头标 `Z(P)`。旧裁剪件 **只保留 `\C→Z(M)→\C` 与上弧，丢失两端 `Z(\emptyset)=`、`=Z(\emptyset).`**；今按原页补全全部端点并重绘。旧 `p078_d3.png` 保留未删。 |
| (6.30) | 79 | 83 | `array{ccc}`，第二行用 `\Downarrow{Z(M)}` | `tikzcd`（`bend right` 弧箭头） | 原 p79 并非向下双箭头：上排 `1_{\cC}\xrightarrow{Z(M_1)}Z(N)\xrightarrow{Z(M_2)}1_{\cC}`；**下方一条从左 `1_{\cC}` 到右 `1_{\cC}` 的下弯弧箭头，下方标 `Z(M)`**。已改为真弧箭头，标在下弧外侧。 |
| (6.32) | 80 | 83 | `array{ccc}`，第二行用 `\Downarrow{Z(M)}` | `tikzcd`（`bend right` 弧箭头） | 原 p80 同型：上排 `\Vect\xrightarrow{Z(M_1)}Z(N)\xrightarrow{Z(M_0)}\Vect`；下方下弯弧箭头从 `\Vect` 回到 `\Vect`，下方标 `Z(M)`。方向、两个上标签与下弧标签均照原。 |
| (6.87) | 86 | 89 | `array{ccc}`（左 `\searrow`、右 `\nearrow`、上标 `\cO_x^\times`） | `tikzcd` | 原 p86：上排左 `Pic(C,\widehat{x})\xrightarrow{\cO_x^\times}Pic(C)`；下方中间为 `Pic(C,nx)`；**两条斜箭头均向下指入中间节点**：左顶→底中、右顶→底中。旧 array 右侧 `\nearrow` 画反（成底→右上），今按原图纠正，标 `\cO_x^\times` 仍在上横箭头。 |
| (6.88) | 86 | 89 | `array{ccc}`（两行用 `=` 占位列） | `tikzcd`（两横 `equal` 等号箭头、两竖向下箭头） | 原 p86 高分辨核对：上排 `Pic(C\setminus x) = Pic(C,\widehat{x})/K^\times`，下排 `Pic(D_x^\times) = \mathrm{pt}/K^\times,`；**两行均为长等号**，左右两列各有向下箭头。新图用 `tikzcd` 的 `equal` 箭头，保留右下逗号。 |

**第 6 章重绘的编号图**

| 编号 | 原 PDF 页 | 新 PDF 页 | 旧形式 | 新形式 | 核对要点 |
|---|---:|---:|---|---|---|
| figure6-3 | 79 | 83 | `\includegraphics[width=0.6\textwidth]{figure6-3.png}` | **`tikzpicture` 全矢量** | 原 p79 高分辨核对：左侧是带两个角点的灰色透镜形带角二维配边（上下角点实心黑圆点，灰底描边）；等号；右侧是 2-态射箭头关系图——左 `$M_1$`、右 `$M_2,$`（原图 M_2 后有逗号），中间 `\rightrightarrows` 双箭头，上方 `$N_1$`、下方 `$N_2$`，`N_1` 到 `N_2` 左右各一条带箭头的下弯弧线（括号形）。已用 TikZ 节点、贝塞尔弧、实心角点重绘整幅，含原逗号；旧 PNG 保留。 |

**第 6 章保留的编号插画**

| 编号 | 原 PDF 页 | 新 PDF 页 | 旧形式 | 处理 | 理由 |
|---|---:|---:|---|---|---|
| figure6-1 | 78 | 82 | `\includegraphics[width=0.58\textwidth]{figure6-1.png}` | **retained non-diagram** | 灰色“裤衩”曲面 `P`，边界圆 `M_1,M_2`，只有形状与标签，无任何箭头或对象间映射；普通配边几何示意画，保留位图。 |
| figure6-2 | 78 | 82 | `\includegraphics[width=0.55\textwidth]{figure6-2.png}` | **retained non-diagram** | 两瓣 `P_1,P_2` 沿 `M` 相交/粘合为 `P`，虚线接缝；纯几何/拓扑示意图，无箭头，保留位图。 |

### 2.3 第 7 章（原 PDF p89–94）

| 对象/式号 | 原 PDF 页 | 新 PDF 页 | 旧形式 | 新形式 | 核对要点与理由 |
|---|---:|---:|---|---|---|
| (7.11) | 90 | 94 | `array{ccc}`（竖直 `\downarrow{AJ_e}`、上斜 `\nearrow{（虚线）}`） | `tikzcd`（实线斜箭头 + `dashed` 斜箭头） | 原 p90：`Σ` 上左、`A` 上右、`Pic` 下中；`Σ→A` 实线横右（无标签）；`Σ→Pic` 实线斜右下，旁标 `\operatorname{AJ}_e`；`Pic⇢A` 为**由 `Pic` 向右上到 `A` 的虚线箭头**。旧 array 把 Σ→Pic 画成竖箭头并用文字“（虚线）”代替线型；今按原图改真斜实线/虚线，去掉非原文的文字标注，仅保留原标签 `AJ_e`。 |
| (7.13) | 91 | 94 | `array{rcl}` | **保留 `array`（未改）** | 多行对应/映射清单：`Σ↔Pic^1`、`Sym^2Σ→Pic^2`、`(x,y)↦x+y`、`…`、`Sym^dΣ→Pic^d`。是分段/分次的映射表与算式对齐，非交换网络，保留原貌。 |
| (7.26) | 92 | 96 | `array{c}`（`↓{k^\times}`） | `tikzcd` | 原 p92：上 `A_\chi=\operatorname{Tot}(\chi)^\times`，中为竖直向下箭头，**`k^\times` 在箭头右侧**，下 `A`。新图与原图标签同侧，保留 `\operatorname{Tot}` 写法。 |
| (7.32) | 93 | 96 | `array{ccc}`（旧稿把 `L(x)` 当竖箭头标签等） | `tikzpicture`（非规则扇形图，逐坐标重排） | 原 p93 高分辨核对后按原图恢复 **5 个节点、4 支箭头**：上排 `Pic×Pic \xrightarrow{\ \otimes\ } Pic`，其右另立节点 `\mathcal L(x)`；中左 `C×Pic` 向上到 `Pic×Pic` 标 `\operatorname{AJ}\times\operatorname{id}`（标签在竖箭头左侧）；`C×Pic` 斜右上到 `Pic` 标 `\mu_C`（标签在斜箭头左上）；最下左 `(x,\mathcal L)` 一条**长斜右上箭头直达 `\mathcal L(x)`**，无标签，尾端带短横杠（`\mapsto` 式带杠尾，非普通实心点尾）。旧 array 把 `(x,L)` 的箭头错画成到 `Pic` 的竖直向上箭头、`L(x)` 当标签，且花体 `\mathcal L` 写成普通 `L`；今全部按原页纠正，未新增任何数学标签。 |
| (7.37) | 94 | 97 | `array{ccc}` | `tikzcd` | 原 p94：上排 `Sym^\bullet C \longrightarrow Pic`（无标签）；下排 `C \xrightarrow{\ AJ\ } Pic^1`；两竖箭头**自下而上**。新图上下横箭头右行、两竖向上，保留 `AJ` 标签。 |

### 2.4 第 8 章（原 PDF p95–114）

| 对象/式号 | 原 PDF 页 | 新 PDF 页 | 旧形式 | 新形式 | 核对要点与理由 |
|---|---:|---:|---|---|---|
| (8.4) | 95 | 99 | `\diageq{8.4}{0.42\textwidth}{p095_d1.png}` | `tikzcd`（两个 `\sim` 上标 + `bend right` 下弧） | 原 p95：`M⊗N \xrightarrow{\sim} N⊗M \xrightarrow{\sim} M⊗N,`；下方从最左 `M⊗N` 跨到最右 `M⊗N` 的下弯弧箭头，下方标直立 `\mathrm{id}`。旧位图虽经重裁完整，仍是图片；今改真公式矢量，保留逗号与 `\sim`/`id` 位置。旧 `p095_d1.png` 保留备查。 |
| (8.66) | 102 | 106 | `array{ccc}` | `tikzcd` | 原 p102：顶 `\mathcal L`，正下到 `G×G^\vee[1]`；再从该基点向左下 `G`、右下 `G^\vee[1]`。两斜箭头标签：`\pi_1` 在左斜箭头下侧、`\pi_2` 在右斜箭头上侧。新图三支箭头方向与标签均照原；右下 `G^\vee[1].` 句点保留。 |
| (8.67) | 102 | 106 | `array{ccc}` | **保留 `array`（未改）** | 普通函子定义/映射表：上排 `\QC(G)\longrightarrow\QC(G^\vee[1])`，下排 `\mathcal F\longmapsto\pi_{2*}(\pi_1^*\mathcal F\otimes\mathcal L)`。是“函子及对象像”的两行定义排版，不是对象间交换网络，保留原貌。 |
| (8.79) | 104 | 108 | `array{ccc}` | `tikzcd` | 原 p104：顶 `\chi`，正下到 `\mathrm{Pic}\times\Loc_1`；再向左下 `Pic`、右下 `\Loc_1.`。无箭头标签，三支方向照原，句点保留。 |
| (8.120) | 110 | 112 | `array{ccc}` | **保留 `array`（未改）** | 两行对应表：上排 `\Loc(\C^\times)\simeq\QC(\G_m)`，下排 `\{L_\mu\}\longleftrightarrow\{O_\mu\}`。是范畴等价与对象匹配的普通对齐表，不是交换/三角图；保留旧译原貌。（原 p110 上排印作带 `\sim` 的箭头，旧译用 `\simeq` 表同一等价；不影响图型，留待审读组知悉。） |
| (8.131) | 111 | 114 | `array{ccc}`（五排上下箭头夹中间标签） | `tikzcd` | 原 p111 为“公共部分”阶梯图：上排 `\mathcal D_{\C^\times}\text{-mod}\simeq\QC(\C/\Z)`；中排左 `有限秩`、右 `点`（原英文 finite rank / points）；每个中排标签各有一支向上箭头到上排、一支向下箭头到下排；下排 `\Loc(\C^\times)\simeq\QC(\C^\times)`。新图保留旧译中文标签、各箭头上下方向及两处 `\simeq`。 |
| (8.146) | 113 | 115 | `array{ccc}` | `tikzcd` | 原 p113：上排 `\Gamma(\mathrm{Jac},\Omega^1)\longrightarrow\mathrm{Conn}^\flat_1 C`；从 `Conn` 正向下箭头到底排 `\mathrm{Jac}\simeq(S^1)^{2g}`，**`Forget` 标签在箭头右侧**。新图按原图将标签置右并保留右下逗号。 |
| (8.152) | 113 | 116 | `array{rcl}`（普通 `\downarrow`） | `tikzcd`（`squiggly` 竖直波浪箭头） | 原 p113 高分辨：上排左 `\hbar=0`、右 `\mathcal O(T^*X)=\C[x_i,\xi_i]`；下排左 `\hbar=1`、右 `\mathcal D_X=\C\langle x_i,\partial_{x_i}\rangle/(\partial_{x_i}x_i-x_i\partial_{x_i}=\delta_{ij}\hbar).`；两排公式之间是**竖直锯齿/波浪形向下箭头**（无形变量化义），旧 array 误作直箭头。今用 `tikzcd` 的 `squiggly` 恢复波浪形；公式文字逐字保留旧译。 |
| (8.155) | 114 | 116 | `array{ccc}`（直 `\downarrow`，中文标签作下标） | `tikzcd`（两条 `squiggly` 竖直向下箭头） | 原 p114：上排 `\QC(T^*\mathrm{Jac})\simeq\QC(T^*\mathrm{Jac})`；左柱波浪向下到 `\mathcal D_{\mathrm{Jac}}\text{-mod}`，右柱波浪向下到 `\QC(\mathrm{Conn}^\flat_1)`；**标签分别在两条波浪箭头右侧**，原英文为 deformation quantize / deform space。旧译中文“形变量子化”“形变空间”予以保留并移到箭头右侧；两条箭头均恢复锯齿波浪形、方向向下。 |

**第 8 章新增的导言区外依赖**：`tikz-cd` 的 `squiggly` 需要 `decorations.pathmorphing`。仅在 `ch08.tex` 的 (8.152) 前加入 `\usetikzlibrary{decorations.pathmorphing}`；**未动 `preamble.tex`**，且不在其他章重复加载。原有四个旧渲染说明注释（`p102_d1.png`/`p104_d2.png`/`p113_d1.png` 等）仍成立：本次即按原版面用 LaTeX（现为 `tikzcd`）重排；另在 (8.4) 前补 D2 注释说明旧 `\diageq` 已换为矢量、旧图保留备查。

### 2.5 第 9 章（原 PDF p115–132）

| 对象/式号 | 原 PDF 页 | 新 PDF 页 | 旧形式 | 新形式 | 核对要点与理由 |
|---|---:|---:|---|---|---|
| (9.1) | 115 | 119 | `array{c}`（`P`/`↓`/`C`） | `tikzcd` | 原 p115 主丛投影图：`\mathcal P`（花体）在上，竖直向下箭头，`C` 在下；无标签。新图照原。 |
| (9.60) | 122 | 126 | `array{ccc}` | `tikzcd` | 原 p122：上排 `\Rep(G)\xrightarrow{(-)^K}\Vect`；`\Rep(G)` 另有一支右下箭头到 `\cH_{G,K}\text{-mod}`（无标签）；再从 `\cH_{G,K}\text{-mod}` 一支右上箭头到 `\Vect`，旁标 `Forget`（在箭头上侧偏左上）。三支方向、标签照原。 |
| (9.61) | 122 | 126 | `array{ccc}`（第二行仅 `\{\text{由 }K\text{-不变量生成}\}\xleftarrow{\sim}`，第三格空） | `tikzcd` | 原 p122 高分辨：上排 `\Rep(G)\xrightarrow{(-)^K}\cH_{G,K}\text{-mod}`；下方居中节点 `\{\text{generated by }K\text{-invariants}\}`（旧译中文保留）。**两支箭头均从下方子范畴节点出发**：一支向左上到 `\Rep(G)`（无标签，是包含），一支向右上到 `\cH_{G,K}\text{-mod}` 并标 `\sim`（等价）。旧 array 箭头/标签位置错且缺右靶；今按原图补全定向。 |
| (9.62) | 123 | 127 | `array{ccc}`（三个 `G` 同一底行） | `tikzcd` | 原 p123 三叉扇形：顶 `G×G`；三支箭头向下，左斜到 `G` 标 `\pi_1`（标签在左箭头下内侧）、中间竖直较长到更低的 `G` 标 `\mu`（右侧）、右斜到 `G` 标 `\pi_2`（右侧上方）。旧 array 三靶同一基线；今按原图左右两 `G` 在中间行，底部中央 `G` 更低。 |
| (9.64) | 123 | 127 | `array{ccc}`（三靶同一底行） | `tikzcd` | 原 p123 同型扇形：顶 `K\backslash G\times G/K`；左下 `K\backslash G`（`\pi_1`）、右下 `G/K`（`\pi_2`）、正下更低 `K\backslash G/K`（`\mu`）。节点、三支箭头、标签位置照原。 |
| (9.65) | 123 | 127 | `array{ccc}` | `tikzcd` | 原 p123：顶 `K\backslash G\times^{K}G/K`（平衡积，`K` 在 `\times` 右上）；三个靶**均为** `K\backslash G/K`（左右中行、中央更低行）；标签 `\pi_1,\mu,\pi_2` 位置同 9.64。新图保留 `\times^{K}` 上标。 |
| (9.71) | 124 | 128 | `array{ccc}` | `tikzcd` | 原 p124 三叉扇形：顶 `X\times X\times X`；左下、右下、正下更低三靶均为 `X\times X`；箭头标 `\pi_{12}`（左斜，下内侧）、`\pi_{13}`（竖直，右侧）、`\pi_{23}`（右斜，右侧上方）。方向与下标照原。 |
| (9.74) | 124 | 128 | `array{ccc}` 五行菱形 | `tikzcd` | 原 p124 纤维积菱形：顶 `\mathrm{pt}\times_{\mathrm{pt}/G}\mathrm{pt}`；左右中行各 `\mathrm{pt}`；底 `\mathrm{pt}/G`。箭头：顶→左 `pt`（左下）、顶→右 `pt`（右下）、左 `pt`→底 `pt/G`（右下）、右 `pt`→底 `pt/G`（左下），四支均无标签、均指向下一层。新图按原菱形重排。 |
| (9.76) | 124 | 128 | `array{ccc}` 五行菱形 | `tikzcd` | 原 p124 同型：顶 `\mathrm{pt}/K\times_{\mathrm{pt}/G}\mathrm{pt}/K`；左右中行各 `\mathrm{pt}/K`；底 `\mathrm{pt}/G`；四支无标签箭头方向同 9.74。新图保留所有 `pt/K` 与下标 `pt/G`。 |
| (9.81) | 125 | 129 | `array{ccc}` 五行，旧稿只有简化的一支向下箭头，多处箭头缺失/位置错 | `tikzcd`（局部 `row sep=1.05cm,column sep=0.95cm`） | 原 p125 高分辨逐支核对，共 **6 个节点、7 支箭头**：顶 `K\backslash G/K`；第二层左 `X/K`、中左 `\mathrm{pt}/K`、右 `\mathrm{pt}/K`（两个独立副本）；底层左 `X/G`、中 `\mathrm{pt}/G`。箭头：① `K\backslash G/K→`左 `pt/K`（左下）；② `K\backslash G/K→`右 `pt/K`（右下）；③ `X/K→`左 `pt/K`（水平右）；④ `X/K→X/G`（竖直下）；⑤ 左 `pt/K→pt/G`（右下）；⑥ 右 `pt/K→pt/G`（左下）；⑦ `X/G→pt/G`（水平右）。新图全部画出、方向照原、无新增标签。旧稿的 `% [Tutor Note: ...]` 数学内容保留原文，并在其后追加 D2 渲染说明更新，指明“只画出一支向下箭头”描述的是旧稿。 |
| (9.82) | 125 | 129 | `array{ccc}` | `tikzcd` | 原 p125：顶 `X\times G`；左下 `X` 标 `p`（在左斜箭头下内侧），右下 `X` 标 `a`（在右斜箭头上侧）。两支箭头由顶向下，方向/标签照原。 |
| (9.83) | 125 | 129 | `array{ccc}` | `tikzcd` | 原 p125：顶 `X/K\times_{\mathrm{pt}/K}K\backslash G/K`（平衡积，下标 `pt/K`）；左下、右下均为 `X/K`；左斜箭头标 `p`、右斜标 `a`，方向由顶向下。新图保留 `\times_{\mathrm{pt}/K}` 与全部标签。 |

**第 9 章保留的编号插画**

| 编号 | 原 PDF 页 | 新 PDF 页 | 旧形式 | 处理 | 理由 |
|---|---:|---:|---|---|---|
| figure9-1 | 131 | 134 | `\includegraphics[width=0.4\textwidth]{figure9-1.png}` | **retained non-diagram** | Bruhat–Tits 建筑 3-正则树局部：黑圆点顶点、实线边、点状末端，无箭头、无对象—态射标签；普通组合/几何树图，保留位图。 |
| figure9-2 | 131 | 135 | `\includegraphics[width=0.78\textwidth]{figure9-2.png}` | **retained non-diagram** | 带红/白顶点与标签 `v_i` 的分形树建筑全图（取自 [Cas14]），是普通几何/组合示意图，无箭头关系，保留位图。 |

## 3. 明确保留的非交换图位图与普通矩阵/表

### 3.1 保留的普通 `array`（4 个）

1. **(5.21)，原 p64，新 p67**：映射 `Pic→Z` 及元素像 `Σ n_x x↦Σ n_x` 的两行定义；普通映射排版，不涉多对象交换。
2. **(7.13)，原 p91，新 p94**：`Σ↔Pic^1`、`Sym^dΣ→Pic^d`、`(x,y)↦x+y` 等组成的对应/映射清单，纯对齐。
3. **(8.67)，原 p102，新 p106**：Fourier–Mukai 函子 `QC(G)→QC(G∨[1])` 及 `F↦π_{2*}(π_1^*F⊗L)` 的定义表；两行定义而非对象关系网络。
4. **(8.120)，原 p110，新 p112**：`Loc(C×)≃QC(G_m)` 与 `{L_μ}↔{O_μ}` 的两行对应表；范畴/对象匹配的普通对齐，无三角/方块映射结构。

以上四个源码保持原 `array`，未作内容改写。

### 3.2 保留的编号非图插画位图（5 个）

- `figure5-1.png`（原 p62，新 p66）：分歧/非分歧覆盖的几何示意画（含单个指示映射的小箭头，但整体是普通示意画，不是交换图/箭头关系图）。
- `figure6-1.png`、`figure6-2.png`（原 p78，新 p82）：配边曲面/相交两瓣的纯几何示意，无箭头。
- `figure9-1.png`、`figure9-2.png`（原 p131，新 p134/135）：Bruhat–Tits 树/建筑的组合几何插画，无箭头。

以上 5 个 `\includegraphics` 原样保留（宽度等参数未动），旧 PNG 未删。

### 3.3 旧位图资产

未删除任何旧资产。本次由位图改为矢量后不再被引用的旧图有：`figures/inline/p078_d3.png`（6.23）、`figures/inline/p095_d1.png`（8.4）、`figures/figure6-3.png`（figure6-3）。其余旧裁件/编号图按原用途保留。

## 4. 需审读组/lead 知悉的遗留事项

1. **原书 (6.18) 左上角本身不完整**：原 PDF p77 只印空心方框 `\square`，不是本次漏画或可据上下文擅补的对象。已原样保留并加 D2 台账说明；不在图内替作者补 `X`。是否在正文/批注补全由高智能审读组决定，D2 不猜造。
2. **(6.23) 旧位图裁切不全**：旧 `p078_d3.png` 少了 `Z(\emptyset)=` 与 `=Z(\emptyset).`；已据原 p78 补全再矢量化，属还原原文，不是改写数学。原书右端句点保留。
3. **(6.30)/(6.32) 的 2-胞形状**：旧译用 `\Downarrow` 第二行，原图实际是上方链式复合、下方一条弯曲箭头标 `Z(M)`；已改真弧箭头并核对标签在下弧外。若审读组对“2-态射绘制为弧箭头”有别的语义批注，可在此新图上加注。
4. **(7.32) 旧译版式错误较大**：旧 array 把 `(x,L)` 的像误配到 `Pic` 的竖直箭头；原 p93 明确 `(x,\mathcal L)` 长斜箭头指向独立的 `\mathcal L(x)` 节点，且尾端有短杠。已按原图重绘；`\mathcal L` 花体恢复。该图无“L(x)”作为箭头标签的写法，旧稿的该处理已撤销。
5. **(9.81) 旧稿缺箭头**：旧稿仅一支向下箭头不能表达原文的下降群胚源/靶两支箭头与拉回方形。已完整重绘 6 节点 7 箭头；旧 Tutor Note 原文保留，另加 D2 注释更新渲染说明。请验收/审读以新矢量图为准。
6. **旧 Tutor Note 的渲染句**：段 (5.94) 的旧注末句“此处用 array 重排”已过时；原 Note 的数学说明（关于 “unit F”）保留原文，其后加 D2 渲染说明更新。全文未删任何旧 `% [Tutor Note: ...]`。
7. **8.120 的符号小差异（非图型，未擅改）**：原 p110 上排是带 `\sim` 的箭头 `Loc(C×)\xrightarrow{\sim}QC(G_m)`，旧译排成 `\simeq`（等价关系符号），下排 `↔` 保留；因归为普通对应表未重排，仅登记供 R2 判断是否需要统一。
8. **旧译中文标签**：(8.131) 的“有限秩/点”（原 finite rank/points）与 (8.155) 的“形变量子化/形变空间”（原 deformation quantize / deform space）沿用旧译中文；位置、线型、方向已按原图。figure6-3 的数学标签保持原英文 `N_1,N_2,M_1,M_2`。
9. 除上述外，D2 重绘未发现需要猜测的顶点、箭头方向或标签；所有新图已逐页看渲染核对。原 (8.152) 中 `δ_{ij}\hbar` 等公式写法属于原/旧译正文数学，照留不改。

## 5. 私有编译自检

- 私有目录：`回炉工程\回炉记录\build_D2`（`源码` 的完整副本；仅在私有目录运行 xelatex/latexmk）。最终源码为 `build_D2\chapters\ch05.tex`–`ch09.tex`，交付 PDF 为 `build_D2\main.pdf`。
- 命令：`latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex`（多轮；含交叉引用/目录稳定所需重复 pass）。
- **基线（未改图前私有编译）**：退出码 **0**；**314 页**；Overfull **2**（均在 `appendix_notes.tex` lines 313–314、381–382）；Underfull 10；Missing character 0。
- **最终（全部重绘且写回版本一致）**：退出码 **0**；**318 页**；PDF 大小 3,458,840 bytes；XDV `Output written on main.xdv (318 pages...)`。
- **最终 Overfull 数：2**，位置仍只在 `appendix_notes.tex` 的 lines 313–314、381–382（原书附录 A 既有排版溢出，与 ch05–09 无关）；**分配五章内 Overfull = 0**。最终 Underfull = 10（与基线相同），**Missing character = 0**；最终日志无未定义控制序列、无 undefined references。Overfull 从基线至最终无新增；页数 314→318（+4）来自若干图改为按原版面的较高矢量图后的正常重新分页。
- 编译命令/日志留档：`build_D2\compile_console_v1.txt`–`compile_console_v4_final.txt`、`main.log`、`main.pdf`。
- 写回：最终把 `build_D2\chapters\ch05.tex`–`ch09.tex` 五个文件复制到 `回炉工程\源码\chapters\`，逐一 SHA-256 校验与私有最终稿一致（D2 落盘时：ch05 `E97A5D2A3965BC56…`、ch06 `BE1FCBAABEB5F923…`、ch07 `5BAC7C443B112E40…`、ch08 `EFBBB30EBFF0FC70…`、ch09 `A2173B2061133BB8…`）。未改 preamble 或其他章；`decorations.pathmorphing` 仅在 ch08 章内加载。若 R1 随后在共享 ch05/06 落审读更正，其新增内容与本台账不冲突；本台账记录的是 D2 的图示改动。

# SY02-05 回炉机械组 D3 台账：第 10 章图示对象重绘

- 角色：机械组 D3；范围仅 `回炉工程\源码\chapters\ch10.tex`（原 1799 行，132007 字节）。
- 已改共享文件：`源码\chapters\ch10.tex`（改后 2297 行，160044 字节，SHA-256 `625617A538DB320C12E0AF1E8E99B0E81388A5DD0329DE41E3F8165640EBC523`）。未改 preamble、其他章、main.tex；未删除任何旧 PNG。
- 私有编译区：`回炉工程\回炉记录\build_D3\`（完整副本）。最终编译产物 `build_D3\main.pdf`；最终日志 `build_D3\main.log`、`build_D3\_compile_final.txt`；原 ch10 备份 `build_D3\_orig_ch10.tex`；重建脚本 `build_D3\_d3_make.py` 与局部样式/图形宏 `build_D3\_d3_defs.tex`。
- **页码口径**：本台账每行的“P.”均为**原文 PDF 物理页序号**，由 `pdftoppm -f N -l N` 直接渲染核对（原 ch10 范围按 lead 校正为 **PDF 133–178**，不是印刷页码）。对读的原页图存于 `build_D3\_orig_pages\orig-N.png`；旧 PNG 放大图存于 `build_D3\_view\`。私有重编本中 ch10 因矢量图排版较紧凑，位于重编 PDF **第 133–172 页**（原 PDF 133–178）；重编证明页渲染存于 `build_D3\_new_pages\`。

## 0. 总览

| 项目 | 原 ch10.tex | 改后 ch10.tex |
|---|---:|---:|
| `\diageq` | 25 | **0** |
| `\diagram` | 2 | **0** |
| `\includegraphics` | 27（行内碎片 21 + 编号图 6） | **1**（仅 `figure10-6.png`，保留非图手稿，见 §4） |
| `array` 环境 | 25 | **0** |
| `tikzcd` 环境 | 0 | 20 |
| `tikzpicture` 环境（源码字面） | 0 | 54（含 1 个在可复用宏 `\DIIIDiskTwo` 内；另有 4 个纯 TikZ 路径宏） |

- 原**位图/裁剪图类对象 53 处**已重绘：25 个 `\diageq`、2 个 `\diagram`、21 个行内 `includegraphics` 碎片、5 幅编号图（10-1、10-2、10-3、10-5、10-7）。其中原 `p152_d3` 一幅复合条图按原文拆还为 (10.108)–(10.110) 三个编号矢量配边图。
- 原 **25 个 `array` 全部为关系/交换图**，无一为普通矩阵或纯等式对齐：20 个改为 `tikzcd`，5 个（10.1、10.12、10.70、10.81、10.83）改为 `tikzpicture`。**保留的普通矩阵/纯等式 array：0 个**。
- 合计处理原对象 **78 处**（53 个位图/图类 + 25 个 array）。
- 新增/重绘全部是真正可编辑的 TikZ / tikz-cd 源码，无 PNG 包装、无 array 拼排。局部样式只在本章内定义（颜色 `DIIIlight/DIIIdark/DIIIblue/DIIIred` 与 `\DIIIpantsdraw`、`\DIIIchapsdraw`、`\DIIIcupdraw`、`\DIIIraviolidraw`、`\DIIIDiskTwo`）。
- 式号核对：原文件 252 个字面 `\tag` + 25 个 `\diageq` 自带式号 = 277；新文件字面 `\tag` 277，逐一序列完全一致。`\label` 原 30、新 30。正文数学未改写（仅图示方程中的占位文字/错误图元按原文恢复，见 §6）。

---

## 1. `\diageq` 25 处：旧 PNG → 新 `tikzpicture`（均置于原 `equation`+原 `\tag`）

| 式号 | 原 PDF 页 | 旧形式 | 新形式 | 核对/说明 |
|---|---:|---|---|---|
| (10.6) | 134 | `\diageq{10.6}` → `p134_d1.png` | `tikzpicture` | 求值配边：上股左入右行、右端弯向下回到下股、下股向左出；黑点在下股；两箭头分别在上股向右、下股向左。加大自然尺寸与线宽，取消旧微小裁件。 |
| (10.8) | 134 | `p134_d2.png` | `tikzpicture` | 余求值配边（反向杯形）：左凸弧，上股右出、下股左入；两黑点分居上、下股右侧。 |
| (10.10) | 134 | `p134_d3.png` | `tikzpicture` | Zorro 图：5 个黑点、上横—右凸弧—中横—左凸弧—下横；标签自左上起为 `V,V,V',V,V`（上排两个 V，中段 V′，下段 V，右下 V），横段箭头向右。旧裁件顶端 V 字被截；按原 PDF p134 高清重渲补全。下段 V 标签略右移避免与弧相碰。 |
| (10.14) | 135 | `p135_d3.png` | `tikzpicture` | 乘法配边：左四端点（上、上中、下中、下）右二端点；顶股左→右，中杯股从下中向右入、向上弯、上中向左出，底股右→左；共 6 黑点，无文字标签。 |
| (10.16) | 135 | `p135_d4.png` | `tikzpicture` | 作用配边：上 U 形股（左上入向右、右凸向下、左下出向左）与下方独立直股（左→右、两黑点）；共 4 黑点。 |
| (10.22) | 136 | `p136_d2.png` | `tikzpicture` | 1-态射示意：浅灰窄带（上宽下略窄）+ 上凸黑弧 + 两端黑点；无文字。 |
| (10.23) | 137 | `p137_d1.png` | `tikzpicture` | 2-态射示意：深灰实心椭圆（黑色描边）+ 左右顶点两黑点；无文字。 |
| (10.33) | 138 | `p138_d3.png` | `tikzpicture` | 边界条件：浅灰右半圆盘，左侧竖边为粗黑界线，内部标 `\mathcal{Z}`（无其他标签）。 |
| (10.36) | 139 | `p139_d2.png` | `tikzpicture` | 复合配边：浅灰矩形；左边界上红、中绿、下蓝，3 黑点（左上下、右中）；右边界上红、下蓝，右中黑点。 |
| (10.37) | 140 | `p140_d1.png` | `tikzpicture` | “马裤对”/chaps：浅灰体、左四黑点、右二黑点；上弧红、下弧蓝、左侧凹口内绿弧；无文字。 |
| (10.52) | 142 | `p142_d1.png` | `tikzpicture` | 表示界面：浅灰右半圆盘，上段蓝边界、下段红边界、中点黑；按原 PDF p142 补全外置标签蓝 `W`（上）、红 `V`（下）。 |
| (10.66) | 144 | `p144_d1.png` | `tikzpicture` | 边界条件之间的界面：同上半圆盘，上蓝下红、中点黑；按原 PDF p144 补全外置标签 `X_1`（上）、`X_2`（下）。 |
| (10.68) | 144 | `p144_d3.png` | `tikzpicture` | 同上，外部三标签 `X_1`（上）、`T`（中）、`X_2`（下）；按原 PDF p144 补全。 |
| (10.71) | 145 | `p145_d2.png`（旧译 2026-11-19 重裁整幅） | `tikzpicture` | 奇点链环：左为带绿弧/蓝红边界的浅灰半圆盘，右为带三黑点的绿色竖区间，中间 `\rightsquigarrow`；标签 `pt/K`（上）、`pt/H`（下）、`pt/G`（右/中）两侧均按原页保留。旧 PNG 已是整幅，重绘为可编辑矢量。 |
| (10.74) | 146 | `p146_d4.png`（旧图实际为 K,K,K） | `tikzpicture` | **旧图标签错配已纠正**：原 PDF p146 的 (10.74) 是三个 X 边界的 chaps：上 `X_3`、凹口内 `X_2`、下 `X_1`。新图按原文标 X 标签；K,K,K 还给 (10.76)。 |
| (10.84) | 147 | `p147_d3.png` | `tikzpicture` | 旧 PNG 只有浅灰矩形、左竖边、中点与内部 `G\times G`，漏掉原页外置标签；新图按原 PDF p147 补全：左外自上而下 `G`、`\frac{G}{G}`、`G`，内部 `G\times G`，左边界黑竖线+中点黑。 |
| (10.127) | 155 | `p155_d1.png` | `tikzpicture` | 挖小圆盘后的带边流形：浅灰矩形，上边界蓝、下边界红，左上蓝点、左下红点，内部白圆孔；按原 PDF p155 补全标签 `V`（左上）、`W`（左下）。 |
| (10.138) | 157 | `p157_d2.png` | `tikzpicture` | 同上矩形、蓝上边/红下边、左上蓝点/左下红点、白圆孔与孔右 `S^1`；按原 PDF p157 补全框外标签：上方 `N^{n-2}\times I`，左侧竖排 `\times`、`I`。 |
| (10.155) | 159 | `p159_d2.png` | `tikzpicture` | 边界条件方块：浅灰方块、左边粗红线、内部 `\mathcal{B}^{n+1}`；按原 PDF p159 补全左侧红色 `\mathcal{Z}`、下方 `M\times I`。 |
| (10.164) | 163 | `p163_d1.png` | `tikzpicture`（宏 `\DIIIDiskTwo`） | 三维线算子的“马裤”：深灰圆盘挖去两个白圆孔；无标签。 |
| (10.167) | 163 | `p163_d3.png` | `tikzpicture` | 辫图：上下两椭圆边界，三股线，上/下两交叉带 over/under 留白（A 股压过 B、C）。**示意性重绘**：保留“三股辫”拓扑语义，但交叉次数与原手绘多交叉走线非逐股等同，无文字标签；详见 §7。 |
| (10.176) | 164 | `p164_d2.png` | `tikzpicture` | 漫画：浅灰正方形+中心蓝点（局部算子）。 |
| (10.177) | 165 | `p165_d1.png` | `tikzpicture` | 同上方块+穿过中心之红色竖线+中心蓝点（坐在平凡线上的局部算子）。 |
| (10.179) | 165 | `p165_d2.png` | `tikzpicture` | 圆盘配边：深灰圆盘 `\simeq` 灰色杯/漏斗形（白色椭圆口朝左、灰体向右收尖）；杯形为平滑示意矢量。 |
| (10.180) | 165 | `p165_d3.png` | `tikzpicture`（宏 `\DIIIDiskTwo`） | 乘法“马裤”：同 (10.164) 的灰圆盘挖两白孔。 |

**`\diageq` 小计：25/25 已重绘为 `tikzpicture`，0 残留。**

---

## 2. `\diagram` 2 处与关联编号式

| 位置/式号 | 原 PDF 页 | 旧形式 | 新形式 | 核对/说明 |
|---|---:|---|---|---|
| (10.11) 后的无编号 `\diagram` | 134 | `\diagram[0.13\textwidth]{p134_d4.png}` | 无编号 `equation*` 内 `tikzpicture` | 复合弧箭头：自左向右下弯的弧，箭头向右，弧下 `\mathrm{id}`。(10.11) 长复合式本身已是 LaTeX，不动；仅把其下小图矢量化。旧裁件上缘被截，新图只画弧+id，不重复复合式文字。 |
| (10.108)–(10.110) 复合条图 | 152 | `\diagram[0.16\textwidth]{p152_d3.png}` 一整条三位图，其后 (10.108)–(10.110) 用中文 `\text{……}` 占位 | 删除该条 PNG 调用；三式分别改为：**10.108 `tikzpicture`**（两件“马裤”沿中间管复合：左裤正视 + 右裤旋转拼接）；**10.109 `tikzpicture`**（灰圆盘挖三白孔）；**10.110 `tikzpicture`**（另一种先右后左复合的旋转拼接）；不再有描述性占位文字 | 按原 PDF p152 恢复“一图一式号”。上下两幅复合裤图为**示意性矢量重绘**：保留“两副裤沿一管粘合、先后顺序不同而结合”的拓扑内容，开口朝向/轮廓为近似，非逐像素复原；详见 §7。 |

---

## 3. 行内 `\includegraphics` 碎片 21 个：全部 → 真 TikZ

| 式号 | 原 PDF 页 | 旧图文件 | 新形式 | 核对/说明 |
|---|---:|---|---|---|
| (10.32) | 138 | `p138_d2.png` | 行内 `tikzpicture` | 左蓝右红的双色圆盘，粗黑竖直分界；同式右端原有 `\textcolor{blue}{...}\bullet\textcolor{red}{...}` 彩色区间为原生 LaTeX，保留。 |
| (10.72) | 146 | `p146_d1.png`, `p146_d2.png`（2 片） | 单个 `tikzpicture` | 左灰矩：左边界红/绿/蓝三段、2 黑点，标签 `X_3,X_2,X_1`；右灰矩：左边界红/蓝两段、1 黑点，标签 `X_3,X_1`；中间 `\simeq`。旧译两 PNG 均无 X 标签，按原 PDF p146 补全。 |
| (10.73) | 146 | `p146_d3.png` | 行内 `tikzpicture` | `\mathcal{Z}\bigl(` 内蓝点—红点区间，点下 `X_1,X_2`；右侧 `=\Hom(X_1,X_2)` 保留。 |
| (10.82) | 147 | `p147_d1.png` | 行内 `tikzpicture` | 区间上的 ravioli：水平线中段鼓成封闭卵形/眼形环；左侧 `I\sqcup_{I\backslash\mathrm{pt}}I=` 保留。 |
| (10.83) | 147 | `p147_d2.png`（原在 array 内） | 行内 `tikzpicture` | 圆圈+左右两黑点，圈上 G、圈下 G，置于 `\Loc_G\!\left(...\right).`；与 §5 的 10.83 同一次替换。 |
| (10.85) | 148 | `p148_d1.png`, `p148_d2.png`（2 片） | 单个 `tikzpicture` | 左：浅灰矩形+左黑竖边+中点，内 `G\times G`，外左上下各一 `G`（旧 PNG 缺外置 G）；右：较宽浅灰矩形+中分黑竖线+中点，内左 `G`、内右 `G`、底偏左 `G`；中间 `=`。 |
| (10.105) | 150 | `p150_d1.png`, `p150_d2.png`（2 片） | 单个 `tikzpicture` | 灰“马裤”（两白口+灰出口）`=` 深灰圆盘挖两白孔。旧两 PNG 分开，今一张可编辑矢量。 |
| (10.181) | 165 | `p165_d4.png`, `p165_d5.png`（2 片） | 同一 `equation` 内两个 `tikzpicture` | 左：深灰圆盘，一白圆孔（实线）、一虚线圆孔；右：灰圆柱（左端灰面、左隐藏弧虚线、右端白椭圆开口、上/下轮廓线）；`\simeq` 与 `\simeq S^{n-2}\times I` 保留。 |
| (10.182) | 166 | `p166_d1.png`, `p166_d2.png`（2 片） | 单个 `tikzpicture` | 左灰杯（白口朝右、镜像）`\sqcup_{S^{n-2}}` 右灰杯（白口朝左）`=` 深灰球（右子午线实、左子午线虚线）`=S^{n-1}`（末句号保留）。旧两 PNG 合成一图，关系符号与文字原为 LaTeX 保留。 |
| (10.184) | 166 | `p166_d3.png`, `p166_d4.png`（2 片） | 同一 `equation` 内两个 `tikzpicture` | 左 ravioli/UFO：浅灰叠层椭圆、实线上穹、虚线内环、点线内下弧；中 `=D^{n-1}\sqcup_{D^{n-1}\backslash\mathrm{pt}}D^{n-1}=` 保留；右浅灰 ravioli 卵形+中央鼓包+下方虚线环+内点。 |
| (10.248) | 174 | `p174_d1.png`, `p174_d2.png`（2 片） | 单个 `tikzpicture` | 左：浅灰三维柱体（右端椭圆、左端隐藏弧虚线、内部小球带赤道虚/实弧）；右：竖直浅灰大椭圆+中央竖线被右凸实线鼓包/左半虚线鼓包穿过+内部点线。**旧译为两张 PNG 中间用 `;`；原 PDF p174 是右向波浪箭头 `\rightsquigarrow`，已按原文恢复并以句号收尾。** |
| (10.255) | 175 | `p175_d3.png` | 行内 `tikzpicture`（宏 `\DIIIraviolidraw`） | 浅灰椭圆 ravioli 图标（中央鼓包、下方虚线环、内点）；位于 `D\sqcup_{D\setminus x}D=` 后。 |
| (10.256) | 175 | `p175_d4.png` | 行内 `tikzpicture` | 左白底双叶花形（黑轮廓，两个眼形裂缝，中央深灰小圆盘）；`\sqcup_{\circ}`；右浅灰 ravioli 卵形图标。整式 `C\sqcup...=...=` 原数学文字保留。 |
| (10.270) | 177 | `p177_d1.png` | 行内 `tikzpicture`（宏 `\DIIIraviolidraw`） | `\Shv(\Bun_G(...))` 括号内 ravioli 图标；旧 PNG 把括号弧也裁入，新图只画图标，外括号由原 LaTeX 提供。 |

**行内碎片小计：21/21 已消除并改真 TikZ；0 残留。**

---

## 4. 编号 `figure` 图：6 幅旧 PNG + 1 幅原缺

| 编号 | 原 PDF 页 | 旧形式 | 新形式 | 核对/说明 |
|---|---:|---|---|---|
| Figure 10.1 | 138（图在 p138，p139 题注前后文另见） | `figure10-1.png`（1718×254 宽条位图） | `figure` 内 `tikzpicture` | 闭双色二维流形：左蓝 `DIIIblue=RGB(178,178,255)`、右红 `DIIIred=RGB(255,178,178)`，各带眼形裂缝；接缝内侧虚线弧。**轮廓示意**：用两叠合圆叶近似原图细颈花生形，非逐像素；颜色/两叶/两裂缝/虚线接缝对应原图。 |
| Figure 10.2 | 139 | `figure10-2.png` | `figure` 内 `tikzpicture` | 两界面之间的界面：浅灰右半圆盘；左直边界上蓝下红，中点黑；左侧三标签 `\mathcal{B}`（上）、`\varphi`（中）、`\mathcal{R}`（下）。 |
| Figure 10.3 | 151 | `figure10-3.png` | `figure` 内 `tikzpicture` | 挖去两个小 3-球的 3-球：外球圆、赤道椭圆（后半虚线、前半实线）、两个小白圆孔（各带虚/实赤道弧）；线框矢量示意。 |
| Figure 10.4 | 151 | 原图缺失 | **保持缺图**，仅 `\caption`，未造图 | 原 PDF p151 只有题注、无图形；旧译“原缺图形”保留。 |
| Figure 10.5 | 152 | `figure10-5.png` | `figure` 内 `tikzpicture` | “马裤”配边：灰马裤（左上/左下白口、右灰出口）`=` 深灰圆盘挖两白孔。与 (10.105) 同一矢量语言，尺寸更大、适宜看图题。 |
| Figure 10.6 | 154 | `figure10-6.png` | **retained non-diagram**：保留原 `\includegraphics[width=0.55\textwidth]{figure10-6.png}` | 原 PDF p154 是横线稿纸上的手写墨迹速写（手写 M、S^{n-1} 等，局部字迹难辨），属非箭头/非交换图的原始手稿示意画；按规程 §2.3“普通示意画、几何图可保留位图并标 retained non-diagram”。不猜描手写标签、不伪造矢量。**这是全章唯一残留的 `\includegraphics`。** |
| Figure 10.7 | 161 | `figure10-7.png` | `figure` 内 `tikzpicture` | 流形 M 的锥：红色原流形闭曲线（花生/扁椭圆状）、底线汇于底端黑点、扇形射线、中央轴上半实线/下半点线；线色与点线对应原图。 |

**编号图小计：旧有 6 幅中 5 幅重绘为 TikZ，1 幅（10.6）保留非图手稿位图；10.4 原缺，只有图题。旧 Figure 10.6 PNG 及其 `_prev` 文件均未删除。**

---

## 5. `array` 25 个：逐一分类与改写

> 分类结论：25 个全是“对象+态射/关系箭头/图形版式”，**没有**普通矩阵、分段映射、普通表或纯等式对齐。全部删除 `array`，改真 TikZ。新形式：`tikzcd` 20 个；`tikzpicture` 5 个（含图形版式 10.1、10.12、10.70、10.81、10.83）。

| 式号 | 原 PDF 页 | 旧 array 内容 | 新形式 | 核对/说明 |
|---|---:|---|---|---|
| (10.1) | 133 | 三列 `\psi_0\in H_{t_0}\xrightarrow{\mathcal{O}}\mathcal{O}*\psi_0\in H_{t_1}` | `tikzpicture` | 按原 PDF p133 真实示意图：水平右向时间轴、3 个黑点、中央上方红色 `\mathcal{O}`、左点下 `\psi_0\in H_{t_0}`、右点下 `\mathcal{O}*\psi_0\in H_{t_1}`。旧 array 把原图压成单箭头，新图恢复时间线。 |
| (10.12) | 134 | 2×2 方块：上 ev、左 Tr 向下、右 id 向下、下 Σe_i⊗e^i | `tikzpicture` | **旧译结构错误，已按原 PDF p134 重绘**：原文不是一般交换方块，而是对偶/维数的三角+曲线图。节点：上左 `V\otimes V^*`、上右 `\mathbb C`、下左 `\mathbb C`、下中 `\End(V)`；边：上 `ev` 向右到 ℂ；下 `\mathrm{id}` 向右；下左 ℂ 斜向右上到 `V\otimes V^*`，标 `\sum e_i\otimes e^{i}`；`\End(V)` 斜向右上到右上 ℂ，标 `\mathrm{Tr}`；ℂ(左下) 底部大弧形箭头绕行到右上 ℂ，下标注 `\mathrm{Tr}(\mathrm{id})=\dim(V)`；`V\otimes V^*` 与 `\End(V)` 之间为竖直双线等号。方向/上下标均照原文。**见 §6 关于旧 Tutor Note 的冲突提示。** |
| (10.29) | 137 | 三列三角阵列 `\Bord_2→\mathcal C`，`\searrow` 到 `\mathrm{Cat}_{\C}`，`\mathcal C\downarrow` | `tikzcd` | 三角：上横 `\Bord_2\to\mathcal C`、斜 `\Bord_2\to\mathrm{Cat}_{\C}`、右竖 `\mathcal C\to\mathrm{Cat}_{\C}`；节点文字照旧稿。 |
| (10.40) | 140 | 五列带 `\xrightarrow{F}`、`\xrightarrow{\mathrm{Shv}}`、`\searrow\swarrow` 和下方标签 | `tikzcd` | 链 `\Bord_2^{\mathrm{or}}\xrightarrow{F}\mathrm{Grpd}\xrightarrow{\mathrm{Shv}}\mathrm{Cat}_{\C}`，下方弯箭头 `\mathcal Z=\mathrm{Shv}(F(-))`；用 `bend right` 真实弧箭头，不再用斜箭头字符拼三角。 |
| (10.49) | 141 | 三列 span：上中 `\Loc_G M`，`\swarrow\searrow` 到 `\Loc_G N_{\mathrm{in}},N_{\mathrm{out}}` | `tikzcd` | 上节点向左右下各一向外箭头；下左右节点 `\Loc_G N_{\mathrm{in}}`、`\Loc_G N_{\mathrm{out}}`。 |
| (10.54) | 142 | 三列：右上 `X/G`，左下 `\partial\Sigma`，`\nearrow`、`\Big\downarrow`、下横到 `\mathrm{pt}/G` | `tikzcd` | 三角：`\partial\Sigma\to\mathrm{pt}/G` 底横、`\partial\Sigma\arrow[ur]` 斜到 `X/G`、`X/G\arrow[d]` 竖到 `\mathrm{pt}/G`。 |
| (10.56) | 142 | 三列方块：`\partial\Sigma\to Z`，两下箭头，下横 `\Sigma\xrightarrow{\varphi}Y` | `tikzcd` | 标准交换方块；底箭头标 `\varphi`（上方）。 |
| (10.58) | 143 | 单列上下 `Z`、`\downarrow`、`Y=\mathrm{pt}/G` | `tikzcd` | 单竖箭头。 |
| (10.59) | 143 | 三列纤维积方块：`X→Z`，两下箭头，`\mathrm{pt}\to Y=\mathrm{pt}/G` | `tikzcd` | 标准方块。 |
| (10.60) | 143 | 单列 `Z=X/G`、`\downarrow`、`Y=\mathrm{pt}/G` | `tikzcd` | 单竖箭头。 |
| (10.62) | 143 | 三列方块：`\partial\Sigma\xrightarrow{\widetilde\varphi_\partial}X/G`，两下箭头，`\Sigma\xrightarrow{\varphi}\mathrm{pt}/G` | `tikzcd` | 保留两个上/下标：上 `\widetilde{\varphi}_{\partial}`、下 `\varphi`。 |
| (10.64) | 143 | 单列 `\mathcal P`，`\downarrow` 旁标 `{\scriptstyle G}`，下 `\Sigma` | `tikzcd` | 竖箭头，标签 `G` 在箭左；下 `\Sigma`。 |
| (10.65) | 143 | 单列 `P\vert_{\partial\Sigma}\times^G X`、`\downarrow`、`\partial\Sigma` | `tikzcd` | 竖箭头，含上标 `G`、下标 `\partial\Sigma`、`\times^{G}` 原样。 |
| (10.67) | 144 | 三列方块 `T→X_2/G`，两下箭头，`X_1/G\to\mathrm{pt}/G` | `tikzcd` | 标准方块，下标 1、2 保留。 |
| (10.69) | 145 | 三列方块 `H\backslash G/K\to\mathrm{pt}/K`，两下箭头，`\mathrm{pt}/H\to\mathrm{pt}/G` | `tikzcd` | 标准方块，左右斜杠与 H/K 位置保持。 |
| (10.70) | 145 | `H\backslash G/K=` 后三列 `\bullet\longrightarrow\bullet` 与上 `\mathrm{pt}/G`、下 `\mathrm{pt}/H,\mathrm{pt}/K` | `tikzpicture` | 按原 PDF p145 高清：**两黑点之间为普通无箭头线段**（旧 array 的 `\longrightarrow` 多画了箭头，已按原文改正）；上中 `\mathrm{pt}/G`、左点下 `\mathrm{pt}/H`、右点下 `\mathrm{pt}/K`，间距放宽避免标签相撞，句末句号按原页补。 |
| (10.81) | 147 | `\mathcal H_{G\times G,G}=\mathcal Z_{G\times G}` 后用三列 array 画 `G\times G`、`\bullet-\!-\!-\!\bullet`、下两端 `G,G` | `tikzpicture` | 整个等式改写为单个 `tikzpicture`：左侧公式与 `\Biggl(`、右侧 `\Biggr),` 均为可排版数学节点；中间线段两点、上方 `G\times G`、两端下方 `G`；无 array。 |
| (10.83) | 147 | `\Loc_G\!\left(\begin{array}{c}G\\ \text{p147\_d2}\\ G\end{array}\right)` | `tikzpicture` | 圆+左右两黑点，圈上 `G`、圈下 `G`，整体仍为 `\Loc_G\!\left(...\right).`；去掉 array 与行内 PNG。 |
| (10.146) | 158 | 三列 span：上中 `\mathrm{Map}(M,X)`，`\swarrow\searrow` 到 `\mathrm{Map}(\partial_{\mathrm{in}},X)`, `\mathrm{Map}(\partial_{\mathrm{out}},X)` | `tikzcd` | 两向外下箭头；in/out 下标保留。 |
| (10.210) | 169 | 单列 `\mathrm{Map}_{\mathrm{lc}}(N,\mathcal M_{\mathcal Z}^1)`、`\downarrow{\scriptstyle\mathrm{ev}_x}`、`\mathcal M_{\mathcal Z}^1` | `tikzcd` | 竖箭头标 `\mathrm{ev}_x`；节点上标 1、下标 Z、lc 原样。 |
| (10.238) | 173 | 三列三角：`\{\mathcal O\}\xrightarrow{i}\mathrm{Pic}`，`\searrow{\widetilde\pi}` 到 `\widetilde{\mathrm{Pic}}`，右 `\uparrow{\widetilde\pi}` | `tikzcd` | 三节点三角：顶横 `\xrightarrow{i}`、斜下 `\widetilde\pi`、右边向上的 `\widetilde\pi`；两个 π 都带波浪号。 |
| (10.253) | 175 | 三列 span：上中 `\mathrm{Hecke}_x=\Bun_G(C\sqcup_{C\setminus x}C)`，下左右 `\Bun_G(C)` | `tikzcd` | 上节点长公式，二向外下箭头到同字母左右 `\Bun_G(C)`；下标 `C\setminus x` 保留。 |
| (10.263) | 176 | 单列 `\Bun_G(C,x)`、`\downarrow{\scriptstyle G(\mathcal O_x)}`、`\Bun_G(C)` | `tikzcd` | 竖箭头，`G(\mathcal O_x)` 在左。 |
| (10.265) | 176 | 三列：`\Bun_G(C,x)\to G(K_x)`；第二行左 `\Bun_G(C)` 上有 `\downarrow{\scriptstyle G(\mathcal O_x)}`；右侧无箭头 | `tikzcd` | 仅上横、左竖两箭头（右上 `G(K_x)` 无向下箭头，保持原图缺角方形）；标签 `G(\mathcal O_x)` 在左竖旁。 |
| (10.275) | 177 | 三列 span：上中 `\mathrm{Hecke}^k_x`，`\swarrow\searrow` 到 `\Bun_n(C)`, `\Bun_n(C)` | `tikzcd` | 两向外下箭头；上标 k、下标 x、Bun 下标 n 保留。 |

**array 小计：原 25 → 新 `tikzcd` 20 + `tikzpicture` 5；保留 array 0；新源中 `\begin{array}` 0。**

---

## 6. 对照原文/旧译发现的问题与处理（交审读组/lead）

1. **(10.12) 旧译 array 结构失真（高优先）**：旧译把原文三角维数/求值图改成一个可能被误读为交换方块的 2×2 array（上 ev、左 Tr↓、右 id↓、下 Σ…）。原 PDF p134 实为：`V⊗V* --ev--> ℂ`；`ℂ --id--> End(V)`；`ℂ` 斜升到 `V⊗V*` 标 `Σ e_i⊗e^i`；`End(V)` 斜升到右上 `ℂ` 标 `Tr`；下方绕行弧 `Tr(id)=dim(V)`；`V⊗V*` 与 `End(V)` 间竖直双线等号。已按原文重绘。**旧 `% [Tutor Note: （10.12）的四个箭头分别是……]` 仍在共享 ch10.tex 第 201 行（式在 184 行起），其内容描述旧方块，现与新图不一致；机械组未改正文/批注，请高智能组/lead 决定同步改写该批注。**
2. **(10.70) 旧 array 多箭头**：旧 array 用 `\longrightarrow`；原 PDF p145 高清渲染显示两黑点间是无箭头线段。已改普通线段，补原页句末句号。
3. **(10.74)/(10.76) 旧图错配**：旧译 (10.74) 嵌入 `p146_d4.png`，该 PNG 实为 K,K,K 标签（对应原 (10.76) 的图）；原 (10.74) 应为 `X_3,X_2,X_1`。今 (10.74) 重绘为 X 标签 chaps；(10.76) 原为中文占位 `\text{……}` 的说明，今恢复原 PDF p146 的 K,K,K 矢量 chaps 图。
4. **(10.108)–(10.110) 旧译为一条三合一 PNG + 三行文字占位**：原 PDF p152 是三个独立编号图。今删除 `p152_d3.png` 条带调用，三式各自为真矢量图，式号/顺序/上下文文字未动。
5. **(10.248) 旧译连接符 `;`**：原 PDF p174 为波浪右箭头；已恢复 `\rightsquigarrow` 并补句号。
6. **旧 PNG 裁件缺外置标签**：`p147_d3` 缺左外 `G,\frac GG,G`（10.84）；`p148_d1` 缺外置上下 `G`（10.85）；`p155_d1` 缺 `V,W`（10.127）；`p157_d2` 缺 `N^{n-2}\times I` 与竖排 `\times I`（10.138）；`p159_d2` 缺红色 `\mathcal Z` 与 `M\times I`（10.155）；`p146_d1/d2` 缺 `X_3,X_2,X_1`（10.72）；`p142_d1`、`p144_d1/d3` 等界面半圆盘旧裁件未含外部标签（10.52/10.66/10.68）；`p134_d3` 顶端 V 字被上缘截断（10.10）。均按原文高清页补全，未改符号。
7. **旧图未被正文引用的旁证不影响范围**：`figures\inline` 另有 p171_d1 等 ch10 未引用资产；未使用、未删除、未替换。`figure10-3_prev.png`、`figure10-6_prev.png` 同样保留在原资产目录。
8. **正文原有原生 LaTeX 彩色/线形图未动**：(10.18)、(10.34)、(10.35)、(10.51)、(10.53)、(10.126)、(10.139) 等由 `\textcolor`、`\rule`、`\bullet`、`\longrightarrow` 等直接在正文排版，非 PNG/array，已是可编辑源码，故保留原貌。

---

## 7. 低置信/示意性重绘与未决项（不猜造，交验收复核）

以下均为**无文字标签的几何/拓扑插画**，新图为真 TikZ，但轮廓/走线是依据旧 PNG 与原文页肉眼对照后的**示意性矢量近似**，不声称逐像素或逐交叉同痕；数学关系文字不受影响：

- **(10.167) 辫图**：原 `p163_d3.png` 是三股线在上下两椭圆边界之间多次交织的手绘图；新图保留“上下椭圆+三股线+两处以上下压交叉（over/under）”的辫图语义，但交叉次数/具体走线做了简化，非原图逐交叉复刻。无标签、无方向箭头。若验收要求逐交叉完全一致，请高智能组/lead 退回重描。
- **(10.108)/(10.110) 裤配边的复合**：原 `p152_d3.png` 上、下两幅为立体手绘多交叉曲面。新图用同一“灰裤”旋转/平移后沿共同灰椭圆管拼接来示意先左后右/先右后左两种结合方式；保留“两裤粘一管、外边界四条”的拓扑含义，但开口朝向、重叠椭圆与轮廓为近似。中间 (10.109) 三孔圆盘直接可辨，无低置信。
- **Figure 10.1**：双色两叶轮廓用两叠合圆叶近似原图细颈花生形；颜色、两叶、每叶眼形裂缝、接缝内侧虚线均保留，轮廓非逐点复原。
- **(10.179)/(10.182) 杯/锥与球**：杯形用平滑三次曲线灰体+白椭圆口示意；球用深灰圆盘+右实/左虚子午线示意。开口朝向/两杯相对/镜像与原文一致；立体阴影未复刻。
- **(10.181) 圆柱、(10.248) 三维柱与右侧坍缩曲面、(10.255)/(10.256)/(10.184) ravioli/UFO**：均为线框示意复刻；内部小虚线/点线环数量与间距可能略有出入，但外部轮廓、主要实/虚线、中央鼓包、两叶/圆孔/洞等关键构件与原文对应。
- **Figure 10.6（保留位图，非重绘）**：原始手稿字迹模糊（部分手写标签不能确定性辨认），故按规程保留原 PNG 并登记 `retained non-diagram`；这是全章唯一未矢量化项，非低置信猜测。

---

## 8. 编译自检与验收数据

- 私有编译命令：`latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex`（在 `回炉工程\回炉记录\build_D3\` 内；先重建基线，再重建后 ch10，多遍至稳定）。最终 `latexmk` **退出码 0**；源文件行号式报错 0；未定义控制序列 0；`Missing character` 0；未定义引用/标签 0；最终 `Rerun to get` 警告 0。
- **页数：314**（`pdfinfo build_D3\main.pdf`，A4）。重编本 ch10 占 PDF 第 133–172 页；原 PDF ch10 为 133–178 页。
- **Overfull `\hbox`：2 条（全私有文档总计），且与未改 ch10 的基线完全相同**。两条均为 `main.log` 中 `lines 313--314`（10.19789pt）与 `lines 381--382`（15.83754pt）的旧警告，位于其他文件（文字为“类似物”“相对上同调”等，不在本 ch10 图表范围）；用原 ch10 重编的 `build_D3\_baseline_private.log` 同为 2 条、同数值；改后 ch10 新增 Overfull **0**。Underfull `\hbox` 10 条，与基线相同（非 ch10 新图产生；新图未报任何 Overfull/Underfull box）。
- 编译后 PDF 未见行内图丢失；`figure10-6.png` 仍正常显示（重编本第 151 页）。旧位图资产全部保留。
- 视觉核对：原 PDF 133–178 共 46 页全部渲染查阅；新私有 PDF ch10 全部页（133–172）逐页查看局部/全页；对首轮发现的标签相碰/等号压图/双线伪影已修正并重渲染确认：
  - (10.10) 下段 `V` 标签右移避开左凸弧；
  - (10.12) 重排弧线与 `Tr(id)=dim(V)`，无重叠；
  - (10.70) 改无箭头线并放宽标签间距；
  - (10.105)/Figure 10.5 等号与圆盘不再压叠；裤形左闭边伪线去除（改 `\fill` + 仅画外轮廓两段弧）；
  - (10.255)/(10.256)/(10.270)/(10.184) ravioli 图标简化掉误加的叠层虚线，清晰可读。
- 最终共享文件与私有编译副本 sha256 完全一致（`625617A5…EBC523`）；共享原 ch10 备份 `_orig_ch10.tex` sha256 `9c2759cc…`。只写了共享 `源码\chapters\ch10.tex` 一处源码 + 本台账 + 私有 `build_D3` 产物/证据。

### 最终计数汇总

| 量 | 数值 |
|---|---:|
| 已重绘原始图类对象 | 53（`\diageq`25 + `\diagram`2 + 行内碎片21 + 编号图5） |
| 由原 array 改写的图 | 25（`tikzcd`20 + `tikzpicture`5） |
| 处理对象合计 | 78 |
| 新源 `\diageq` / `\diagram` 残留 | 0 / 0 |
| 新源行内图残留 | 0 |
| 新源编号图 `\includegraphics` 残留 | 1（`figure10-6.png`，retained non-diagram 手稿） |
| 保留的普通矩阵/纯等式 `array` | 0（原 25 个全为关系图） |
| 私有编译退出码 | 0（latexmk / xelatex，多遍稳定） |
| 私有 PDF 页数 | 314 |
| Overfull `\hbox`（全文档/基线） | 2 / 2（均非 ch10；ch10 新增 0） |
| Underfull `\hbox`（全文档/基线） | 10 / 10 |
| Missing character / undefined | 0 / 0 |

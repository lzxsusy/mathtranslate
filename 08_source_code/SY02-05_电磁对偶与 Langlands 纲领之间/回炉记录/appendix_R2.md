# appendix_R2.md — R2（第 7–12 章）对旧 Tutor Note 的附录更正

> **范围与边界**：第二阶段第一批仅 ch07–ch09。高智能审读组不得直接改共享 `源码/appendix_notes.tex`；本文件记录 canonical 中已更正的两条旧 Tutor Note 在旧附录里的定位、原因和**可直接整段替换**的文本，供 `lead` 合并进 `appendix_notes.tex`。两条均属确定错误：一条因回炉校正正文后原文“照留”的说明已过时，一条是旧注自己把 \((\C^\times)^g\) 当作正确事实重复。
>
> **旧段行号**均按 2026-12-25 00:47 读取的共享 `源码/appendix_notes.tex`（1,073 行、92,935 bytes）；合并前请以“章节标题＋旧段文字”再定位，勿只依赖行号。

## A-R2-01｜ch07《特征层》旧注 (7.31)：“照原文保留箭头”的说明已由回炉更正

- **旧段定位**：共享 `appendix_notes.tex` §“几何类域论”→§“特征层”，第 446–449 行的 `quote`（段落旧文为第 448 行，整段在 `\begin{quote}\small` 与 `\end{quote}` 之间）。对应旧稿 `ch07.tex` 旧 Tutor Note（原第 308–313 行，D2 落盘后同位置）；回炉后 canonical 已就地改写为“Tutor Note（回炉更正）”。
- **旧文首句**（定位用）：“式 (7.31) 原文用右箭头 ‘\(\to\)’ 把 L\(\chi\)|x 与 \(\chi\)(L) 连接起来……此处照原文保留箭头，理解时按张量积。”
- **更正原因**：旧稿把原文笔误照录为 \(\to\)。本批已按原文本身可独立判定的 (7.30) 校正 canonical 式 (7.31) 的箭头为张量积 \(\otimes\)，故附录中“此处照原文保留箭头”不再是真的；同时补记 (7.33) 的 \(L\) 应按 (7.30) 读作 \(L_\chi\)（原式保留，可见批注 N02 校准）。旧注后半段关于 \(\operatorname{Tot}(\chi)^\times\) 与 \(\operatorname{Ext}^1\) 的说明仍成立，应保留。
- **处理方式**：**【回炉更正】整段替换**第 448 行的段落；保留外层第 446–449 行的 `quote` 环境与 `\small`，不要改章节标题。

完整替换文本（纯文本风格，与原附录一致；放在 `\begin{quote}\small` … `\end{quote}` 之间）：

```tex
式 (7.31) 原文用右箭头 “$\to$” 把 $L_\chi|_x$ 与 $\chi(L)$ 连接起来；由 (7.30) 应读作张量积 $\chi(L(x))\simeq L_\chi|_x\otimes\chi(L)$。这是原文的笔误（源文 p.92），【回炉更正】回炉版正文已将该箭头校正为 $\otimes$，并在紧邻可见批注重申理由；另 (7.33) 原文的 $L\boxtimes\chi$ 应按 (7.30) 读作 $L_\chi\boxtimes\chi$。另 (7.26) 中的 $\operatorname{Tot}(\chi)^{\times}$ 是把 $k^\times$-torsor 去掉零截面得到的 $k^\times$-丛；说 $A_\chi$ 是阿贝尔群即该 torsor 有群结构，等价于 $\chi$ 给出 $\operatorname{Pic}$ 到 $B\GG_m$ 的同态，即 $\operatorname{Ext}^1$ 类。
```

## A-R2-02｜ch08《几何 CFT》旧注：把 \(\Loc_1(C)\) 误写成 \((\C^\times)^g\)

- **旧段定位**：共享 `appendix_notes.tex` §“谱分解 2.0：Tannakian 重构”→§“几何 CFT”，第 490–492 行的第二个 `quote`（旧文为第 491 行）。对应旧稿 `ch08.tex` 旧 Tutor Note（D2 落盘后第 887 行）；回炉后 canonical 第 887 行已改写为“Tutor Note（回炉更正）”，正文同段两处指数已改为 \(2g\)。
- **旧文首句**（定位用）：“注意 Conn1 C与 Loc1(C)虽然作为实流形都同胚于 (S1)2g×纤维，但前者是 Cg 上的仿射丛……后者是 (C×)g（仿射簇）。”
- **更正原因**：原文 PDF p.113 确实把两处印成 \((\C^\times)^g\)，但同章 (8.140) 已给出 \(\Loc_1(C)=H^1(C,\Z)\otimes\C^\times\)，而 \(H^1(C,\Z)\simeq\Z^{2g}\)（式 (8.137)、(8.140)，PDF pp.112）。故秩一局部系统环面是 \((\C^\times)^{2g}\)，复维数 \(2g\)。旧注不但照录，还说“后者是 \((\C^\times)^g\)（仿射簇）”，把错误当正确事实重复。de Rham 侧 \(\mathrm{Conn}^\flat_1 C\to\mathrm{Jac}\) 的纤维复维数是 \(g\)，底 \(\mathrm{Jac}\) 的复维数也是 \(g\)，总复维数为 \(2g\)，与 Betti 侧不矛盾；“作为实流形都同胚于 \((S^1)^{2g}\times\)纤维”的旧表述也不精确，回炉注不再用这句。
- **处理方式**：**【回炉更正】整段替换**第 491 行的段落；保留外层第 490–492 行的 `quote` 环境，不改前一注（第 487 行“用纤维维数 \(g\)”的说明本身仍成立）。

完整替换文本（放在 `\begin{quote}\small` … `\end{quote}` 之间）：

```tex
注意 $\mathrm{Conn}^{\flat}_1 C\to\mathrm{Jac}$ 是复 $g$ 维仿射纤维的丛，底 $\mathrm{Jac}$ 的复维数也为 $g$，总复维数同为 $2g$；前者是 $\C^g$ 上的仿射丛（带复结构、属于代数几何对象），而 $\Loc_1(C)\simeq(\C^\times)^{2g}$ 是仿射簇。由 (8.140)，$\Loc_1(C)=H^1(C,\Z)\otimes\C^\times\simeq(\C^\times)^{2g}$，因为 $H^1(C,\Z)\simeq\Z^{2g}$；不能把 Betti 侧环面写成 $(\C^\times)^g$。【回炉更正：原文及旧注此处误作 $(\C^\times)^g$，回炉版正文已按 (8.140) 校正为 $(\C^\times)^{2g}$。】作者借此说明 de Rham 与 Betti 两侧的几何性质相反。
```

## A-R2-03｜ch10《态空间》旧注 (10.12)：“四个箭头”的方块读法错误

- **旧段定位**：共享 `appendix_notes.tex` §“拓扑场论中的算子与缺陷”→§“态空间”，第 540–542 行的第二个 `quote`（旧文为第 541 行）。对应旧稿 `ch10.tex` 旧 Tutor Note（D3 重绘后仍在 `(10.12)` `\end{equation}` 之后、旧约第 201 行）；回炉后 canonical 已改写为“Tutor Note（回炉更正）”，并在图后紧邻插入可见 N07。
- **旧文首句**（定位用）：“（10.12）的四个箭头分别是：上边 ev、左边 Tr（从 V⊗V* 到 C）、右边 id（从 C 到 End(V)）、下边 Σi ei⊗ei。注意左右两条竖边的方向不同，容易画反……”
- **更正原因**：D3 已按原文 PDF p.134 将式 (10.12) 重绘为**三角恒等图＋绕行弧＋双线恒等号**。原文并没有“左 Tr 向下、右 id 向下”的交换方块：上边是 \(\mathrm{ev}:V\otimes V^*\to\C\)，下边是 \(\mathrm{id}:\C\to\End(V)\)，左下是 \(\mathrm{coev}:\C\to V\otimes V^*\)，右边斜升的是 \(\mathrm{Tr}:\End(V)\to\C\)，中间是 \(V\otimes V^*\simeq\End(V)\) 双线，底弧是 \(\mathrm{Tr}(\mathrm{id})=\dim V=\mathrm{ev}\circ\mathrm{coev}\)。旧注对错图逐箭赋义，必须整段撤销改写；新图代码是 D3 的，R2 未动。
- **处理方式**：**【回炉更正】整段替换**第 541 行的段落；保留外层第 540–542 行的 `quote` 环境。

完整替换文本（放在 `\begin{quote}\small` … `\end{quote}` 之间）：

```tex
原文 (10.12)（物理 PDF p.134）是一张三角恒等图，不是旧注所说的“四个箭头”交换方块。上边是 $\mathrm{ev}:V\otimes V^*\to\C$；下边是 $\mathrm{id}:\C\to\End(V)$，$1\mapsto\mathrm{id}_V$；左下 $\C$ 斜升到 $V\otimes V^*$，标 $\sum_i e_i\otimes e^i$（余求值）；$\End(V)$ 斜升到右上 $\C$，标 $\mathrm{Tr}$；$V\otimes V^*$ 与 $\End(V)$ 之间是恒等同构（双线）；下方绕行弧是复合 $\C\to\End(V)\to\C$，其值为 $\mathrm{Tr}(\mathrm{id})=\dim V=\mathrm{ev}\circ\mathrm{coev}$。【回炉更正：旧注“左 Tr 向下、右 id 向下”的读法已撤销；D3 已按原图重绘，见紧邻可见批注。】
```

## 核对清单

| 编号 | canonical 更正 | 旧附录需替换 | 是否需改共享附录（由 lead 执行） |
|---|---|---|---:|
| A-R2-01 | `ch07.tex` N02 后旧 Tutor Note 已改写；式 (7.31) 已由 \(\to\) 校正为 \(\otimes\) | §几何类域论/特征层，旧第 448 行整段 | 是 |
| A-R2-02 | `ch08.tex` N04 后旧 Tutor Note 已改写；正文两处 \(g\to2g\) | §谱分解 2.0/几何 CFT，旧第 491 行整段 | 是 |
| A-R2-03 | `ch10.tex` D3 新图后旧 Tutor Note 已改写并加 N07；未动 D3 图码 | §拓扑场论中的算子与缺陷/态空间，旧第 541 行整段 | 是 |

R2 的条目共 **3 条**。初版曾记“R2 未编辑共享附录”；领导后续授权 R2 为唯一整合者，最终合入情况以文末“整合回执”为准。除以上三条外，ch07–ch12 未判出需替换的其他旧附录段落。新增的可见 `reforgenote` 不属于旧 Tutor Note 汇编，不移入本附录。

## 整合回执（领导授权 R2 为唯一整合者后执行）

- **授权与范围**：第二阶段收尾，lead 授权 R2 直接修订共享 `源码/appendix_notes.tex`，合入 `appendix_R1.md`、`appendix_R3.md` 已终稿的确定旧注更正，以及 R2 本文件 3 条。未改任何正文可见注或章节，仅改共享附录；备份在 `_R2_work/before_stage2/appendix_notes_before_R2_ch10_12.tex`。
- **实际动作**：**原位整段替换 28 条 = R1 5 条 + R3 20 条 + R2 3 条**；全部在被替换段开头加 **`【回炉更正】`**，并在附录开头导言（现第 11–12 行）加“回炉说明：2026-12-25 回炉审读已在原位更正或追补若干旧注；以下标有【回炉更正】的条目及回炉版正文中的可见批注为准。”未采用追加重复段，故无双重旧段；**未合并 R1 明标未决保留的 B2（ch05 定理 2 后旧注）**，未将任何未决升格为定论。
- **定位与完整性校验**：脚本 `_R2_work/integrate_appendix.py` 在替换前逐条断言“旧段行号＋旧段开头检索键”命中且不是 LaTeX 命令/已修订段；R3 从终稿抽取 20 个 `latex` 代码块、R2 从本文件抽取 3 个 `tex` 代码块，块数均断言为 20/3。R1 五段按终稿文字合入，仅把 Markdown 中裸露的上下标/下划线改为与原附录兼容的行内数学（不改措辞、不加结论）。R1 每条只取“完整替换文字”一次，未同时追加其备选【回炉更正】段。
- **新附录规模**：旧 1,073 行、225 个 `quote` 段落、0 个 `【回炉更正】`；新 **1,074 行、225 个 `quote` 段落**（仍一一对应原旧注，无新增/删除 quote 条目）、**28 个段首标记**（另有 2 处标记在 R2 替换文内部，全文共 30 次 `【回炉更正】`）。旧错误关键词“四个箭头分别是”“这里伴随的方向容易记反”“作为实流形都同胚于”等扫描均为 0。目标文件 99,595 bytes，SHA-256 `FE186C57FA0DC1EAD861E552C50FD8C79DB10926585712A81161B62A322F0805`。
- **合并后 clean 私有编译**：`_R2_work/build_R2_final` 是从 canonical 重新完整复制、删除旧 aux/xdv 后 `latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex`，**exit 0，322 页**，`Missing character` 0，`Undefined control sequence` 0，未定义引用 0，`Rerun` 0；`Underfull \\hbox` 13；`Overfull \\hbox` **仍为 2**，仅为旧 `appendix_notes.tex` 所在段的两条（日志行号 314–315、382–383，因新增导言行整体 +1；宽度仍 10.19789pt、15.83754pt），**没有因 28 条替换新增 Overfull**。已渲染检查附录 pp.291–292、303、308（以及前批 R2 与新增正文页），导言、R1/R2/R3 替换段与行内数学均正常显示。
- **产物一致性**：编译副本与共享 canonical 的 ch07–12 六文件及 `appendix_notes.tex` 逐文件 SHA-256 相等。R2 最终产物索引：canonical ch07/08/09/10/11/12 均已在位；报告 `review_R2.md`；本文件；私有成品 `_R2_work/build_R2_final/main.pdf`。

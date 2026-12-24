# SY02-05 回炉 R2 审读报告（第 7–12 章）

> **阶段与状态**：第一阶段只读草案，2026-12-25。已完整读取《回炉作业规程》；独立核对旧稿 `ch07.tex`–`ch12.tex` 与作者 2021 PDF。**尚未修改任何 `chapters/*.tex`，尚未向共享源码插入批注或编译整书。** 仅另在 `_R2_work/smoke_notes/` 对 14 条批注源码做了私有语法冒烟（见 §4.0）。等 `lead` 下达第二阶段指令后再落盘到章节并做私有编译验收。
>
> **配套草案**：本文件第 4 节是 14 条可直接插入的 `reforgenote` 原文与锚点；`回炉工程/资料卡/原料_R2.md` 是与之配套的 14 张卡片。提取、渲染的私有中间文件只在 `回炉工程/回炉记录/_R2_work/`。

## 0. 范围、证据口径与总评

### 0.1 页码口径（先看这一条）

规程第 12–24 行的章范围与作者 PDF 的实际物理页有统一的 **−1 偏差**：每章开出的一页没有列入。用 `pdftotext -f N -l N` 和 `pdfinfo` 逐页核对，六章实际范围为：

| 章 | 实际 PDF 物理页 | 含章题的首页 | 规程所列范围 | 结果 |
|---|---|---|---|---:|
| 7 | 89–94 | p.89 `Chapter 7` | 90–94 | 少 p.89 |
| 8 | 95–114 | p.95 `Chapter 8` | 96–114 | 少 p.95 |
| 9 | 115–132 | p.115 `Chapter 9` | 116–132 | 少 p.115 |
| 10 | 133–178 | p.133 `Chapter 10` | 134–178 | 少 p.133 |
| 11 | 179–206 | p.179 `Chapter 11` | 180–206 | 少 p.179 |
| 12 | 207–221 | p.207 `Chapter 12` | 208–221 | 少 p.207 |

本报告的“原文 p.N”**一律是 PDF 物理页**（`pdftoppm -f N` 的 N）。作者正文印刷页码通常为物理页 −1；旧稿注释里的“源文 p.91/92”等有时指印刷页码。**我实际多读了六个章开页，未把规程的少一页误当原文缺页。** 关键公式不只用 `pdftotext`：已打开并人工看图核对了 p.90–93、107–108、113–114、130–132、134、210、219（其余用逐页 `-layout` 文本、前后公式号与内部一致性交叉核验）。

### 0.2 总量与判断标准

- 覆盖：旧稿 6 章共 5,892 行（按本次读取的各文件末行号计）、原文 133 个物理页（含六个章开页）；逐章核了定义、定理、编号公式、箭头/包含方向、术语、`keytakeaways`、`sectionkey` 与代表性旧 Tutor Note。
- 旧译整体：正文相当忠实，大多数旧 Tutor Note 经核是对的，**不是“为改而改”的对象**。但旧稿不是无错：发现 **9 项确定错误**（5 项为旧稿重排/概括自身失真，4 项为原文已误而旧译照录且未校正），**8 项疑似或未决**，**3 项低风险可读性建议**。最重的是 **D05：式 (10.12) 的维数/迹图被排成一般不可交换的方块，且旧 Tutor Note 把这个错图“解释圆了”**；另有 (8.147) 的 \(g\) 应为 \(2g\)、Bruhat–Tits 树上格包含方向写反等实质错误。
- “确定错误”只用于有原文逐字/逐图证据、且数学上可独立判定者；“疑似/未决”不妄改；“可读性”不升格成错误。原文本身的笔误与旧译新引入的误排分别标明，不把作者的问题说成译者的，也不拿“忠实原文”替错误背书。

### 0.3 判定索引

| 编号 | 位置（旧稿；PDF 页） | 一句话判定 | 第二阶段建议动作 |
|---|---|---|---:|
| D01 | ch07:185–187 概括块；(7.20)，p.92 | 概括漏掉因子 \(\chi_E(L)\) | 改概括块；加 N01 |
| D02 | ch08:7–8 vs 136–142，定理 4/(8.27)，p.98 | 定理 4 的适用范围被章首概括说反 | 改概括块；加 N03 |
| D03 | ch08:887 两处、888 旧注；(8.147)，p.113 | \((\C^\times)^g\) 应为 \((\C^\times)^{2g}\) | 改两处并重写旧注；加 N04 |
| D04 | ch09:778、782；(9.122)–(9.123)，p.130 | 格的包含方向写反 | 校正并加 N05；同时校正文句 |
| D05 | ch10:75–83；(10.12)，p.134 | 三角维数图被误排成非交换方块，旧注随之失真 | 重画为三角/正确交换图，删改旧注；加 N07 |
| D06 | ch10:691；(10.99)，p.149 | 右端 \(O_y\) 漏撇，应为 \(O'_y\) | 直接补撇（低风险） |
| D07 | ch10:1091–1092、1228 概括块；原文 p.162、164、171–172 | 余维/链环维数概括错，四维线算子不是余维 2 | 改两处概括；加 N08 |
| D08 | ch11:136；(11.21)，p.181 | \(t^{-N}\) 与 \(t^N\) 的夹逼方向写反 | 校正并加 N11 |
| D09 | ch12:611–614；(12.87)，p.219 | \(\End\) 缺 \(G(\F_q)\)-等变下标，等式按字面不成立 | 加等变下标或等效说明 |
| S01 | ch07:301；(7.33)，p.93 | 花体 \(L\) 应为 \(L_\chi\)，否则类型不合 | 不改公式也可，加 N02 校准；或在校勘本说明 |
| S02 | ch09:786–788；(9.124) 及“等价关系”句，p.130 | 方向确定不可能；正确改写与“等价关系”原意未决 | 只存疑，N05 仅提醒重写，不猜公式 |
| S03 | ch09:456–458；(9.73)，p.124 | 未说明对角作用；共轭读法错，左乘读法对 | 加 N06；不改公式 |
| S04 | ch09:815（(9.126) 后），p.132 | “仿射 Grassmann 形”指顶点集还是整棵树有歧义 | 建议明说“顶点集”；不把整树称 ind-概形 |
| S05 | ch11:176，Remark 71，p.183 | “甚至是同胚”比正文所示同伦等价强得多，未获证实 | 仅存疑，待核 [PS86]；不擅自改成同胚或删 |
| S06 | ch11:711；(11.114)，p.194 | `pt/B=G\backslash G/B` 记号按字面不成立，原意未决 | 仅标疑，交作者/lead |
| S07 | ch10:1191–1200、1759；原文 p.164、177、197 | 从 \(\operatorname{Conf}_2\) 单连通直接称四维线算子 \(E_\infty\)/对称，论证过强；作者自己说球谱上只 \(E_3\) | 保留原文，加条件说明或待核；不径改数学结论 |
| S08 | ch12:691；(12.100)，p.221 | \(H^\vee\) 未定义，按上下文应为极大环面 \(T^\vee\) | 加 N14；是否直接改符号由 lead 定 |
| A01 | ch09:172；(9.23)，p.118 | 把中文“中的格”塞进等式，定义读起来像 \(\mathcal L=\C\) | 改排为“\(\mathcal L\) 是 \(\C\simeq\R^2\) 中格的集合” |
| A02 | ch10:1386、1406、1414、1443 等 | `Map_slc` 与 `Map_lc` 混用且未定义 `slc` | 首次出现处说明记号（旧注 1449 只解释区别） |
| A03 | ch12:242，Warning 1 | “\(K_0\) 比 \(\HH_*\) 精细得多”易读成包含关系；二者记不同信息 | 建议改为“保留的结构不同”；不改数学 |

## 1. 确定错误：逐项证据

### D01｜ch07 概括块把“乘子”写成整段取值（旧稿自身）

- **位置**：旧稿 `ch07.tex:185–187`（本节要点），旧注定位式 (7.20)，原文 PDF p.92。
- **原文**：“this number \(\chi_E(\mathcal O(x))\) should be the value of the local system \(E\) on \(\mathrm{Fr}_x\)”；同页 (7.19)–(7.20) 为 \(\chi_E(L(x))=\chi_E(L\otimes\mathcal O(x))=\chi_E(\mathcal O(x))\cdot\chi_E(L)\)。
- **旧译**：概括块写“\(\chi_E\) 在单点修改 \(L(x)=L\otimes\mathcal O(x)\) 上的取值就是 \(E\) 在 \(x\) 处 Frobenius 元素上的取值”。旧稿正文 206–207 行与式 (7.20) 本身是对的。
- **判定**：**确定错误（旧概括失真）**。\(\chi_E(L(x))\) 带额外因子 \(\chi_E(L)\)；作为 \(x\) 处的乘子/Frobenius 值的是 \(\chi_E(\mathcal O(x))\)。
- **建议动作**：第二阶段把概括改为“\(\chi_E\) 在除子线丛 \(\mathcal O(x)\) 上的取值 \(\chi_E(\mathcal O(x))\) 是 \(E\) 在 \(\mathrm{Fr}_x\) 上的取值，从而是单点修改 \(L\mapsto L(x)\) 的乘子”。并插入 **N01**。

### D02｜ch08 章首把 Tannakian 重构的适用范围说反（旧稿自身）

- **位置**：旧稿 `ch08.tex:7–8` 对照 `ch08.tex:136–142`；原文 PDF p.98，定理 4 与 (8.27)。
- **原文**：“**Theorem 4. If \(X\) is a geometric stack then \(X\xrightarrow{\sim}\Spec\QC(X)\) is an isomorphism. I.e. \(X\) is Tannakian/categorically affine.**”紧接下段定义 geometric stack 为拟紧、对角仿射的叠，并说“includes anything we encounter in practice. In particular ... any quasicompact scheme.”
- **旧译概括**：“对 1-仿射叠有 \(X\simeq\Spec\QC(X)\)，一般几何叠只有典范映射 \(X\to\Spec\QC(X)\)（见 (8.20)）。”旧稿正文 136–142 行却正确译成“若 \(X\) 是几何叠，则……是同构”。
- **判定**：**确定错误（旧概括与原文定理、旧稿自身正文三重冲突）**。“一般几何叠只有典范映射”是把“对任意 \(X\) 有典范映射 (8.20)，而在几何叠上它恰好是同构”误读成“只对子类同构”。
- **建议动作**：改章首为“对几何叠（拟紧且仿射对角），典范映射 \(X\to\Spec\QC(X)\) 是同构；更一般的叠/前叠未必在该范围内。”并插入 **N03**。不要改动定理 4 的正文或 (8.27)。

### D03｜ch08：秩一局部系统是 \(2g\) 维环面，不是 \(g\) 维（原文笔误，旧译照录且旧注复述）

- **位置**：旧稿 `ch08.tex:887`（同一段两处 \((\C^\times)^g\)）、旧 Tutor Note `ch08.tex:888`（再次说“后者是 \((\C^\times)^g\)”）；原文 PDF p.113，式 (8.147) 后两行；对照旧稿 (8.140) `ch08.tex:842–844`、原文 PDF p.112。
- **原文**（p.113）：“… we get \(\Loc_1(C)\simeq(\C^\times)^g\). Here \(\operatorname{Conn}_1^\flat\) is an affine bundle over \(\Jac\simeq(S^1)^{2g}\) with fibers that look like \(\C^g\). I.e. it is an affine bundle over a torus, but \(\Loc_1(C)\simeq(\C^\times)^g\) is an affine variety.”
- **旧译**：照录为 \((\C^\times)^g\)；旧注 888 行还把它当正确事实重复。
- **证据/判定**：**确定数学错误（原文算错，旧译与旧注未校正）**。同章正确的 (8.140) 写 \(\Loc_1(C)=\{\pi_1\to\C^\times\}=H^1(C,\Z)\otimes\C^\times\)，而 (8.137) 为 \(H^1(C,\Z)\simeq H_1(C,\Z)\simeq\Z^{2g}\)。故 \(\Loc_1(C)\simeq(\C^\times)^{2g}\)，复维数 \(2g\)。de Rham 侧 \(\operatorname{Conn}_1^\flat\to\Jac\) 的纤维是 \(\C^g\)，底 \(\Jac\) 的复维数也是 \(g\)，总维数同为 \(2g\)；不能因纤维维数 \(g\) 就把 Betti 侧写成 \((\C^\times)^g\)。
- **建议动作**：第二阶段把正文两处明改 \(2g\)，重写旧注末句为 \(2g\)（并说明保留了原文笔误的校订记录）；插入 **N04**。这是“可核验的算术，不是风格偏好”。

### D04｜ch09：Bruhat–Tits 树上格的夹层方向写反（原文误，旧译照录）

- **位置**：旧稿 `ch09.tex:778` 式 (9.122)、`:782` 式 (9.123)、`:786` 式 (9.124)、正文 `:788`、`:792`；原文 PDF p.130（已渲染看原图，`t` 的确印成这些方向）。
- **原文/旧译**：\(\Lambda_0=\Z_p e_1\oplus\Z_p e_2\)，\(p\Lambda_0=p\Z_p e_1\oplus p\Z_p e_2\)，且原文写
  \[
  \Lambda_0\subset\langle e_1,pe_2\rangle\subset p\Lambda_0\quad(9.122),\qquad
  \Lambda\subset\Lambda'\subset p\Lambda\quad(9.123).
  \]
  以及“we ask how many lattices \(\Lambda'\) can be sandwich between: \(\Lambda_0\subset\Lambda'\subset p\Lambda_0\)”。
- **证据/判定**：**确定错误（方向；原文笔误照录）**。\(p\Lambda_0\subsetneq\Lambda_0\)，且 \(e_1\in\langle e_1,pe_2\rangle\) 但 \(e_1\notin p\Lambda_0\)。所以两链均不可能。正确夹层为
  \[
  p\Lambda_0\subset\langle e_1,pe_2\rangle\subset\Lambda_0
  \quad(\text{同样 }\langle pe_1,e_2\rangle),
  \]
  相邻格（可乘 \(p\) 的幂选代表后）应写成 \(p\Lambda\subset\Lambda'\subset\Lambda\)，等价地 \(\Lambda\subset\Lambda'\subset p^{-1}\Lambda\)。于是中间格对应 \(\Lambda_0/p\Lambda_0\simeq\F_p^2\) 中の直线，共 \(|\PP^1(\F_p)|=p+1\)，这正好解释原文下一句。旧稿 788 行“夹在 \(\Lambda_0\subset\Lambda'\subset p\Lambda_0\)”与 792 行“每个顶点有三个邻居”也须随上下文改为“中间格在 \(p\Lambda_0\) 与 \(\Lambda_0\) 之间”；\(p=2\) 时 \(p+1=3\) 才是“3-正则”。
- **建议动作**：校正 (9.122)、(9.123) 及紧邻句；插入 **N05**。不要只改公式不改 788 行文字。

### D05｜ch10 式 (10.12)：把正确的三角维数图重排成一般不可交换的方块（旧译重排致误，旧注错上加错）

- **位置**：旧稿 `ch10.tex:75–83`，式 (10.12) 的 `array` 及紧随其后的旧 Tutor Note；原文 PDF p.134（我以 200 dpi 查看全页原图）。
- **原文图**：不是把四个映射摆成“上 ev、左下行 Tr、右下行 id、下 \(\sum e_i\otimes e^i\)”的方块。原文是一张**三角/星形恒等式图**：
  - \(V\otimes V^*\xrightarrow{\mathrm{ev}}\C\)（上边）；
  - \(\C\xrightarrow{\mathrm{coev}=\sum_i e_i\otimes e^i}V\otimes V^*\)（左边向上，从下方 \(\C\) 到左上）；
  - \(V\otimes V^*\xrightarrow{\cong}\End(V)\)（中间竖的等号/同构）；
  - 下方 \(\C\xrightarrow{\mathrm{id}} \End(V)\) 是 \(1\mapsto\mathrm{id}_V\)；
  - \(\End(V)\xrightarrow{\mathrm{Tr}}\C\)（从右下向右上）；
  - 从下方 \(\C\) 到右上 \(\C\) 还有复合弧线 \(\operatorname{Tr}(\mathrm{id})=\dim(V)\)。
- **旧译误排**：
  \[
  \begin{array}{ccc}
  V\otimes V^*&\xrightarrow{\mathrm{ev}}&\C\\
  {\scriptstyle\mathrm{Tr}}\downarrow&&\downarrow{\scriptstyle\mathrm{id}}\\
  \C&\xrightarrow{\sum e_i\otimes e^i}&\End(V).
  \end{array}
  \]
  其中左边 \(\mathrm{Tr}\) 从 \(V\otimes V^*\) 打到 \(\C\)（与右侧的 \(\mathrm{id}\) 复合类型虽能接上），但“左上→右上→右下”与“左上→左下→右下”分别得到 \(\mathrm{ev}\) 与“标量乘 \(\mathrm{id}\)”的两种不同映射，**方块不交换**。旧注 `ch10.tex:83` 把错误箭头逐条“赋义”为 Tr、id、\(\sum e_i\otimes e^i\)，因此不是可靠依据。
- **判定**：**确定错误（旧译图的箭头/位置错，旧注失准）**。这是本区最严重的显示性数学错误。
- **旁证/不误改**：ch12 的 (12.26) `ch12.tex:181–193`（原文 PDF p.210，已看图）是同一恒等式的正确旋转排版：底边 \(\C\xrightarrow{\mathrm{id}}\End(V)\)，左边斜上 \(\sum e_i\otimes e^i:\C\to V\otimes V^*\)，右边 \(\mathrm{Tr}:\End(V)\to\C\)，顶边 \(\mathrm{ev}\)；所以 ch12 不要“顺手改”。ch10 可照 ch12 的方位重排为 `tikz-cd` 或正确的三角 `array`。
- **建议动作**：第二阶段由 lead 协调重画 (10.12)，删/重写旧注 83 行；在修正后的公式后插入 **N07**。不要保留错误方块只加文字说明。

### D06｜ch10 式 (10.99)：相关函数右端漏了撇（旧译小误）

- **位置**：旧稿 `ch10.tex:691`，式 (10.99)；原文 PDF p.149。
- **原文**：\(\langle\mathcal O_x\mathcal O'_y\mathcal O''_z\rangle=\int \mathcal O_x(\phi)\,\mathcal O'_y(\phi)\,\mathcal O''_z(\phi)e^{-S}\,D\phi\)（原文图中 \(O'_y\) 清楚有撇）。
- **旧译**：右端写成 `\mathcal{O}_y(\varphi)`，左端保留 `\mathcal{O}'_y`。
- **判定**：**确定错误（旧译抄漏撇，低严重度）**；同一积分的被积函数应与左端算符对应。
- **建议动作**：第二阶段把旧稿 691 行的 `\mathcal{O}_y` 改为 `\mathcal{O}'_y`，无需批注。

### D07｜ch10 两处概括把缺陷的余维/链环维数说错（旧稿自身）

- **位置**：旧稿 `ch10.tex:1091–1092`（10.8 节要点）、`ch10.tex:1228`（10.8.3 节要点）；原文 PDF p.162（式 (10.161) 前后）及 pp.171–172。
- **原文**（p.162）：“if we look at \(n\)-manifolds together with an embedded \((k-1)\)-manifold, then … the link of the singularity … is a sphere \(S^{\,n-k}\). So we need to give an element of \(\mathcal Z(S^{\,n-k})\).”紧接线算子是嵌入的一维流形，赋值在 \(\mathcal Z(S^{n-2})\)。p.171–172 对四维 Maxwell 明说“codimension 3 defects”，链环为 \(S^2\)。
- **旧译概括**：1091–1092 行写“余维 \(k\) 缺陷由 \(Z(S^{k-1})\) 标记。线算子（\(k=2\)）……”；1228 行更直接写“四维时线算子（**余维 \(2\)**）”。旧稿正文 1141–1145 行、1532 行是对的（“链环 \(S^{n-k}\)”“余维 \(3\) 缺陷”）。
- **判定**：**确定错误（旧概括自相矛盾且与原文相反）**。正确口径：若缺陷是嵌入的 \((k-1)\)-维子流形，则链环 \(S^{n-k}\)，由 \(\mathcal Z(S^{n-k})\) 标记；四维时空中的线是一维、余维 \(4-1=3\)，链环 \(S^{4-2}=S^2\)。四维的曲面算子才是余维 2。
- **建议动作**：第二阶段重写 1091–1092、1228 两处；可在 1229 行后插入 **N08** 作可见校准。不要动正确的正文 1141–1145 行。

### D08｜ch11 式 (11.21)：\(\Gr\) 的格夹逼界方向写反（原文误，旧译照录）

- **位置**：旧稿 `ch11.tex:134–138`，式 (11.21)；原文 PDF p.181（已渲染查看，原图确实是反的）。
- **原文/旧译**：\(t^{-N}\cO^n\subset V(D)\subset t^N\cO^n\subset K^n\)。
- **判定**：**确定错误（原文笔误，旧译照录）**。对 \(N\ge0\)，\(t^{-N}\cO^n\supset\cO^n\supset t^N\cO^n\)，左边两项不能依次包含一个介于其间的 \(V(D)\)。正确为
  \[
  t^{N}\cO^n\subset V(D)\subset t^{-N}\cO^n\subset K^n .
  \]
  此时 \(V(D)\) 与两端都只差有限维商，才有原文下一句“这个夹层两端的商是有限维向量空间”及后续 \(\Gr_n=\bigcup_N\) 有限维 Grassmann 簇。取 \(V(D)=t^{-N}\cO^n\) 或端点也不影响夹逼等式采用非严格包含；旧稿的 \(\subset\) 可保留。
- **建议动作**：第二阶段改式并插入 **N11**；紧邻 134 行“用某个 \(N\) 界定极点阶”不用改。

### D09｜ch12 式 (12.87)：Hecke 代数是 \(G(\F_q)\)-等变自同态，不是全体线性自同态（原文漏标，旧译照录）

- **位置**：旧稿 `ch12.tex:611–614`，式 (12.87)；原文 PDF p.219（已以 180 dpi 查看原图，确实只印 \(\End(\overline\Q_\ell[G(\F_q)/B(\F_q)])\)）。
- **原文/旧译**：\(\mathcal H_{G(\F_q),B(\F_q)}=\End(\overline\Q_\ell[G(\F_q)/B(\F_q)])\)。
- **证据/判定**：**确定数学遗漏（原文漏下标，旧译未补正）**。右边若读作向量空间的全自同态代数，维数为 \(|G/B|^2\)，并非 \(B\backslash G/B\) 的 Hecke 代数；应是 \(G(\F_q)\)-等变自同态 \(\End_{G(\F_q)}(\Qbar_\ell[G(\F_q)/B(\F_q)])\)。这与第 9 章 (9.57) 及同章 (12.86)/(12.89) 的维数/基一致；原文前一句也明说是 “endomorphisms of the representation given by functions on the flag variety”。
- **建议动作**：第二阶段补下标 \(G(\F_q)\)（低风险校勘），并在报告中记录原文缺标；无需另加可见批注（N13 讲 \(K_0/\HH_*\)，不重复此点）。

## 2. 疑似、未决与不可擅改

### S01｜ch07 (7.33) 的 \(L\) 应为 \(L_\chi\)（原文记号，可由上下文解）

- **位置**：旧稿 `ch07.tex:285` 定义 \(L_\chi=\AJ^*\chi\)，`:301` 却写 \(\mu_C^*\chi\simeq L\boxtimes\chi\)；同页原文 PDF p.93 亦为 \(L\boxtimes\chi\)。另 `:287` (7.31) 的 \(\to\) 原图（p.93）也是箭头，不是张量积。
- **判断**：**(7.31) 为确定原文笔误**：由 (7.30) 拉回，左右作为 \(C\times\Pic\) 上局部系统必须用外张量 \(\boxtimes\)（逐点张量），已有 Tutor Note 处理得对，不需再改公式；可在新增的 N02 中同时给出可见说明。**(7.33) 判疑似记号滥用**：右边若 \(L\) 是图中任意线丛/点，则不是 \(C\) 上局部系统；唯一可使等式成立的是 Rank-one local system \(L_\chi\)。建议 N02 校准，原文式可保留并加校记。
- **证据**：式 (7.30) 给 \(\chi(L(x))\cong\chi(\mathcal O(x))\otimes\chi(L)=(L_\chi)_x\otimes\chi(L)\)；族形式即 \(\mu_C^*\chi\simeq L_\chi\boxtimes\chi\)。

### S02｜ch09 (9.124) 与“这是等价关系”一句：方向可判错，作者原意未决

- **位置**：旧稿 `ch09.tex:785–788`，原文 PDF p.130。
- **原文/旧译**：式 (9.124) 写 \(p^{-1}\Lambda\subset\Lambda\subset\Lambda'\subset p\Lambda\)；紧接原句“One can check this is an equivalence relation because …”。
- **判断**：按已定义的 \(p\Lambda\subset\Lambda\)，该链中间已不可能；且相邻关系本身不是等价关系（其传递闭包才是连通分量/同一栋的内蕴关系）。**方向错误确定，但正确公式与作者到底想证对称、传递还是“等价于同伦”未决。** N05 只说“需重写”，不替作者写具体新式；第二阶段也不要在没有出处时自行定稿 (9.124)。

### S03｜ch09 (9.73)：对角作用没有说明；左乘读法成立，共轭读法不成立

- **位置**：旧稿 `ch09.tex:451–458`，式 (9.72)–(9.73)；原文 PDF p.124。
- **原文/旧译**：“\((\C G,*)\subset\C[G\times G]\), matrices … and in fact it is equal to \(\C G=\C[G\times G]^{\mathrm{diag}G}\).”
- **判断**：不是必错，而是**定义缺口/极易误读**。若 \(\mathrm{diag}G\) 同时左乘两个变量，映射 \(f\mapsto K_f(x,y)=f(x^{-1}y)\) 给出卷积与矩阵乘法的同构，等式对；若读成共轭作用，右端是 \(G\) 的类函数/中心，维数仅共轭类数，通常不等于 \(\lvert G\rvert\)。建议 N06 明示“同时左乘”，公式不动。

### S04｜ch09 p.132：“仿射 Grassmann 形”到底指顶点集还是树

- **位置**：旧稿 `ch09.tex:794–815`（(9.126) `G(K)/G(O)` 给出顶点；图后 815 行“这也称为 \(G\) 的仿射 Grassmann 形”）；原文 PDF p.132。
- **原文**：“the vertices of this graph are given by \(G(K)/G(\cO)\), which is also called the affine Grassmannian for \(G\). This is the \(p\)-adic analogue of hyperbolic space. … features … reflected in the geometry of this tree.”
- **判断**：**疑似术语风险（旧译“这也称为”指代不清）**。作者称 \(G(K)/G(O)\) 这个顶点集（\(p\)-进仿射 Grassmann 形）为 affine Grassmannian；整棵树是 Bruhat–Tits building，不是第 11 章的代数 ind-概形 \(\Gr_G\)。建议第二阶段把“这”明确为“顶点集 \(G(K)/G(\cO)\)（\(p\)-进仿射 Grassmann 形）”，不要写成“这棵树是仿射 Grassmann 形”。是否加可见注可交 lead；本轮 14 条名额已用于更确定的点。

### S05｜ch11 Remark 71 的“甚至是同胚”过强（未决）

- **位置**：旧稿 `ch11.tex:175–177`；原文 PDF p.183。
- **原文/旧译**：“This is even a homeomorphism (i.e. more than just the same homotopy type)”. 旧译“这甚至是同胚（即不止是同伦型相同）：\(\Omega G_c\) 与 \(\Gr\) 同胚。”
- **判断**：**疑似过强，未决**。旧稿 165–172 的链只给出同伦等价 \(\Gr_G\simeq\Omega^2BG\simeq\Omega G_c\)。\(\Gr_G\) 是 ind-复代数簇，\(\Omega G_c\) 是映射空间；一般结论是同伦等价，不是字面同胚。原文亲口说 more than same homotopy type，可能作者另有约定/定理，也可能口误。建议仅记录为待核，不擅改成“同伦等价”，不要把它写进新可见批注冒充定论。

### S06｜ch11 (11.114) 的 `pt/B=G\backslash G/B` 记号（原文误，旧译照录，原意未决）

- **位置**：旧稿 `ch11.tex:709–713`，式 (11.114)；原文 PDF p.194 原图亦同。
- **判断**：**疑似原文排版/记号错误，未决**。\(G\backslash G/B\) 与 classifying stack \(\mathrm{pt}/B\) 显然不是同一对象；上下文是在说拉回的 \(G\)-等变线丛落在旗簇 \(G/B\) 上（前推得 \(\Gamma(G/B,L_\lambda)\)）。可能意为 \(G\backslash(G/B)\)、\(G/B\) 或 \(B\backslash G/B\) 的某种等变描述，不能凭猜测定式。仅报告，不建议本阶段动公式。

### S07｜ch10 四维线算子“由 \(E_\infty\)/对称”的论证条件（高影响，谨慎存疑）

- **位置**：旧稿 `ch10.tex:1191–1200`（(10.169) \(\pi_{\le1}(\mathrm{Conf}_2D^{\ge3})=0\) 后称四维及以上 \(E_\infty\)、对称幺半）、`:1237`、`:1759`（\(\Sph\) 交换张量范畴）；原文 PDF pp.164、177；原文自己又在 p.197 Remark 81 写“over the sphere spectrum … not symmetric monoidal (it is only \(E_3\))”。
- **说明**：原文确实如此主张，旧译没有翻反；**问题在数学论证的强度与系数环境**。\(\operatorname{Conf}_2(D^3)\simeq S^2\) 单连通只控制两对象交换的二次复合及低阶相干，不等于作为 \(E_3\)-代数就自动具备 \(E_\infty\) 的全套相干；作者在球谱情形明确降为只 \(E_3\)。在 Abel 群层/特征 0 的截断语境下球面 Hecke 范畴的对称性另有几何 Satake 支持。**判疑似/条件未明，不把原文断言直接标成错，更不建议在第二阶段把“四维”擅改为“五维”；不纳入新批注。**

### S08｜ch12 (12.100) 的 \(H^\vee\)（原文记号，按上下文为最大环面）

- **位置**：旧稿 `ch12.tex:691`，原文 PDF p.221。原文/旧译文均为 \(\mathcal O(G^\vee/G^\vee)=\mathcal O(H^\vee)^W\)。
- **判断**：**疑似记号笔误/未定义**。前文极大环面一致记 \(T^\vee\)，\(H\) 在第 11 章又是上半平面；由类函数限制到极大环面得 Weyl 不变函数，正确对象应为 \(T^\vee\)（或作者称为 Cartan 的 \(H^\vee\)，需定义）。**N14** 明确此点；第二阶段是否把公式直接改为 \(T^\vee\) 留 lead 决定，最小动作是加可见说明。

## 3. 可读性建议（不是错误，不以此改数学）

- **A01 ch09:172，(9.23)**：现排“\(\mathcal L=\C\simeq\R^{2}\ \text{中的格}\)”把定义写成了一个等于式。建议改为“\(\mathcal L\) 是 \(\C\simeq\R^2\) 中的（秩 2 自由）\(\Z\)-格的集合”。原文 p.118 本就是 “\(\mathcal L=\text{lattices in }\C\simeq\R^2\)”的文字说明。
- **A02 ch10:1386、1406、1414、1443 等**：`Map_slc` 与 `Map_lc` 混用，正文首次出现 `slc` 处没有定义。旧注 1449 行说二者分别是“带基本群胚的局部常值映射”和普通局部常值映射，建议把 `slc` 首次出现处写清（或统一到原文的 slc 并加术语脚注）。这不是公式错，别把 `slc` 全删成 `lc`，否则 (10.202) 的 \(\Loc_G\) 等式不成立。
- **A03 ch12:242**：“Grothendieck 群是比 \(\HH_*(\cC)\) 精细得多的不变量”容易读成一方包含另一方。较稳的说法是“二者记录的结构不同：\(K_0\) 记录对象生成的 Grothendieck 群并可带乘法，\(\HH_*\) 记录范畴的迹/圈；有限群时前者是表示环、后者是类函数空间，张量 \(\C\) 后作为向量空间同构”。不改公式。

## 4. 新可见批注草案（14 条，可直接插入）

> 约定：每条都是完整 `reforgenote` 环境；标题短、正文尽量 2–6 行。以下为**草案文本，当前未写入任何 chapters 文件**。行号均指本次读取的旧稿行号（UTF-8 源码从 1 起）；同一文件后续改动后请按“式号 + 所在段”再定位。N07 须与 D05 的图一并处理，N04 须与旧注 888 行的修正一并处理。

### 4.0 私有语法冒烟结果与公共 preamble 的阻断项（已单独急报 lead）

- 把当前公共 `源码/preamble.tex` 原样复制到 `_R2_work/smoke_notes/`，把下面 14 个 `reforgenote` 代码块全部放进私有 `smoke.tex`，在工作目录为该私有目录下跑 `latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error smoke.tex`：**初次 exit 12，报 `smoke.tex:4: Package pgfkeys Error: I do not know the key '/tcb/jigsaw'`，无 PDF**。原因不是批注正文，而是当时公共 `preamble.tex:31` 的 tcolorbox 选项 `breakable,enhanced,jigsaw,boxrule=0.55pt,...`：`enhanced jigsaw` 是一个带空格的皮肤名，拆成 `enhanced,jigsaw` 后第二个键不存在。共享 `smoke_preamble.log` 的整书编译没有实际使用 `reforgenote`，故未暴露这一点。
- **只在私有副本**把这一处改为 `breakable,enhanced jigsaw,boxrule=0.55pt,...` 后重跑：**exit 0，两遍完成，PDF 2 页**；pdftoppm 渲染两页逐条看过，14 条全部成为可见蓝框，标题/公式正常，日志无 `Undefined control sequence`、`Missing character`、`Overfull`。这验证了 §4 文本本身的 LaTeX 语法；**公共 preamble 由 lead 负责修，我未改**。急报后 lead 已于 0:31 修复公共文件（现为第 30 行 `breakable,enhanced jigsaw,...`）；复查其 SHA256 与我私有通过冒烟的副本完全相同（`B9A607AC…5FA7`）。因此第二阶段可直接落盘批注，不再有该阻断项。

### N01｜ch07　插在旧稿第 207 行之后、原 Tutor Note（第 209 行）之前；(7.20) 后

```tex
\begin{reforgenote}{乘子才是 Frobenius 值}
式 (7.20) 中真正对应 $E$ 在 $\mathrm{Fr}_x$ 上取值的是乘子
$\chi_E(\mathcal O(x))$，不是整个 $\chi_E(L(x))$：后者还含因子
$\chi_E(L)$。读本章“本节要点”时须把这两层分开；只有取
$L=\mathcal O$ 时二者才一致。
\end{reforgenote}
```

### N02｜ch07　插在旧稿第 302 行之后、原 Tutor Note（第 305 行）之前；(7.33) 后

```tex
\begin{reforgenote}{Hecke 本征式里的 $L$ 是谁}
式 (7.33) 的 $\mu_C^*\chi\simeq L\boxtimes\chi$ 应按 (7.30) 读作
$\mu_C^*\chi\simeq L_\chi\boxtimes\chi$，其中
$L_\chi=\operatorname{AJ}^*\chi$；在纤维 $(x,L)$ 上即
$\chi(L(x))\simeq (L_\chi)_x\otimes\chi(L)$。若把这里的 $L$
当成图中任意线丛，类型和次数都对不上。(7.31) 中间的右箭头
$\to$ 亦应读作张量积 $\otimes$。
\end{reforgenote}
```

### N03｜ch08　插在旧稿第 142 行 `\end{srcthm}` 之后、第 144 行定义之前；定理 4/(8.27) 后

```tex
\begin{reforgenote}{定理 4 并不只说 1-仿射叠}
对任何几何叠（这里指拟紧且对角为仿射的叠），原文定理 4 断言
(8.27) 的典范映射就是同构，并非只对“1-仿射叠”成立、其余
只有映射。后一路径适用于更一般的叠或前叠。本章章首概括
第 7--8 行的说法与原文 PDF 第 98 页的定理及本段正文冲突，
应据定理原文校正。
\end{reforgenote}
```

### N04｜ch08　插在旧稿第 887 行之后、原 Tutor Note（第 888 行）之前；须同时修正旧注该行

```tex
\begin{reforgenote}{$(\mathbb C^\times)^{2g}$，不是 $(\mathbb C^\times)^g$}
由 (8.140) $\Loc_1(C)=H^1(C,\Z)\otimes\C^\times\simeq(\C^\times)^{2g}$：
$H^1(C,\Z)\simeq\Z^{2g}$。因此本段两处 $(\C^\times)^g$ 都是
原文的指数笔误；de Rham 侧仿射丛的纤维复维数为 $g$，底
$\Jac$ 的复维数为 $g$，总复维数仍为 $2g$，并不能把 Betti 侧
环面的复维数也降成 $g$。下方旧批注末句应随之改为
$(\C^\times)^{2g}$。
\end{reforgenote}
```

### N05｜ch09　插在旧稿第 787 行之后、第 788 行正文之前；(9.124) 后

```tex
\begin{reforgenote}{树上相邻格的夹层方向}
设 $\Lambda_0=\Z_p e_1\oplus\Z_p e_2$，则 $p\Lambda_0$ 比 $\Lambda_0$
小。故 (9.122) 应读作
$p\Lambda_0\subset\langle e_1,pe_2\rangle\subset\Lambda_0$；
两条相邻格（在容许伸缩代表后）应满足
$p\Lambda\subset\Lambda'\subset\Lambda$，即 (9.123) 的包含方向
也须反过来。这样 $\Lambda_0/p\Lambda_0$ 中的直线才参数化
$\Lambda_0$ 与 $p\Lambda_0$ 之间的 $p+1$ 个中间格。含 $p^{-1}$
的 (9.124) 同样需重写。
\end{reforgenote}
```

### N06｜ch09　插在旧稿第 458 行 `\end{equation}` 之后、第 460 行小节之前；(9.73) 后

```tex
\begin{reforgenote}{矩阵实现里的“对角 $G$”}
式 (9.73) 把群代数 $\C G$ 实现为 $\C[G\times G]^{\mathrm{diag}G}$，
靠的是把 $f\in\C[G]$ 写成核 $K_f(x,y)=f(x^{-1}y)$（约定可差
逆元），而 $\mathrm{diag}G$ 同时左乘两个变量。这样卷积正是核
的矩阵乘法。若误读成共轭不变，右端维数只是共轭类数，通常
不等于 $\lvert G\rvert$；共轭不变给出的是中心/类函数，而不是
整个群代数。
\end{reforgenote}
```

### N07｜ch10　插在旧稿第 81 行 `\end{equation}` 之后，占原 Tutor Note（第 83 行）的位置；须先按 D05 改正图

```tex
\begin{reforgenote}{迹的两种算账}
原文 (10.12) 是一张三角化简图，不是把 $\mathrm{Tr}$ 与 $\mathrm{ev}$
硬拼成的交换方块：上边是 $\mathrm{ev}\colon V\otimes V^*\to\C$，
左边是余求值 $1\mapsto\sum_i e_i\otimes e^i$，右边是
$\mathrm{Tr}\colon\End(V)\to\C$，下边是 $1\mapsto\mathrm{id}_V$，
中间用 $V\otimes V^*\simeq\End(V)$。两条从 $\C$ 到 $\C$ 的复合
因此都等于 $\dim V$：
$\mathrm{ev}\circ\mathrm{coev}=\dim V=\mathrm{Tr}(\mathrm{id}_V)$。
可与式 (12.26) 的排法互校。
\end{reforgenote}
```

### N08｜ch10　插在旧稿第 1229 行 `\end{sectionkey}` 之后、第 1231 行正文之前；四维线算子段

```tex
\begin{reforgenote}{四维的线算子余维是 3}
不要把 (10.161) 附近的 $k$ 当成“链环的维数”：若缺陷是嵌入的
$(k-1)$-维子流形，其链环为 $S^{n-k}$，赋值是 $\mathcal Z(S^{n-k})$。
四维时空里线算子是一维、余维 $3$，链环 $S^2$，故由
$\mathcal Z(S^2)$ 标记；余维 $2$ 的对象在四维里是曲面算子。
本节要点中“余维 2”的括注应改为“余维 3”。
\end{reforgenote}
```

### N09｜ch10　插在旧稿第 1068 行 `\end{equation}` 之后、第 1070 行之前；(10.154) 后

```tex
\begin{reforgenote}{$\mathcal Z$ 是高一维 B-模型的边界}
式 (10.154) 的方向要读准：由局部算子环 $R=\mathcal Z(S^{n-1})$
造出的 B-模型 $B^n_{\Spec R}$ 只是“朴素近似”；一般 $\mathcal Z$
并不等于该体理论，而是高一维理论 $B^{n+1}_{\Spec R}$ 的一个
边界条件（等价地，取值落在其上的模范畴）。这也解释了为什么
取 $\Spec$ 后只得到作用在 $\mathcal Z(M)$ 上的模，而不是把
$\mathcal Z(M)$ 本身变成 $R$。
\end{reforgenote}
```

### N10｜ch10　插在旧稿第 1759 行段落之后、第 1761 行 Example 70 之前；\(\Sph\) 结论后

```tex
\begin{reforgenote}{是哪一个 Hecke 代数在交换？}
这里“$\Sph$ 是交换张量范畴”专指球面（不带水平约化）的
$G(\cO)\backslash G(K)/G(\cO)$；它是无限维局部环群的双陪集，
交换性来自因子化/几何 Satake，而不是任意双陪集代数都交换。
有限群情形 $\mathcal H_{G(\mathbb F_q),B(\mathbb F_q)}
=\C[B\backslash G/B]$ 一般非交换；把它当作“点处 Hecke 代数”
的普通例子，就会与这里的球面结论冲突。
\end{reforgenote}
```

### N11｜ch11　插在旧稿第 137 行 `\end{equation}` 之后、第 138 行正文之前；(11.21) 后

```tex
\begin{reforgenote}{$\Gr$ 的格夹逼界}
$t^{-N}\cO^n$ 比 $\cO^n$ 大，而 $t^N\cO^n$ 比它小；所以
(11.21) 现在的左右包含方向不可能同时成立。应写成
$t^{N}\cO^{n}\subset V(D)\subset t^{-N}\cO^{n}\subset K^{n}$
（$N\ge0$）。这样中间商才是有限维的，$\Gr_n$ 才是这些有限维
Grassmann 簇的并。
\end{reforgenote}
```

### N12｜ch11　插在旧稿第 754 行 `\end{equation}` 之后、第 756 行小节之前；(11.118) 后

```tex
\begin{reforgenote}{抛物限制不是限制到 $T$}
抛物限制沿 $\mathrm{pt}/B\to\mathrm{pt}/G$ 拉回、再沿
$\mathrm{pt}/B\to\mathrm{pt}/T$ 前推，在 $V\in\Rep(G)$ 上得到
$(V|_B)^N$：只保留最高权向量的 $T$-权。以 $G=GL_2$ 的标准
表示为例，朴素限制给对角环面两个权，抛物限制只留下最高权
$\varepsilon_1$；把整个权空间都留下会漏掉“最高权”这一
几何 Satake 所需的关键筛选。
\end{reforgenote}
```

### N13｜ch12　插在旧稿第 242 行之后、第 244 行 `\begin{srcrem}{87}` 之前；Warning 1 后

```tex
\begin{reforgenote}{$K_0$ 与 $\HH_*$ 是两种账本}
本节的 $K_0(\cC)$ 记录对象的 Grothendieck 类（如 $\Rep(G)$ 的
表示环，保留乘法与基），而 $\HH_*(\cC)$ 记录范畴的迹/圈（有限
群时是类函数向量空间）。对 $\Rep(G)$，二者张量 $\C$ 后作为
向量空间可同构，但并非同一个不变量；不要把 (12.33) 的等同
读成环同构，也不要把它当作“任何范畴都能由 $K_0$ 还原”的
依据。
\end{reforgenote}
```

### N14｜ch12　插在旧稿第 691 行 `\end{equation}` 之后、第 693 行之前；(12.100) 后

```tex
\begin{reforgenote}{$H^{\vee}$ 应读作极大环面 $T^{\vee}$}
式 (12.100) 中的 $H^\vee$ 是原文对 Cartan/极大环面的临时记号，
本章前文一致记作 $T^\vee$；$\cO(G^\vee/G^\vee)$ 是 $G^\vee$ 上的
共轭不变函数，限制到极大环面给出 $W$-不变函数，反之由 Weyl
群取商决定。这正是经典 Satake 同构“环面上 Weyl 不变函数”的
环面形式，统一记号可免去把 $H^\vee$ 误当成另设的上半平面。
\end{reforgenote}
```

## 5. 独立核验过、建议保留不动的旧注/写法（避免第二阶段误伤）

- **ch07**：旧注 305–310 行指出 (7.31) 原文的 \(\to\) 应为 \(\otimes\)，经原图 p.93 核验正确；可保留（N02 只把它变成可见信息）。(7.18) 与 (7.19) 看似重复，原图 p.92 确实重复编号写同一等式，保留是对的。
- **ch08**：旧注 635 行对 (8.106) 的类型批评、旧注 651 行对 (8.109) 的形式群符号、旧注 918 行对 (8.152) 指标 \(i,j\) 的校正，经 p.107、108、113 核对均合理，保留。旧注 888 行是反例（D03），不能因为“旧注已有”就信。
- **ch09**：式 (9.91) 的两项值 \(T*T(\text{相等})=q\)、\(T*T(\text{不等})=q-1\) 与 (9.94) \((T+1)(T-q)=0\) 自洽；旧注 608 行的计数解释正确。有限 Hecke 代数非交换、Harish-Chandra 与 Satake 的交换性层级在旧稿 632、700、833 等处区分清楚，不要把它们与 N10 的球面交换结论混改。
- **ch10**：(10.216) 原文确实印 \(\mathcal A(S^1)\) 而上下文/线算子链环应为 \(\mathcal A(S^2)\)，旧注 1503 行正确；(10.136) 的 \(\Sigma^G\to\Sigma^g\)、(10.163) 的 \(S^{m-1}\to S^{n-1}\)、(10.212) 的 \(\mathcal M^2\to\mathcal M^1\) 旧注均指得有理，保留（其中 (10.212) 旧注为审慎推测，仍标“疑为”，不要当已证）。**唯 (10.12) 的旧注 83 行是错误解释（D05）**。
- **ch11**：Remark 81 原文自己区分“Abel 群层上的对称”与“球谱上只 \(E_3\)”；这段和第 451–463 行对球面范畴对称性的论述应一起读，不能把“\(E_3\)”简单等同“\(E_\infty\)”（见 S07）。式 (11.148) 的 \(A_i,B_i\) 呈现、\(q=1\) 的有限 Hecke 退化为 \(S_2\) 等计算核对无误。
- **ch12**：(12.26) 的 \(2\times2\) 箭头阵列虽然省略了弧形复合，但四条边方向正确、交换成立；它是 D05 的正确对照，不改。式 (12.27) 的 \(\dim A=A\otimes_{A\otimes A^\op}A\) 是在非导出/阿贝尔化层面的 HH\(_0\) 陈述，旧注 256 行已提醒导出 Tor 给出外代数，保留。

## 6. 未决与第二阶段清单

1. **未决不擅改**：S02 的 (9.124) 正确公式及“equivalence relation”原句；S05 的“同胚”；S06 的 `pt/B=G\setminus G/B`；S07 的 \(E_\infty\)/对称条件的最终口径；S08 是否把 \(H^\vee\) 直接换 \(T^\vee\)。这些请 lead/作者核，不进入本轮“确定错误”自动修订。
2. **第二阶段优先落地**：D05（先改图、删错注，再加 N07）→ D04/D08（包含方向，影响理解）→ D03（\(2g\)）→ D09/D06（符号）→ D01/D02/D07（概括块）。仅改所属 `ch07.tex`–`ch12.tex`，不碰他人文件。
3. **插入后检查**：14 条均须在私有目录编译并看 PDF 页面；特别检查 `reforgenote` 是可见彩色框、跨页不断裂异常、公式/宏不报错、N05/N10 的长 formula 不越界。`_R2_work` 是临时区，不属最终交付。

**阶段结论：草案已齐，未修改 chapters，按要求在此停下，等 lead 发第二阶段指令。**

---

## 7. 第二阶段执行记录（2026-12-25，canonical 与私有验收均已完成）

> 本节追加于 lead 授权之后。上文的“只读草案”“未修改”描述的是第一阶段；实际执行以本节为准。先只做 ch07–09 并验收，随后按 lead 新指令读 D3/D4 台账、重定位并完成 ch10–12，最后按新授权作为唯一整合者合并共享附录。

### 7.1 canonical 实际改动（只动 ch07–12 + 获授权后的 appendix_notes）

| 章 | 已确认校正 / 旧注处理 | 实际插入可见注（最终 PDF 页） |
|---|---|---|
| 7 | 重写 §7.3 概括（D01：Frobenius 值是乘子）；由 (7.30) 将 **原式 (7.31) 的 \(\to\) 校正为 \(\otimes\)**；旧注改写为“回炉更正”，保留其中仍正确的 \(\operatorname{Ext}^1\) 说明。未动 D2 的 (7.32) 新图。(7.33) 的 \(L\) 仅批注校准，原式保留。 | N01 p.95；N02 p.97 |
| 8 | 重写章首（D02：定理 4 对几何叠）；同段两处 \((\C^\times)^g\) 与 (8.140) 一致改为 \((\C^\times)^{2g}\)（D03，原文笔误）；撤销并重写错误的旧 Tutor Note。未动 D2 的 (8.4)、(8.66) 等新图。 | N03 p.102；N04 p.116 |
| 9 | 校正 (9.122)、(9.123) 及紧邻三处文字（\(\Lambda_0\) 与 \(p\Lambda_0\) 夹层、“当且仅当可选取代表”、中间格计数与 \(p+1=3\) 的 \(\Q_2\) 语境）；N05 明记原文方向及校正理由。**未决的 (9.124) 和“等价关系”句原式原文照存**，由紧邻注标未决；N06 校准对角左乘。未动 D2 的 (9.62)–(9.83) 新图。 | N06 p.128；N05 p.134 |
| 10 | **未动 D3 的任何 TikZ/图代码**。D3 已把 (10.12) 重绘正确；撤销解释错图的旧 Tutor Note，改写为准确几何说明。旧译 (10.99) 右端漏撇已补 \(\mathcal O'_y\)（原 PDF p.149 有撇）。纠正 §10.8 与 §10.8.3 两处概括（嵌入 \((k-1)\)-维、链环 \(S^{n-k}\)、四维线算子余维 3）。 | N07 p.138–139（breakable 自然跨页，两段均完整可见）；N09 p.160；N08 p.164；N10 p.176 |
| 11 | 将 **原式 (11.21)** 改为 \(t^N\cO^n\subset V(D)\subset t^{-N}\cO^n\subset K^n\)，N11 明记原文幂次颠倒及理由。未动 D4 的 25 处新图（(11.15)(11.17)(11.105) 等均按 D4 报告核对）；N12 解释抛物限制。Remark 71“同胚”未决照存。 | N11 p.179；N12 p.192 |
| 12 | 按上下文、(9.57)、(12.86)/(12.89) 将 **(12.87)** 的 \(\End\) 校正为 \(\End_{G(\F_q)}\)，N13 明记原文只印 \(\End\) 及全体线性自同态维数不符的理由。N14 将未定义的 \(H^\vee\) 校准为极大环面 \(T^\vee\)（原式保留）。未动 D4 的 (12.9)/(12.26)/(12.82)/(12.94)/(12.99) 等新图。 | N13 p.214（落地版改为 (12.87) 等变校正，草案中 K0/HH 的旧 N13 未插入，以保 14 条上限）；N14 p.216 |

**共插入 R2 可见 `reforgenote` 14 条**（编号 N01–N14；N13 标题/内容按上表替换）。D2/D3/D4 图码零改动；D4 台账的图问题为既有重绘，不在本轮再编辑。

### 7.2 私有 clean 编译、日志与渲染

- **最终私有目录**：`_R2_work/build_R2_final/`，由整合后的 canonical 全量复制、移除旧 aux/xdv 后运行 `latexmk -xelatex -interaction=nonstopmode -halt-on-error -file-line-error main.tex`。
- **结果**：**exit 0；PDF 322 页**；PDF 2,905,115 bytes；`Missing character` **0**；`Undefined control sequence` **0**；undefined refs/citations **0**；`Rerun to get` **0**；Underfull `\hbox` 13。
- **Overfull `\hbox` = 2，无新增**：仅 `appendix_notes.tex` 所在旧两段（最终日志行 314–315、382–383；因附录导言插入一行而由旧 313–314、381–382 各 +1；宽度 10.19789pt、15.83754pt 与基线相同）。R2 ch07–12 与新增批注贡献 0；附录 28 条替换后仍为 2。
- **逐页渲染抽查**：ch07–09 的六蓝框 PDF pp.95、97、102、116、128、134 及更正后的 ch08 章首 p.99；ch10–12 的 N07 p.138 与续页 p.139（蓝框自然跨页，标题在 p.138、后两行在 p.139，无裁切）、N09/N10/N11/N12/N13/N14 所在页；附录 pp.291（导言）、292（R1/A1–A2）、303（R2/A-R2-03 所在）、308（R3/A1）等。蓝框为可见深蓝标题/淡蓝底框，校正式/概括均正常显示。
- **副本一致性**：最终编译副本与共享 canonical 的 ch07–12 六文件和 `appendix_notes.tex` 逐文件 SHA-256 相等。canonical SHA-256（前 16 位）：ch07 `EE3273102E81064F`、ch08 `072D40AB09E8CA2B`、ch09 `0E5FA4765B93560B`、ch10 `22F5C70B2D500D20`、ch11 `CA4FF199087182AC`、ch12 `6C8169DF47B05C83`、appendix `FE186C57FA0DC1EA`。

### 7.3 收尾职责：共享附录整合（唯一整合者）

- 已直接修订共享 `源码/appendix_notes.tex`：**原位整段替换 28 条** = `appendix_R1.md` **5**（A1–A4、B1）+ `appendix_R3.md` **20**（A1–A8、B1–B2、C1–C5、D1、E1–E4）+ R2 本文件 **3**（A-R2-01/02/03）。每段段首加 `【回炉更正】`；R1 仅把 Markdown 裸上下标改成与原附录兼容的行内数学，措辞不变；只取其“完整替换”一遍，未重复追加备选段。R1 的 B2 明标未决，不合并、不升格。R3 全部按最终稿20个代码块合入；其未列正确旧注未动。
- **规模**：旧 1,073 行/225 个 `quote` → 新 **1,074 行/225 个 `quote`**（条目数不变）；旧 0 个更正标记 → **28 个段首标记**（全文共 30 次，另2处在R2替换文内）。旧错误关键词扫描0命中；含 `【回炉说明】` 的导言行入位。详见 `appendix_R2.md` 文末“整合回执”和 `_R2_work/integrate_appendix.py`。
- **未决仍未擅改**：ch07 (7.33) 仅校准；ch09 (9.124)/“等价关系”句；ch11 Remark71“同胚”与 (11.114) 可疑记号；ch10 \(E_\infty\)/对称的系数条件；ch12 \(H^\vee\) 仅 N14 校准未改式。原正确旧注（如 (7.31) 旧注后半的 Ext 说明、ch08 (8.106)/(8.109)/(8.152) 旧注等）均保留。

**第二阶段终态：ch07–12 的确认校正、14 条 R2 可见注、`appendix_R2.md`（含 R1/R2/R3 全部整合回执）与最终私有 PDF 均就绪；canonical 与已验副本一致。**

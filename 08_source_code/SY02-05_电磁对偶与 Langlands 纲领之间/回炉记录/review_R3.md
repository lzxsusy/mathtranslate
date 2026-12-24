# review_R3.md｜第 13–17 章独立审读报告（第一阶段草案）

> **第二阶段落盘见 `review_R3_stage2.md`。** 本文件保留为第一阶段草案（未回改），其中少量定位/数量已被第二阶段修正：A17 的第二处旧注在 ch17 旧第180行（非 ch16）；D4 新揭示的 ch13 (13.18)(13.30)(13.37) 图误旧注及最终构建数据均见 stage2。

- 审读员：R3（高智能审读组，负责 ch13–ch17）。
- 状态：**第一阶段只读**。未修改 `回炉工程\源码\chapters` 任何文件，未改动其他成员的任何文件；本报告与 `回炉工程\资料卡\原料_R3.md` 均为待 lead 发第二阶段指令后据以落盘的草案。
- 对象：旧稿 `chapters/ch13.tex`–`ch17.tex`（行号按审读时文件），原文 `参考底本/langlands_author_2021.pdf` 及同目录 txt。
- **并发落盘提示**：审读开始读取时 ch13–17 均为 2026/12/9 10:27:32 的旧版；完成草案时（2026/12/25 0:33）检测到 ch15、ch16、ch17 的大小/时间已被其他成员更新（0:25–0:32，非本 Agent 操作；ch13、ch14 未变）。因此本报告及 12 条批注的“旧稿行号/锚点”是针对**审读时读到的旧版**；二阶段写 canonical 前须按机械组新落盘文本重新定位锚点（式号/章节结构未变，定位不难）。本 Agent 未回滚、未覆盖这些并发修改。
- 方法：逐段对读英汉；对关键公式、符号、图形另行渲染原 PDF 页（170/400 dpi）核对字形、实虚箭、钩箭、圆箭方向与箭头挂位；对移位号、对偶群、层范畴等作独立数学核验，不把旧 `% [Tutor Note: ...]` 当作依据。

## 0. 页码校正（先读）

规程表中的章起页比旧稿实际收录的章首页各多 1：旧稿实际从 **PDF p.222、242、251、265、280** 开始，分别对应原书 Chapter 13–17 的章首页，并分别收至 p.241、250、264、279、301。也就是说旧稿覆盖的是：

| 章 | 旧稿实际覆盖的 PDF 页 | 原书印刷页码（=PDF 页−1） |
|---|---|---:|
| 13 | 222–241 | 221–240 |
| 14 | 242–250 | 241–249 |
| 15 | 251–264 | 250–263 |
| 16 | 265–279 | 264–278 |
| 17 | 280–301 | 279–300 |

本报告所有“p.”均指 **PDF 页序号**。例如 (13.1) 在 p.222（不是 p.223），(16.1) 在 p.265（不是 p.266），(17.1) 在 p.280（不是 p.281）。旧稿已含这些章首页，故本次审读把它们一并纳入。原书印刷页在本机提取的 txt 中已是 PDF 页−1；不要混引。

---

## 1. 总体结论与计数

1. **旧稿主体翻译总体可靠**：绝大多数正文、公式和旧 Tutor Note 与原文一致；旧注中确有一批很有价值的校勘（见 §5 已复核正确者），不能因本次发现错误而一概推翻。
2. **真正需要处理的高优先问题集中在四类**：
   - (a) **移位号/对偶记号/层范畴等的数学失准**：如 (15.51)(15.55)(15.56) 把 `[-1]` 写成 `[1]`；(13.111)/(13.112) 的 `Rep(T)` 应为 `Rep(T∨)`；(14.25) 缺 `⊗`；Gl_n 局部 Langlands 的“Galois”应为 Weil–Deligne。
   - (b) **旧 Tutor Note 本身的错误或自相矛盾**：共约 12 条，最突出的是 (13.1) 的 `*` 误称“线性对偶”、(13.90)–(13.91) 解释颠倒、(14.32) 移位指标自相矛盾、(15.22) 对原文图形的描述失实、`M^1` 误称 2-移位辛、(17.152) 把 `|Rep|` 误称非标准“底层范畴”。
   - (c) **图形不保真**：D5 报来的 11 处中 **9 处确认**（15.22、15.57、16.87、16.88、17.26、17.47、17.72、17.137、17.55），另有 2 处（17.49、17.134）经放大原图复核**不成立，不建议改**；详见 §3 表。
   - (d) **原文自身的疑误/未完成处**：旧译多照录而未标，如 (14.25) 缺 `⊗`、(16.38) 缺上标 `*`、(17.112) 的 `ξ(s)` 与 (17.113) 不符、(17.124) 明显未写完（原稿页边已有 “missed” 批注）。这些宜“标明原文如此 + 可见注”，不要静默改成另一结论。

统计（去重后的条目）：

| 类别 | 条数 | 所在表 |
|---|---:|---|
| A 确定错误（旧译/旧注/图形；含原文与旧译共同出错） | 27 | §2.1 |
| B 疑似、原文疑误或未决（不静默改） | 13 | §2.2 |
| C 可读性、术语一致性建议（非错误） | 10 | §2.3 |
| D5 图形对照复核 | 11 项（确认 9，否掉 2） | §3 |
| P 旧注/旧译经复核正确，建议保留 | 8 组 | §5 |

> 原则：原文错了但旧译照译的，不把责任记成“误译”；但旧稿既有“全书对照校订”与大量注释，读者会把未标疑的公式当作已核，故仍列为需处理项。**数学不确定处一律进 B 表并写未决，不擅自改公式。**

---

## 2. 逐项问题表

### 2.1 A 类：确定错误（需处理）

| ID | 位置（旧稿行/式号；PDF 页） | 原文 | 旧译/旧注 | 判定 | 证据 | 建议动作 |
|---|---|---|---|---|---|---|
| A01 | ch13 第4行 keytakeaways；p.222 | “Representations $V$ … label Wilson loops in $\mathcal B_{G^\vee}$ … given a flat connection … trace of holonomy in $V$ … defines a function on $\Loc$.” | “Wilson 线算子（在 $G^\vee$ 一侧由局部系统标号）实现”。 | 错·概括块 | Wilson 圈的**标号**是 $V\in\Rep(G^\vee)$；平坦联络/局部系统是代入其后得到函数的变量。p.222 同段与 (13.15) 一致。 | 二阶段改为“Wilson 线由 $V\in\Rep(G^\vee)$ 标号；在平坦联络上取和乐的迹，得到 $\Loc$ 上的函数”。 |
| A02 | ch13 第31行 Tutor Note；p.222 (13.1)–(13.3) | $(A_G(S^2),*)\simeq\Rep(G^\vee)$，随后 $\dim A_G(S^2)=\lvert\Rep(G^\vee)\rvert$。 | “左端的 $*$ 是线性对偶……$\mathcal A_G(S^2)$ 是某种 $K_0$ 型不变量”。 | 错·Tutor Note | 二元运算 $*$ 与 $\Rep(G^\vee)$ 的乘法（张量积）对应，是线算子的卷积乘；“线性对偶”不会给出与表示范畴的乘法等价。(13.2)–(13.3) 是取范畴迹/去范畴化得到表示环，不是把 $*$ 解释成对偶。p.223 (13.11) 亦写球面 Hecke 代数作用。 | 删除或重写该旧注：$*$ 是卷积乘；`dim` 是范畴迹；$\lvert\Rep(G^\vee)\rvert$ 是其 $K_0$/表示环影子。不要保留“线性对偶”说。 |
| A03 | ch13 第668–672行 Thm 13 与第672行旧注；p.238 | “rank $n$ Galois representations over $K$, $\Loc_{\mathrm{GL}_n}/\sim$”；旧注称“$\operatorname{Gal}(K)$ 到 $\mathrm{GL}_n$ 的连续半单表示”。 | “$K$ 上秩 $n$ 的 Galois 表示”；旧注“$\operatorname{Gal}(K)$ 的连续半单表示（带适当分歧条件）”。 | 错（原文用语失准；旧注的数学陈述错） | Harris–Taylor/Henniart 的 $\mathrm{GL}_n$ 局部 Langlands 对应是 $n$ 维 Frobenius 半单 **Weil–Deligne** 表示（等价地半单 Weil 群表示）与不可约光滑表示的双射。紧投射有限群 $\operatorname{Gal}(K)$ 到 $\C$ 的连续表示必有限像（旧稿 p.229 自己论证过），不足以参数化所有光滑表示；须用 $W_K$/$\mathrm{WD}(K)$。本书 (13.98) 也已提醒 Galois、Weil、Weil–Deligne 的版本差别。 | 用可见注 **N13-1**（草案 §4）校准；旧注改写为 Weil–Deligne。不要把定理原文“Galois”误当通常的有限像复表示。 |
| A04 | ch13 第590行 Tutor Note；p.236 (13.90)–(13.91) | 原式 (13.90) 有 `/∏×H`，(13.91) 只有 `/∏`；正文：“Aut is functions on (13.90), $\widetilde{\mathrm{Aut}}$ is functions on (13.91)”。 | 旧注：“(13.90) 才是在 $S$ 处不模掉……(13.91) 则是 $S$ 处也模掉 ∏ 的版本”。 | 错·Tutor Note（与旧稿正文亦矛盾） | 原书 (13.90) 分母的 `×H` 正是在 $p$ 处模掉 $H$：其上的函数是 $H$-不变函数，对应 $\mathrm{Aut}$；(13.91) 不再含 `×H`，即在 $p$ 处什么也不模掉，函数带完整 $G(K_p)$ 作用，对应 $\widetilde{\mathrm{Aut}}$。旧稿正文第581–589行译得正确。 | 删除/重写该旧注；保留正文。 |
| A05 | ch13 第714、738行（(13.107)、(13.111)–(13.112)）；p.239–240 | $T(K)/T(\mathcal O)\simeq\Lambda$；底行左为 $\Lambda\text{-}\mathbf{mod}\otimes\Rep(T)$；但 (13.112) 明写 $\Rep(T^\vee)=\QC(\mathrm{pt}/T^\vee)$。 | “其中 $\Lambda$ 是 $T$ 的特征格”；“$\Lambda\text{-}\mathbf{mod}\otimes\Rep(T)$”。旧注已疑 `Rep(T)` 为笔误。 | 错（原文两处对偶记号笔误，旧译照录） | 对分裂环面 $T(K)/T(\mathcal O)\simeq X_*(T)$（余特征格），不是 $X^*(T)$；且 Langlands 对偶满足 $X^*(T^\vee)=X_*(T)$，故 $\QC(T^\vee)\simeq X_*(T)\text{-}\mathbf{mod}$。又 $\Loc^{\mathrm{unram}}_{T^\vee}=[T^\vee/T^\vee]\simeq T^\vee\times BT^\vee$，$\QC(BT^\vee)\simeq\Rep(T^\vee)$，故底行左应为 $\Lambda\text{-}\mathbf{mod}\otimes\Rep(T^\vee)$。 | 二阶段改正文为 $X_*(T)$、$\Rep(T^\vee)$（或至少加可见注 **N13-2** §4）。旧注第719行前半正确，但第720行“二者在环面情形恰好一致，故不影响结论”只对抽象秩成立，作为自然同构不成立，一并改。 |
| A06 | ch14 第232行 (14.25)；p.246 | 原图公式印作 $H_*(\mathrm{Conf}_k(\R^n))\to H^*(A)^{\otimes k}\to H^*(A)$。 | 同原式照录。 | 错（原文/旧译共同；公式作为映射不成立） | 从 $H_*(\mathrm{Conf}_k)$ 到 $H^*(A)^{\otimes k}$ 没有自然映射；E_n 结构给出的是 $H_*(\mathrm{Conf}_k(\R^n))\otimes H^*(A)^{\otimes k}\to H^*(A)$（先由构型类作用再相乘）。对照上一行 (14.24) 有 $\otimes A^{\otimes k}\to A$；共 $H_0$ 给乘法、$H_{n-1}$ 给括号（(14.28)）。已放大 p.246 确认印刷确实缺 $\otimes$。 | 改公式补 `\otimes`；加可见注 **N14-2**。 |
| A07 | ch14 第311–312行正文与旧注；p.247–248 | TFT 局部算子 $H^*(\mathcal Z(S^{n-1}))$ 是 $\PP_n$；T$^*[1]M$ 为 1-shifted symplectic，$\HH^*(M)$ 为 Gerstenhaber。p.248 原文说“$n$-shifted … functions should be $\PP_n$”。 | 旧注：“$n$-移位辛流形的函数环是 $\PP_n$（即括号次数 $1-n$）……$T^*[1]M$ 是 1-移位辛的，故其函数是 $\PP_2$”。 | 错·Tutor Note 自相矛盾；原文 p.248 指标也偏 1 | 若 $n$-移位⇒$\PP_n$，$n=1$ 应为 $\PP_1$、括号次数 0；但旧注下一句又正确说 $T^*[1]M$ 给 $\PP_2$、括号次数 $-1$。正确通则是 $k$-移位辛⇒函数带次数 $-k$ 括号⇒$\PP_{k+1}$。本书 p.267 自证：$T^*[3](\mathrm{pt}/G^\vee)$ “3-shifted symplectic, i.e. a $\PP_4/\mathbb E_4$ stack”。 | 改旧注；在 (14.33) 后加可见注 **N14-1**；原文 p.248 句宜注明“$k$-shifted 对应 $\PP_{k+1}$”。 |
| A08 | ch15 第414、432、436行 (15.51)、(15.55)、(15.56)；p.261 | 原书三式确印 $\operatorname{Sym}T_X[1]$、$T_X[1]$、$\operatorname{Sym}T_X[1]$；而 (15.46) p.260 印 $\HH^*(X)=\operatorname{Sym}T_X[-1]$。 | 三式照印为 $[1]$。旧注未察。 | 错（原文移位号笔误，旧译未校） | 按约定 $V[k]^i=V^{i+k}$：$T_X$ 在次数 0，则 $T_X[-1]$ 在次数 $+1$，故 $\Sym T_X[-1]$ 才是 $\HH^\bullet$（p.260 正文亦说 $T_X$ 在次数 0、$T_X[-1]$ 在次数 1）。$T_X[1]$ 在次数 $-1$，既不能给出 $\HH^\bullet$，也不能映射到正次数的 $\Ext^1(\mathcal F,\mathcal F)$（$\Ext^{<0}=0$）。Atiyah 类 $\xi\in\Vect(X)\mapsto\xi_{\mathcal F}\in\Ext^1$ 正对应 $T_X[-1]\to\Ext^\bullet$。 | 二阶段把 (15.51)(15.55)(15.56) 的 `[1]` 改为 `[-1]`（保留原文页图可查），并加可见注 **N15-1**。 |
| A09 | ch15 第108行 Tutor Note；p.253–254 | “there are many variants of what one might mean by a polarization.” 后文 $M=T^*X$ 给 $L^2(X)$；紧 Kähler 给全纯截面。 | “这里作者用‘极化’指实极化（把 $T_\C M$ 分解为全纯与反全纯两部分）；(15.11) 对应取零截面上的函数，是‘实极化’的一种。” | 错·Tutor Note | 把复化切丛分成全纯/反全纯部分是 **Kähler/复极化**（紧 Kähler 例 (15.12) 所属），不是实极化。$T^*X$ 的垂直极化（纤维为 Lagrangian）才是实极化，其极化截面沿纤维常值，对应 $X$（零截面）上的函数/半密度。旧注把两类混淆。 | 重写：实极化=Lagrangian 叶状结构；$T^*X\to X$ 的垂直极化给 $L^2(X)$；Kähler 情形用全纯线丛。 |
| A10 | ch15 第210–217行 (15.22) 与旧注；p.256 | 原图只有两行水平箭头：上行 $\mathcal Z(S^{n-1})\longrightarrow\C$，下行 $\mathcal Z(D^n)\longrightarrow\mathcal Z(M)$；无竖箭、无方块。 | 旧译改成 $2\times2$ 交换方块并加了左右两条竖箭；旧注称“作者原文只画了右侧竖直箭头，这里补成完整的交换方块……数学内容不变”。 | 错·图形 + Tutor Note 失实 | 放大 p.256 原图确认：两行之间没有任何竖直箭头（只有一个印刷句点）。且 $\C\to\mathcal Z(M)$ 作为线性空间映射并不自然；原意是“元素 $\mathcal Z(D^n)$ 在映射 $\mathcal Z(M\setminus\{x\})$ 下的像是数 $\mathcal Z(M)$”的逐元素图式。补成线性交换方块改变了图的性质。 | 还原为原图两行水平箭头（必要时用文字说明“$\mathcal Z(D^n)$ 代入求值得到 $\mathcal Z(M)$”），删除“只画了右侧竖箭”的旧注。TikZ 重绘须保留“只有两条水平箭”。 |
| A11 | ch15 第441行 (15.57)；p.261 | 原图顶行是 $X\hookrightarrow Z$（左端钩箭），竖排两箭下行，底行 $*\longrightarrow Y$。 | 旧译顶行 `X \longrightarrow Z`，丢了钩。 | 错·图形（机械保真） | 400 dpi 裁图 p.261 可见左端钩形开口。$X$ 是纤维，写嵌入比普通箭头更准确；D5 所报属实。 | 改 `X\hookrightarrow Z`；其余箭保持。 |
| A12 | ch15 第158行 Tutor Note；p.255 | 原句 “a shifted symplectic form”，行右只有一个橙色标签框 “sign”；句子本身并没有 “sign” 一词。 | 旧注：“原文此处印作 ‘shifted sign symplectic form’……多出的 ‘sign’ 是笔误或批注残留”。 | 错·Tutor Note（对原图的描述不实） | p.255 染色图显示 “shifted” 在行末，紧接着另起一行 “symplectic form”；“sign” 仅在右侧批注气泡中。正文译文“移位辛形式”本来正确，不必以“原文印错”解释。 | 删去“原文印作 shifted sign…”说法，最多注“页边有手写标签 sign，非正文”。 |
| A13 | ch15 第519行 Tutor Note；p.263 (15.66) | 换位子积映射 $\Pi_{[,]}$；曲面群关系为 $\prod_{i=1}^{g}[a_i,b_i]=1$。 | 旧注写 $\prod_i[g_i,g_{i+1}]$（且称“2g 个元素之积的换位子”）。 | 错·Tutor Note（公式错） | 若按相邻配对 $[g_1,g_2][g_2,g_3]\cdots$ 并非曲面基本群关系；标准关系是 $g$ 个换位子 $[a_1,b_1]\cdots[a_g,b_g]=1$。正确写法 $\prod_{i=1}^{g}[a_i,b_i]$。 | 修正旧注公式与措辞（“$g$ 个换位子的乘积等于 1”）。 |
| A14 | ch16 第252行；p.270 | “when we pass to the ind-coherent world, $k$ becomes a compact object”。 | “当我们过渡到导出凝聚世界时，$k$ 变成一个紧对象”。 | 错译（术语） | `ind-coherent` 是 **ind-凝聚**（归纳凝聚）层，不是“导出凝聚”。同段前后已译 `IndCoh`、`ind-凝聚层`。 | 改为“ind-凝聚（归纳凝聚）世界”。 |
| A15 | ch16 第534–542行 (16.87) 与旧注；p.277 | 原图：4 节点 $\fg,\Sym\fg,\cO(T^*M),\mathrm{Vect}(T^*M)$；5 条箭：$\fg\to\Sym\fg$、$\Sym\fg\to\cO(T^*M)$、$\fg\to\cO(T^*M)$、$\fg\to\mathrm{Vect}(T^*M)$（标 action）、$\cO(T^*M)\to\mathrm{Vect}(T^*M)$（标 $\{,\}$）。原图**没有** $H$ 与 $\iota$ 两个节点标签。 | 旧译改为 $2\times2$ 交换方块：上横 $H$、左竖 $\iota$、右竖 $\{ ,-\}$、下横 action；并加注“按数学含义重排”。 | 错·图形不保真（数学等价不等于原图） | p.277 放大：原图是 4 节点 5 箭的有向图（两条从 $\fg$ 出发的斜/横箭），旧方块把它改成 4 箭并新增 $H,\iota$ 两个名字；原文 $H$ 只在 (16.85) 正文定义。审读组规程要求标签/方向/位置保持原样。 | 按原图重绘（tikz-cd 或 tikz），保留 action、$\{,\}$ 两处标签，去掉 $H,\iota$ 标签；正文已定义 $H$，无需在图里再造。 |
| A16 | ch16 第545–550行 (16.88)；p.277 | 原图 $M\longrightarrow\fg^*$ 下方两个小圆箭**同为顺时针**（箭头均在右上侧）。 | 旧译左 `\circlearrowleft`（逆），右 `\circlearrowright`（顺）。 | 错·图形（左圆箭反向） | 170 dpi 裁图 p.277：两枚圆形弯箭形状相同，均顺时针。虽只表 $G$-作用、不改变公式意义，但违反“重绘不改图”的保真要求。 | 两枚同向（均顺时针）；或用文字标明两侧皆 $G$-作用。 |
| A17 | ch16 第120行与 ch17 第180行的 Tutor Notes；p.267 (16.15)–(16.18)、p.282 (17.8)–(17.11) | “This is 3-shifted symplectic, i.e. a $\PP_4/\mathbb E_4$ stack … this gets 3-shifted …”. | 旧注第120行：“$\cM^1$ 按定义是 $2$-移位辛的；而 $T^*[3]$ 是 $3$-移位辛的……作者把两种描述混在一起”。第180行又称“$\QC(\fg^{\vee*}/G^\vee)$ 的 $2$-移位辛结构”。 | 错·Tutor Note | 与 A07 同一误区。$\fg^{\vee*}[2]$ 的 $[2]$ 只是向量空间的上同调移位；$\fg^{\vee*}[2]/G^\vee\simeq T^*[3](\mathrm{pt}/G^\vee)$ 是 $3$-移位辛（$\PP_4/\mathbb E_4$）。作者没有“混”；是旧注把 cohomological shift 当 symplectic shift。 | 改两条旧注；加可见注 **N16-1** 于 (16.18) 后。 |
| A18 | ch16 第11行 keytakeaways；p.271 (16.51)–(16.54) | $\cM^1=\fg^{\vee*}[2]/G^\vee\to\cM^0=\fh^{\vee*}[2]/W$ 是特征多项式映射；$\cM^0$ 是 Coulomb branch。 | 概括块称 $\cM^0=\fh^{\vee*}[2]/W$ 为“幂零锥”。 | 错·概括块概念误标 | $\cM^0$ 是 Cartan 的仿射商（Coulomb 分支），并非幂零锥 $\mathcal N=\{\chi=0\}\subset\fg^{\vee*}$；后者只是 $\chi$ 的一个特殊纤维。AG 的幂零奇异支撑限制的是 $T^*[1]\Loc\to\cM^0$ 的 $0$-纤维。 | 改概括块为“Cartan 商/ Coulomb 分支 $\cM^0$”；加可见注 **N16-2**。 |
| A19 | ch16 第220行 (16.38)；p.270 | 原书印 $S=H_{S^1}(\mathrm{pt})=H^*(BS^1\simeq\C\PP^\infty)\simeq k[u]$。 | 旧译照录 $H_{S^1}(\mathrm{pt})$，无上标 $*$。 | 错（原文记号漏星；旧译未校） | 等变上同调的标准记号是 $H^*_{S^1}(\mathrm{pt})$；右端 $H^*(BS^1)=k[u]$、$\lvert u\rvert=2$ 是上同调。旧稿 (16.37) 也写 $H^*(pt)$。 | 改 $H^*_{S^1}(\mathrm{pt})$（并在校记说明原书漏星）。 |
| A20 | ch17 第271–283行 (17.26)；p.285 | 原图：$\operatorname{Gal}(\overline\Q_p/\Q_p)\longrightarrow G^\vee\xrightarrow{V}\mathrm{GL}$ 为实箭；$\operatorname{Gal}\to\langle F\rangle$ 实箭；$\langle F\rangle\dashrightarrow G^\vee$ 为**虚箭**。 | 旧译 $\langle F\rangle$ 到上方只用实 `\nearrow`，旁边以文字“（虚线）”标注；上排第三节点写 $\mathrm{GL}(V)$。 | 错·图形（虚箭被画成实箭） | p.285 放大清楚：上行第三节点原为 $\mathrm{GL}$（$V$ 标在第二箭上方），底到顶的斜箭是虚线。文字“（虚线）”不能替代线型，且易被读成实箭。 | 用 `\dashrightarrow`/TikZ dashed 从 $\langle F\rangle$ 到 $G^\vee$；节点作 $\mathrm{GL}$，保留 $G^\vee\xrightarrow{V}\mathrm{GL}$。 |
| A21 | ch17 第416–423行 (17.47)；p.287 | 原图 $V_\rho$ 在上、$C$ 在下，中间有**两条**竖箭：左侧直下（投影），右侧由 $C$ 弯向上回 $V_\rho$ 的曲箭（截面）。 | 旧译只有一条 `\downarrow`。 | 错·图形（漏右曲箭） | p.287 放大；正文紧接着“look at locally constant sections”，曲箭正是截面的图式，漏掉后 (17.48)–(17.49) “$\rho+$ flat section”失去图形来源。 | 恢复两条箭：投影向下的直箭 + 右侧从 $C$ 向上回 $V_\rho$ 的弯曲箭。 |
| A22 | ch17 第576–583行 (17.72)；p.290 | 原图 4 节点排成上排 $\Loc^{M^\vee}_{G^\vee}\xrightarrow{\mu}T^*[1]\Loc_{G^\vee}\xlongequal{}\operatorname{Map}(C,\fg^{\vee*}/G^\vee)$，下排 $\Loc_{G^\vee}\xlongequal{}\operatorname{Map}(C,\mathrm{pt}/G^\vee)$；**三条下行箭**：最左竖直 $\Loc^{M^\vee}\to\Loc$；中间斜箭 $T^*[1]\Loc_{G^\vee}\to\Loc_{G^\vee}$；最右斜箭 $\operatorname{Map}(C,\fg^{\vee*}/G^\vee)\to\operatorname{Map}(C,\mathrm{pt}/G^\vee)$。 | 旧译改成 $2\times2$ 方块：上左 $\to$ 上右，再左右各一条竖直下箭到底行；只留两条下箭，且右竖箭从上右（被等号合并的 $T^*[1]\Loc=\Map(C,\fg^\vee*/G^\vee)$）落到右下。 | 错·图形结构（把三箭菱形/梯形改成双方块） | p.290 放大：没有右侧竖直边；三条下行箭的起点/终点各不同（见上）。旧方块把中间斜箭删掉、把右斜箭改成从 $T^*[1]\Loc$ 直下的竖箭，既丢信息又误挂源对象。 | 按原图重绘；加可见注 **N17-4** 解释三条下行箭各是什么。不要用对称 2×2 方块。 |
| A23 | ch17 第1046–1054行 (17.137)；p.297 | 原图上行 $\prod' X(K)/G(\cO)\xlongequal{}\Bun^X_G\xlongequal{}\operatorname{Map}(C,X/G)$；下行 $G(F)\backslash G(\A)/G(\cO_\A)\xlongequal{}\Bun_G\xlongequal{}\operatorname{Map}(C,\mathrm{pt}/G)$；三条下行箭均标 $\pi$。 | 旧译两行各列之间没有等号，仅三列并排，三条箭画在中间行。 | 错·图形（漏链中等号） | p.297 放大：上下两行每个相邻对象间都有双线等号；旧稿 (17.137) 两个 `&` 处直接空着。箭本身三条位置大体正确。 | 在两行相邻项间补 `=`（或 `\xlongequal{}`），保留每列三支 $\pi$ 箭。 |
| A24 | ch17 第468–475行 (17.55)；p.288 | 原图下行箭 $\pi$ 位于**最左** $\Loc^{M^\vee}_{G^\vee}$ 正下方，右侧才是 $\xlongequal{}\Map(C,M^\vee/G^\vee)$。 | 旧译用 `array{c}`：上行是整条等式居中，箭 $\downarrow\pi$ 排在整条长等式正下方（视觉上挂在等号/右半），下行居中。 | 错·图形挂位（较 A22 轻，但确实不保真） | p.288 裁图：箭中心对准左端 $\Loc^{M^\vee}$，不在长公式中点。旧稿 `{c}` 使箭脱离源对象。 | 改为左对齐多列（如 `aligned`/`array{ccc}`），确保 $\pi$ 箭在 $\Loc^{M^\vee}$ 正下方。 |
| A25 | ch17 第795–799行 Tutor Note；p.291–293，Remark 122、Example 118/(17.98) | “Secretly we are quantizing the $\PP_3$-variety $M^\vee$ to an $\mathbb E_3$-algebra”；“We have $\omega$ instead of $\mathcal O$ because of the same reason that we need $\mathrm{IndCoh}$ instead of $\QC$.” | 旧注称 $\PP_3$ 是“$M^\vee$ 的 $3$-移位 Poisson 结构（$\PP_3$）”；称 (17.98) 的 $\omega$ 是“$T^*X^\vee$ 上的全纯体积形式/Canonical bundle 的平方根型对象”。 | 错·Tutor Note（两处概念混淆） | (i) $\PP_3$ 在这里来自 $\C^\times$ 权 2 的辛形式/括号次数 $-2$ 的分次 Poisson 结构（对照 (16.93)–(16.94) 与 Example 113），不是“3-移位”的辛/泊松结构；按 A07 的对应，3-移位辛是 $\PP_4$，切勿混。(ii) (17.98) 的 $\omega$ 是相对对偶化层/体积形式层（与 (13.19) Remark 90 的 $\omega$、IndCoh 对偶化同一角色），不是“任选的全纯体积形式”更不是典范丛的平方根。 | 删改注：$\PP_3$ 说明为“权 $-2$ 的括号/分次 $\PP_3$”；$\omega$ 说明为对偶化层（为什么用 $\omega$ 而不是 $\mathcal O$）。不要自造“平方根”来源。 |
| A26 | ch17 第1278–1285行 Tutor Note；p.299 (17.148)–(17.152) | 原书：$\mathcal H\simeq\lvert\Rep(G^\vee)\rvert\simeq\cO(G^\vee/G^\vee)$；$\lvert\Rep\rvert$ 自第 12–13 章以来就是表示环。 | 旧注：“$\lvert\Rep(G^\vee)\rvert$ 记号并不标准……竖线可能表示取‘底层范畴’或‘同伦范畴’……当 Satake 等价简写即可”。 | 错·Tutor Note（与全书记号冲突） | (13.3) 明写 $\lvert\Rep(G^\vee)\rvert$ 是表示环；(13.7) 经典 Satake $\mathcal H\simeq\lvert\Rep(G^\vee)\rvert$；(13.60) $\lvert\Rep\rvert=\cO(G^\vee/G^\vee)$。竖线是去范畴化/取 Grothendieck 环类，不是未知的“底层范畴/同伦范畴”。 | 重写该注；并用可见注 **N17-1** 在 (17.152) 后校准。 |
| A27 | ch17 第59–63行 Tutor Note；p.280 (17.1)–(17.2) | 原文只称 locally constant representations of $G$ 由 $H_*(G)$ 作用；未称 $H_*(G)\cong H^*(\Omega G)$。 | 旧注：“对连通紧群，$H_*(G)\cong H^*(\Omega G)$，它与 $H^*(BG)$ 通过 Koszul 对偶相关联”。 | 错·Tutor Note（一般事实不成立） | 反例 $G=S^1$：$H_*(S^1)=k\oplus k[-1]$ 有限维外代数，而 $\Omega S^1\simeq\Z$ 离散，$H^*(\Omega S^1;k)\cong k^{\Z}$ 无限维。$H_*(G)$ 的 Pontryagin 代数与 $H^*(BG)$ 的 Koszul 对偶是另一回事；不能说 $H_*(G)\cong H^*(\Omega G)$（一般需同伦群超越次数等条件，且对象是链代数/Eilenberg–Moore 对偶）。 | 删除该错误同构句；如要讲 Koszul 对偶，改为 $H_*(G)$ 的 Pontryagin 代数与 $H^*(BG)$ 的适当 Koszul 对偶，勿用 $\Omega G$ 同构。 |

### 2.2 B 类：疑似、原文疑误或未决（不静默改）

| ID | 位置（旧稿行/式号；PDF 页） | 原文 | 旧译/旧注 | 判定 | 证据 | 建议动作 |
|---|---|---|---|---|---|---|
| B01 | ch13 第368行 (13.52)；p.231 | 原印 $\dfrac{1}{\det(1-F_v)}$，无 $t$。 | 照录。 | 疑·原文省略变量 | (13.44) 与 (13.53) 均用 $\det(1-tF)$；此式应是把 $t=1$ 代入的简写或漏 $t$。直接写 $\det(1-F_v)$ 在 $F_v$ 为形式变量/特征值集合时需解释。 | 不静默改；如再版可在 $F_v$ 注“$t=1$ 的特例”。 |
| B02 | ch13 第388行 (13.56)；p.231 | 原印 $L(\rho,V,s)=\prod'\det(1-F_{\mathfrak p}p^{-s})^{-1}$，未写 $V(\rho(F_{\mathfrak p}))$。 | 照录。 | 疑·记号省略/笔误 | 对照 (13.68) 写的是 $\det(1-p^{-s}V(\rho(F_{\mathfrak p})))$；(13.56) 中的 $F_{\mathfrak p}$ 若不先作用 $V$ 不能取 $V$ 上的行列式。 | 建议改/注为 $\det(1-p^{-s}V(\rho(F_{\mathfrak p})))$；标为原文简写。 |
| B03 | ch13 第311行；p.229 | “An automorphic form $f\in\mathrm{Aut}$ is, in particular, a joint eigenfunction of all of the Hecke operators.” | “自守形式 $f\in\mathrm{Aut}$ 尤其是所有 Hecke 算子的联合特征函数。” | 疑·原文过强 | 一般自守形式不必是 Hecke 联合特征函数；只有在不可约自守表示/一维特征空间内（或取特征分解后）才有联合特征形式。原文接着说“我们可以问如何刻画特征值”，语境是 Hecke 特征形式。 | 建议改“Hecke 特征形式（或在适当分解下的特征向量）”；至少加“特征形式”限定。 |
| B04 | ch13 第479–480行及旧注；p.233 | “Langlands conjectures imply that $L(\rho,V,s)$ is entire for $\rho$ irreducible (and dim $>1$).” | 旧译照译；旧注只说一维 ζ 有极点、要去掉可能极点。 | 疑·原文不充分 | 若 $V$ 含 $G^\vee$ 的平凡子表示，则 $V\circ\rho$ 含平凡表示，$L$ 仍含 $\zeta(s)$ 因子而有极点，$\dim\rho>1$ 不排除。标准整性要另外对 $V$（如无平凡分量）或对 $L$-因子的归一化作条件；旧注未指出这一点。 | 不改正文；旧注补“还须 $V$ 无平凡分量/按归一化取整”。列为未决待查作者约定。 |
| B05 | ch14 第248–259行 Example 98、第90行 Example 94、第4行 keytakeaways；p.246–247 | “A small $n=1$: ordinary Poisson”；另 p.251 称 $n$ 奇像普通 Poisson、$n$ 偶是 Gerstenhaber。 | 旧译照录；keytakeaways“$n=1$ 是普通 Poisson 代数”。 | 疑·原文边界/高 $n$ 过宽 | $H_*(E_1)$ 是结合操作子，$H^*(E_1\text{-代数})$ 一般为分次结合、未必交换，不能因此成为普通 Poisson；$\PP_1$ 若按“括号次数 $1-n=0$”抽象定义则为普通 Poisson，但与 $\HH^*$ 的退化叙述不一致。$n=4,6,\dots$ 的括号次数为 $-3,-5,\dots$ 也不等于通常 $-1$ 的 Gerstenhaber。 | 作为边界注/讨论题；不要把“$n=1$ 普通 Poisson”“偶 $n$ 全为 Gerstenhaber”当定理。可在卡片 C04 讨论。 |
| B06 | ch14 第282行；p.247 | “for $X$ an affine variety and $\cO(M)$ (instead of $C^\infty(M)$)”。 | “用 $\cO(M)$（而非 $C^\infty(M)$）”。 | 疑·原文笔误 | 上下文 $X=\Spec R$；仿射簇的函数环应是 $\cO(X)$，不是 $\cO(M)$（$M$ 是流形）。 | 可改 $\cO(X)$ 并注明原书误；勿静默。 |
| B07 | ch14 第344行 Tutor Note；p.248 (14.36) | 原图三支：Assoc→Lie 取括号、Lie→Assoc 取 U、Assoc→Comm 取交换化。 | 旧注称“交换化一支图中省略”，但紧前 (14.36) 旧译实际写了 $\mathrm{Comm}\xleftarrow{}\mathrm{Assoc}$。 | 疑·旧注自述与排版不符（小） | 读旧稿 (14.36)；Comm←Assoc 已存在，未省。 | 改“图中保留/线性化写法已含交换化一支”，或删末句。 |
| B08 | ch15 第111–116行 Example 106；p.253 | “looking at holomorphic functions, i.e. something like $\Gamma(M,\mathcal L)$ for a line bundle … $c_1(\mathcal L)=\omega$”。 | “全纯函数，即形如 $\Gamma(M,\cL)$”。 | 疑·原文概念不精确 | $\Gamma(M,\cL)$ 是线丛的全纯截面，不是 $M$ 上全纯函数；且 $c_1(\cL)=\omega$ 要求 $[\omega]$ 整。Kähler 极化几何量子化还常需 $\cL\otimes K_M^{1/2}$（metaplectic/square-root canonical）才有半密度配对。 | 不改正文但加可见注 **N15-2** 校准；旧注如需补一句“截面非函数”。 |
| B09 | ch16 第214行；p.269 | “For a finite group, the homology of the group is literally the group algebra.” | “对有限群，群同调字面上就是群代数。” | 疑·原文表述不确 | 有限群 $G$ 的群同调 $H_*(G;k)$ 是分次（余交换 Hopf）代数，一般不是群代数 $k[G]$；例如 $G=C_2$，$H_*(C_2;k)$ 在奇特征下是分次多项式，与 $k[C_2]\cong k\times k$ 不同。作者此句只是类比“群代数有乘法”来引出 Pontryagin 乘。 | 建议改“类比：有限群的群代数…；群同调亦带 Pontryagin 乘，但不是字面上的群代数”。仅存疑。 |
| B10 | ch17 第900–903行 (17.112)；p.295 | 原印 $\Xi(s)=\dfrac{\Gamma(s/2)}{\pi^{s/2}}\xi(s)$。 | 旧译照录 $\xi(s)$。 | 疑·原文符号/公式误（高置信） | 紧接 (17.113) $\Xi(s)=\int_0^\infty y^{s/2}\sum_{n\ge1}e^{-n^2\pi y}dy$；逐项积分得 $\Gamma(s/2)\pi^{-s/2}\zeta(s)$。若 $\xi$ 取通行 Riemann $\xi(s)=\frac12s(s-1)\Lambda(s)$，右端更不相等。故右端应为 $\zeta(s)$（或作者把 $\xi$ 另定义为 completed zeta，但全文未说明）。 | 加可见注 **N17-2**；不静默改，因可能是作者记号约定。 |
| B11 | ch17 第951–954行 (17.124)；p.296 | 原印 $L_\infty=\displaystyle\int_{\mathbb R^\times}\Phi_\infty(x)\,e^{-\pi x^2}$；重复写出 $\Phi_\infty(x)=e^{-\pi x^2}$，无 $\lvert x\rvert^s$、无 $d^\times x$；原稿页边手写 “missed”。 | 旧译照录，无旧注。 | 疑·原文公式未完成（明显） | 按字面积分无测度、被积函数只是 Gaussian 平方，不能定义局部 $L$-因子。标准阿基米德局部 zeta 积分形如 $\int_{\mathbb R^\times}\Phi_\infty(x)\lvert x\rvert^s\,d^\times x$（是否含 $\pi^{-s/2}$ 依归一化）。 | 加可见注 **N17-2** 指明残缺；不要替作者编造唯一归一化。 |
| B12 | ch17 第823行；p.293 | “so $G=\mathrm{PSL}_2(\Z)$”。 | 旧译照录“$G=\mathrm{PSL}_2(\Z)$”。 | 疑·原文笔误 | 后文 $H=N\subset\mathrm{PSL}_2$、$H=T\subset\mathrm{PSL}_2$，且模曲线商为 $\mathrm{PSL}_2(\Z)\backslash\mathbb H$；$G$ 应是 $\mathrm{PSL}_2(\R)$（或 $\mathrm{SL}_2(\R)$），不是 $\mathrm{PSL}_2(\Z)$（那是离散子群）。 | 改 $G=\mathrm{PSL}_2$（或 $\mathrm{SL}_2$）并注明；至少列为原文笔误。 |
| B13 | ch17 第996–998行 (17.132)；p.297 | 原图分母为 $\mathcal A_{\mathbb A}^{\times}$（花体 A、下标黑板 A）；$\Pic(C)(k)=F^\times\backslash\mathbb A^\times/\mathcal A_{\mathbb A}^\times$。 | 旧译分母排成 $\mathbb A_A^{\times}$（黑板 A、下标 A）。 | 疑·字形/记号未决 | 400 dpi 原图分母首字母是花体 $\mathcal A$，不是黑板 $\mathbb A$。标准函数域 Picard 群应为 $F^\times\backslash\mathbb A^\times/\mathcal O_{\mathbb A}^\times$（或 $\widehat{\mathcal O}{}^\times$，整体可逆元的极大紧开子群）；原书 $\mathcal A_{\mathbb A}^\times$ 可能是该符号的手写变体/印刷失常。旧译改成黑板 A 更易被读成 adele 环而失去 moduli 意义。 | **未决，不静默改**：保留原图符号或统一为 $\mathcal O_{\mathbb A}^\times$ 并加校记；请 lead/作者考证。 |

### 2.3 C 类：可读性、术语一致性建议（不是数学错误）

| ID | 位置 | 现状 | 建议 | 依据 |
|---|---|---|---|---|
| C01 | ch13 第649、801、803行 | “完全胚（perfectoid）” | 统一“完美胚（perfectoid）”或保留 perfectoid 英文。 | 中文数学界更通行“完美胚空间”；本书他处未出现另一写法。 |
| C02 | ch13 全章 vs ch17 第813–862行 | ch13 用“Hecke 特征值/特征形式”；ch17 多处“Hecke 本征值/本征形式”，同页又偶见“特征”。 | 择一统一（建议“特征值/特征形式”，与 ch13 及本书多数一致；至少同一章不要混）。 | `ch13` 与 `ch17` 自检；属风格不是错。 |
| C03 | ch17 第495、500行 | “解范畴化”仅 2 见；全书其余 19 处为“去范畴化”。 | 改“去范畴化（decategorification）”。 | 全文检索去范畴化 19、解范畴化 2，均在本章。 |
| C04 | ch17 第898行 | “Hecke 本征特征（Hecke grössencharacters）”。 | “Hecke 特征（Größencharaktere/Hecke characters）”；不必叠“本征”。 | 中文惯用；避免与“本征值”混淆。 |
| C05 | ch17 第824行 | “红线是 horocycle” | “极限圆（horocycle）”或保留英文并加中文。 | 可读性。 |
| C06 | ch14 第272行 (14.30) | $\wedge^\bullet T_M=\mathrm{Sym}\,T[-1]$，第二项漏下标 M。 | $\mathrm{Sym}\,T_M[-1]$（与第298行及 (14.32) 一致）。 | 同页 (14.32) 写 $T_M$；纯排版。 |
| C07 | ch15 第245行 | “Ran 空间（你空间的有限子集构成的空间）”。 | “Ran 空间（所给空间/原空间的有限子集所成空间）”；“你空间”是 your space 硬译。 | 可读性。 |
| C08 | ch17 第941行 (17.122)；p.296 | 旧译 $\int\chi_v\Phi_v(x)\,d^*x\cdot\lvert x\rvert_v^s$，$\lvert x\rvert^s$ 排在微分之后，形式上一层可读成乘在积分外。 | 写 $\int_{K_v^\times}\chi_v(x)\Phi_v(x)\,\lvert x\rvert_v^s\,d^\times x$，并补括号 $\chi_v(x)$。 | 原书也排在后面，但数学上应在积分内；公式清晰度建议。 |
| C09 | ch13 第638行 | “在红点之外”（away from the red point）。 | “在奇点（原稿标红处）之外”。 | 直译“红点”读者不知指什么；非数学错。 |
| C10 | ch17 第916–926行 | “它由单个数确定，即 $\chi_v\in\C^\times$”；后文又用 $\chi_v$ 既作特征又作取值。 | 写 $\chi_v(\varpi)=:\chi_v\in\C^\times$（并固定均匀化子 $\varpi$），避免特征与其值混用。 | 可读性/概念清晰。 |

---

## 3. D5 报来的旧译图形问题：独立复核专表

以下均以原书渲染图核对（170 dpi 全页，关键处 400 dpi 裁图放大），不依赖 D5 的转述。旧稿行号是当前 ch15–ch17.tex。

| 编号 | 式号/旧稿行 | D5 报告 | 独立复核结果 | 原图事实与修复要点 | 关联 |
|---|---|---|---|---|---|
| D5-01 | (15.22) / ch15 210–217 | 原文只两行水平箭头、非交换方块、旧注失准 | **确认** | p.256：上行 $\mathcal Z(S^{n-1})\to\C$，下行 $\mathcal Z(D^n)\to\mathcal Z(M)$；无竖箭。旧稿加了左右竖箭成方块；旧注“原文只画右侧竖箭”也假。 | A10 |
| D5-02 | (15.57) / ch15 443 | $X\hookrightarrow Z$ 漏钩 | **确认** | p.261 顶行左端为钩箭；旧稿 `\longrightarrow`。其余三箭头方向正确。 | A11 |
| D5-03 | (16.87) / ch16 536–540 | 原文 4 节点 5 箭头、无 $\iota/H$ | **确认** | p.277：4 节点 $\fg,\Sym\fg,\cO(T^*M),\Vect(T^*M)$；5 箭如上；只有 action 与 $\{,\}$ 两标签，无 $H,\iota$。旧方块：4 箭、增两标签。 | A15 |
| D5-04 | (16.88) / ch16 545–550 | 两圆箭同向、旧译相反 | **确认** | p.277 两个小圆箭同为顺时针；旧左 `\circlearrowleft` 反向。 | A16 |
| D5-05 | (17.26) / ch17 276–282 | $\Gal\to G^\vee\to GL$ 与实/虚箭 | **确认** | p.285：上横两实箭，$\Gal\to\langle F\rangle$ 实箭，$\langle F\rangle\dashrightarrow G^\vee$ 虚箭；上行第三节点是 $\mathrm{GL}$（$V$ 标在箭上），旧译节点 $\mathrm{GL}(V)$ 且实箭加文字“（虚线）”。 | A20 |
| D5-06 | (17.47) / ch17 418–423 | 漏右侧弯曲箭 | **确认** | p.287：直下投影箭 + 右侧从 $C$ 弯向上到 $V_\rho$ 的曲箭（截面）；旧仅一条下箭。 | A21 |
| D5-07 | (17.72) / ch17 577–583 | 三角/菱形被错成双方块 | **确认** | p.290：三条下行箭（左竖、从上中 $T^*[1]\Loc$ 到左下 $\Loc$、从右上 $\Map(C,\fg^\vee*/G^\vee)$ 到右下 $\Map(C,\pt/G^\vee)$）；旧只有左右两条竖箭，结构错。详见 A22。 | A22 |
| D5-08 | (17.137) / ch17 1048、1051 | 漏链中等号 | **确认** | p.297：上下两行每个相邻项间均有长双等号；旧两行等号全缺。三支 $\pi$ 箭及挂位大体对。 | A23 |
| D5-09 | (17.49) / ch17 431–437 | 声称箭头挂位有误 | **不成立（不建议改）** | p.287 放大：下行箭在 $\Loc^V_{G^\vee}$ 正下方（居中于该词，不在等号下）。旧稿用 `array{ccc}`，箭在第二行第一列，正对第一列 $\Loc^V$；与原文一致。仅为旧译用单 `=` 代替原长双线，属字体差异。 | 无 |
| D5-10 | (17.55) / ch17 469–475 | 箭头挂位有误 | **确认** | p.288：$\pi$ 箭在左端 $\Loc^{M^\vee}$ 正下方；旧用 `array{c}` 把整行等式居中，箭落到长公式中点/等号下方。 | A24 |
| D5-11 | (17.134) / ch17 1006–1011 | 箭头挂位有误 | **不成立（不建议改）** | p.297 放大：$\pi$ 箭在左上 $\operatorname{Pic}^{\mathbb A^1}$ 下方；旧 `array{ccc}` 第二行第一列 `\downarrow\pi` 正对第一列 $\Pic^{\mathbb A^1}$，挂位正确。仅旧用 `=` 代替原长双线等号、及首列宽度不同，可读性无实质问题。 | 无 |

**给 D5/机械组的净结论**：D5 的 11 项中 9 项确认（15.22、15.57、16.87、16.88、17.26、17.47、17.72、17.137、17.55），2 项（17.49、17.134）属误报/过度敏感，请勿改原已正确挂位。图形还原属机械重绘；可见新注只对概念性最强的 (17.72) 草案一条（N17-4），其余用修图与改旧注处理即可，以免注文膨胀。

---

## 4. 新可见批注草案（12 条，均可直接放入 PDF）

说明：`\begin{reforgenote}{短标题}…\end{reforgenote}` 为 lead 已加入 preamble 的环境；以下每条给出**确切旧稿锚点**（建议插在该行后/该式后，不要插进数学环境内部）。正文中文标点、公式均按旧稿宏（`\cA,\cO,\cG` 等原有宏；未用新宏）。条数 12 在 8–12 上限内，内容优先给“校准/误解/原文疑误/指标”，不重复正文。

### N13-1｜局部 Langlands 的参数不是有限像 Galois 表示
- **锚点**：`ch13.tex` 第 670 行 `\end{srcthm}` 之后、第 671 行“这是在说…”之前（Theorem 13 后；PDF p.238）。
- **拟插入源码**：

```latex
\begin{reforgenote}{局部 Langlands 的参数类型}
定理 13 的精确对象是 $K$ 上 $n$ 维 Frobenius 半单 Weil--Deligne 表示（等价地，相应的半单 Weil 群表示），而不是投射有限群 $\operatorname{Gal}(K)$ 到 $\mathrm{GL}_n(\mathbb C)$ 的连续表示：后者必为有限像，远不足以参数化所有不可约光滑表示。Harris--Taylor/Henniart 的 $\mathrm{GL}_n$ 局部 Langlands 对应应在此意义下阅读；本书 (13.98) 已提醒 Galois、Weil、Weil--Deligne 的版本差别。
\end{reforgenote}
```

### N13-2｜环面 Koszul 对偶：余特征格与对偶稳定化子
- **锚点**：`ch13.tex` 第 742 行 `\end{equation}`（(13.112)）之后、第 743 行“我们可以把这看作…”之前（PDF p.240）。
- **拟插入源码**：

```latex
\begin{reforgenote}{对偶环面的稳定化子}
这里 $\Lambda$ 应是余特征格 $X_*(T)=X^*(T^\vee)$（故 $\Gr_T\simeq X_*(T)$，$\QC(T^\vee)\simeq\Lambda\text{-}\mathbf{mod}$）。又 $\QC([T^\vee/T^\vee])\simeq\QC(T^\vee)\otimes\QC(\mathrm{pt}/T^\vee)$，而 $\QC(\mathrm{pt}/T^\vee)=\Rep(T^\vee)$（正是 (13.112)）；因此 (13.111) 左下应为 $\Lambda\text{-}\mathbf{mod}\otimes\Rep(T^\vee)$，原印 $\Rep(T)$ 应是同一个对偶记号的笔误。环面情形两格作为抽象格虽同秩，$\Lambda$ 与 $\Lambda^\vee$ 的角色并不可互换。
\end{reforgenote}
```

### N14-1｜移位辛的编号：$k$-移位对应 $\PP_{k+1}$
- **锚点**：`ch14.tex` 第 305 行 `\end{equation}`（(14.33)）之后、第 307 行旧 Tutor Note 之前（或紧接第 309 行“事实上它是 1-移位辛流形”后；PDF p.247–248）。
- **拟插入源码**：

```latex
\begin{reforgenote}{移位辛的指标差一}
$T^*[1]M$ 是 $1$-移位辛的，故 $\cO(T^*[1]M)\simeq\mathrm{HH}^\bullet(M)$ 带的是次数 $-1$ 的括号，即 $\PP_2$（Gerstenhaber），不是 $\PP_1$。一般地，$k$-移位辛流形上的函数带次数 $-k$ 的括号，属于 $\PP_{k+1}$：后文 (16.16) 的 $3$-移位辛对应 $\PP_4/\mathbb E_4$ 正是同一约定。原文第 248 页“$n$-shifted $\Rightarrow\PP_n$”的编号应按 $k=n-1$ 校正；若照字面取 $n=1$，会得到次数 $0$ 的括号，与 $\HH^\bullet$ 不符。
\end{reforgenote}
```

### N14-2｜(14.25) 漏掉的张量积
- **锚点**：`ch14.tex` 第 233 行 `\end{equation}`（(14.25)）之后、第 234 行“带有这种额外结构…”之前（PDF p.246）。
- **拟插入源码**：

```latex
\begin{reforgenote}{(14.25) 左端漏了 $\otimes$}
(14.25) 从 $H_*(\mathrm{Conf}_k(\R^n))$ 到 $H^*(A)^{\otimes k}$ 并无自然映射，应有一个张量积符号。$\mathbb E_n$ 结构给出的是
$H_*(\mathrm{Conf}_k(\R^n))\otimes H^*(A)^{\otimes k}\to H^*(A)$：先用构型空间的同调类作用，再相乘/代入。$k=2$ 时 $H_0\oplus H_{n-1}$ 的两个类分别给出乘法与次数 $1-n$ 的括号，这正是下文 (14.28)--(14.30) 的来源。
\end{reforgenote}
```

### N15-1｜Atiyah 类的移位号：$T_X[-1]$ 而非 $T_X[1]$
- **锚点**：`ch15.tex` 第 438 行 `\end{equation}`（(15.56)）之后、第 440 行“现在设 $X$ 奇异”之前（PDF p.261）。
- **拟插入源码**：

```latex
\begin{reforgenote}{Atiyah 类的移位号}
(15.46) 把 $\mathrm{HH}^\bullet(X)$ 写成 $\operatorname{Sym}T_X[-1]$，即向量场是次数 $+1$ 的生成元；因此 $\mathrm{HH}^\bullet$ 在 $\mathrm{Ext}^\bullet(\cF,\cF)$ 上的作用、以及 Atiyah 类 $\xi\mapsto\xi_\cF\in\mathrm{Ext}^1$ 给出的映射都应当用 $T_X[-1]$、$\operatorname{Sym}T_X[-1]$。此处 (15.51)、(15.55)、(15.56) 印成 $T_X[1]$ 会使生成元落在次数 $-1$，既不能映到正次数的 $\mathrm{Ext}$，也与 (15.46) 矛盾；宜视为移位号笔误。
\end{reforgenote}
```

### N15-2｜Kähler 极化的输出是全纯截面，不是函数
- **锚点**：`ch15.tex` 第 116 行 `\end{equation}`（(15.12)）之后、第 118 行 `\paragraph{配对}` 之前（PDF p.253）。
- **拟插入源码**：

```latex
\begin{reforgenote}{截面不是函数；Kähler 极化还要整性}
这里 $\Gamma(M,\cL)$ 是线丛 $\cL$ 的全纯截面空间，不是 $M$ 上的全纯函数；预量子化还要求 $[\omega]\in H^2(M,\mathbb Z)$ 才能取到 $c_1(\cL)=\omega$。若按半密度/自旋修正，实际 Hilbert 空间还要再作 metaplectic 修正（例如取 $\cL\otimes K_M^{1/2}$ 的全纯截面，若平方根存在）。$L^2(X)$ 的直写只在平直 $T^*X$ 的垂直极化下成立；不要把 $\Gamma(M,\cL)$ 读成普通函数环。
\end{reforgenote}
```

### N16-1｜$\cM^1_B$ 是三重移位，不是两重
- **锚点**：`ch16.tex` 第 119 行 `\end{equation}`（(16.18)）之后、第 120 行旧 Tutor Note 之前（PDF p.267）。
- **拟插入源码**：

```latex
\begin{reforgenote}{三重移位，不是两重}
$\mathfrak g^{\vee*}[2]/G^\vee$ 中的 $[2]$ 只是 $\mathfrak g^{\vee*}$ 的上同调次数；$[2]$ 与取余切一起并不把辛移位降为 $2$。由 $T(\mathrm{pt}/G^\vee)=\mathfrak g^\vee[1]$ 得 $T^*[3](\mathrm{pt}/G^\vee)\simeq\mathfrak g^{\vee*}[2]/G^\vee$，而移位余切丛 $T^*[3]$ 是 $3$-移位辛的，故 $\cM^1_B$ 的函数为 $\PP_4$、在线算子意义下对应 $\mathbb E_4$。若只盯住记号 $[2]$ 而称其“$2$-移位辛”，就与 (16.16) 的“3-shifted symplectic, i.e. $\PP_4/\mathbb E_4$ stack”直接冲突。
\end{reforgenote}
```

### N16-2｜Coulomb 分支不是幂零锥
- **锚点**：`ch16.tex` 第 298 行 `\end{equation}`（(16.54)）之后、第 299 行旧 Tutor Note 之前（PDF p.271）。
- **拟插入源码**：

```latex
\begin{reforgenote}{Coulomb 分支与幂零锥}
$\cM^0=\mathfrak h^{\vee*}[2]/W$ 是 Cartan 的仿射商（$\mathcal N=4$ 理论的 Coulomb 分支），并不是幂零锥 $\mathcal N=\{\xi\in\mathfrak g^{\vee*}:\chi(\xi)=0\}$。后者（放在次数 $0$）是特征多项式映射 $\cM^1=\mathfrak g^{\vee*}[2]/G^\vee\to\cM^0$ 的一个特殊纤维；Arinkin--Gaitsgory 的“幂零奇异支撑”限制的是 $T^*[1]\Loc_{G^\vee}\to\cM^0$ 的 $0$-纤维，而不是把 $\cM^0$ 本身称作幂零锥。
\end{reforgenote}
```

### N17-1｜$|\Rep(G^\vee)|$ 是表示环，不是未知“底层范畴”
- **锚点**：`ch17.tex` 第 1194 行 `\end{equation}`（(17.152)）之后、第 1196 行“我们甚至不会尝试…”之前（PDF p.299）。
- **拟插入源码**：

```latex
\begin{reforgenote}{竖线是表示环，不是未知范畴}
这里 $|\Rep(G^\vee)|$ 不是未定义的“底层范畴”，而是第 13 章起一直使用的表示环（$\Rep(G^\vee)$ 的去范畴化）；经典 Satake 同构 (13.7) 把它与球面 Hecke 代数等同，故 (17.148)、(17.152) 中 $\cH\simeq|\Rep(G^\vee)|\simeq\cO(G^\vee/\!/G^\vee)$ 是同一可交换分次代数的三种写法。它不是 $\Rep(G^\vee)$ 本身；后者是张量范畴，对象/态射的信息只在前者取 $K_0$/特征标后才留下痕迹。
\end{reforgenote}
```

### N17-2｜$\theta$ 函数的归一化与未写完的 $L_\infty$
- **锚点**：`ch17.tex` 第 954 行 (17.124) 后、第 956 行 `\subsection{Iwasawa--Tate}` 之前（PDF p.295–296）。为同时说明 (17.112)，也可放在第 902–903 行；建议集中在 (17.124) 后一条，避免断章。
- **拟插入源码**：

```latex
\begin{reforgenote}{阿基米德局部因子未写完}
(17.112) 右端若用通行的 $\xi(s)$ 定义则与 (17.113) 不符：后者是 $\theta$ 的 Mellin 变换，逐项积分得 $\Gamma(s/2)\pi^{-s/2}\zeta(s)$，故 (17.112) 的 $\xi(s)$ 应作 $\zeta(s)$（或作者另有 completed zeta 的定义，须说明）。又 (17.124) 把 $\Phi_\infty(x)=e^{-\pi x^2}$ 重复写入，且缺 $\lvert x\rvert^s$ 与 Haar 测度 $d^\times x$，按字面不能定义局部因子；原稿页边已注“missed”。阿基米德局部 $L$-因子应由 $\int_{\mathbb R^\times}\Phi_\infty(x)\lvert x\rvert^s\,d^\times x$（按所选归一化）给出，不可照印本 (17.124) 使用。
\end{reforgenote}
```

### N17-3｜$L$-值是纤维上的迹，不是整体截面上的迹
- **锚点**：`ch17.tex` 第 454 行 `\end{equation}`（(17.53)）之后、第 455 行“这就是‘$L$-可观测’层”之前（PDF p.287）。
- **拟插入源码**：

```latex
\begin{reforgenote}{迹取在纤维上}
$L(V,\rho)$ 中的迹是 Frobenius 在 $\cA_V=\pi_*\cO$ 的\emph{纤维} $\cA_V|_\rho=\cO(\text{平直截面})\simeq\Sym H^\bullet(C,V_\rho)$ 上的迹，而不是在整体截面 $\Gamma(\Loc_{G^\vee},\cA_V)$ 上取迹。点 $\rho$ 是 Frobenius 的不动点，故 Frobenius 作用在其纤维上；把全部点合起来，$\cA_V$ 是 $\Loc$ 上的交换代数层，而沿曲线取因子化同调（(17.65)、(17.76)）给的是整体可观测代数，两者层次不同，不要混同。
\end{reforgenote}
```

### N17-4｜读 (17.72)：三条下行箭各是什么
- **锚点**：`ch17.tex` 第 583 行 `\end{array}\end{equation}`（(17.72)）之后、第 584 行“于是从某种意义上说…”之前（PDF p.290）。
- **拟插入源码**：

```latex
\begin{reforgenote}{读图：三条下行箭}
此图的三条下行箭各有不同来源：最左 $\Loc^{M^\vee}_{G^\vee}\to\Loc_{G^\vee}$ 是忘掉截面；中间斜箭 $T^*[1]\Loc_{G^\vee}\to\Loc_{G^\vee}$ 是（移位）余切丛的投影，与矩映射相容；最右斜箭 $\operatorname{Map}(C,\mathfrak g^{\vee*}/G^\vee)\to\operatorname{Map}(C,\mathrm{pt}/G^\vee)$ 则沿 $C$ 逐点取 $\mathfrak g^{\vee*}\to\mathrm{pt}$。不要把它重排成一个只有两条竖直边的交换方块：上中与上右各落到底部不同的对象，这正是因子化同调“逐点下降”与整体矩映射的区别。
\end{reforgenote}
```

**注**：这 12 条里，N13-1、N14-1、N15-1、N16-1、N16-2、N17-1、N17-2、N17-4 直接对应本报告 A 类高优先项；N13-2、N14-2、N15-2、N17-3 为概念校准/讨论。未单独给图形机械错误 (15.22)(15.57)(16.87)(16.88)(17.26)(17.47)(17.55)(17.137) 写 8 条可见注：它们靠“按原图修复”即可，不应把注文当补丁；若 lead 坚持每条图误都要可见注，建议只加 (15.22) 一条（说明“原图是逐元素两行箭而非交换方块”），其余入校记即可，不要突破 12 条上限凑数。

---

## 5. 旧注/旧译经独立复核正确，建议保留（不要误删）

| ID | 位置 | 复核结论 | 证据 |
|---|---|---|---|
| P01 | ch13 第165行旧注：(13.21) 应为对全部点的乘积 | **正确** | p.225 原印分母 $x\in S$；p.226 (13.22) 对 $x\notin S$ 用 $G(\cO_x)$、$x\in S$ 用 $K_x$，前后一致要求 (13.21) 是处处 $\cO$ 紧开。旧译正文照原、注中标明，处理恰当。 |
| P02 | ch14 第19–23行旧注：p.242 “$Z(S^2)^{\otimes2}$” 应为 $Z(S^1)^{\otimes2}$ | **正确** | p.242 渲染：正文确印 $Z(S^2)^{\otimes2}$，紧接 (14.1)(14.2) 都写 $Z(S^1)^{\otimes2}$；旧注说“照印本保留 S²”与旧译正文相符。 |
| P03 | ch15 第25行旧注：p.251 “states via deformation quantization, observables via geometric quantization” 说反 | **正确** | p.251 原句如此；紧接 §15.1 p.252 定义：deformation quantization 造可观测量 $A$，geometric quantization 造态 $\mathcal H$。旧注按作者口误标明而正文不改，恰当。 |
| P04 | ch15 第74行旧注：形变参数是斜体 $h$，不是 $\hbar$ | **正确** | 170 dpi p.252–253 公式 (15.6)–(15.9) 字形确为普通斜体 $h$；pdftotext 把相关符号抽成波浪号造成误会。旧译统一 $h$ 有据。 |
| P05 | ch15 第480行旧注：p.262 “automorphisms of sheaves”应为 endomorphisms | **正确** | 上下文是 $\End(\cO_x)$/$\Ext(\cO_x,\cO_x)$ 的有限性判据；旧译正文“自同态”正确并注明原文用词。 |
| P06 | ch17 第688–692行旧注：(17.83) 不是真正短正合列 | **正确** | 原句“short exact sequence $\Z F\to G^\vee\to GL(W)$”中 $\Z F$ 只是 Frobenius 生成的循环子群，$\GL(W)$ 无相应核关系；旧注说“仅示意，局部由共轭类 $[F]$ 决定”是恰当提醒。 |
| P07 | ch17 第885–889行旧注：(17.109) 末尾分母留空是原书省略级结构 | **正确** | p.294 原图确实写成 $[H]_F=H(F)\backslash H(\mathbb A)/.$；应为与 (17.108) 相匹配的 level。旧译保留空并注明，恰当。 |
| P08 | ch17 第1183–1187行旧注：(17.148) 左端 $X(K)/X(O)$ 应为 $X(K)/G(O)$ | **正确（高置信）** | p.299 原书确印 $X(K)/X(O)$；球函数的定义是 $X(K)$ 上 $G(\cO)$-不变（同页正文明确说 invariant under the positive half of $G(\mathcal O)$），后文 (17.149) 起即用 $X(K)/G(\cO)$。旧注标疑不改，恰当。 |

> 另有大量旧注（如 (13.21)、(13.99)、(15.18)、(16.15) 等处的补充）经抽读未见抵触；但本表只列本轮逐条核实且**建议保留**的 8 组。旧注数量多，不应把 A 类发现理解为“旧注整体不可用”。

---

## 6. 第二阶段建议动作与待决事项（供 lead 决策）

### 6.1 二阶段可立即落盘（待您指令）
1. **高优先数学修复**：A05（Rep(T∨)、余特征格）、A06（⊗）、A08（三处 [−1]）、A03/A04、A07、A15–A18、A20–A24、A19。其中“原文本身印错而旧译照录”的（A03 部分、A05、A06、A07 部分、A08、A19）建议**改正文 + 在可见注或校记中说明原文如此**，不要静默。
2. **删除/重写错误旧注**：A02、A04、A07、A09、A12、A13、A17、A25、A26、A27（共 10 条左右；A15/A10/A16 是图误，旧注随之改）。旧注是 `%` 注释，不影响 PDF 字面，但影响后续维护与审读，应清理。
3. **按 §3 机械修图**：9 项确认（D5-01…08、10）；17.49、17.134 不改。
4. **插入 §4 可见新注**：12 条按所列锚点；请 lead 复核环境是否接受中文与 `\operatorname{Sym}` 等现有宏（均可换为标准写法）。
5. **B 类**：仅在正文旁加“原书疑误/未决”校记，或在可见注已覆盖处（B10/B11）不再重复加注；不要改数学结论。

### 6.2 未决、需作者/文献或 lead 定夺
- **B01、B02、B04**：是否属于作者默认简写（$t=1$、$F_{\mathfrak p}$ 已作用 $V$、隐含归一化/无平凡分量）？若不能核实，保留原文并以“疑”标。
- **B05**：$n=1$ 的 $\PP_1$ 是否作者另有“形式 Poisson 操作子”的约定？本报告只按 $H_*(E_n)$ 与 $\HH^*$ 实例指出边界失真，不擅改定义。
- **B08**：Kähler 量子化是否假定预量子化线丛/平方根存在；可见注已写成条件式。
- **B10–B12**：$\xi/\zeta$、$L_\infty$ 残缺、$G=\PSL_2(\Z)$ 三处高置信原文笔误；因涉及作者原稿，建议**加注不改原式**或二阶段由 lead 决定是否以 `\text{（原文如此）}` 形式保留可追溯。尤其 (17.124) 不能替作者猜出唯一归一化。
- **B13**：$\Pic$ 分母的 $\mathcal A_\mathbb A^\times$ 字形/标准记号未决；本报告不据旧译下“错”结论，建议原图保留或查作者他稿。
- **A05 的 $\Rep(T)$**：若作者使用 $T$ 同时指双对偶群（不标准），需作者说明；本报告按全书 $T^\vee$ 约定判为笔误，高置信但已在正文要求“加可见注/校记”，不主张无说明改。 
- **A03 的原文“Galois”**：是否作者把 Weil–Deligne 参数口语化总称？无论动机，旧注把对象写成 $\operatorname{Gal}(K)$ 的连续半单复表示是明确错误；可见注按标准定理校准。

---

## 7. 产物与退出状态

- 本报告路径：`回炉工程\回炉记录\review_R3.md`（UTF-8）。
- 卡片草稿：`回炉工程\资料卡\原料_R3.md`（12 张，见另文件）。
- 本章第一阶段**未运行** xelatex/latexmk（只读源码；未改 chapters；按规程编译应留待二阶段在私有 build 区进行）。本阶段无编译退出码可报；文件写入由 `write` 工具完成，工具无报错即成功。
- 本 Agent 未修改任何其他成员文件，未改动 `回炉工程\源码\chapters\ch13.tex`–`ch17.tex`；但在草案完成时观察到 ch15–17 已被其他成员并发更新（见文首“并发落盘提示”），二阶段锚点须按新文本重新定位。

（完）

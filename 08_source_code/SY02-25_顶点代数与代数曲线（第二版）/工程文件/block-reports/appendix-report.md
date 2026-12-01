# appendix 块交稿报告

块：附录 A（A.1–A.4），原书 pp.375–382（底本 PDF p-387–p-394；p.382 为空白页，不排）
译稿：`源码/chunks/appendix.tex`（206 行、13 699 字符、汉字 3 693 个；含 `\chapter`，main.tex 的 `\appendix` 使其自动编为「附录 A」）
编译：`tools/check_chunk.py appendix` → **error 0 / undefined 0 / missing char 0 / Overfull 0**；`mutool info` 实测 **6 pages**（checker 的「页数」因 `Output written` 行折行显示 `?`，属已知现象）

---

## 1. 结构对照（编号一处不缺）

| 原书编号 | 中文标题 | 原书页 | 译稿位置 |
| --- | --- | --- | --- |
| Appendix | 附录 A（章题留空，由 `\appendix` 生成） | 375 | `appendix.tex:6` |
| §A.1 | 圆盘、形式圆盘与 ind-概形 | 375 | `appendix.tex:8` |
| A.1.1 | 圆盘 | 375–376 | `appendix.tex:11` |
| 图 | x → lim D_n → D̂ → D → lim D_conv → D_an → X | 375 | `appendix.tex:13–15` |
| A.1.2 | ind-概形 | 376 | `appendix.tex:43` |
| A.1.3 | 定义（ind-概形、严格 ind-概形） | 376 | `appendix.tex:50` |
| A.1.4 | 例（形式圆盘、形式完备化、ind-群、形式群、Ĝ_K、Harish–Chandra 对、例 (1)–(3)、G(K) 与仿射 Grassmann 簇） | 376–377 | `appendix.tex:52–71` |
| §A.2 | 联络 | 377 | `appendix.tex:73` |
| A.2.1 | 平坦结构 | 377 | `appendix.tex:78` |
| A.2.2 | 命题（[Gr]），(1)(2) | 377 | `appendix.tex:85–88` |
| A.2.3 | 无穷小邻近的点 | 378 | `appendix.tex:90–95` |
| §A.3 | 李代数胚与 D-模 | 378 | `appendix.tex:97` |
| A.3.1 | D-模（关系式、滤过、相伴分次、symbol map） | 378 | `appendix.tex:100–111` |
| A.3.2 | 李代数胚（定义 (1)(2)、作用代数胚、Atiyah 代数、(A.3.1)、包络代数） | 378–379 | `appendix.tex:113–136` |
| A.3.3 | 中心扩张与 TDO（(A.3.2)、(A.3.3)、𝔤̂、𝒟_ℒ、TDO 定义） | 379 | `appendix.tex:138–157` |
| A.3.4 | 线丛与中心扩张（(A.3.4)、(A.3.5)、𝒯、𝒟_𝒯、整性） | 380 | `appendix.tex:159–183` |
| §A.4 | 李代数上同调（Chevalley 复形、Shapiro、Clifford 模、半无限上同调） | 380–381 | `appendix.tex:185–205` |
| p.382 | 空白页 | 382 | 不排 |

## 2. 公式核对清单（逐条对页面图 p-387–p-392）

| 位置 | 公式 | 核对结果 |
| --- | --- | --- |
| A.1.1 图 | $x\to\underset{\varinjlim}{D_n}\to\widehat D\to D\to\underset{\varprojlim}{D_{\mathrm{conv}}}\to D_{\mathrm{an}}\to X$ | 与 p-387 一致：lim→ 在 $D_n$ 下、lim← 在 $D_{\mathrm{conv}}$ 下，箭头七段 |
| A.1.1 | $\C[[z]]=\varprojlim\C[z]/(z^n)$、$\Spec\C[z]/(z^{n+1})$、$\Spec\mathcal O_x$、$\Spec\C((z))$、$\mathcal V(D_x^\times)=\mathcal V(D_x)\otimes_{\mathcal O_x}\mathcal K_x$ | p-387/388 逐字 |
| A.2.2 | $\eta:p_1^*E\simeq p_2^*E$；$p_{23}^*\eta\circ p_{12}^*\eta=p_{13}^*\eta$ | p-389 逐字（含 $\hat\Delta\times_X\hat\Delta\subset X^3$，见笔误 2） |
| A.3.1 | $[j(\xi),i(f)]=i(\xi\cdot f)$；$\mathcal D_{\le0}=\mathcal O_S$；$\mathcal D_{\le k}=j(\Theta_S)\cdot\mathcal D_{\le k-1}$；$[\mathcal D_{\le k},\mathcal D_{\le m}]\subset\mathcal D_{\le k+m-1}$；$\gr\mathcal D\simeq\mathcal O_{T^*S}$ | p-390 逐字 |
| A.3.2 | $[f_1\otimes l_1,f_2\otimes l_2]=f_1f_2\otimes[l_1,l_2]+(f_1a(l_1)\cdot f_2)\otimes l_2-(f_2a(l_2)\cdot f_1)\otimes l_1$ | p-391 逐字（两项负号、圆括号位置均同原书） |
| (A.3.1) | $0\to\fg_{\mathcal P}\otimes\mathcal O_S\to\mathcal A_{\mathcal P}\to\Theta_S\to0$ | p-391 |
| 包络代数 | $[j(l),i(f)]=i(a(l)\cdot f)$ | p-391 |
| (A.3.2) | $0\to\mathcal O_S\to\mathcal A_{\mathcal L}\to\Theta_S\to0$ | p-391 |
| (A.3.3) | $0\to\C\to\Gamma(S,\mathcal A_{\mathcal L})\to\Gamma(S,\Theta_S)\to0$ | p-391 |
| (A.3.4) | $0\to\C\mathbf 1\to\hat\fg\to\fg\to0$ | p-392（1 为粗体，保留 `\mathbf 1`） |
| (A.3.5) | $0\to\mathcal O_S\to\mathcal T\to\Theta_S\to0$ | p-392 |
| A.4 | Chevalley 微分式（两行，$(-1)^{i+1}$、$(-1)^{i+j+1}$、$\widehat{x}_i$、$\widehat{x}_j$） | p-392 逐字 |
| A.4 | $H^n(\fg,\Coind^{\fg}_{\fh}M)\simeq H^n(\fh,M)$ | p-392 |
| A.4 | $C^\bullet(\fg,M)=M\otimes\bigwedge^\bullet\fg^*$；$M\otimes\bigwedge^\bullet\fg$ | p-392 |

编号公式一律 equation + `\tag{A.3.x}` + `\label{eq:A.3.x}`；未编号显示公式用 `\[ \]`。公式符号一个未改。

## 3. 原文笔误与疑点（8 条，详见 `appendix-formula-fixes.tsv`）

| 页 | 位置 | 原文 | 应为 | 处理 |
| --- | --- | --- | --- | --- |
| 376 | A.1.1 末段，对偶丛限制 | $\mathcal V(\mathcal O_x)\to\mathcal O_x$ | $\mathcal V(D_x)\to\mathcal O_x$ | 照排 + `\zhnote`①【原文如此】 |
| 377 | 命题 A.2.2 (2) | $\hat\Delta\times_X\hat\Delta\subset X^3$ | $\hat\Delta\times_S\hat\Delta\subset S^3$ | 照排 + `\zhnote`③【原文如此】 |
| 378 | A.2.3 第 2、3 段 | $\hat D_x$ of $X$ at $x$；on $X$ | 应为 $S$ | 照排（保留 $X$），与上条共用 `\zhnote`③ |
| 378 | A.3.1 第 2 段关系式 | $f\in\mathcal O$ | $f\in\mathcal O_S$ | 照排，未加注（形近，不致误读） |
| 378 | A.3.1 第 3 段首句 | By condition (1) above | 前文无编号 (1) | 照译，报告列疑点 |
| 378 | A.3.1 第 3 段滤过 | $\mathcal D_{\le k}=j(\Theta_S)\cdot D_{\le k-1}$ | 右端应为 $\mathcal D_{\le k-1}$ | 照排 + `\zhnote`④【原文如此】 |
| 378 | A.3.1 第 2 段末 | flat connection on $\mathcal E$ | on $\mathcal M$ | 照排 + `\zhnote`④【原文如此】 |
| 378 | A.2.3 第 3 段 | (techincally, formal groupoid) | (technically, …) | 译作「严格说是形式群胚」，不保留错拼，仅登记 |

另：A.1.4 例 (2) 的 $(\Der\KK,\Aut\OO)$ 是原书原意，**不是笔误**，已在 `\zhnote`② 中说明，校对时勿改。

## 4. 译注清单（5 条，均 ≤4 行并带来源）

| 位置 | 主题 | 来源标记 |
| --- | --- | --- |
| `appendix.tex:41` | $\mathcal V(\mathcal O_x)$ 应为 $\mathcal V(D_x)$ | [来源：原书 p.376 A.1.1 末段] |
| `appendix.tex:65` | 例 (2) 对 $(\Der\KK,\Aut\OO)$ 非笔误 | [来源：原书 p.376 例 (2)，参看 §17.3.4] |
| `appendix.tex:88` | $\hat\Delta\times_X\hat\Delta\subset X^3$ 与 A.2.3 的 X/S 混用 | [来源：原书 pp.377–378] |
| `appendix.tex:109` | $\mathcal E$ 未定义；$D_{\le k-1}$ 作正体 | [来源：原书 p.378 A.3.1] |
| `appendix.tex:203` | Chevalley 微分 = Clifford 代数中 Koszul 型元素 $\sum_i x_i^*x_i$ 的作用 | [来源：原书 p.380 A.4；译者按（无外部依据）：显式写法为译者展开] |

5 条注的密度与全书各块相当（ch01 4 条、ch08a 5 条、ch08b 4 条、ch09 4 条、ch17a 4 条、ch18a 4 条、ch20a 5 条；本块共 7 个原书页）。其中 4 条属「笔误照排 + 说明」，1 条为直觉展开（A.4 末，带「译者按（无外部依据）」）。

## 5. 新增术语（8 条，已追加至 `工程文件/work/glossary.tsv` 末尾）

| 英文 | 中文 | 等级 | 说明 |
| --- | --- | --- | --- |
| convergent disc | 收敛圆盘 | B | 原书 §A.1.1（p.375） |
| C-space | C-空间 | B | 原书 §A.1.2（p.376） |
| functor of points | 点函子 | A | 原书 §A.1.2（p.376） |
| symbol map | 象征映射 | B | 原书 §A.3.1（p.378）；与 ch08a「主象征」相配 |
| action algebroid | 作用代数胚 | B | 原书 §A.3.2（p.378） |
| Atiyah sequence | Atiyah 正合列 | B | 原书 §A.3.2（p.379） |
| formal group | 形式群 | A | 原书 §A.1.4（p.376） |
| Artinian scheme | 阿廷概形 | B | 原书 §A.1.4（p.376） |

已有条目未重复：Lie algebroid、ind-scheme、D-module、ind-group、loop group、affine Grassmannian、central extension、Harish-Chandra pair、Chevalley complex、主象征、TDO（扭微分算子，首现 ch18a）、Artinian ring。

## 6. 编译与版式

- 6 页：p.1 章题 + §A.1 + A.1.1（含图）；p.2 A.1.2–A.1.4 前半；p.3 A.1.4 末（$G(\KK)$）+ §A.2 + A.2.1–A.2.3 + §A.3 起 + A.3.1 前半；p.4 A.3.1 末 + A.3.2 + A.3.3；p.5 A.3.3 末 + A.3.4 + §A.4 前半；p.6 A.4 末（5 行收尾）。
- 逐页目视（mutool `-r 110`）：章题「附录 A」、节号 A.1–A.4、编号公式右对齐、脚注 1–5 落位正常、无溢版与孤行。
- 首页图居中、`\varinjlim`/`\varprojlim` 在符号下方，与 p-387 版式一致。

## 7. 未决与合册注意

1. 章题用 `\chapter{}` 空标题：`\chapter{附录}` 会渲染成「附录 A　附录」（ctex 的 chapter 名为「附录」），故留空。合册若统一处理章题，需与排版块协调，勿直接补标题。
2. 块内交叉引用一律用原书编号字面（「§A.3.2」「命题 A.2.2」「公式 (15.1.5)」「注 18.1.7」），不用 `\ref`，故 undefined 0；本块已备 label：`app:A`、`sec:A.1`–`sec:A.4`、`thm:A.1.3`、`thm:A.1.4`、`thm:A.2.2`、`eq:A.3.1`–`eq:A.3.5`。
3. 「proper varieties」（p.377）译作「完备代数簇」，未用「真」，避免与「实」形近混淆；若全书统一作「固有簇」，此处需回改一处。
4. 原书「$X$ 表示一条光滑代数曲线」之后同节又称 $S$，A.2.2/A.2.3 两处 $X$ 已照排并由 `\zhnote`③ 说明；`\hat D_x$ 的记号在两节中通用，未统一。

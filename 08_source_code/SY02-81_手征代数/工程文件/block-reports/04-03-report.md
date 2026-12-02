# 04-03 块翻译报告

## 1. 块信息

- 作品：《手征代数》（Beilinson–Drinfeld, *Chiral Algebras*）中译本
- 源文：`C:\Users\admin\Downloads\bd_src\chunks_v2\04-03.txt`（UTF-8，390 行，19839 字节）
- 原书页：p.287–p.293（PDF p.289–p.295，共 7 页）
- 块首：`4.1.13. The next technical proposition assures that while do`（编号段落，直接 `\srcnum`）
- 块尾：4.1.16 推论末句 "…and the canonical morphism P → (P*)* is an isomorphism. □"（源文在此截断；同页 PDF p.295 其后的 4.1.17 *Perfect DG algebras* 属 04-04，未译）
- 编号段落：4 个 —— 4.1.13、4.1.14、4.1.15、4.1.16
- 节标题：本块位于 4.1 *The cookware*（4.1 炊具）中段，既非章首也非节首，故块首直接 `\srcnum{4.1.13.}`，不写 `\chapter`/`\section`，也不把页眉 "4.1. THE COOKWARE" 写成 `\srcnum`。

## 2. 交付

- `源码/chapters/04-03.tex`（23549 字节，135 行）
- 本报告

## 3. 自检结果

| 项目 | 结果 |
| --- | --- |
| `grep -c '\srcnum'` | 4（与源文编号段落数一致） |
| 页标记 `% [p.NNN]` | 7 个，连续覆盖 p.287–p.293 |
| 花括号 | 498 开 / 498 闭，平衡 |
| `$` | 逐行成对（脚本扫描无奇数行） |
| `\begin`/`\end` | 1 对（`equation*`，即 (4.1.13.1)） |
| Markdown 围栏 | 无 |
| 反斜杠 | 单写，无 `\\` 连写；无反斜杠双写 |
| 脚注 | `\footnote` 5 个（源文脚注 13–17，逐一对应）+ `\zhnote` 2 个（源文笔误，见 §6） |
| 中文字数（汉字） | 3300 |
| 试编译 | 以项目 `源码/preamble.tex` + `\input{04-03.tex}` 单独 xelatex 编译：退出码 0，5 页，无 Missing character / Overfull / Undefined control |

## 4. 逐段内容

1. **4.1.13** 技术性命题：$R\in\mathcal{C}om_u$、纤维 $\mathcal{H}o\mathcal{L}ie\mathcal{A}lg_{[R]}$、$\mathcal{H}o\mathcal{L}ie\mathcal{A}lg^{BV}_{[R]}$ 与函子 (4.1.13.1)；命题（$R$ 余纤维化时这些函子本质满）。证明：对象上的满性 (i)(ii)(iii)（半自由李 $P$-代数胚按基本层逐步构造、$\mathcal{L}_T(Q,\tau^T_Q,\epsilon^T)$、$\Theta_S\to\operatorname{Der}_{\nu_S}(S,T)\leftarrow\Theta_T$、三元组 $(\varphi,\chi,\kappa)$ 定义 $\mathcal{L}_U$、归纳极限）；态射上的满性（同伦提升、可缩理想 $I\subset T$、$\mathcal{L}_T/I\mathcal{L}_T$、余极限 $\mathcal{L}_Q$、$\kappa=\beta i_\pi$）。
2. **4.1.14** 同伦含幺交换代数与模：同伦单位代数（$H^{\neq 0}E=0$、$H^0E=k$）、$E\leftarrow\tau_{\le0}E\to H^0E=k$、同伦单位 $E\to R$、$\mathcal{C}om_{hu}$；命题（闭模型范畴结构；$\mathcal{H}o\mathcal{C}om_u\to\mathcal{H}o\mathcal{C}om_{hu}$ 是等价）与证明概要（$\mathcal{C}om_u\subset\mathcal{C}om''_{hu}\subset\mathcal{C}om'_{hu}\subset\mathcal{C}om_{hu}$ 三级嵌入、$R*_{E_R}k$、$R_u:=i_R(1)\cdot R$）；同伦含幺模与 $C(R)_{hu}$、$D(R)_{hu}$、张量结构、$\tilde1$ 与半自由消解。
3. **4.1.15** 同伦含幺 BV 代数：$E\to C_0$、$i_C:E_C\to C$、$\mathcal{BV}_{hu}$；命题（闭模型范畴；$\mathcal{H}o\mathcal{BV}_u\simeq\mathcal{H}o\mathcal{BV}_{hu}$）；同伦含幺李 $R$-代数胚与 BV 扩张、$\mathcal{L}ie\mathcal{A}lg^{BV}_{hu}$、伴随对、$C^L_{BV}(R,\mathcal{L})^\flat$。
4. **4.1.16** 完美复形：紧对象、完美对象、厚子范畴 $D_{perf}$、$D(F)$ 的 $t$-结构与跨度、Zariski 局部化 $D(F_{\bar f})$；引理 (i)(ii)(iii) 与证明（半自由消解 $\phi:T\to P$、$\operatorname{Cone}$、$\tilde P=T_{a-b}$、$B\otimes_F^{\mathrm L}H^0F=\bar Q[-b]$）；推论 $P^*=R\operatorname{Hom}(P,R)$。

## 5. 术语处理

- 首现括注 English（术语表未收，按统一译法新定，**请 Lead 复核后入表**）：
  - cofibrant algebra 余纤维化代数；essentially surjective 本质满；elementary layer 基本层
  - homotopy unit algebra 同伦单位代数；homotopy unit 同伦单位；homotopy unital 同伦含幺
  - compact（object） 紧（对象）；perfect object 完美对象；thick subcategory 厚子范畴
  - finite span 有限跨度；span 跨度；$t$-category $t$-范畴；retract 收缩；Čech complex Čech 复形
  - homotopically projective 同伦投射（沿用 04-02）；filtered quasi-isomorphism 滤过拟同构（沿用 04-02）；closed model category 闭模型范畴（沿用 04-02）
- 术语表内已冻结条目照用：perfect 完美的、filtration 滤过、Lie algebroid 李代数胚、pseudo-tensor 伪张量、operad（运算元）（本块未再首现，故不重复括注）。
- 固定不译：BV、Batalin–Vilkovisky、Lie、DG、Chevalley、Zariski、Čech、de Rham、Spec、Hom、Cone、Sym、[H]。
- 记号依原书字体与 04-02 保持一致：李代数胚一律 $\mathcal{L}$（$\mathcal{L}_R,\mathcal{L}_{Rn},\mathcal{L}'_T,\mathcal{L}^\flat,\mathcal{L}_U,\mathcal{L}_Q$）；范畴写 $\mathcal{C}om,\mathcal{C}om_u,\mathcal{C}om'_{hu},\mathcal{C}om''_{hu},\mathcal{BV},\mathcal{BV}_u,\mathcal{BV}_{hu},\mathcal{L}ie\mathcal{A}lg,\mathcal{H}o$；算子写 $\Theta_R,\Omega_S,\operatorname{Der}_{\nu_S}(S,T),\operatorname{gr},\operatorname{Hom},\operatorname{Spec},\operatorname{Cone},\operatorname{Sym}$、$\mathrm{id}$。

## 6. 存疑与判读

1. **p.288 归纳步的 $\mu_n$**：文本层作 "$\mathcal{L}_{Fn}\xrightarrow{\mu_n}\mathcal{L}_{Tn}$"，页面图（PDF p.290）实为 $\mathcal{L}_{Pn}$，与上句 "$\mathcal{L}_{Rn}\leftarrow\mathcal{L}_{Fn}\to\mathcal{L}_{Pn}$" 及 $\pi_{n+1}j_n=i_{Rn}\pi_n$、$\mu_{n+1}j_n=i_{Pn}\mu_n$ 一致。译文取 $\mathcal{L}_{Pn}$。
2. **p.289 "p i_π = id"**：源文"存在自然投影 $p$ …使得 $p\epsilon_S=\dots$ 且 $p i_\pi=\mathrm{id}_{\mathcal{L}_T}$"一句中 $i_\pi$ 尚未定义（下一句才由 $0_T\xrightarrow{\gamma_\pi}0_S\to\mathcal{L}_Q$ 延拓得到），疑为 $i_\mu$ 之误。**译文照录 $i_\pi$**，未改。
3. **p.290 "E → C" 与 "$H^\cdot C$"**：源文 "a homotopy unit in $R$ is a morphism $E\to C$ such that … $k=H^0E\to H^\cdot C$ is a unit in the (graded) algebra $H^\cdot R$"——$C$ 应为 $R$（页面图确认原书即作 $C$）。译文**照录 $C$**，并加 `\zhnote` 说明，未擅改。
4. **p.292 "$\mathcal{BV}''_{hu}$"**：源文 "For $R\in\mathcal{BV}''_{hu}$ the element $i_R(1)\in R$ is idempotent"——此处讨论嵌入 $\mathcal{C}om_u\subset\mathcal{C}om''_{hu}$，$R$ 应是同伦含幺交换代数，页面图确认原书作 $\mathcal{BV}''_{hu}$。译文**照录**，并加 `\zhnote`。
5. **p.288 "$\nu\epsilon^S=\epsilon^F$"**：页面图确认上标为 $F$（非 $T$），照录；$F$ 即 $(\mathcal{L}_F,\varphi)$ 中的 $F$。
6. **p.293 推论 $P^*:=R\operatorname{Hom}(P,R)$**：源文作 $R\operatorname{Hom}(P,R)$（$R$ 大概指底环 $F$），照录，未改为 $F$。

## 7. 与任务书/源文核对

- 任务书标"编号段落数 4"，与源文实际编号段落一致（4.1.13–4.1.16），**不存在折行把行首交叉引用或节标题行误计为编号段落的情况**；页眉 "4.1. THE COOKWARE" 与文内 "4.1.13." 的换行也未被误计。
- 页范围 p.287–p.293 与 chunk 的 7 个页标记一一对应（PDF 289–295）；块首、块尾与任务书一致。块尾只到 4.1.16 推论，未越界译 4.1.17。
- 除 §6 第 1 条按页面图纠正文本层误读、第 3/4 条加译注外，其余照录源文，未作合并、省略或概括。

## 8. 图表

本块无图、无表、无图表编号；唯一带编号的展示公式为 (4.1.13.1)（一行两个函子），已按原编号 `\tag{4.1.13.1}` 排印。无 DIAGRAM-MISSING 项（块内所有交换图均为行内箭头描述，源文本身没有 picture 环境）。

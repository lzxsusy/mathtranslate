# ch17b 块交付报告

| 项 | 内容 |
| --- | --- |
| 块 | ch17b（第 17 章 §17.3–§17.4，含 §17.2.14 末段承接） |
| 原书范围 | pp.300–310（p.310 空白）；底本 PDF p.312–p.322 |
| 译稿 | `源码/chunks/ch17b.tex`（597 行） |
| 编译 | `tools/check_chunk.py ch17b`：error 0 / undefined 0 / missing char 0 / Overfull 0；8 页 |
| 交稿时间 | 2026-11-23 |

页数说明：原书正文 10 页（300–309），p.310 全页空白（`(a<128).sum()==0`，无墨迹）；中译排版更密，check 构建为 8 页。脚本自身页数正则被含空格与换行的路径破坏（`Output written ... (N pages` 被换行截断），恒显示「页数 ?」，实际页数取 `_build/ch17b/check_ch17b.log` 的 `Output written on ... (8 pages`；与 ch17a/ch16b 同一现象。

**块边界**：本块承 ch17a 末（§17.2.14 在 p.299 的中途收束），**不写 `\chapter`**，开头是 §17.2.14 的**无段号续文**，从半句「因此，我们只对 $\Ker a\hookrightarrow\hat\fg\otimes\OO_Z$ 取……的余不变量」起译。块尾止于 p.308 §17.3 收束句「……但这已超出本书的范围。」＋§17.4 文献注记五段。

## 1. 结构对照

| 原书编号 | 中文内容 | 原书页 | 译稿行 |
| --- | --- | --- | --- |
| （承接） | §17.2.14 续：只对 $\Ker a$ 取余不变量；$\widehat V_{\mathrm{stab}}$；TDO 层 $\mathcal D'_Z$；$\Delta$ 函子与纤维 | 300 | 16–44 |
| （承接） | $C_1$、$V'_{\hat\fg,K}$、$\Delta(V')\simeq\mathcal D'_Z$、$\mu'$；一般 $\tilde{\mathfrak l}$ 与 $\widetilde\Delta(V)$ | 300 | 46–58 |
| §17.3 | 曲线的模（节标题） | 300 | 63 |
| 17.3.1 | Virasoro 均匀化：$S=\mathfrak M_{g,1}$、$Z=\widetilde{\mathfrak M}_{g,1}$、万有曲线 $\mathcal X_g$、$\Aut_{\mathcal X_g}$ | 301 | 100 |
| 插图 | 底座 $\mathfrak M_g$、三条纤维上各两个 $\mathcal O$、标 $\mathcal X_g$（无图注，`\srcpage{301}`） | 301 | 112–129 |
| 17.3.2 定理 | $\Der\KK$ 在 $\widetilde{\mathfrak M}_{g,1}$ 上的传递作用（参看 [ADKP, BS, Ko, TUY]） | 302 | 135 |
| 17.3.3 注 | 粘合直觉：$D_x$ 与 $X\setminus x$ 沿 $D_x^\times$ 粘，$\rho$ 扭转；一阶近似即 Kodaira–Spencer | 302 | 141 |
| 17.3.4 证明 | $\Aut\KK(R)$ 的描述；$(X_\rho,x_\rho,z)$ 的构造与结构层；右作用与传递性；$D_\epsilon$ 论证、$F_1=F_2=F$ | 302–303 | 156 |
| 17.3.5 | 切空间的识别：$\Aut\KK_{\mathrm{out}}$、形式邻域、$T_{(X,x)}\mathfrak M_{g,1}$ | 303 | 227 |
| 17.3.6 引理 | $H^1(X,\Theta_X)\simeq\Vect(X\setminus x)\backslash\Der\KK_x/\Der_0\OO_x$ | 304 | 254 |
| 17.3.7 证明 | **(17.3.1)** 与 $\mathcal F_0,\mathcal F_1$；$\delta_x$ 的短正合列 ⇒ $H^1(X,\mathcal F_0)=0$ | 304 | 262 |
| 17.3.8 | 中心荷为 0 时的局部化：$\mathcal A$、$\mathcal A_{\mathrm{out}}$、$V=\Vir_0$、$\mathfrak l=U(V)$、$\mathcal U(V)_{\mathrm{out}}$ | 304 | 282 |
| 17.3.9 | $\mathcal U(V)_{\mathrm{out}}$ 的构造：$\mathcal X'_g$、$\widetilde{\mathfrak M}'_{g,1}$、$\mathcal V_{\mathcal X'_g}$、相对 de Rham 复形、$\mathcal U(V)_{\mathrm{out}}$ | 304–305 | 309 |
| 17.3.10 | 无标题段：取 $\mathfrak l=U(V)$、$\tilde{\mathfrak l}=\mathcal U(V)_{\mathrm{out}}$；含 $\Der\KK$ 与 $\mathcal A_{\mathrm{out}}$ | 305 | 355 |
| 17.3.11 定理 | $\mathcal U(V)_{\mathrm{out}}$ 在 $\mathcal A$ 的作用下不变 | 305 | 360 |
| 17.3.12 证明 | **(17.3.2)** $U_{X_\rho\setminus x_\rho}(V)=R(\rho)^{-1}U_{X\setminus x}(V)R(\rho)$；两条 $\Res_x$ 显示式 | 305–306 | 363 |
| 17.3.13 引理 | $Y(A,z)=R(\rho)Y(R(\rho_z)^{-1}\cdot A,\rho(z))R(\rho)^{-1}$，$\rho\in\widehat{\Aut}R((t))$ | 306 | 405 |
| 17.3.14 证明 | (7.2.3) 的特例；中心荷 0 时经 $\Aut R((t))$ 分解；引理 6.5.6 的推广 | 306 | 413 |
| 17.3.15 | 余不变量层：$\widetilde\Delta(V)$，纤维 $H(X,x,V)$ | 306 | 419 |
| 17.3.16 | 非零中心荷：扭 D-模；$\mathcal D_c\simeq\Delta(\Vir_c)$ | 306–307 | 429 |
| 17.3.17 | 行列式丛：$\operatorname{Det}_\mu$、$\operatorname{Det}_{-1}$ 与 Kodaira–Spencer、$\operatorname{Det}_1$（Hodge 线丛）、Picard 群、**(17.3.3)**、$\bigwedge$ 与 $\Vir\to\mathcal A(\widehat\pi^*\operatorname{Det}_\mu)$、交换图 | 307 | 440 |
| 17.3.18 | 多点：$\mathfrak M_{g,n}$、$\widetilde{\mathfrak M}_{g,n}$ | 308 | 508 |
| 17.3.19 定理 | $(\Der\KK)^n$ 在 $\widetilde{\mathfrak M}_{g,n}$ 上的传递作用 | 308 | 514 |
| 17.3.20 | 任意模插入：$\mathcal A_n$、$\mathcal U(V)_{n,\mathrm{out}}$、$H_V$ 显示、非整 $L_0$ 特征值、双波浪号空间、扭 D-模 | 308 | 518 |
| （收束） | 本章主要目标；可延拓到 Deligne–Mumford 紧化 | 308 | 566–568 |
| §17.4 | 文献注记（五段） | 308–309 | 570 |

**编号统计**：原书编号项 20 个（17.3.1–17.3.20），译稿 `\para` 9 个 + 手写编号段 1 个（17.3.10 原书无标题）+ `\statement` 10 个 = 20，一一对应（定理 3、引理 2、证明 3、注 1、编号段 11）。带 `\tag` 的编号公式 3 条：(17.3.1)、(17.3.2)、(17.3.3)。无编号 display 公式 20 条。

**节号说明**：check 构建把 `chapter` 计数器置为 16 再 `\section`，故单块预览显示「16.3 曲线的模」「16.4 文献注记」；合册时 ch17a 的 `\chapter` 先把计数器推到 17，实际排为 **17.3 / 17.4**。非编号错误，未做特殊处理。

## 2. 公式核对清单

底本文字层的公式会丢上下标与花体，全部以页面图为准逐条核对（`pages/p-312`…`p-321`）。

| 编号 / 位置 | 原书页 | 内容要点 | 结果 |
| --- | --- | --- | --- |
| $\widehat V_{\mathrm{stab}}$ | 300 | $\OO_Z\otimes V/\Ker a\cdot(\OO_Z\otimes V)$ | 通过；**帽**在 $V$ 上（非波浪号），页面图逐字核对 |
| $\Delta$ 函子 | 300 | $\Delta:(\hat\fg,K)\text{--mod}\longrightarrow\mathcal D'_S\text{--mod}$ | 通过；用 `--` 连字符，与原书一致 |
| $C_1$ 与诱导表示 | 300 | $\C_1$；$\mathfrak k\oplus\C\mathbf 1$；$\Ind_{U(\mathfrak k\oplus\C\mathbf 1)}^{U(\hat\fg)}\C_1$ | 通过；$\C_1$ 为**空心 C**（不是斜体 $C_1$），$\mathfrak k$ 为哥特体 |
| $\mu'$ | 300 | $\mu':(V'_{\hat\fg,K})^K\to\Gamma(S,\mathcal D'_S)$ | 通过 |
| $\tilde{\mathfrak l}$ 段 | 300 | $\mathfrak l$ 带帽：$\hat{\mathfrak l}$；$\tilde{\mathfrak l}\subset\hat{\mathfrak l}\otimes\OO_Z$ | 通过；仅此段带帽，17.3.10/17.3.20 的 $\mathfrak l$ 无帽 |
| $R=\Spec\C[\epsilon]/(\epsilon^2)$ | 302 | 见笔误表第 1 条 | 照排＋脚注 |
| $(X_\rho,x_\rho,z_\rho)$ | 302 | 见笔误表第 2 条 | 照排＋脚注 |
| $(X'\setminus x')\simeq(X\setminus x)\times D_\epsilon$ | 303 | $D_\epsilon=\Spec\C[\epsilon]/(\epsilon^2)$ | 通过 |
| $\C[\epsilon]((z))/(\epsilon^2)$ | 303 | 两处有理函数环及其补全 | 通过；括号层次照原书 |
| （17.3.1） | 304 | $0\to\Theta_X\to\mathcal F_0\to\mathcal F_1\to0$ | 通过 |
| $\mathcal F_0,\mathcal F_1$ | 304 | $\mathcal F_0(U)=\Vect(U\setminus x)\oplus\Vect(D_x)$（$U\ni x$），否则 $\Vect(U)\oplus\Vect(D_x^\times)$；$\mathcal F_1(U)=\Vect(D_x^\times)$ | 通过 |
| $\delta_x$ 正合列 | 304 | $0\to\mathcal F_0\to\Theta_X(\infty\cdot x)\oplus(\Vect(D_x^\times)\cdot\delta_x)\to(\Vect(D_x^\times)/\Vect(D_x))\cdot\delta_x\to0$，$\delta_x=\OO_X(x)/\OO_X$ | 通过；$\infty\cdot x$ 的中心点在页面图上确认 |
| $\mathcal V_{\mathcal X'_g}$ | 305 | $\widetilde{\mathfrak M}'_{g,1}\times_{\Aut\OO}V$ | 通过；$\widetilde{\mathfrak M}'_{g,1}$ 的撇在花体 M 上 |
| 相对 de Rham 复形 | 305 | $0\to\mathcal V_{\mathcal X'_g}\xrightarrow{\nabla}\mathcal V_{\mathcal X'_g}\otimes\Omega\to0$，次数 $-1,0$ | 通过 |
| （17.3.2） | 305 | $U_{X_\rho\setminus x_\rho}(V)=R(\rho)^{-1}U_{X\setminus x}(V)R(\rho)$ | 通过 |
| 两条 $\Res_x$ 式 | 305–306 | $\sum_i\Res_x Y(A_i,z)\varphi_i(z)\omega$；$\sum_i\Res_x Y(\tilde A_i,w)\tilde\varphi_i(w)\omega$ | 通过；两式的哑标在原书都印作 $i$，照排 |
| $\rho_z$ | 306 | $\rho_z(t)=\rho(z+t)-\rho(z)$ | 通过 |
| 引理 17.3.13 式 | 306 | $Y(A,z)=R(\rho)Y(R(\rho_z)^{-1}\cdot A,\rho(z))R(\rho)^{-1}$，$\rho\in\widehat{\Aut}R((t))$ | 通过；帽子在 $\Aut$ 上 |
| $\operatorname{Det}_\mu$ | 307 | $\det R^\bullet\pi_*\omega^{\otimes\mu}_{\mathcal X_g/\mathfrak M_g}$ | 通过；$\det$ 直立、$R^\bullet\pi_*$ |
| $\operatorname{Det}_\mu$ 纤维 | 307 | $\bigwedge^{\max}H^0(X,\Omega_X^{\otimes\mu})\otimes\bigwedge^{\max}H^1(X,\Omega_X^{\otimes\mu})^*$ | 通过 |
| $\operatorname{Det}_{-1}$、$\operatorname{Det}_1$ | 307 | $\bigwedge^{3g-3}H^1(X,\Theta_X)^*$；$\bigwedge^{g}H^0(X,\Omega_X)$ | 通过；注意 $3g-3$ 与 $g$ 的指数位置 |
| （17.3.3） | 307 | $\operatorname{Det}_\mu\simeq(\operatorname{Det}_1)^{\otimes(6\mu^2-6\mu+1)}$ | 通过 |
| 中心荷 | 307 | $c(\mu)=-2(6\mu^2-6\mu+1)$ | 通过 |
| 提升同态 | 307 | $\Vir\to\mathcal A(\widehat\pi^*\operatorname{Det}_\mu)$，$C\mapsto c(\mu)$ | 通过；照原书的不一致，见笔误表第 5 条 |
| 交换图 | 307 | 四行、左右两列、$\cap\cap\uparrow$ 与 $\downarrow\downarrow\uparrow$ | 通过；用 `array` 排，箭头逐一核对 |
| $H_V$ 显示 | 308 | $H_V(X,(x_i),(M_i))_{i=1}^n=\bigotimes M_{x_i}/U_{X\setminus\{x_1,\dots,x_n\}}(V)\cdot\bigotimes M_{x_i}$ | 通过；$U(\cdots)$ 上标的集合花括号完整 |
| 双波浪号空间 | 308 | $\widetilde{\widetilde{\mathfrak M}}{}_{g,n}$ | 通过；见下方「记号考据」 |

**记号考据：双波浪号的 $\widetilde{\widetilde{\mathfrak M}}{}_{g,n}$**。§17.3.20 里「带非零切向量 $(\tau_i)$ 的模空间」在原书是与 $\widetilde{\mathfrak M}_{g,n}$ 不同的符号。用 pymupdf rawdict 读 p-320 字符层：该字符为 CMEX10 的 wide-tilde 字形（码位 `f`），与普通 `\widetilde`（码位 `c`）**同宽 9.96pt、同基线 y=569.1**，但墨迹更高、上移，说明是**叠了两层波浪号**；pdftotext 也把普通 tilde 记作 `c`、把这一处记作 `f`。故译稿写作 `\widetilde{\widetilde{\mathfrak M}}{}_{g,n}`，渲染后可清楚看到两条波浪，与带形式坐标的 $\widetilde{\mathfrak M}_{g,n}$ 区别开。此项未登记入 tsv（属记号而非笔误），译稿只按上面写法排版，不加译注。

## 3. 译注清单（6 条 `\zhnote`，均 ≤4 行）

| # | 位置 | 原书页 | 类型 | 内容 |
| --- | --- | --- | --- | --- |
| 1 | $\mathcal D'_Z$ 处 | 300 | 译注·点拨 | $\mathcal D'_Z$ 不是 $\mathcal D_Z$：$\mathcal T$ 比 $\Theta_Z$ 多出 $\hat\fg$ 中沿 $\Aut\OO$-纤维的竖直方向；把 $\OO_Z\subset\mathcal T$ 的 $\mathbf 1$ 与单位元等同，等于在包络代数里压掉竖直方向，余下才是「真正移动点」的部分。依据：[译者按（无外部依据）：由 §17.2.12 与 §A.3.3 的构造读出] |
| 2 | $R=\Spec\C[\epsilon]/(\epsilon^2)$ | 302 | 【原文如此】 | $R$ 是 $\C$-代数，右端却写成谱；应读作 $R=\C[\epsilon]/(\epsilon^2)$ |
| 3 | $(X_\rho,x_\rho,z_\rho)$ | 302 | 【原文如此】 | 上一段写 $z_\rho$，此处起一律 $z$；按证明构造，形式坐标不变，两种写法指同一点 |
| 4 | $\mathcal U(V)_{\mathrm{out}}$ 的纤维点 | 304 | 【原文如此】 | 底空间写作 $\mathfrak M_{g,1}$，但 $(X,x,z)$ 是带形式坐标的点，应为 $\widetilde{\mathfrak M}_{g,1}$ |
| 5 | $V$ 的向量丛所在空间 | 305 | 【原文如此】 | 下标作 $g,1$，按上下文应为 $\mathcal X'_g$（本小节开头定义的纤维积）；同段后文即用正确下标 |
| 6 | $\mathcal A(\pi^*\operatorname{Det}_\mu)$ | 307 | 【原文如此】 | 同一句第二处写 $\widehat\pi^*\operatorname{Det}_\mu$；按上下文两处都应有帽 |

密度：6 条 / 8 页，满足「每 2–3 页 ≤1 条」上限；无一条复述原文，均为易错点、点拨或笔误提示。

## 4. 新增术语（8 个 `\term`，追加 glossary 10 行）

正文首现加 `\term{english}{中文}`（共 8 处）：universal curve 万有曲线（p.301）、Artinian ring 阿廷环（p.302）、dual numbers 对偶数（p.303）、relative dualizing sheaf 相对对偶层（p.305）、relative canonical bundle 相对典范丛（p.307）、Hodge line bundle Hodge 线丛（p.307）、Picard group Picard 群（p.307）、Kodaira–Spencer isomorphism Kodaira–Spencer 同构（p.304）。

另追加 glossary 2 行（不在正文加 `\term`，因其中文词在更早的块已出现）：`anchor map 锚映射`（首现 ch17a）、`TDO 扭微分算子（TDO）`（「扭微分算子」ch11 已用，缩写 TDO 首见本块）。

未加 `\term` 的其他词及理由：

- **moduli space 模空间、moduli stack 模叠、pointed curve 带点曲线、genus 亏格、stable curve 稳定曲线、canonical bundle 典范丛、determinant line bundle 行列式线丛、quasi-coherent 拟凝聚、fermionic vertex superalgebra 费米顶点超代数、flag manifold 旗流形、coinvariant 余不变量、twisted D-module 扭 D-模**：glossary 已有，且更早的块已首现。
- **gluing 粘合、stabilizer 稳定化子**：ch11 / ch08a 已用中文，本块只作回指。
- **Deligne–Mumford compactification**：专名，正文直接用「Deligne–Mumford 紧化」，不列入术语表（与 ch18b 的 Deligne–Mumford 用法一致）。

## 5. 笔误与疑点

见 `ch17b-formula-fixes.tsv`（8 行）：5 条照排＋【原文如此】＋脚注（第 1–5 条），2 条同类简写照排不另加注（p.308 两处把 $\widetilde{\mathfrak M}_{g,n}$ 上的纤维点记作 $\mathfrak M_{g,n}$ 的点，与脚注 4 同类），1 条英文拼写误（p.309「coinvariats」，只影响英文，译文不受影响，登记备查）。

## 6. 排版说明

- **插图**（p.301）：`tikzpicture` 重绘——宽扁椭圆底座标 $\mathfrak M_g$，其上三条细高竖椭圆（纤维）各含两个 $\mathcal O$，右上标 $\mathcal X_g$；照 ch10a 的无题图样式，图下 `{\small\srcpage{301}}`，不加 caption。
- **交换图**（p.307）：`\[ \begin{array}{ccc} ... \end{array} \]`，行间用 `\\[3pt]`，左列 `\cap` / `\uparrow`、右列 `\downarrow` / `\uparrow` 逐行对齐；两端列宽由 `\longleftrightarrow` 撑开，宽度未超版心（Overfull 0）。
- **无标题编号段**（17.3.10）：原书只有编号没有标题，`\para{17.3.10}{}` 会多印一个句点（「17.3.10. .」），故按 `chunks/ch11.tex:40` 的既有写法手排：`\par\medskip\noindent\textbf{17.3.10.}\ 现在照……`。
- **`\statement` 后接行内公式**：`\statement` 定义为 `\textbf{#1~#2.}#3`，正文若以 `$` 起头会与编号粘连（「17.3.11.$\mathcal U(V)$」），故定理 17.3.11 正文前加一个控制空格 `\ `。

## 7. 未决事项

1. 原书 p.308 两处以 $\mathfrak M_{g,n}$ 的点标记 $\widetilde{\mathfrak M}_{g,n}$ 上的纤维（与脚注 4 同类简写）。译文照排、未逐处加注；若合册时希望统一加注，需再补两条脚注。
2. 双波浪号 $\widetilde{\widetilde{\mathfrak M}}{}_{g,n}$ 的写法依赖 xeCJK + amsmath 的嵌套 `\widetilde`；若合册换字体或换引擎，需目视复核是否仍能看出两层波浪。
3. §17.3.17 的「交换图」在原书是无编号显示图，译文同样不编号；后续若有交叉引用需求，可加 `\tag`。

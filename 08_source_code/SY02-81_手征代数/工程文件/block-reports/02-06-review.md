# 校订报告 02-06（2.4.5 – 2.5.6）

- **底本**：Beilinson–Drinfeld, *Chiral Algebras*，原书 p.91–p.99（PDF p.93–101）；抽文 `C:\Users\admin\Downloads\bd_src\chunks_v2\02-06.txt`（566 行）；页面图 `bd_src/pages/p093.png`–`p101.png` 逐页核对，拿不准的公式另放大裁图（`bd_src/crops/p94_diagram.png`、`p94_JD.png`、`p96_spf.png`、`p97_rs.png`、`p98_adjunction.png`）。
- **译稿**：`源码/chapters/02-06.tex`（231 行，29795 字节）。
- **参照**：`工程文件/术语表.tsv`、`工程文件/STYLE_GUIDE.md`、`源码/preamble.tex`；相邻块 `源码/chapters/02-04.tex`、`03-02.tex` 的体例与记号。
- **方法**：源文逐段—译文逐行对齐（脚本 `bd_src/check_0206.py` 做页标记、编号多重集、配平与标签计数）；公式逐式对页面图；改动一律用 `edit` 就地替换，未触碰 `\srcnum` 体系，未新增 `\label`/`\ref`，未重写整段。

## 结论

**通过（已修 7 处：P1 3 处，P2 4 处）。**

- 覆盖：编号段落 14/14，无编号小节 28/28，页标记 9/9，脚注 5/5，带号公式 11/11。无漏段、无编号错位、无无编号小节缺失。
- 公式：逐页对照 p.91–p.99，符号、上下标、正负号、左右方向、`\boxtimes`/`\otimes` 用法均与底本一致；11 个 `\tag` 编号逐个对上；(2.4.6.1) 两支竖直箭头方向（自下而上）与 (2.5.1.1) 的 `i_*`/`i^!` 左右方向正确。
- 数学：假设/结论/量词方向无误（含 2.4.7(ii) 的 `H^1_DR=0` 与 `H^0_DR` 投射这一对条件、2.4.8 的 `\Xi^{as}_x` 构造、2.5.5 的三条性质、2.5.6 的 `\mathrm{Tr}_2` 与 `\mathcal D^{\otimes2+}_X` 论证）。
- 术语：按术语表；本块用到的「伪张量」「增广函子」等括注已在 02-03 首现，本块未重复括注。
- 编译：`_rev0206.tex` 包装后 xelatex 两遍 exit 0，7 页；0 error、0 Overfull/Underfull、0 Missing character；两处改动均渲染确认（详见「核对记录」）。

## P1 修改清单（3 处）

1. **p.96「Comu_D」记号（行 70，2.4.8）**
   - 原文：*For $R^\ell\in\text{Comu}_{\mathcal D}(U_x)$ consider the topology $\Xi^{as}_x=\Xi^{as}_x(j_{x*}R)$ on $j_{x*}R$ at $x$ …*（$\mathcal D$ 是 `Comu` 的下标）
   - 原译（行 70）：`对 $R^\ell\in\operatorname{Comu}\mathcal{D}(U_x)$，考虑 …`
   - 改后（行 70）：`对 $R^\ell\in\operatorname{Comu}_{\mathcal{D}}(U_x)$，考虑 …`
   - 依据：`Comu` 是「$D$-代数范畴」的算子，$\mathcal D$ 是它的下标（`Comu_𝒟`）；原译把 $\mathcal D$ 写成函数参数，读作「$\operatorname{Comu}$ 作用在 $\mathcal D(U_x)$ 上」，含义被改变。全书只在 02-06 出现 3 处这种写法，`03-02.tex` 作 `\operatorname{Comu}_{\mathcal{D}}(X)`，已统一为下标式。
2. **p.96「Comu_D」（行 171，2.5.3）**
   - 原文：*Consider the category $\Phi^{Lie}$ of all functors $F$ on $\text{Comu}_D(X)$ with values in the category of sheaves of Lie $k$-algebras on $X$ …*
   - 原译（行 171）：`考虑 $\operatorname{Comu}\mathcal{D}(X)$ 上取值于 $X$ 上 Lie $k$-代数层的范畴的全体函子所成的范畴 …`
   - 改后（行 171）：`考虑 $\operatorname{Comu}_{\mathcal{D}}(X)$ 上取值于 …`
   - 依据：同上。
3. **p.97「Comu_D」（行 188，2.5.4 注(i)）**
   - 原文：*For $R^\ell\in\text{Comu}_D(X)$ there is an obvious morphism from $h(L^{\bar m}\otimes R^\ell)$ to the stabilizer of $\bar m\in h(M\otimes R^\ell)$ in $h(L\otimes R^\ell)$ …*
   - 原译（行 188）：`对 $R^\ell\in\operatorname{Comu}\mathcal{D}(X)$，存在从 …`
   - 改后（行 188）：`对 $R^\ell\in\operatorname{Comu}_{\mathcal{D}}(X)$，存在从 …`
   - 依据：同上。

## P2 修改（4 处）

| # | 页码 | 原文 | 原译 | 改后 |
| --- | --- | --- | --- | --- |
| 1 | p.96（行 147，共 3 处） | `B^*(X_ét)`、`M(X_ét,L)` `on X_ét`（`ét` 为 X 的下标） | `X_{\mathrm{\text{\text{é}t}}}` | `X_{\text{ét}}` |
| 2 | p.95（行 139 注释） | 源文节标题行「2.5. Lie* algebras and algebroids」不构成独立段落 | 注释称紧随的导言段「照录该编号」，但文件中并无 `\srcnum{2.5.}` | 注释改为「…由下面的 `\section` 生成，节号不另占 `\srcnum`；紧随其后的导言段在原文中无编号」 |

- #1：`\mathrm{\text{\text{é}t}}` 是 `\text` 重复嵌套进 `\mathrm` 的畸形写法，虽能编译（编译产物第 4 页 pdftotext 确为「Xét」×3），但属机械错误；全书其余 6 处均作 `X_{\text{ét}}`，已按此统一（é 用 U+00E9，非 `\'e`）。
- #2：译者报告中仍称本块有 15 个 `\srcnum`（含 `\srcnum{2.5.}`），实况只有 14 个且无该行，注释随之失真；只改注释文字，不动 `\srcnum` 体系。

## 遗留疑点（3 处）

1. **原书 p.95 的 `R^{as}_{x_s}` 疑为 `R^{as}_S` 之误（照录未改）**。原文：「so, by 2.4.3, we have the canonical maps $R^{as}_{x_s}\to\langle R\rangle(U_S)$」，而紧接着的 (2.4.12.1) 与 (2.4.12.2) 用的都是 $R^{as}_S$；按文义应是 $R^{as}_S\to\langle R\rangle(U_S)$。属底本文字且不影响下文，未改；如需勘误可一并登记。
2. **原书 p.92 的 `i_s` 应为 `i_x`（译文已按 `i_x`）**。原文：「Then $\tilde i^!_x(R\boxtimes R)=(i^!_sR)\otimes R$」，该段只出现 $x$，$s$ 显系 $x$ 的误排；译文写 `(i^!_xR)`。若编委会要求「严格照录底本」，此处需回改并加译注。
3. **「Lie* algebroid」写法**：术语表收「Lie* algebroid → Lie*-代数胚」，而全书（含本块前后文）一律作「Lie$^*$ 代数胚」；本块从全书用法未改，待统稿统一。

## 覆盖率

- 编号段落：**14/14**（2.4.5、2.4.6、2.4.7、2.4.8、2.4.9、2.4.10、2.4.11、2.4.12；2.5.1、2.5.2、2.5.3、2.5.4、2.5.5、2.5.6）。§2.5 在原书是节标题行（"2.5. Lie* algebras and algebroids"），译文由 `\section` 生成节号，不另设 `\srcnum`，故不计入编号段落。
- 无编号小节：**28/28**——p.92 引理+证明、引理+证明、注（含图 2.4.6.1）；p.93 命题(2.4.7)+证明+注；p.94 注+例+引理+证明；p.95 命题(2.4.9)+证明+注+推论(2.4.10)+注+注(2.4.11)+注($r_S$)；p.97 注(2.5.4)+例(2.5.4)+命题(2.5.5)+证明；p.98 引理+证明+例(2.5.6)+注；p.99 注。逐个核对引导词与辖域，无缺失、无合并。
- 页标记：**9/9**（`% [p.91]`–`% [p.99]`，对应原书 p.91–99）。
- 脚注：**5/5**（原书 53、54、55、56、57）。原书脚注 52「Here $F$ is a commutative algebra」的锚点在 02-05 块（p.91 上方的 2.4.3 命题证明），本块未重复，正确。
- 带号公式：**11/11**（2.4.5.1、2.4.6.1、2.4.8.1、2.4.9.1、2.4.10.1、2.4.12.1、2.4.12.2、2.5.1.1、2.5.2.1、2.5.3.1、2.5.4.1），`\tag` 与原文编号一一对应。
- 额外核对的无编号行间公式：2.4.5 的复合态射链；p.94 例的三个拓扑代数；2.4.7(ii) 的 $\operatorname{Ext}^1$ 与 Hom 式；2.4.9 的 $\operatorname{Spf}R^{as}_x:=\bigcup\operatorname{Spec}R^\ell_{\xi x}$ 与 $H\hat\otimes\mathcal O_x$、$H\hat\otimes K_x$ 的定义式；2.4.8.1；2.4.11 的 $\sum R^\ell_\xi[\mathcal D_X]\cdot t^nm_\alpha$；2.5.6(c) 的 $E\tilde\to R^{\ell n}$。

## 核对记录

- **公式（逐页对 p.91–p.99 图）**：2.4.5 的 $Rj_*j^*(R\boxtimes R)\to\Delta_*\Delta^!(R\boxtimes R)[1]\cong\Delta_*(R\otimes^L_!R)[-n+1]$、乘积 $R\otimes^L_!R\to R\otimes_!R\to R$、$\mu:H^0_{DR}(U,R\boxtimes R[2n-1])\to H^0_{DR}(X,R)$；p.92 的 $C$ 为锥、$\nu'$、$H^{n-1}D=\Delta_*\mathcal J$（放大裁图确认为花体 $\mathcal J$，非 $I$）、$H^{2n-1}_{DR}(X\times X,D)=H^n_{DR}(X,\mathcal J)$、$\nu':H^n_{DR}(X,\mathcal J)\to H^n_{DR}(X,R)^{\otimes2}$；图 (2.4.6.1) 上下排与两支向上箭头；2.4.6 的 $f:\prod R^\ell_{x_s}\to\otimes R^\ell_{x_s}$、$a_s\otimes1^{\otimes S\setminus\{s\}}$、$\alpha_S$；2.4.7 的 $M_{\langle R\rangle}=M/I^\ell_0M$、$\Omega_{\langle R\rangle}\cong H^0_{DR}(X,(\Omega_R)_{\langle R\rangle})$、$H^1_{DR}(X,(\Omega_R)_{\langle R\rangle})=0$ 且 $H^0$ 投射、$\operatorname{Ext}^1_{R^\ell[\mathcal D_X]}(\Omega_R,N\otimes\omega_X)=\operatorname{Ext}^1_{\langle R\rangle\otimes\mathcal D_X}((\Omega_R)_{\langle R\rangle},N\otimes\omega_X)$、$\operatorname{Hom}_{\langle R\rangle}(R\Gamma_{DR}(X,\Omega_R)_{\langle R\rangle}[n-1],N)$；2.4.8 的 $\Xi^{as}_x$、$R^\ell_{\xi x}=i^!_x((j_{x*}R)/R_\xi)=h((j_{x*}R)/R_\xi)_x$、$R^{as}_x$ 为 $\Xi^{as}_x$-投射极限；p.94 三代数与「不合理」例；2.4.9 的 $(\operatorname{Sym}\mathcal N^\ell)^{as}_x=\operatorname{Sym}\hat h_x(j_{x*}N)$、$\operatorname{Sym}(\omega_{K_x})$、$(\otimes R_\alpha)^{as}_x=\hat\otimes R^{as}_{\alpha x}$；2.4.11–2.4.12 的 $\Xi^R_x(j_{x*}M)$、$\hat h^R_x(M)$、$v:R^{as}_S\to\langle R\rangle(U_S)$、$r_S=\varprojlim\operatorname{Res}^{R_\xi}_S$；2.5.1 的 $\mathcal B^*(X_{\text{ét}})$ 与 (2.5.1.1)；2.5.2 的 $\tilde h(L)(R^\ell)=h(L\otimes R^\ell)=L\otimes_{\mathcal D_X}R^\ell$、(2.5.2.1)；2.5.3 的 $\mathcal P^*_2(\{L,L\},L)$、$\Delta_*[M,N]:=[\,](M\boxtimes N)$、(2.5.3.1)；2.5.4 的 $\bar\ell(m)=\operatorname{Tr}_2(\cdot(\ell\boxtimes m))$、$\operatorname{Tr}_2:\Delta\cdot\Delta_*M=\mathrm{pr}_2\cdot\Delta_*M\to M$；2.5.5 的 $\mathcal D^{\otimes2}_X$、$L^{\otimes2}_+\subset L^{\otimes2}$、$\mathcal D^{\otimes2+}_X$、$\operatorname{Tr}_2[\,]:L^{\otimes2}\to L$；p.98 引理证明的坐标与多指标（$\alpha=(\alpha_1,\dots,\alpha_n)\in\mathbb Z^k_+$、$t^\alpha=t_1^{\alpha_1}\cdots t_k^{\alpha_k}$、$\partial^\alpha=\partial^{\alpha_1}_{t_1}\cdots\partial^{\alpha_k}_{t_k}$——底本 $n/k$ 混用，照录未改）；2.5.6 的 $\mathfrak{gl}(M)$、$\Theta_{\mathcal D}:=\Theta_X\mathcal D$、$(\omega^{\otimes j}_X)_{\mathcal D}$、$\mathfrak g_{\mathcal D}=\mathfrak g\otimes\mathcal D_X$、$\mathrm{Diff}(F,F)_{\mathcal D}\tilde\to\mathcal E nd^*(F_{\mathcal D})$；p.99 注的 $E\tilde\to R^{\ell n},\ \tau\mapsto(\langle\nu_i,\tau\rangle)$、$\Theta_R=E_{\mathcal D}$、$\mathfrak g\otimes\omega_X[-\dim X]$。以上均与底本一致，未发现上下标、正负号或左右方向错误。
- **$\boxtimes$ 与 $\otimes$**：`\boxtimes` 15 处，全部对应原书 $\boxtimes$（$\Delta_*$ 版张量：$R\boxtimes R$、$M\boxtimes N$、$\ell\boxtimes m$、$\ell_1\boxtimes\ell_2$ 等）；标量/模张量一律 `\otimes`（88 处，含 $\otimes_{\mathcal D_X}$、$\otimes_{\mathcal O_X}$、$\otimes^L_!$、$\hat\otimes$），无混用。
- **术语**：手征代数、留数、紧合、对称代数、余核、operad（运算元，本块未再括注）、增广函子、凝聚 $\mathcal D$-模、形式圆盘/去心圆盘、光滑/形式光滑、水平截面、Lie$^*$ 代数、Lie 代数胚、可靠的，均按术语表；「微分算子」「括号」等通用词无出入。
- **英文残留**：正文无整段英文；仅保留原书即有的引号别名「conformal algebras」「pseudoalgebras」与首现括注「精确三角（exact triangle）」；(2.5.2.1) 公式内的「modules in $\mathcal M(X)$」为原书公式原文，未译。
- **页标记位置**：`% [p.96]`、`% [p.97]` 落在段首而非原书页首句处（跨页句落在段中），与译者报告声明的做法一致，未动。
- **机械**：`\srcnum` 14、`\tag` 11、`\bdhead` 26、`\footnote` 5（行 18 有两条）、页标记 9、`$` 1226（偶）、花括号净差 0、`equation*` 11 个、`tikzcd` 2 个，均配平；无 `\TODO`、无 `\label`/`\ref`、无手写脚注编号、无 `\newcommand`。
- **编译**：`源码/_rev0206.tex`（`\input{preamble}` + `\begin{document}\input{chapters/02-06}\end{document}`）xelatex 两遍 exit 0，7 页；0 error、0 Overfull/Underfull、0 Missing character。渲染核对：编译产物第 5 页（含 2.5.2–2.5.4）「考虑 $\operatorname{Comu}_{\mathcal D}(X)$ 上……」与「对 $R^\ell\in\operatorname{Comu}_{\mathcal D}(X)$」显示正确；第 4 页（含 2.5.1）pdftotext 输出「Xét」×3（字节 `58 c3a9 74`），确认 `\text{ét}` 正常。包装与中间文件已删除，`源码/` 未留多余文件。

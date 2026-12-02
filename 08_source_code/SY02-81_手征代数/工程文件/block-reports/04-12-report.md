# 块报告 · 04-12

## 一、页范围与规模

- 底本：`C:\Users\admin\Downloads\bd_src\chunks_v2\04-12.txt`（UTF-8，440 个非空行，约 22 004 个英文字符）
- 输出：`C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters\04-12.tex`（212 行）
- 原书印刷页 **p.352–p.359**（PDF p.354–p.361），共 **8 页**
- 编号段落 **10 个**：`4.7.3.`、`4.7.4.`、`4.8.1.`、`4.8.2.`、`4.8.3.`、`4.8.4.`、`4.8.5.`、`4.9.1.`、`4.9.2.`、`4.9.3.`
- 页标记 **8 个**（p.352…p.359）
- 带号公式 **15 个**：(4.7.3.1)–(4.7.3.3)、(4.7.4.1)、(4.8.1.1)–(4.8.1.2)、(4.8.2.1)、(4.8.3.1)–(4.8.3.3)、(4.8.4.1)、(4.9.1.1)–(4.9.1.2)、(4.9.2.1)、(4.9.3.1)
- 另有 **2 个源文无编号的行间公式**（p.355，4.8.2 证明中 $\otimes h(M_t)$ 的两个展开式，按 `\[ \]` 处理）
- 脚注 **5 个**（源文 80–84）：80、81（p.352）、82（p.356）、83、84（p.359）
- 中文字数（正文汉字计，不含注释行）：**3486**（含文件头注释为 3510）
- 交换图：**无**（本块 (4.7.3.3) 是链状箭头，用行间公式排，不需 `tikzcd`）

## 二、编号段落与任务书的一致性

任务书写“编号段落 **10** 个，首 `4.7.3.`，末 `4.9.3.`；页标记应覆盖 p.352–p.359”，逐页核对**完全一致**，无差异：

p.352 的 `4.7.3.`、`4.7.4.`；p.354 的 `4.8.1.`、`4.8.2.`；p.355 的 `4.8.3.`；p.356 的 `4.8.4.`；p.357 的 `4.8.5.`；p.358 的 `4.9.1.`、`4.9.2.`；p.359 的 `4.9.3.`。

节标题两处位于本块内部，按任务书中译：

- p.353 的 `4.8. Chiral homology of chiral envelopes` → `\section{手征包络的手征同调}`（置于 `% [p.353]` 之前，即 4.7.4 的注之后）
- p.357 的 `4.9. Chiral homology of lattice chiral algebras` → `\section{格手征代数的手征同调}`

块首是编号段落 `4.7.3.`（4.7 节的延续，4.7 节标题在上块 04-11 内），故未补 `\chapter`/`\section`。

## 三、编号段落清单

| 编号 | 内容一句话 |
|---|---|
| 4.7.3. | Coisson 代数情形：$C^{ch}(X,\mathcal{C}^{cois}(R))$ 与 $\mathcal{C}^{pois}(C^{ch}(X,R))$ 的典范同伦等价 (4.7.3.1)；证明经半自由消解 $\Phi$、Lie 代数胚 $\Omega_\Phi[-1]$ 与纤维积 $T$，得 (4.7.3.2)、(4.7.3.3)；脚注 80、81 |
| 4.7.4. | 整体 oper 的形式邻域：$\operatorname{Spf}\mathcal{C}^{pois}(\langle R\rangle)\xrightarrow{\sim}\langle\Spec R^\ell/\mathcal{G}\rangle$ (4.7.4.1)；Gelfand-Dikii 例（$\mathrm{Op}_{\mathfrak{g}}$ 在 $\operatorname{LocSys}_G$ 中的形式邻域）；注 |
| 4.8.1. | Lie$^*$ 代数的包络代数：定理 (4.8.1.1) $C(R\Gamma_{DR}(X,L))\to C^{ch}(X,U(L))$；非含幺版本 (4.8.1.2) 及 PBW 证明 |
| 4.8.2. | 系数：命题 (4.8.2.1) $C(R\Gamma_{DR}(U_T,L),\otimes h(M_t))\to C^{ch}(X,U(L),\{M_t\})$ 与证明（含两条无编号行间公式） |
| 4.8.3. | 扭包络代数：$U(L)^\flat$、$\omega$-扩张、迹 $\tr$、扭 Chevalley 复形；命题 (4.8.3.1)、证明概要；两个变体 (i)(4.8.3.2)、(ii)(4.8.3.3) |
| 4.8.4. | 手征微分算子：$R^\ell$、Lie$^*$ $R$-代数胚 $\mathcal{L}$、$U(\mathcal{L})^\flat$、$C^{ch}(R,\mathcal{L})^\flat$；定理 (4.8.4.1)；脚注 82（原书自承记号不一致）；练习（跨页） |
| 4.8.5. | 推论：极光滑 $R^\ell$-cdo 的手征同调有限维；证明与问题 |
| 4.9.1. | 格手征同调的下降构造：$\mathcal{T}ors(X,T)$、$\mathcal{D}iv(X,\Gamma)$、$\operatorname{div}$、$\mathcal{C}one(\operatorname{div})\xrightarrow{\sim}\mathcal{T}ors(X,T)$ (4.9.1.1)；命题 (4.9.1.2) 与证明（含 itemize 两条） |
| 4.9.2. | 态射 (4.9.2.1) $\mathcal{P}^\theta(X,\Gamma)\to\mathcal{P}ic(\mathcal{T}ors(X,T))$；例 $\lambda_\mathcal{L}$；$\delta_\lambda:\Gamma\to\Gamma^\vee$ |
| 4.9.3. | 引理（$\delta_\theta$ 仿射、线性部分 $\kappa$；$\theta\in\mathcal{P}^0$ 时常值）、证明、注；定理 (4.9.3.1) $C^{ch}(X,A)\xrightarrow{\sim}R\Gamma(\mathcal{T}ors(X,T),\lambda^*)^*$ 与注 (i)(ii)(iii)；脚注 83、84 |

## 四、新术语（术语表未收，建议 Lead 合并）

| english | 建议中译 | 依据/备注 |
|---|---|---|
| coisson algebra | Coisson 代数 | 术语表；首现括注 `（coisson algebra）`（源文此处小写） |
| chiral envelope | 手征包络 | 术语表；首现括注 |
| chiral differential operator (cdo) | 手征微分算子（cdo） | 术语表 |
| chiral homology | 手征同调 | 术语表 |
| lattice chiral algebra | 格手征代数 | 术语表 |
| oper | oper（不译） | 人名缩写；`global opers` = 整体 oper，`$\mathrm{Op}_{\mathfrak{g}}$` 保留 |
| formal neighbourhood | 形式邻域 | — |
| symplectic formal tube | 辛形式管 | — |
| Lagrangian embedding | 拉格朗日嵌入 | — |
| jet scheme | jet 概形 | jet 保留（同 04-11） |
| Gelfand-Dikii coisson algebra | Gelfand-Dikii Coisson 代数 | 人名保留 |
| moduli space of $G$-bundles with connection | $G$-丛带联络的模空间 | — |
| flat connection | 平坦联络 | — |
| irregular singularities (at infinity) | （无穷远处的）非正则奇点 | — |
| Picard stack / Picard groupoid | Picard 叠 / Picard 群胚 | Picard 保留 |
| coarse moduli space | 粗模空间 | — |
| super line bundle | 超线丛 | 术语表 |
| $\theta$-datum | $\theta$-数据 | 同 04-10 |
| torsor | 主齐性空间 | 术语表；首现括注 `（torsor）` |
| fppf topology | fppf 拓扑 | 不译 |
| ample line bundle | 丰沛线丛 | — |
| numerical class | 数值类 | — |
| canonical polarization | 典范极化 | — |
| number of negative squares | 负平方的个数 | — |
| homotopically $\OO_X$-flat | 同伦 $\OO_X$-平坦 | 同 04-05/04-08 |
| homotopically flat $R^\ell$-module | 同伦平坦的 $R^\ell$-模 | — |
| filtered quasi-isomorphism | 滤过拟同构 | 同 04-08 |
| perfect (BV algebra) | 完美（BV 代数） | 术语表 |
| affine (map / functor) | 仿射的 | — |
| symmetric $\theta$ | 对称的 $\theta$ | 脚注 83：关于 $\gamma\mapsto-\gamma$ 不变 |
| adding the unit | 添加单位 | 同 04-05 |

## 五、存疑公式与记号决定

1. **p.353，(4.7.3.2)** 中间项：源文本层作 `CCch(X,R)PQ(P)`，放大 p.355 图后确认是**两个 $\mathcal C$**——Chevalley 复形函子作用在 Lie 代数胚 $P$ 上。排作 `\mathcal{C}\,\mathcal{C}^{ch}(X,R)_{\mathcal{P}\mathcal{Q}}(P)`。
2. **p.356，(4.8.4.1)** 左上标：放大后确认为 $C^{L}_{BV}$（不是 $C_{BV}$），照录 `C^L_{BV}`。
3. **$\mathcal L$ 与 $L$ 的混用**：4.8.4 中 Lie$^*$ $R$-代数胚本体用花体 $\mathcal{L}$（源文即花体），但源文在 `L_{PQ}-action`、`L_P → U(L)_P` 等处排斜体 $L$，本块照原书分别处理，未强行统一（书中同一对象两种字形并存）。
4. **p.359 的 $\mathrm{Tors}$**：$\mathcal{T}ors(X,T)$ 为花体叠记号，而注中“次数为 $\gamma$ 的 $T$-主齐性空间的同构类的粗模空间”处原书作正体 `Tors (X,T)_γ`，本块照录 `\mathrm{Tors}(X,T)_\gamma`。
5. **p.358，(4.9.1.1)** 的 $\mathcal{C}one(\operatorname{div})$：$\mathcal C$ 花体、`div` 正体，按图。
6. **p.359，(4.9.3.1)** 右端 $\bigoplus_{\gamma\in\Gamma}$ 与 $\lambda^*=\lambda^{\otimes-1}$：按图。
7. **p.353，(4.7.4.1)** 右端 $\langle\Spec R^\ell/\mathcal{G}\rangle$ 的尖括号为原书的形式化括号（形式商），照录。
8. **p.355 两条无编号行间公式**：源文为行间公式，未给编号，按 `\[ \]` 排，未擅自加 `\tag`。
9. **p.357 例中 $\mathcal{J}Y_X$**：jet 概形记号沿用原书手写体 $\mathcal{J}$（与 04-11 的 $\mathcal{J}$ 一致）。
10. **p.356 脚注 82** 原书自承“记号的不协调（hideous incongruency）”，照译并保留自嘲语气；该脚注锚点在“BV 扩张的公理 (ii)（见 4.1.9）”之后。

## 六、与源文不一致处

- 无省略、无合并、无概括。无编号的 Proposition./Theorem./Proof./Remark./Example./Exercise./Question./Lemma./Corollary./Sketch of a proof. 全部译出（`\bdhead` 24 处）。
- 脚注 5 个（源文 80–84）全部译出，LaTeX 自动编号 1–5。
- 页界落在句中时，页标记以注释行插在句中（`%` 不产生空格，不影响中文连排）：p.353 起首 `get the filtered quasi-isomorphisms...`（译作“得到 DG 代数的滤过拟同构”，页标记插在“我们”与“得到”之间）、p.354 起首 `HoBVu`、p.357 起首 `(see (4.6.10.1))`、p.358 起首 `Let {M_t} be a T-family...`、p.359 首段。
- 页眉（running head “4. GLOBAL THEORY: CHIRAL HOMOLOGY”/“4.8 …”/“4.9 …”）与页码未抄入正文。
- 块尾止于 4.9.3 的注 (iii)（“……留给好奇的读者。”）；p.359 同页还有 `4.9.4. Proof of the theorem.` 及后续内容，**不属本块**（归 04-13），未译。
- 定理/命题的陈述原文为斜体，本块按全书既定体例用 `\bdhead{定理.}` 正体引出，未用斜体环境。

## 七、自检结果

- `grep -c '\srcnum'` = **10** ✓（与源文编号段落数、任务书一致）
- `grep -c '% \[p\.'` = **8** ✓（p.352–p.359，无重无漏）
- `\tag{...}` = **15** ✓（编号与源文逐一对应：(4.7.3.1)–(4.9.3.1)）
- 花括号 `{`/`}` = 716/716 ✓；`$` = 980（偶数，成对）✓；`\[`/`\]` 各 2 ✓
- `\begin{...}`/`\end{...}` 各 16（15 个 `equation*` + 1 个 `itemize`），配对 ✓
- 无 `\documentclass`/`\usepackage`/`\newcommand`/`\label`/`\ref`/`\cite`/Markdown 围栏 ✓
- 全文 `\\` 出现 **0 次**（无双反斜杠）✓
- 实编译：`test_0412.tex`（`\input{preamble}` + `\input{chapters/04-12}`）**xelatex 通过，7 页，0 error，无 Missing character**，仅 2 处轻微 Overfull（10.0pt、4.6pt，均为长行内公式，视觉无溢出）✓
- 通读检查：无整句英文残留（保留 oper、cdo、jet、Picard、Coisson、Gelfand-Dikii、Fourier-Mukai、Virasoro、Heisenberg、Gauss-Manin 类固定不译词与人名/文献标签 [BD]、[Ga]、[FS]、[GMS2]、[SGA 4]）

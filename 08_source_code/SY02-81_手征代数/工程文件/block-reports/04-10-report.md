# 块报告 · 04-10

## 一、页范围与规模

- 底本：`C:\Users\admin\Downloads\bd_src\chunks_v2\04-10.txt`（UTF-8，504 行）
- 输出：`C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters\04-10.tex`（189 行，29 638 字节）
- 原书印刷页 **p.337–p.344**（PDF p.339–p.346），共 **8 页**
- 块首：`4.5.8.`（续块，不写 `\chapter`/`\section`，直接从 `\srcnum{4.5.8.}` 起）
- 块尾：4.6.3 引理证明末 "Use semi-free resolutions of $R^\ell[D_X]$-modules. □"（“证明. 使用 $R^\ell[D_X]$-模的半自由解消。$\square$”）
- 编号段落 **9 个**：`4.5.8.`、`4.5.9.`、`4.5.10.`、`4.5.11.`、`4.5.12.`、`4.5.13.`、`4.6.1.`、`4.6.2.`、`4.6.3.`
- 节标题 **1 个**：`4.6. The case of commutative $\mathcal{D}_X$-algebras` → `\section{交换 $D_X$-代数情形}`（按 04-06/04-08/04-09/04-12 惯例，节标题行本身不写 `\srcnum`）
- 页标记 **8 个**（p.337…p.344）
- 带号公式 **13 个**：(4.5.10.1)、(4.5.11.1)、(4.5.11.2)、(4.5.12.1)、(4.6.1.1)、(4.6.2.1)–(4.6.2.7)、(4.6.3.1)
- 无编号小标题 **9 个**（`\bdhead`）：4.6.1 定理/证明、4.6.2 命题/定理证明的完成/命题的证明、4.5.9 引理/证明、4.6.3 引理/证明
- 脚注 **6 条**（原书 65–70）：65 `\tilde C^{ch}$ 为 $C^{ch}(X/Z,A\otimes\mathrm{Sym}P)$ 中度 $1^S$ 的分量；66 4.1.4 引理的相对版本；67 主齐性空间（沿 $X\times Z\to X$ 拉回）；68 沿 $X$-方向的联络；69 投影 $\bar{\mathcal{K}}\to\pi^{-1}\mathcal{L}$ 满射（$G$ 光滑）；70 [Q1] 特征 0 与 $\mathcal{C}om/\mathcal{L}ie$ Koszul 对偶
- 中文字数（汉字计）：**3573**
- 编译：`test_0410.tex`（`\input{preamble}` + `\input{chapters/04-10}`），xelatex 2 遍，**6 页，0 error，0 Overfull**，仅 1 条 hyperref 书签警告

## 二、编号段落数与任务书的差异（须 Lead 留意）

任务书规则写"编号段落 **11** 个（首 4.5.8、末 4.6.3）"，与源文实际的 **9** 个不符。逐页核对源文，能对上的编号段落只有：

`4.5.8.`(p.337)、`4.5.9.`(p.337)、`4.5.10.`(p.338)、`4.5.11.`(p.339)、`4.5.12.`(p.339)、`4.5.13.`(p.340)、`4.6.1.`(p.341)、`4.6.2.`(p.342)、`4.6.3.`(p.344)。

多出的 2 个来自机械计数：① 节标题行 `4.6. The case of commutative D_X-algebras` 被计入；② p.344 第 6 行 "the chiral homology of $R^\ell[\mathcal{D}_X]$-modules) is considered in 4.6.5." 换行后 `4.6.5. It implies…` 恰好行首，被正则当成编号段落。两者都不是编号段落（前者是节标题，后者是句首引用）。本块按"编号必须与源文完全一致，不多不少"写 **9 个 `\srcnum`**，未凑数。（04-06 任务说 9、实际 8；04-08 说 9、实际 10；04-09 说 8、实际 7——同类差一已在各块报告中记录。）

## 三、编号段落清单

| 编号 | 页 | 内容一句话 |
|---|---|---|
| 4.5.8. | 337–338 | 带系数的手征同调：$\{M_s\}_{s\in S}$ 为 $\mathcal{O}_Z$-平坦手征 $A$-模族，Lie $\pi^{-1}\mathcal{O}_S$-代数胚 $\mathcal{K}$ 的作用与 $D_{X/Z}$、手征 $A$-模、$h_{/Z}(L)$、$\Theta_{X/Z}$ 的相容性 ⇒ $\mathcal{L}^\flat$ 在 $R\pi^{ch}_\cdot(X/Z,A,\{M_s\})$ 上的左含幺同伦作用 |
| 4.5.9. | 337–338 | 截面 $x_s:Z\to X$ 给出的 $\tilde A_s$；引理：$R\pi^{ch}_\cdot(X/Z,A,\{\tilde A_s\})\xrightarrow{\sim}R\pi^{ch}_\cdot(X/Z,A)$ 与 $\mathcal{L}^\flat$-作用相容；证明（用 (4.4.3.4)、(4.3.5.1) 与 $C^{ch}$-复形） |
| 4.5.10. | 338–339 | 每个 $M_s$ 支撑在 $x_s(Z)$ 上时的经济复形 $C^{ch}(X/Z,A,\{M_s\})_{\tilde{\mathcal{P}}}$；(i) $\bar{\mathcal{K}}=\mathcal{K}/s(\Theta_{X/Z})$、$\mathcal{L}^\diamond_{\tilde{\mathcal{P}}^+_\ddagger}$、$\Phi\subset\tilde\Phi$、$\hat{\mathcal{L}}$；(ii) $S_s$、$h_{/Z}(L)^{\flat_s}$、$\Phi^{\flat_s}\subset\tilde\Phi^{\flat_s}$；(iii) Baer 和 $\pi_\cdot\tilde\Phi^\flat$、$\hat{\mathcal{L}}^\flat$；(iv) 作用公式 (4.5.10.1) |
| 4.5.11. | 339–340 | 与 4.5.8 一般构造同伦等价：拟同构 (4.5.11.1)、中间复形的 $\hat{\mathcal{L}}'^\flat$（$\mathcal{L}_{\mathbb{Q}},\mathcal{L}^\flat_{\mathbb{Q}},\bar{\mathcal{K}}_{\mathbb{Q}}$）、(4.5.11.2) |
| 4.5.12. | 339–340 | $\mathcal{L}$ 为通常 Lie 代数胚（$\mathcal{L}^\flat\xrightarrow{\sim}H^0\mathcal{L}^\flat$）时，$\gamma^\flat$ 由 $(\phi,\{\ell^\flat_s\})$ 给出；公式 (4.5.12.1)；$H^{ch}_0=\langle A\rangle_{/Z}$ 情形 |
| 4.5.13. | 340–341 | **例**：(i) $Z$-族曲线、$\mathcal{L}=\Theta_Z$、$L=\Theta_{X/Z\mathcal{D}}$、$\mathcal{K}$、数据 (a)–(d)、Virasoro 向量 $\iota$ 与 $\bar\iota$；(ii) $D_X$-概形 $G$、$L=\mathrm{Lie}(G)$、$G$-主齐性空间 $P=P_Z$、$A(P)$、$\bar{\mathcal{K}}$、$Bun_H$（Kac-Moody 情形） |
| 4.6.1. | 341–342 | 半自由/便利 $D_X$-代数；定理 (4.6.1.1) $\phi_F:C^{ch}(X,F)\xrightarrow{\sim}\langle F\rangle$；证明 (a) 归结、(b) $\mathrm{gr}$ 化归、(c) $F=\mathrm{Sym}\,V$ |
| 4.6.2. | 342–344 | 命题 (4.6.2.1)（$V$ 同伦 $\mathcal{O}_X$-平坦 ⇒ 拟同构）；定理证明完成；命题证明 (i)–(iv)：(4.6.2.2)–(4.6.2.7)，滤过 $W_\bullet$、$\mathcal{L}ie^*_S$、$\mathrm{gr}^W_{-1}$ 的 $\mathbb{S}^\circ$-图 $\Phi$ |
| 4.6.3. | 344 | 半自由模：$\mathcal{M}(X,R^\ell)$、$DM(X,R^\ell)$、半自由滤过与便利生成元、半自由消解、$f_\cdot\dashv f^*$；引理 (4.6.3.1) 及证明 |

## 四、新术语（术语表未收，建议 Lead 合并）

| english | 本块中译 | 备注 |
|---|---|---|
| economic complex | 经济复形 | 4.5.10，源文 "economic complex C^{ch}(…)_{\tilde P}" |
| Baer sum | Baer 和 | 术语表已有 |
| sum of residues formula | 留数之和公式 | 4.5.10 (iii) |
| convenient (filtration, generators, resolution) | 便利（滤过/生成元/消解） | 4.6.1、4.6.3；术语表 convenient→便利 |
| semi-free (module, resolution, generators) | 半自由（模/消解/生成元） | 4.6.3 |
| elementary morphism | 初等态射 | 4.6.1 证明 (a)，见 4.3.7 |
| ring filtration | 环滤过 | 4.6.1 (b) |
| Chevalley-Cousin complex | Chevalley-Cousin 复形 | 4.6.2 (ii)，人名保留 |
| symmetric power (w.r.t. $\otimes^*$) | （关于 $\otimes^*$ 的）对称幂 | $\mathrm{Sym}^n_*$ |
| cofree Lie coalgebra | 余自由 Lie 余代数 | 4.6.2 (iv) |
| homotopy direct limit | 同伦直极限 | $C(\mathbb{S}^\circ,\Phi)$ |
| induced $\mathbb{S}^\circ$-diagram | 诱导 $\mathbb{S}^\circ$-图 | 4.6.2 (iv) |
| (co)tangent complex | （余）切复形 | 4.6 导语，术语表 cotangent→余切 |
| complete intersection | 完全交 | 术语表已有 |
| pre-triangulated / well defined | （未出现） | — |

## 五、存疑公式与记号决定

1. **$\mathcal{L}$ vs $L$**：源文文本层把两者都打成 `L`，只能靠页面图区分。本块处理：李代数胚/$\mathcal{O}_Z$-代数胚扩张一律花体 $\mathcal{L}$（$\mathcal{L}^\flat,\tilde{\mathcal{L}},\hat{\mathcal{L}},\hat{\mathcal{L}}'^\flat,\mathcal{L}_{\mathbb{Q}},\mathcal{L}^\diamond_{\tilde{\mathcal{P}}^+_\ddagger}$）；$h_{/Z}(\cdot)$ 内按 04-09 的成例用正体 $L$（`h_{/Z}(L)`、`h_{/Z}(j_{S*}j^*_S L^\flat)` 等，共 30 处）；4.5.13 (i) 保留原书区分："取 $\mathcal{L}=\Theta_Z$"（代数胚）与 "令 $L=\Theta_{X/Z\mathcal{D}}$"（竖直向量场的 Lie$^*$ 代数），(ii) 的 $L=\mathrm{Lie}(G)$、$L(P)$、$\iota(P)$、$L^\flat$ 亦为正体。
2. **推前与下标**：与紧邻的 04-09 一致，用 $\pi_\cdot$（源文 "π·"），不用 $\pi_*$；$R\pi^{ch}_\cdot$；分辨下标用 $\mathcal{P},\mathcal{Q},\tilde{\mathcal{P}},\tilde{\mathcal{Q}}$（04-09 与 04-11/04-12 的写法，替代 04-05–04-07 的 `_{PQ}`）。
3. **(4.5.10.1)**：$\phi^\flat(c):=(\otimes m_s)\otimes\phi(c_A)+\sum_{s\in S}\big(\bigotimes_{s'\ne s}m_{s'}\big)\otimes\big((\phi-\ell_s)m_s+\ell^\flat_s m_s\big)\otimes c_A$——页面图 p.341 逐字核对（含 $\ell^\flat_sm_s$ 项与 $\otimes c_A$ 的位置）。
4. **4.5.10 (iv) 中 $\alpha(c):=c\boxtimes 1_A(\alpha)$、$\beta(c):=c\boxtimes\iota^\flat(\beta)$**：页面图显示确为 $\boxtimes 1_A(\alpha)$（把 $\alpha$ 视为 $1_A$ 的倍数），照录；若按几何意义应作 $c\cdot\alpha$ 亦通，未改，供复核。
5. **4.5.11 "$\hat{\mathcal{L}}'^\flat$ 是 $\hat{\mathcal{L}}'$ 被 $\otimes\mathbb{Q}_s$ 的扩张"**：源文与页面图均作 "by $\otimes\mathbb{Q}_s$"（疑为 $\bigotimes_s\mathbb{Q}$ 或 $\mathbb{Q}_s$ 之误），照录。
6. **4.5.10 (ii) "中心 $s\cdot\mathcal{O}_Z$-扩张"**：源文与页面图均作 "central $s\cdot\mathcal{O}_Z$-extension"（疑为 $x_{s*}\mathcal{O}_Z$ 之误，同段前文两处均作 $x_{s*}\mathcal{O}_Z$），按"编号/公式与源文一致"照录，未擅改。
7. **4.5.11 公式 (4.5.11.1)**：$M_{s\mathbb{Q}}$ 源文排作 $M_{sQ}$（Q 为黑体/正体难辨），按上下文（同段 $L_{\mathbb{Q}}:=L\otimes\mathbb{Q}$）取 $\mathbb{Q}$。
8. **4.6.2 (iii)** 一般式 $\mathrm{gr}^W_{-n}C(F^{>0})_{X^I}=\bigoplus_{S\in Q(I)}\bigoplus_{T\in Q(S,n)}\Delta^{(I/T)}_*(\boxtimes_T(F^{>0}[1])^{\otimes S_t})\otimes\mathcal{L}ie^*_{S/T}$：指数 $S_t$ 为源文排印（放大图确认非 $S_T$），照录；$\mathcal{L}ie^*$ 按原书花体排作 `\mathcal{L}ie^*`。
9. **脚注 65 "度 $1^S$"**：放大图确认上标为 $S$（非下标），照录 `$1^S$`。
10. **4.6.2 (iv) "$F^{>0\ell}$"**：源文 "the commutative algebra structure on $F^{>0\ell}$" 上标 $\ell$ 紧贴 $>0$，照录。
11. **4.6.1 导语 "4.12"**：源文 "considered in 4.12" 系 4.5.12 之误（文本层原文如此），按"引用编号原样"照录为 4.12，未改动；供 Lead 决定是否统一为 4.5.12。
12. **4.6.3 引理 (4.6.3.1)**：互逆等价用 `tikzcd`（`column sep=6em`，双箭头 `shift left/right=3pt`，上标 $Lf^*$、下标 $f_\cdot$），与 04-08/04-09 的双向箭头版式一致。

## 六、与源文不一致处

- 无省略、无合并、无概括；无编号的 Theorem./Proposition./Lemma./Proof. 全部译出并保留引用编号（定理/命题/引理/证明用 `\bdhead` 另起段，与 04-08 一致）。
- 6 条脚注（65–70）全部译出，`\footnote` 编号由 LaTeX 自动（独立编译时为 1–6）。
- 页眉（running head "4.5. RIGIDITY AND FLAT PROJECTIVE CONNECTIONS" / "4.6. THE CASE OF COMMUTATIVE $\mathcal{D}_X$-ALGEBRAS"）与页码未抄入正文。
- 页界落在句中时，页标记以注释行插在句中并用 `%` 抑制空格：p.339/340（"（见 (4.4.4.1)），/ 且 $\mathcal{L}^\flat$ 作用在其上为"）与 p.342/343（"$\Delta^{(S)}_*F^{>0}\hookrightarrow$ / $C(F^{>0})$ 定义…"）两处；其余 6 处页界都落在段间。
- 4.6.2 (iii) 的滤过公式 $W_n\Delta^{(I/T)}_*j^{(T)}_*j^{(T)*}(F^{>0}[1])^{\boxtimes T}:=\Delta^{(I/T)}_*((F^{>0}[1])^{\boxtimes T}\cdot W_nj^{(T)}_*\mathcal{O}_{U^{(T)}})$ 按原书居中公式（`\[…\]`，无编号）译出。
- 节标题 `\section{交换 $D_X$-代数情形}` 置于 p.341 末尾（原书节标题即在 p.341 中部），其前为 4.5.13 (ii) 末段，其后为 4.6 导语；`\section` 在独立编译的 `test_0410.tex` 中显示为 "0.1"，接入 `main.tex` 第 4 章后应为 "4.6"。
- 块尾严格止于 4.6.3 引理证明末；p.344 之后（4.6.4 起）属下一块，未译。
- 4.6.1 导语 "4.12"、4.5.10 (ii) "$s\cdot\mathcal{O}_Z$"、4.5.11 "$\otimes\mathbb{Q}_s$" 三处为源文排印疑误，已照录并在第五节标注。

## 七、自检结果

- `grep -c '\srcnum'` = **9** ✓（与源文实际编号段落数一致；任务书作 11，差异见第二节）
- `grep -c '% \[p\.'` = **8** ✓（p.337–p.344）
- `grep -c '\tag{'` = **13** ✓（(4.5.10.1)、(4.5.11.1)、(4.5.11.2)、(4.5.12.1)、(4.6.1.1)、(4.6.2.1)–(4.6.2.7)、(4.6.3.1)）
- 花括号 `{`/`}` = **858/858** ✓；`\begin{...}`/`\end{...}` 各 **14** 个（13 个 `equation*` + 1 个 `tikzcd`），嵌套配对 ✓；`$` 成对（1042 个，偶数）✓；`[`/`]` = 42/42 ✓
- 无 `\documentclass`/`\usepackage`/`\newcommand`/`\label`/`\ref`/Markdown 围栏 ✓；无反斜杠双写 ✓
- `xelatex test_0410.tex`：**6 页，0 error，0 Overfull**，仅 1 条 hyperref 书签警告 ✓
- 视觉抽查（`latex_look` 渲染 p.1–p.6）：`\srcnum` 与 `\textbf{例./半自由模./手征同调作为左导出函子.}` 同行、编号公式居中且编号右对齐、(4.5.10.1) 的 $\bigotimes_{s'\ne s}$ 嵌套下标、(4.6.2.6) 的 $\bigoplus_{S\in Q(I)}$、(4.6.3.1) 双向箭头与 $Lf^*/f_\cdot$ 标注均无重叠 ✓
- 通读检查：无整句英文残留（保留 de Rham、Chevalley-Cousin、Baer、Ran、Koszul、operad、Bun、Kac-Moody、Virasoro、jet、CM、DG 等固定不译词与人名/文献标签、[Q1]/[Sp]/[GK]）✓
- 与相邻块接缝：04-09 止于 4.5.7 (ii)，本块起于 4.5.8，无重叠、无缺漏；$\pi_\cdot$、$\mathcal{P}/\mathcal{Q}$、$h_{/Z}(L)$、$R\pi^{ch}_\cdot$ 已与 04-09 对齐 ✓

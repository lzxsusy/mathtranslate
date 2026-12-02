# 04-02 块翻译报告

## 1. 块信息

- 作品：《手征代数》（Beilinson–Drinfeld, *Chiral Algebras*）中译本
- 源文：`C:\Users\admin\Downloads\bd_src\chunks_v2\04-02.txt`（UTF-8，384 行，21159 字节）
- 原书页：p.281–p.287（PDF p.283–p.289，共 7 页）
- 块首：`4.1.6. Batalin-Vilkovisky algebras.`（编号段落，直接 `\srcnum`）
- 块尾：`4.1.12` 末句 "…Sym^L_R L."（已核对 p.289 页面图，下一段 4.1.13 属下一块）
- 编号段落：7 个 —— 4.1.6、4.1.7、4.1.8、4.1.9、4.1.10、4.1.11、4.1.12
- 节标题：本块位于 4.1 *The cookware*（4.1 炊具）中段，既非章首也非节首，故块首直接 `\srcnum{4.1.6.}`，不写 `\chapter`/`\section`，也不把页眉 "4.1. THE COOKWARE" 写成 `\srcnum`。

## 2. 交付

- `源码/chapters/04-02.tex`（25681 字节，137 行）
- 本报告

## 3. 自检结果

| 项目 | 结果 |
| --- | --- |
| `grep -cF '\srcnum'` | 7（与源文编号段落数一致） |
| 页标记 `% [p.NNN]` | 7 个，连续覆盖 p.281–p.287 |
| 花括号 | 590 开 / 590 闭，平衡 |
| `$` | 1046 个（偶数，无未闭合行内公式） |
| `\begin`/`\end` | 0 对（本块无独立公式环境，全部为行内公式；带编号的展示公式 (4.1.13.1) 属下一段 4.1.13，不在本块） |
| 反斜杠 | 单写，共 940 个 `\`，无 `\\` 连写 |
| 脚注 | 5 个（源文脚注 8–12，逐一对应） |
| Markdown 围栏 | 无 |
| 残留英文整句 | 无（已用 ASCII 长串扫描复核） |
| 中文字数（汉字） | 3352 |

## 4. 逐段内容

1. **4.1.6** Batalin-Vilkovisky 代数：BV operad 的生成元与关系；$d(\cdot)=\{\ \}$；BV 代数即带 1-Poisson 结构的复形且 $d(\cdot_C)=d_C\cdot_C-\cdot_C d_{C\otimes C}=\{\ \}_C$；中心化子 $\operatorname{Cent}(m)$；BV 模去关系 $\{\ \}=0$ 所得的商 operad 是 $\mathcal{C}om$；$k[t]$-平坦族与 BV 量化；滤过情形与 $\mathcal{BV}$、$\bar{\mathcal{BV}}$、$\mathcal{BV}_u$；含幺化；张量积。
2. **4.1.7** 命题：$\mathcal{BV}$、$\bar{\mathcal{BV}}$、$\mathcal{BV}_u$ 为闭模型范畴（弱等价 = 滤过拟同构，纤维化 = $\operatorname{gr}f$ 满射）；证明概要（[H] 2.2 的 (H0)(H1)、标准余纤维化、$\operatorname{gr}(f^\natural)$）；$\mathcal{H}o$ 与全子范畴；任意阿贝尔张量范畴中的版本；注（DG 伪张量范畴）。
3. **4.1.8** BV 包络代数：(a) $\bar{C}:\mathcal{L}ie\to\bar{\mathcal{BV}}$ 及其含幺版本，Chevalley 复形 $\operatorname{Sym}(L[1])$；(b) 交换滤过与 $\mathcal{L}ie_\cdot\to\mathcal{BV}_u$ 的左伴随性；(c) 中心扩张 $L^\flat$、$\flat$-扭曲 Chevalley 复形 $C(L)^\flat$、标准滤过。
4. **4.1.9** BV 扩张：$0\to R[-1]\xrightarrow{\iota}\mathcal{L}^\flat\xrightarrow{\pi}\mathcal{L}\to 0$ 及条件 (i)(ii)；范畴 $\mathcal{L}ie\mathcal{A}lg_R$、$\mathcal{L}ie\mathcal{A}lg^{BV}_R$；刚性化 BV 扩张之例；群胚 $\mathcal{P}^c(\mathcal{L})$、$\mathcal{P}^{BV}(\mathcal{L})$ 与 Baer 和、torsor；截面集合 $\mathcal{P}^c_s$、$\mathcal{P}^{BV}_s$；引理（$\omega^{BV},\omega^c$ 为 2-余循环、$\mu$ 的关系）；注 (i)(ii)(iii)（右 $\mathcal{L}$-模结构、Calabi–Yau 结构、de Rham–Chevalley 代数）。
5. **4.1.10** BV 代数胚的 BV 包络：$R_C=C_0$、$\mathcal{L}=\operatorname{gr}_1C[-1]$、$C_{BV}(R,\mathcal{L})^\flat=\operatorname{Sym}^\flat_R(\mathcal{L}[1])$；李代数态射与拟同构；光滑代数之例（$D$-模、de Rham 复形）；$\mathcal{C}_R(\mathcal{L})$-模结构（脚注 11）。
6. **4.1.11** 同伦方面：命题（两组闭模型范畴结构）；证明概要（$C(k)\times C(k)$、自由李代数 $Fr(Q)$、$C(k)_{\Theta_R}$、$\operatorname{Der}(R,R)$）；通常构造与初等/标准余纤维化、半自由、左半自由消解；注（$\chi$ 给出的标准同构）。
7. **4.1.12** 函子 $\mathcal{L}ie\mathcal{A}lg^{BV}\to\mathcal{L}ie\mathcal{A}lg\to\mathcal{C}om_u$ 等保持（余）纤维化与弱等价；全忠实嵌入与提升；$C_{BV}$ 不保持弱等价、其同伦版本 $C^L_{BV}$；左消解与 $\operatorname{gr}C^L_{BV}(R,\mathcal{L})^\flat=\operatorname{Sym}^L_R\mathcal{L}$。

## 5. 术语处理

- 首现括注 English：可缩李代数（contractible Lie algebra）、BV 量化（BV quantization）、笨滤过（stupid filtration）、闭模型范畴（closed model category）、滤过拟同构（filtered quasi-isomorphism）、纤维化（fibration）、标准余纤维化（standard cofibration）、初等余纤维化（elementary cofibration）、无环余纤维化（acyclic cofibration）、交换滤过（commutative filtration）、中心扩张（central extension）、标准滤过（standard filtration）、刚性化的（rigidified）、主齐性空间（torsor）、2-余循环（2-cocycle）、半自由（semi-free）、顶点 0-代数胚（vertex 0-algebroid）。
- `operad` 首现按术语表作 "operad（运算元）"，其后沿用 `operad`。
- 固定不译：BV、Batalin–Vilkovisky、Chevalley、Calabi–Yau、Baer、Picard、de Rham、Lie、DG、GMS2、[H]。
- 记号依原书字体：李代数胚记 $\mathcal{L}$（普通 $L$ 只用于李代数，如 4.1.8(c) 的 $L^\flat$）；operad 写普通 $BV$，滤过 BV 代数范畴写书法 $\mathcal{BV}$、$\bar{\mathcal{BV}}$、$\mathcal{BV}_u$；另用 $\mathcal{C}om_u$、$\mathcal{L}ie$、$\mathcal{L}ie\mathcal{A}lg$、$\mathcal{H}o$、$\mathcal{C}_R(\mathcal{L})$、$\mathcal{P}^c(\mathcal{L})$、$\mathcal{P}^{BV}(\mathcal{L})$。

## 6. 存疑与判读

1. **p.287 末式** $\operatorname{gr}C^L_{BV}(R,\mathcal{L})^\flat=\operatorname{Sym}^L_R\mathcal{L}$：右上标在页面图上较小，判读为斜体 $L$（与左端消解指标 $C^L_{BV}$ 一致）；若读作书法 $\mathcal{L}$ 则语义不通，故取斜体 $L$。
2. **p.284** 源文 "$\varphi:(R_1,\mathcal{L}_1)\to(R_1,\mathcal{L}_2)$" 显系排印错误：右端 $R_1$ 应为 $R_2$（紧接的 $\varphi_R:R_1\to R_2$ 可证），译文按数学含义作 $(R_2,\mathcal{L}_2)$。
3. **p.285** 源文 "For $(\mathcal{L}^\flat,s)\in\mathcal{P}^{BV}_s(\mathcal{L})$ we have a similarly defined pair $(\omega^c,\mu^c)$" 与上下文矛盾（此处应为 $c$ 情形），译文作 $(\mathcal{L}^c,s)\in\mathcal{P}^c_s(\mathcal{L})$。
4. **p.286** 源文 "Let $\mathcal{L}^{\flat\gamma}$ the translation of $\mathcal{L}^\flat$…" 缺谓语，译文按 "设 $\mathcal{L}^{\flat\gamma}$ 为 … 的平移" 处理。
5. **4.1.6** 文本层作 "L†"，页面图显示为下标 dagger，译作 $L_\dagger$。
6. 4.1.6 首句 operad 在原书为普通 $BV$，4.1.7 起范畴为书法 $\mathcal{BV}$；译文保持这一区分，未统一。

## 7. 与任务书/源文核对

- 任务书标"编号段落数 7"，与源文三节实际编号段落一致（4.1.6–4.1.12），**不存在折行把行首交叉引用或节标题误计的情况**；块内亦无页眉/节标题被计入编号段落。
- 页范围 p.281–p.287 与 chunk 的 7 个页标记一一对应；块首、块尾与任务书一致。
- 除第 6 节第 2、3 条两处排印错误按数学含义改正外，其余照录源文（含 4.1.6 "as a mere graded…" 等表述按原意译出）。

## 8. 图表

本块无图、无表、无编号展示公式。

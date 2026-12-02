# 校订报告 00-02（导言，p.8–10）

- 底本：Beilinson–Drinfeld, *Chiral Algebras*, AMS Colloquium Publications 51, 2004
- 范围：原书 p.8–10（PDF p.010–p012）；源文 `bd_src/chunks_v2/00-02.txt`
- 译稿：`源码/chapters/00-02.tex`（44 行；`\bdhead{0.14.}` 起，0.20 止）
- 对照材料：`bd_src/pages/p010.png`–`p012.png`；`工程文件/术语表.tsv`；`工程文件/STYLE_GUIDE.md`；邻块 `源码/chapters/00-01.tex`（0.11 用语核对）

## 结论

**已修 2 处（P1 2 处；其中 P1-2 同句附带 1 处 P2 级补译），遗留 0 处。** 逐段、逐式对照页面图：7 个编号段落（0.14–0.20）全部对应，本块无无编号小节；行内公式逐条核对（0.14 的 $\mathcal{G}r$ 系列、0.15 的 $A^{as}_x$、0.18 的 $H^{ch}_0$、0.20 的 $\mathcal{M}^{\circ}$/$\mathit{Sets}$/$\Theta_X$/$D_X$ 等）；交叉引用 0.8、0.11、0.12、0.13、1.4、2.9、3.1.16、3.3.14、3.4.17、3.6.4、[FBZ] 18.3.3、[HL2]、[BD]、[Be] 与原书一致；6 个脚注（原书 5–10）与原文对应。未发现漏段、正负号、编号、术语类 P1 错误。

## P1 修改清单（2 处）

### P1-1　原书 p.8（PDF p.010）　0.14：Ran 空间记号应为花体 $\mathcal{R}(X)$（5 个出现位置）

- 原文：`we have to define a factorization algebra $A^\ell_{\mathcal{R}(X)}$. We have a $\mathcal{D}$-ind-scheme $\mathcal{G}r_{\mathcal{R}(X)}$ over $\mathcal{R}(X)$`；`The factorization property for $A^\ell_{\mathcal{R}(X)}$ follows from the similar property of $\mathcal{G}r_{\mathcal{R}(X)}$ itself`
- 原译（行 6）：`$A^\ell_{R(X)}$`（×2）、`$R(X)$`（×1）、`$\mathcal{G}r_{R(X)}$`（×2），均为正体/斜体 R
- 改后（行 6）：`$A^\ell_{\mathcal{R}(X)}$`（×2）、`$\mathcal{R}(X)$`（×1）、`$\mathcal{G}r_{\mathcal{R}(X)}$`（×2）
- 依据：`p010.png` 放大（crop_R.png、crop_R2.png）显示下标/变量为花体 ℛ，与 0.11（00-01 行 132/134/138 的 `\cA^\ell_{\mathcal{R}(X)}`、`\mathcal{R}(X)`）同一字形；源文转写层写作 `R(X)` 不区分字形。5 处一并改，未动 `\bdhead` 编号体系、未加 `\label/\ref`。

### P1-2　原书 p.9（PDF p.011）　0.15：`The equivalence means` 误作“等变性意味着”

- 原文：`The equivalence means that such an object yields a chiral algebra on any non-coordinate formal disc on the curve, and, in fact, by patching, on any curve (see [FBZ] 18.3.3 and [HL2]).`
- 原译（行 16）：`等变性意味着这样的对象在任意非坐标形式圆盘上给出一个手征代数，并且事实上通过粘接，在任意曲线上给出一个手征代数`
- 改后（行 16）：`这种等价性意味着，这样的对象在曲线上的任意非坐标形式圆盘上给出一个手征代数，并且事实上通过粘接，在任意曲线上给出一个手征代数`
- 依据：原文主语是 “The equivalence”，指上一句“坐标圆盘上的手征代数 = 拟共形顶点代数”的等价，不是 “equivariance”；“等变性”把句子的数学理由说反了。同句补回原文 `on the curve`（“曲线上的”）并加逗号，属随句的 P2 级准确性修正。

## P2 记录（未改）

1. `\mathrm{Aff}`（行 14、16 两处）与原书斜体 $Aff$ 字形不同；数学对象一致、术语统一，不改。
2. 正文俄词译作 `задопасовый волъ`（行 24），页面图在 “-пас-” 与 “-лас-” 间字形略糊，源转写层作 `zadopasomy$i`（支持 -пас-），保留原译。
3. 行 42 “……感谢他的妻子和孩子们\footnote{…} 感谢他们能够忍受草稿的一次次重写。”两个“感谢”因脚注插入而稍重复，可加逗号；不涉数学，未改。
4. 行 24 原文 `might resemble though ... features` 语法略怪（疑为 those 之误），译文“也许让人觉得与……颇为相似”已按语义处理，不改。

## 遗留疑点

无 P1 遗留。

## 覆盖率

- 编号段落：**7/7**（0.14、0.15、0.16、0.17、0.18、0.19、0.20）。
- 无编号小节：**0/0**（本块无 Lemma/Proof/Remark/Example/Theorem）。
- 页标记：**3/3**（`% [p.8]`、`% [p.9]`、`% [p.10]`，与原书分页一致）。
- 脚注：**6/6**（原书 5、6、7、8、9、10；8/9/10 为俄文原文 + 中文，编号接续 00-01 的 1–4）。
- 公式：本块无带号公式；行内公式逐条对照页面图核对。
- 交叉引用：15 处（0.8、0.11×2、0.12、0.13、1.4、2.9、3.1.16、3.3.14、3.4.17、3.6.4、[FBZ] 18.3.3、[HL2]、[BD]、[Be]）全部一致。

## 核对记录

- 0.11 交叉核对：00-01 行 134 “$\cA^\ell$ 上的因子化代数结构等同于 $A$ 上的手征代数结构”——0.14 “正如 0.11 中那样……因子化代数 $A^\ell_{\mathcal{R}(X)}$” 指代正确；0.11 的 $\cA$（花体）与 0.14 的斜体 $A$ 均为原书字体，译文照原文，未强改统一。
- 0.18 几何 Langlands 段：geometric automorphic forms / oper construction at the critical level / twisted chiral Hecke algebras / de Rham $G^\vee$-local systems / spectral decomposition / negative integral level / lattice Heisenberg algebras 逐词核对，译文准确；$H^{ch}_0$ 的下标 0 经 p012 放大确认，原译正确。
- 公式字形：$\mathcal{G}r_x$、$\mathcal{G}r_X$、$\mathcal{G}r_{[S]}$、$\mathcal{G}r_{X^n}$、$\mathcal{G}r_{[S\cup T]}$、$A^\ell_x$、$A^\ell_X$、$A^\ell_{[S]}$、$A^{as}_x$、$H^{ch}_0$、$\mathcal{M}^{\circ}$、$\mathit{Sets}$、$\Theta_X$、$D_X$、$\operatorname{Aut}\mathbb{C}[[t]]$、$\operatorname{Spec}\mathbb{C}[[t]]$ 均与页面图一致。
- 编译：`源码/_check0002/check.tex`（`\input{../preamble}` + 00-01 + 00-02）xelatex 三遍 exit 0，8 页；`Missing character` = 0；无 Overfull/Underfull；仅模板既有 hyperref 空锚点警告。渲染 p.6/p.7 目视：0.14 的 $\mathcal{R}(X)$（花体）与 0.15 改句均正常，无溢出。
- 未改而核可：`\mathrm{Aff}` 斜体差异；脚注 8/9/10 俄文照录（Times New Roman 局部包裹）；0.19 人名按原书拼写（Lepowski、Wiennfield、O'Sean）。

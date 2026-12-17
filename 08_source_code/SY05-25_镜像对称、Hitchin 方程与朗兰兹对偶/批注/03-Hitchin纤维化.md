# §3 Hitchin 纤维化（含 §3.1，10 条）

第 3 节是全文的枢纽。它做两件事：先把 $\mathcal{M}_H\to B$ 看成 $I$ 侧的特征多项式映射（复可积系统），再把它看成 $A$-模型所用的 $\omega_K$ 下的特殊拉格朗日纤维化（SYZ 图像）。同一张映射图因此同时是代数几何的纤维化与辛几何的纤维化；把对偶侧的纤维取为对偶阿贝尔簇，就得到 $G$ 与 ${}^LG$ 的 Hitchin 纤维化共用底 $B$ 的图景，从而回答 §2 的镜像问句。节末 §3.1 的“几点提示”则划清这个二维镜像例子与通常几何 Langlands 表述之间的三类距离：D-模、Hecke 算子、叠。

---

### 批注 3.1｜Hitchin 映射：忘掉 $E$ 与 $\varphi$ 的大部分，只记特征多项式

> **原文**：“We will have to use the Hitchin fibration. This is the map, holomorphic in complex structure $I$, that takes a Higgs bundle $(E,\varphi)$ to the characteristic polynomial of $\varphi$. For example, for $G=SU(2)$, $(E,\varphi)$ is mapped simply to the quadratic differential $\det\varphi$.”（§3，pp.3–4）
> **中译**：“我们将用到 Hitchin 纤维化。这是在复结构 $I$ 下全纯的映射：它把 Higgs 丛 $(E,\varphi)$ 送到 $\varphi$ 的特征多项式。例如当 $G=\mathrm{SU}(2)$ 时，$(E,\varphi)$ 被送到二次微分 $\det\varphi$。”（§3）
> **定位**：pp.3–4；`HitchinFinal.tex` 第 301–306 行；译文 `sec3.tex` 第 7 行；形式 (3.1) 在原文中未编号。

**〔段落功能〕** 这是 §3 的主工具的定义。映射在复结构 $I$ 下取 Higgs 丛 $(E,\varphi)$，送到 $\varphi$ 的特征多项式；目标是由这些系数构成的 Hitchin 底（SU(2) 时是 $B=H^0(C,K^2)$，一般 $G$ 有自然的类比）。它的作用是把 $2\dim$ 维的模空间压到 $\dim$ 维的仿射底上：底记录规范不变量（特征多项式的系数），纤维记录其余信息（$E$ 与 $\varphi$ 中不被特征多项式决定的部分）。

**〔论证与强度〕** 映射良定义是因为特征多项式在规范变换下不变、不依赖 $E$ 的局部平凡化；在 $I$ 下全纯是因为 $\varphi$ 的矩阵元全纯且系数由多项式给出。SU(2) 情形因 $\mathrm{ad}\,E$ 无迹，特征多项式只有 $\det\varphi$ 一项，它落在 $H^0(C,K^2)$。原文写“对任何 $G$ 有自然的类比”，即取 $\varphi$ 在各基本不变多项式下的像；细节见译注 3.1、3.2。**注意字母**：这里的 $B$ 是 Hitchin 纤维化的底（原排作粗花体），不是 B-模型；译文两者都排成 $B$，读时须靠上下文区分，本卷凡称“底 $B$”皆指此。

**〔呼应／误读〕** 误读之一是以为 $\pi$ 在 $J$ 下也全纯：原文明确说在复结构 $I$ 下全纯；$J$ 下 $\mathcal{M}_H$ 是平坦丛空间，特征多项式并非那个复结构的全纯函数。误读之二是以为纤维只由“$\varphi$ 的特征值”给出而忘了 $E$：$\pi$ 只记特征多项式，故纤维包含多种 $E$ 与 $\varphi$；一般纤维是阿贝尔簇/torsor（批注 3.2）。到 §3.1 末 $B$ 与两个 Hitchin 系统的关系成为对偶的核心：$G$ 与 ${}^LG$ 的底自然同一（批注 3.5）。

**延伸阅读**：译注 3.1、3.2；Hitchin (1987b)；批注 3.2、3.5。

---

### 批注 3.2｜全纯侧：一般纤维是对偶环面，整体是完全可积系统

> **原文**：“From the standpoint of complex structure $I$, the generic fiber of the map $\pi:\mathcal{M}_H\to B$ is a complex abelian variety (or to be slightly more precise, in general a torsor for one). The fibers are Lagrangian from the standpoint of the holomorphic symplectic form $\Omega_I$. Such a fibration by complex Lagrangian tori turns $\mathcal{M}_H$ into a completely integrable Hamiltonian system in the complex sense [Hitchin 1987b].”（§3，p.4）
> **中译**：“从复结构 $I$ 的角度看，映射 $\pi:\mathcal{M}_H\to B$ 的一般纤维是复阿贝尔簇（说得稍准确些，一般地是某个阿贝尔簇上的 torsor）。从全纯辛形式 $\Omega_{I}$ 的角度看，这些纤维是拉格朗日的。这样一种以复拉格朗日环面为纤维的纤维化，使 $\mathcal{M}_H$ 成为一个复意义下的完全可积 Hamilton 系统，见 Hitchin (1987b)。”（§3）
> **定位**：p.4；`HitchinFinal.tex` 第 308–314 行；译文 `sec3.tex` 第 7 行。

**〔段落功能〕** 这段从 $I$ 侧说明 Hitchin 纤维化的几何：一般纤维是复阿贝尔簇（更精确地是某个阿贝尔簇的 torsor），关于全纯辛形式 $\Omega_I$ 是拉格朗日的，所以 $\pi$ 是一个复意义下的完全可积 Hamilton 系统。它给下一段提供了“纤维是环面”这一事实，下一段才能把它改读成 $A$-模型里的特殊拉格朗日环面。

**〔论证与强度〕** 三个限定不能省：`generic fiber`（一般纤维，避开判别式上的奇异纤维）；`or to be slightly more precise … a torsor`（没有典范原点，故只能说是某个阿贝尔簇的 torsor，“是阿贝尔簇”是粗略说法）；`in the complex sense`（复可积系统，不是实辛流形上的实 Hamilton 系统；尽管两者共享“拉格朗日纤维”的结构）。结论归属 Hitchin (1987b)。至于纤维为什么是阿贝尔簇、torsor 的具体构造（谱曲线/Prym 等），原文不展开，译注 3.3 给了 SU(2) 的提示；本文只需“环面/对偶环面”的图像。

**〔呼应／误读〕** 误读之一：把“一般纤维”推广到所有纤维；在分支点/奇异纤维上不一定是光滑环面，而 §6 恰恰指出 $\mathcal{M}_H$ 的奇点（以及 sigma 模型失效）与这些退化纤维有关。误读之二：以为“完全可积”给出了 $\mathcal{M}_H\cong B\times T$ 的全局乘积或典范原点；一般只有 torsor 与单值性，复结构的形变正是使问题困难之处。下一段不从 $I$ 侧加新结构，只是**换眼看同一映射**；这就是为什么“另一视角”是可能的：$\Omega_I=\omega_J+i\omega_K$ 使纤维对复辛形式拉格朗日，从而也对实部/虚部中的 $\omega_K$ 拉格朗日。

**延伸阅读**：译注 3.2、3.3；Hitchin (1987b)；批注 3.3、6.4。

---

### 批注 3.3｜视角转换的枢纽：同一 Hitchin 纤维化也是特殊拉格朗日纤维化

> **原文**：“There is, however, another way to look at the Hitchin fibration, as first described in [Hausel–Thaddeus 2002]. Let us go back to the $A$-model defined with the real symplectic structure $\omega$. Since the fibers of $\pi:\mathcal{M}_H\to B$ are Lagrangian for $\Omega_I=\omega_J+i\omega_K$, they are in particular Lagrangian for $\omega=\omega_K$. Moreover, being holomorphic in complex structure $I$, these fibers are actually area-minimizing in their homology class … So the Hitchin fibration, from the standpoint of the $A$-model, is actually a fibration of $\mathcal{M}_H$ by special Lagrangian tori.”（§3，p.4）
> **中译**：“不过，对 Hitchin 纤维化还有另一种看法，最早由 Hausel 与 Thaddeus (2002) 描述。让我们回到以实辛结构 $\omega$ 定义的 $A$-模型。既然 $\pi:\mathcal{M}_H\to B$ 的纤维关于 $\Omega_{I}=\omega_{J}+i\omega_{K}$ 是拉格朗日的，它们特别地关于 $\omega=\omega_{K}$ 也是拉格朗日的。而且，这些纤维关于复结构 $I$ 是全纯的，因此实际上在同调类中是面积最小的——这里面积用 $\mathcal{M}_H$ 上的超凯勒度量计算。于是，从 $A$-模型的角度看，Hitchin 纤维化实际上是 $\mathcal{M}_H$ 的一个特殊拉格朗日环面纤维化。”（§3）
> **定位**：p.4；`HitchinFinal.tex` 第 316–326 行；译文 `sec3.tex` 第 9 行。

**〔段落功能〕** 这是 §3 的枢纽段，也是全文从“代数几何纤维化”切换到“SYZ 纤维化”的开关。同一映射、同一纤维，从 $I$ 侧看是特征多项式的复可积系统；从 $A$-模型（实辛形式 $\omega=\omega_K$）一侧看，由于纤维对 $\Omega_I$ 拉格朗日且复全纯，它们是特殊拉格朗日环面。原文把“另一视角”的首创归于 Hausel–Thaddeus。没有这一步，Hitchin 纤维化只是可积系统；有了这一步，它才是镜像对称的 SYZ 数据。

**〔论证与强度〕** 逻辑分两步：① $\Omega_I=\omega_J+i\omega_K$ 拉格朗日 ⇒ 对实、虚部都拉格朗日，特别对 $\omega_K=\omega$；② 纤维是 $I$-全纯子流形，故在超凯勒度量下达到同调类中面积最小（按：这是 Kähler 几何中全纯子流形经 Wirtinger 型校准极小的标准事实），因此不只是拉格朗日，而是**特殊**拉格朗日。这里所说的“纤维”应理解为一般光滑纤维（环面），奇异纤维的极小性/光滑性需另外处理；原文的句式是概括性的。又：$\omega=\operatorname{Im}\Omega=\omega_K$ 的等同来自 [批注 2.8](02-镜像对称与Hitchin方程.md)，此处只是调用。译注 3.4 有特殊拉格朗日定义与 Wirtinger 定理的细节；本批注只强调它在论证中的位置。

**〔呼应／误读〕** 误读之一：以为这是为 Hitchin 纤维化找到了一个**新的**辛结构或新的纤维化；其实纤维与映射都没变，变的是把它放在哪个模型（$A$-模型）里看。误读之二：把“特殊拉格朗日”与“全纯”混同：全纯是相对于 $I$，特殊拉格朗日是相对于实辛形式 $\omega_K$ 与超凯勒度量，二者由超凯勒恒等式联系而非同义。误读之三：把“面积最小”当成证明“镜像对称成立”；它只说明纤维有 SYZ 所需的特殊拉格朗日性质，镜像的 T-对偶机制仍是下一段所说的 `is believed`。

**延伸阅读**：译注 3.4、3.2；批注 2.8、3.4；Strominger–Yau–Zaslow (1996)。

---

### 批注 3.4｜“is believed”：SYZ 是信念，本文显式做到的是特殊拉格朗日纤维化

> **原文**：“Mirror symmetry is believed to arise from $T$-duality on the fibers of a special Lagrangian fibration, see [SYZ]. Generally, it is very difficult to explicitly exhibit a non-trivial special Lagrangian fibration. The present example is one of the few instances in which this can actually be done, with the aid of the hyper-Kähler structure of $\mathcal{M}_H$ and its integrable nature.”（§3，p.4）
> **中译**：“人们相信，镜像对称来自特殊拉格朗日纤维化在纤维方向上的 T-对偶，见 Strominger 等 (1996)。一般而言，要显式地给出一个非平凡的特殊拉格朗日纤维化是极其困难的。目前的例子是极少数确实做得到的例子之一，靠的是 $\mathcal{M}_H$ 的超凯勒结构及其可积性质。”（§3）
> **定位**：p.4；`HitchinFinal.tex` 第 328–338 行；译文 `sec3.tex` 第 11 行。

**〔段落功能〕** 这段引入 SYZ 机制，并说明 Hitchin 系统为何是稀有例子：通常显式构造非平凡的特殊拉格朗日纤维化极难，难点在于奇点结构；Hitchin 纤维化的纤维在另一个复结构（$I$）下全纯，于是可以用 Higgs 丛的代数几何来控制——这是“超凯勒语境使一切容易把握得多”的意思。它同时为下一段“构造对偶纤维化”的任务作铺垫。

**〔论证与强度〕** **语气是本节最重要的阅读点**：`Mirror symmetry is believed to arise from T-duality …` 是物理信念/机制假设，不是这里被证明的定理；`see [SYZ]` 指向猜想性文献。本文“actually be done”的宾语是“显式给出一个非平凡的特殊拉格朗日纤维化”，不是“证明镜像对称”或“证明 SYZ”。作者随后会在 §3 后半把这套几何与 KW 的四维拓扑场论联系起来（批注 3.7），并说镜像对称不依赖复结构的选择；那也仍是引用 KW 的结果，不能倒填成对 SYZ 的证明。译注 3.5 可帮助理解纤维 T-对偶的内容；其末句关于对偶阿贝尔簇的措辞有可议之处，见[批注者报告](07-全集批注.md)。

**〔呼应／误读〕** 误读：“既然 is believed 只是信念，那这一段对后文没有论证作用”。恰恰相反：本文的路线是接受 SYZ/T-对偶的物理框架，然后利用超凯勒几何把这个框架所需的特殊拉格朗日纤维化显式化，并把对偶纤维化认成 ${}^LG$ 的 Hitchin 纤维化（批注 3.5）；这是一条有内容的构造，只是在“为什么 T-对偶给出镜像”这一点上依赖信念。另一误读是“奇点困难已经解决”：原文只说超凯勒使它可把握，§6 还会指出 $\mathcal{M}_H$ 的奇点比轨形奇点更坏、二维 sigma 模型失效。译注 3.4 的极小性说明与译注 3.5 的 SYZ 概述可配读。

**延伸阅读**：译注 3.4、3.5；Strominger–Yau–Zaslow (1996)；批注 3.5、3.7、6.4。

---

### 批注 3.5｜对偶纤维化就是对偶群的 Hitchin 纤维化：Hausel–Thaddeus 的结果

> **原文**：“In the present context, there is a very beautiful description of the dual fibration: it is, as first shown in [Hausel–Thaddeus 2002], simply the Hitchin fibration of the dual group. … It turns out that the bases of the Hitchin fibrations for $G$ and ${}^LG$ can be identified in a natural way. … In complex structure $I$, the fibers over a generic point $b\in B$ are, roughly speaking, dual abelian varieties (more precisely, they are torsors for dual abelian varieties).”（§3，p.4）
> **中译**：“在目前的语境中，对偶纤维化有一个非常漂亮的描述：正如 Hausel 与 Thaddeus (2002) 首先证明的，它恰好就是对偶群的 Hitchin 纤维化。……结果，$G$ 与 ${}^LG$ 的 Hitchin 纤维化的底可以自然地等同。……在复结构 $I$ 下，一般点 $b\in B$ 上的纤维粗略地说是对偶阿贝尔簇（更准确地说，是对偶阿贝尔簇上的 torsor）。”（§3）
> **定位**：p.4；`HitchinFinal.tex` 第 347–364 行；译文 `sec3.tex` 第 15、30 行。

**〔段落功能〕** 这一步把前一节的 SYZ 要求真正兑现：若镜像由纤维 T-对偶给出，那么镜像侧应有一个特殊拉格朗日纤维化，其纤维逐点对偶。原文说这个对偶纤维化恰好是对偶群 ${}^LG$ 的 Hitchin 纤维化；并且 $G$ 与 ${}^LG$ 的 Hitchin 底可自然同一，于是两个模空间都是同一个底 $B$ 上的纤维化（原文用两棵箭头汇入 $B$ 的图表示），一般纤维互为对偶阿贝尔簇（torsor）。这就是“Hitchin 系统镜像”的具体内容。

**〔论证与强度〕** 三点保留：第一，这是 Hausel–Thaddeus “first shown”的结果，本文只引用；第二，`bases … can be identified in a natural way` 依赖 $G$ 与 ${}^LG$ 有相同的外尔群/不变多项式结构（根与余根互换不改变不变多项式），但原文不证；第三，纤维 `roughly speaking, dual abelian varieties … more precisely torsors for dual abelian varieties` 提醒没有典范原点。所谓“同一底”不是两个模空间相同：$\mathcal{M}_H(G,C)$ 与 $\mathcal{M}_H({}^LG,C)$ 通常不同构，纤维才是对偶的。译注 3.5 末尾说对偶阿贝尔簇是“Pontryagin 对偶 $\operatorname{Hom}(A,\mathbb R/\mathbb Z)$ 的复化”，措辞不确：Pontryagin 对偶是实环面，其复化非紧；对偶阿贝尔簇是与 $A$ 同实环面、配以对偶复结构的复环面。此处只作报告。

**〔呼应／误读〕** 误读之一：“$G$ 与 ${}^LG$ 的 Hitchin 纤维化共用底，所以两者的模空间一样”——底同而纤维对偶是全部要点。误读之二：把“对偶阿贝尔簇”当成“每个环面自对偶”；SU(N) 对 PSU(N) 正是非平凡对偶的典型。误读之三：把 torsor 忽略后当作有原点，进而以为可逐点平方/取其零截面；一般没有典范原点，这正是镜像对应中需要小心的地方。此段与 §2 开头对偶群的例子（批注 2.1）呼应；下一段用这一图景回答 §2 的基本问句。

**延伸阅读**：译注 3.3、3.5；Hausel–Thaddeus (2002)；批注 2.1、3.6。

---

### 批注 3.6｜同一幅图怎样回到 §2 的问句：$J$ 侧的 B 与 $\omega_K$ 侧的 A

> **原文**：“Alternatively, the fibers are special Lagrangian submanifolds in the symplectic structure $\omega=\omega_K$. From this second point of view, the same picture leads to a mirror symmetry between the $B$-model of $\mathcal{M}_H({}^LG,C)$ in complex structure $J$ and the $A$-model of $\mathcal{M}_H(G,C)$ with symplectic structure $\omega_K$.”（§3，p.4）
> **中译**：“换一个角度，这些纤维是辛结构 $\omega=\omega_{K}$ 下的特殊拉格朗日子流形。从后一角度看，同一幅图给出的是 $\mathcal{M}_H({}^LG,C)$ 在复结构 $J$ 下的 B-模型与 $\mathcal{M}_H(G,C)$ 以辛结构 $\omega_{K}$ 的 A-模型之间的镜像对称。”（§3）
> **定位**：p.4；`HitchinFinal.tex` 第 367–371 行；译文 `sec3.tex` 第 30 行。

**〔段落功能〕** 这是 §3 对 §2 基本问句的正式回应。前一段的图是“两个 Hitchin 纤维化共用底 $B$”；本段把它的读法说定：同一张图（两个 Hitchin 纤维化）给出的是 **$\mathcal{M}_H({}^LG,C)$ 在复结构 $J$ 下的 B-模型** 与 **$\mathcal{M}_H(G,C)$ 配辛结构 $\omega_K$ 的 A-模型** 之间的镜像对称。于是可以用 §2 末的字典把它翻回 $\mathcal{Y}$ 的语言。

**〔论证与强度〕** 这里最容易缠绕的是“$I$”与“$J$”的角色，须分层理清：Hitchin 纤维化 $\pi$ 本身是在 $I$ 下全纯的，纤维在 $I$ 下全纯；但做 SYZ/T-对偶并谈总空间的 A-模型时，$G$ 侧用的是超凯勒实辛形式 $\omega_K=\omega=\operatorname{Im}\Omega$；而对偶侧的总空间 B-模型取的是复结构 $J$（不是 $I$）。翻译：由批注 2.8，$(\mathcal{M}_H({}^LG,C),J)$ 就是 $(\mathcal{Y}({}^LG,C),\text{自然的复结构})$，$(\mathcal{M}_H(G,C),\omega_K)$ 的 A-模型就是 §1 在 $\mathcal{Y}(G,C)$ 上用 $\omega=\operatorname{Im}\Omega$ 的 A-模型。故本段与 §2.3 的问句一致。原文说“leads to a mirror symmetry”是在 SYZ 物理框架内；其严格地位仍受批注 3.4 的 `is believed` 限定。

**〔呼应／误读〕** 误读之一：把 B-模型取在 $I$ 下（那是 Higgs 丛/代数几何的一侧，不是这里作为镜像对的 B-模型）；或把 A-模型的辛形式取成别的分量（如 $\omega_I$）。误读之二：以为“对偶群的 Hitchin 纤维化”意味着对偶侧的 B-模型也在 $I$ 下；不，对偶纤维化用 $I$ 描述，但最终镜像陈述用的是对偶空间在 $J$ 下的 B-模型。误读之三：忘记 $\mathcal{M}_H$ 的两种复结构只是同一个光滑空间的两种呈现，而把 $\mathcal{M}_H({}^LG)\xrightarrow{B}\mathcal{M}_H(G)$ 看成两个 $I$-复流形的镜像；实际是 $J$ 对 $\omega_K$。此段是全文从 §2 过渡到 §3 的落点，也是 §6 四维解释之前二维论证的最高点。

**延伸阅读**：批注 2.3、2.7、2.8、3.3；译注 2.5、2.7、3.4。

---

### 批注 3.7｜工具依赖 $C$ 的复结构，结论不依赖：KW 的四维证明

> **原文**：“Those structures depend on the choice of a complex structure on $C$, but in fact, the resulting mirror symmetry does not really depend on this choice. This was shown in [Kapustin–Witten 2007] in the process of deriving this example of mirror symmetry from a four-dimensional topological field theory. The topological field theory in question is obtained by twisting of $\mathcal{N}=4$ super Yang-Mills theory.”（§3，p.5）
> **中译**：“这些结构依赖于 $C$ 上复结构的选择，但事实上所得的镜像对称并不真正依赖这一选择。这一点是在 Kapustin 与 Witten (2007) 中、在从四维拓扑场论导出这一镜像对称例子的过程中被证明的。这里所说的拓扑场论，由 $\mathcal{N}=4$ 超 Yang–Mills 理论经扭转得到。”（§3）
> **定位**：p.5；`HitchinFinal.tex` 第 373–381 行；译文 `sec3.tex` 第 32 行。

**〔段落功能〕** 在给出二维几何的镜像图景之后，作者立即补上“这个结论是否依赖我们为使用 Hitchin 方程而选的复结构”的元论证：超凯勒结构、Hitchin 纤维化等工具都依赖 $C$ 的复结构，但所得的镜像对称并不真正依赖；这一点是在 Kapustin–Witten 从四维拓扑场论导出该例子的过程中证明的，而该拓扑场论来自 $\mathcal{N}=4$ 超 Yang–Mills 的扭转。它既收束 §2–§3 的“复结构只是工具”主题，又为 §6 把四维立为更基本的出发点作铺垫。

**〔论证与强度〕** `does not really depend` 是原文的说法，不是“已给出与复结构无关的典范构造”；严格内容依赖 KW 的证明，本文只报告。`This was shown in … in the process of deriving …` 说明证明不是另一个二维 SYZ 计算，而是来自四维拓扑场论；该拓扑场论由扭曲 $\mathcal{N}=4$ SYM 得到。注意此处尚未证明“唯一性”或“所有复结构的镜像都典范等同”，只是不依赖。译注 3.6 与原文将“工具 vs 结论”对照；批注者补：工具包括所选复结构上的 $I$、Higgs 丛、Hitchin 纤维化等；依赖 $C$ 拓扑的 $J$、$\Omega_J$ 与 $\omega_K$ 则是例外（批注 2.8）。

**〔呼应／误读〕** 误读：把“does not really depend on complex structure”读成“证明中不需要复结构”，或读成“$\mathcal{M}_H$ 的超凯勒结构本身只依赖拓扑”。两句话恰恰分开：工具依赖，结论不依赖；证明借助 4d 拓扑场论。与 §5 的 `we expect`（映射类群）呼应：那里把“只依赖定向二维流形”换成对映射类群的交换性期待（批注 5.9）；与 §6 的 4d 扭转理论首尾相接（批注 6.2、6.12）。另外，`This was shown` 是转述他人结果，不应当作本文的自证。

**延伸阅读**：译注 3.6；批注 2.8、5.9、6.2；Kapustin–Witten (2007)。

---

### 批注 3.8｜§3.1 提示之一：从 A-膜到 D-模需要“特殊的 A-膜”

> **原文**：“One key point is that in the usual formulation, the dual of a $B$-brane on $\mathcal{M}_H({}^LG,C)$ is supposed to be not an $A$-brane on $\mathcal{M}_H(G,C)$ – which is what we most naturally get from the above construction – but a sheaf of $\mathcal{D}$-modules on $\mathcal{M}(G,C)$, the moduli space of $G$-bundles over $C$ … This relation is possible because, as explained in Hitchin (1987a), $\mathcal{M}_H(G,C)$ contains $T^*\mathcal{M}^{st}(G,C)$ as a Zariski open set.”（§3.1，p.5）
> **中译**：“一个要点是：在通常的表述中，$\mathcal{M}_H({}^LG,C)$ 上一个 B-膜的对偶，应当不是 $\mathcal{M}_H(G,C)$ 上的 A-膜——而那恰恰是我们从上述构造中最自然地得到的东西——而是 $\mathcal{M}(G,C)$（$C$ 上 $G$-丛的模空间）上的 D-模层……这种联系之所以可能，是因为如 Hitchin (1987a) 所述，$\mathcal{M}_H(G,C)$ 以 $T^{*}\mathcal{M}_{\mathrm{st}}(G,C)$ 作为一个 Zariski 开集；这里 $\mathcal{M}_{\mathrm{st}}(G,C)$ 是 $\mathcal{M}(G,C)$ 中参数化严格稳定丛的子空间。”（§3.1）
> **定位**：p.5；`HitchinFinal.tex` 第 391–404 行；译文 `sec3.tex` 第 38 行。

**〔段落功能〕** §3.1 开头承认从上面的镜像构造到通常的几何 Langlands 还有障碍，只给“几点提示”。第一点就是范畴错位：上面的构造最自然给出 $\mathcal{M}_H({}^LG,C)$ 的 B-膜对偶于 $\mathcal{M}_H(G,C)$ 的 A-膜；而通常几何 Langlands 的（自守）一侧是 $C$ 上 $G$-丛模空间 $\mathcal{M}(G,C)$ 上的 D-模。原文说明 KW §11 用 $\mathcal{M}_H(G,C)$ 上一个与微分算子密切相关的“特殊 A-膜”连接二者，并要求 $\mathcal{M}_H(G,C)\supset T^*\mathcal{M}^{st}(G,C)$ 是 Zariski 开集（Hitchin 1987a）。

**〔论证与强度〕** `is supposed to be`（应当是）、`The link … is explained in [KW]`——这是转述 KW 的对应，不是本文证明。按：$T^*\mathcal{M}^{st}$ 作为开集提示了“Higgs 丛 = 稳定丛余切方向的量子化”的直觉：D-模是微分算子代数上的模，而余切丛的纤维化/共形（conormal）A-膜的自同态代数对应微分算子；这里只给出线索，精确构造在 KW §11。原文括注还给出“D-模层”的工作定义（微分算子层 $\mathcal D$ 上的模层）。注意此处 $\mathcal{M}(G,C)$ 还是半稳定丛的模空间，下一批注（及 §6.1）才会指出 Hecke 算子迫使改用所有丛的叠。

**〔呼应／误读〕** 误读之一是以为“镜像是 B-膜与 D-模的等价”是本文的定理；实际上本文先把镜像说成 B-膜↔A-膜，而 D-模是通常几何 Langlands 的右侧，二者的联系由特殊 A-膜给出，细节在 KW §11。误读之二是把 $T^*\mathcal M^{st}$ 看作整个 $\mathcal M_H$：它只是 Zariski 开集；其补集（不稳定/非严格稳定方向）正是 Hecke 与奇点问题进入的地方。与 §6 的 $\mathrm{Bun}_G$、Hecke 算子相衔接；与 §1 的 GIT 注（原注 1）同属“模空间的光滑开集不是全部”的伏笔。

**延伸阅读**：译注 3.7；Kapustin–Witten (2007) §11；Hitchin (1987a)；批注 3.9、6.7。

---

### 批注 3.9｜§3.1 提示之二：Hecke 算子是从二维镜像走向四维的缺口

> **原文**：“A central role in the usual formulation is played by the geometric Hecke operators … They have a natural role in the present story, but this is one place that one misses something if one attempts to express this subject just in terms of two-dimensional sigma models and mirror symmetry. This particular instance of mirror symmetry actually originates from a duality in an underlying four-dimensional gauge theory.”（§3.1，p.5）
> **中译**：“在通常的表述中，几何 Hecke 算子起着核心作用……它们在这一图景中有其自然的位置，但正是在这里，若只试图用二维 $\sigma$ 模型与镜像对称来表达这一主题，就会漏掉一些东西。这一特定的镜像对称例子实际上源自一个底层四维规范场论中的对偶。”（§3.1）
> **定位**：p.5；`HitchinFinal.tex` 第 406–421 行；译文 `sec3.tex` 第 40 行。

**〔段落功能〕** 第二个“要点”：通常表述的核心是几何 Hecke 算子，它作用在 $C$ 上全纯 $G$-丛（从而 D-模）上；在此图景中它有其自然位置，但只靠二维 sigma 模型与镜像对称会漏掉东西。原文随即给出替代来源：这个镜像例子源自底层四维规范场论中的对偶；一旦理解，Wilson 与 't Hooft 线算子的基本事实就导出 Hecke 特征层的通常陈述（KW §§9–10）；几何 Hecke 算子在此语境中自然由三维规范场论的 Bogo­molny 方程重新解释（如 Atiyah–Hitchin 1988 所研究）。

**〔论证与强度〕** `this is one place that one misses something` 是作者明确承认二维描述的不完备处——不是 sigma 模型算错，而是 Hecke 算子的起源/作用在纯二维镜像语言里不显。`Once this is understood … lead to … as explained in sections 9 and 10 of [KW]` 把结果归属于 KW；Bogomolny 方程的重新解释是物理图景，本文只说“naturally reinterpreted”。注意译文中“Hecke 特征层”对应原文 `Hecke eigensheaves`，是通常几何 Langlands 的核心对象；原文没有在此定义它。对我们的阅读而言，此段的功能主要是**引出 §6**：为什么四维是必需的，而不是仅仅为了美感。

**〔呼应／误读〕** 误读：把 Hecke 算子当成“Hitchin 纤维化对偶”的一个技术细节；原文把它作为二维镜像框架的缺口，是与 §6 四维来源相扣的主要动机之一。另一面，后面 §6.1 会说 Hecke 算子必须允许不稳定丛才能定义，因而需要叠；此处先点出 Hecke 是核心，二者是同一问题的两层：先在四维中看它的线算子起源，再在数学一侧看它的模叠作用域。译注 3.8 给出 Hecke 算子与 Bogomolny 方程的背景。

**延伸阅读**：译注 3.8、6.6；Kapustin–Witten (2007) §§9–10；Atiyah–Hitchin (1988)；批注 6.2、6.7、6.11。

---

### 批注 3.10｜§3.1 提示之三：Hecke 迫使从半稳定模空间走向叠——通向 §6

> **原文**：“The usual formulation of geometric Langlands involves $\mathcal{D}$-modules not on the moduli space of semistable $G$-bundles but on the moduli stack of all $G$-bundles. The main reason for this is that one cannot see the action of the Hecke operators if one considers only semistable bundles. As we will explain in section 6, the role of stacks in the standard description can be understood as a strong clue for an alternative approach that starts in four-dimensional gauge theory.”（§3.1，p.5）
> **中译**：“几何 Langlands 的通常表述所涉及的 D-模，不是在半稳定 $G$-丛的模空间上，而是在所有 $G$-丛的模叠上。主要原因是：若只考虑半稳定丛，就看不到 Hecke 算子的作用。正如我们将在第 6 节说明的，叠在标准描述中的这种地位，可以被理解为一条强有力的线索，指向一个从四维规范场论出发的替代进路。”（§3.1）
> **定位**：p.5；`HitchinFinal.tex` 第 423–432 行；译文 `sec3.tex` 第 42 行。

**〔段落功能〕** 本节最后一段（§3.1 末）给出第三个、也是直接通向 §6 的要点：通常几何 Langlands 的 D-模不是在半稳定 $G$-丛模空间上，而是在所有 $G$-丛的模**叠** $\mathrm{Bun}_G(C)$ 上；主要原因是半稳定丛不足以看见 Hecke 算子的作用。原文说这一“合法性问题”带来的叠，将被 §6 解释成“从四维规范场论出发的替代进路”的强线索。它把 §3.1 的障碍清单收束为一个积极的纲领：奇点/不稳定的麻烦指回四维。

**〔论证与强度〕** 这段是预告，不是证明。`can be understood as a strong clue`（可以被理解为一条强线索）比“证明”弱；作者把“为什么数学上要叠”与“为什么物理上要从四维出发”并列，真正展开在 §6.1。原文此处的 `moduli stack of all G-bundles` 指所有全纯 $G_\mathbb C$-丛（不限于半稳定），这与 §6.1 的 ${\rm Bun}_G(C)$ 一致；Hecke 算子改变丛的稳定类型，故只在半稳定模空间上看不到它。译注 6.6 有这方面背景。注意这里的 D-模对象与批注 3.8 的 $\mathcal M(G,C)$ 上的 D-模有层次差别：先指出应有特殊 A-膜把 B-膜对应到 D-模，再指出正确的 D-模所在不是粗模空间而是叠。

**〔呼应／误读〕** 误读之一：“叠只是为了处理奇点的技术修补，与物理无关”。在本文的叙事中，叠的必然性有两个来源——奇点使 sigma 模型不定义（§6.1 开头前的方式），以及 Hecke 算子须作用于不稳定丛（此处）——并且二者在 §6 被统一为四维规范场论的自然性。误读之二：把 `all G-bundles` 与 `all Higgs bundles` 混同；此时说的是 $G$-丛，到 §6 末才“叠化”到 Higgs 侧，并指出代数几何的 Higgs 丛叠只强调一个复结构、不够用（批注 6.12）。请与本节的“工具依赖复结构、结论不依赖”的对照一起读：叠的讨论正是要把结论放回不依赖复结构的四维语言。

**延伸阅读**：译注 6.6、6.7；批注 3.8、3.9、6.7、6.12；原文 §6.1。

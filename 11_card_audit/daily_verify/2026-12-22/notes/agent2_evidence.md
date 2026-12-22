# 2026-12-22 agent2（卡6–10）核验精确摘录与定位命令

本文件与 `agent2.json` 配套：下列 `quote` 与记录文件中的 `evidence[].quote` 完全相同（逐字符），均为仓库外/仓内一手文本的逐字切片。PDF 文本层的空格、上标扁平化、ﬁ 连字、U+2126 Ω 等原样保留；不改写、不加省略号。

## 0. 复现/自检命令

```powershell
# 设仓库根；PDF 逐页提取放仓库外 temp（不写 datasets/**）
$R='D:\数译发布\gitee_shuyi'; $T="$env:TEMP\dv_20261222_2"
# 6 hit06
pdftotext -f 17 -l 17 -layout "$R\08_source_code\SY02-92_G2谱曲线与Langlands对偶（Hitchin）\工程文件\work\底本.pdf" "$T\hit06\p17.txt"
# 7 sy02150
pdftotext -f 14 -l 14 -layout "$R\08_source_code\SY02-150_约化群的受限chtoucas与局部Langlands参数化\工程文件\work\底本.pdf" "$T\sy02150\p14.txt"
# 8 ggl17（审计用一手 PDF）
pdftoppm -f 24 -l 24 -r 170 -png "$R\datasets\_audit\third_party_2026-11-26\tmp\sources\ggl17.pdf" "$T\ggl17_p24"
# 9 gaits04 原书（本轮到仓库外 temp 下载；URL 见卡9节）
pdftotext -f 276 -l 276 -layout "$T\Introduction_to_Langlands_program.pdf" "$T\gaits_pdf276.txt"
pdftoppm -f 276 -l 276 -r 120 -png "$T\Introduction_to_Langlands_program.pdf" "$T\gaits_p276"
# 10 sy0255（仓库外 wt 工作副本）
$W='D:\数译发布\wt_sy0255\08_source_code\SY02-55_几何Langlands猜想GL2证明纲要\工程文件\work\src'
```

grep 示例：`grep -nF '<quote>' <文件>`。对 PDF 文本层，先按上表 `pdftotext` 生成文本（或直接 `pdftotext ... - | grep -nF '<quote>'`）。对跨行/多重空白，`pdftotext -layout` 行内文本可用 `grep -F`，工程 `fulltext.txt` 的 `az(G)` 等为去格式文本。

---
## 卡 6 · hit06/concept/intermediate-curve — verdict=issue / confidence=high

### issue 1：`definition.text`（major）

- card_says（去空白后为卡 raw 子串，已机检）：`K_Ω 在 C 上有本征值 ±√λ 与 0，其中 ±√λ 的本征子丛 W± 秩为 3`
- problem：K_Ω 是 E（秩 6）上的算子 E→E⊗K³；在 C 上一般点 λ≠0，它只有两个本征值 ±√λ，各重数 3，本征子丛为 W±。原文没有给 K_Ω 一个 0 本征线丛；0 本征线丛 V0 是 Higgs 场 Φ 的核（K_Ω 与 Φ 是不同对象）。加上「与 0」既与原文 p.15–p.17 不符，也与卡内 W± 秩 3+3 占满 E 的秩 6 冲突。
- should_be：删去「与 0」：『K_Ω 在 C 上有本征值 ±√λ（各重数 3），其本征子丛 W± 秩为 3』；如要提零本征空间，应单独说『V0=ker Φ 是 Higgs 场 Φ 的秩 1 零本征子丛』。

**evidence 1** kind=`pdf-text`；ref=底本.pdf p.17（印刷=PDF 17）§5.4；pdftotext -layout p.17，工程副本 temp/hit06/p17.txt

```text
denote the projection. On C we have well-defined rank 3 vector bundles W + , W − ⊂
```

**evidence 2** kind=`pdf-text`；ref=底本.pdf p.17 §5.4，紧接下一行

```text
p∗C E which are eigenspaces of KΩ .
```

**evidence 3** kind=`pdf-text`；ref=底本.pdf p.16（印刷=PDF 16）§5.3 末式(16)，pdftotext -layout

```text
KΩ : E → E ⊗ K 3 .                              (16)
```

**evidence 4** kind=`pdf-text`；ref=底本.pdf p.15（印刷=PDF 15）§5.1，λ(Ω)≠0 时 KΩ 恰有两个三维本征空间

```text
When λ(Ω) 6= 0, KΩ has two three-dimensional eigenspaces on which Ω restricts to
```

### issue 2：`sources[0].anchor`（minor）

- card_says（去空白后为卡 raw 子串，已机检）：`08_source_code/SY02-92_G2谱曲线与Langlands对偶（Hitchin）/源码/chunks/ch-5b.tex:L3-L20`
- problem：anchor 的行区间止于 L20；式(17) Λ³W⁺≅p_C^*K^{−9/2} 及其推导在 ch-5b.tex L21–L24（式在 L23）。卡 definition.text、key_points[4]、formulas[2] 都以式(17)为内容，按所给 anchor 切出的 L3–L20 看不到它（页面 [17] 本身正确）。
- should_be：08_source_code/SY02-92_G2谱曲线与Langlands对偶（Hitchin）/源码/chunks/ch-5b.tex:L3-L24（至少 L3-L23）

**evidence 1** kind=`tex`；ref=工程译本 源码/chunks/ch-5b.tex:L23（式(17)）

```text
\Lambda^3W^+\cong p_C^*K^{-9/2}. \tag{17}
```

---
## 卡 7 · sy02150/concept/torseur-stack — verdict=issue / confidence=high

### issue 1：`sources[1].pages`（minor）

- card_says（去空白后为卡 raw 子串，已机检）：`"pages": [13]`
- problem：第二条 quote（『En d’autres termes a_z(G) est la modification… perte de niveau…』）在底本 PDF 第14页（页眉14，偏移0），不在第13页；p.13 只到 Construction 2.9 开头。故 sources[1].pages 应为 [14]。
- should_be："pages": [14]

**evidence 1** kind=`pdf-text`；ref=底本.pdf p.14（印刷=PDF 14）页首；工程 fulltext.txt『BOOK PAGE 14 (PDF 14)』

```text
14                      ALAIN GENESTIER ET VINCENT LAFFORGUE
```

**evidence 2** kind=`pdf-text`；ref=工程 fulltext.txt p.14（BOOK PAGE 14）该句首行

```text
En d’autres termes az(G) est la
```

**evidence 3** kind=`pdf-text`；ref=工程 fulltext.txt p.14 紧接下一行

```text
modification de G par z et le lemme dit que cette modification est possible avec
```

### issue 2：`key_points[1]`（minor）

- card_says（去空白后为卡 raw 子串，已机检）：`用有限 level 完成修正（p13）。`
- problem：key_points[1] 把『a_z(G) 是 G 经 z 的修正、可在损失 level Σn_i y_i 下用有限 level 完成』标为 p13；该段原文（含 En d’autres termes 句）与中译 ch03.tex L96 对应的底本页是 PDF p.14（Construction 2.9 跨 p13–p14，结论句在 p14）。属页码引用错，内容本身正确。
- should_be：用有限 level 完成修正（p14）。

**evidence 1** kind=`pdf-text`；ref=底本.pdf p.14（印刷=PDF 14）页眉行

```text
14                      ALAIN GENESTIER ET VINCENT LAFFORGUE
```

**evidence 2** kind=`pdf-text`；ref=工程 fulltext.txt p.14（BOOK PAGE 14）

```text
En d’autres termes az(G) est la
```

---
## 卡 8 · ggl17/concept/gauge-anomaly-flag-manifold — verdict=issue / confidence=high

### issue 1：`pitfalls[2]`（major）

- card_says（去空白后为卡 raw 子串，已机检）：`(3.1) 是两项之「和」为零，不是分别要求 c₁^T=0 与 p₁^G=0。`
- problem：这是对式(3.1)的误读。原文(3.1)是等号链『0=½c1(Σ)c1^G(X)=½p1^G(X)』，即 ½c1(Σ)c1^G(X)=0 与 ½p1^G(X)=0 两个条件；原文紧接着称『the first condition in (3.1)』，后文明确说模型有两个反常并要求相关项 independently vanish。它们不是可互相抵消的两项之和；且第一条件在 G=T 时为 ½c1(Σ)c1^T(X)=0（旗流形在 c1(Σ)=0 时自动满足），不是单独要求 c1^T=0。此误读与卡自身 formulas[0]、definition.notation 及 pitfalls 前的公式直接冲突。
- should_be：(3.1) 是两个分别成立的条件（Künneth 两个独立分量/原文的 two anomalies）：½c1(Σ)c1^T(X)=0 且 ½p1^T(X)=0（取 G=T；c1^T=2ρ≠0）；不是两项相加为零，也不是笼统地要求 c1^T=0。

**evidence 1** kind=`arxiv-tex`；ref=arXiv:1111.0691 工程副本 src.tex §3 式(3.1), \label{an}（PDF p.24）

```text
0= {1\over 2} c_1(\Sigma) c^G_1 (X) = {1\over 2} p^G_1(X),
```

**evidence 2** kind=`pdf-text`；ref=ggl17.pdf p.24（印刷=24）§3 式(3.1) 下第1行；pages/p024.txt

```text
The ﬁrst condition in (3.1) just means that we can either
```

**evidence 3** kind=`arxiv-tex`；ref=arXiv:1111.0691 src.tex §4.6『The Other Anomaly』前一句（PDF 后文）

```text
ought to possess two anomalies; one involving $p^T_1(X)$, and the other involving $c_1(\Sigma)c^T_1(X)$
```

**evidence 4** kind=`arxiv-tex`；ref=arXiv:1111.0691 src.tex 关于 (sheaf anomaly) 的段落

```text
must independently vanish
```

### issue 2：`summary`（major）

- card_says（去空白后为卡 raw 子串，已机检）：`其 Chern 类为 ½c₁(Σ)c₁^G(X)+½p₁^G(X)`
- problem：summary 把『其（L 的）Chern 类』写成这两项之和：原 p.24 明说 c1(L)=π_*(ch2(V))（从 H⁴(Σ×B) 推到 H²(B)），而 ½c1(Σ)c1^G(X) 与 ½p1^G(X) 是 ch₂(V) 的两个四次类分量；反常消失条件是式(3.1) 两个等式分别成立，不是 c1(L) 等于这二者之和。『+』号与同卡 formulas[0]、definition.notation 的等号链不一致，并与 pitfalls[2] 的同一种误读相呼应。
- should_be：由指数定理 c1(L)=π_*(ch2(V))；反常消失当且仅当式(3.1)的两项分别消失：½c1(Σ)c1^G(X)=0 且 ½p1^G(X)=0（两项属不同 Künneth 分量，不可相加抵消）。

**evidence 1** kind=`pdf-text`；ref=ggl17.pdf p.24（印刷=24）§3 第6–7行；工程 pages/p024.txt

```text
the ﬁrst Chern class of L is given by π(ch2(V))
```

**evidence 2** kind=`pdf-text`；ref=ggl17.pdf p.24 §3 式(3.1) 下第1行

```text
The ﬁrst condition in (3.1) just means that we can either
```

**evidence 3** kind=`arxiv-tex`；ref=arXiv:1111.0691 工程副本 src.tex §3 式(3.1), \label{an}

```text
0= {1\over 2} c_1(\Sigma) c^G_1 (X) = {1\over 2} p^G_1(X),
```

### issue 3：`definition.text`（minor）

- card_says（去空白后为卡 raw 子串，已机检）：`其中 V=K^{−1/2}⊗Φ*(ker dπ_E)`
- problem：原文 p.23 与 src.tex 把 V 定义为 \overline K^{-1/2}⊗Φ^*(\overline{ker dπ_E})：\overline K 是反典范丛（(0,1) 形式丛，K 的复共轭），ker dπ_E 也取复共轭。卡漏掉两处复共轭横线并把半幂写在 K 上，所写 V 是原 V 的复共轭。因原文 p.24 已指出 ch2(Ē)=ch2(E)，ch2(V) 与既约条件不变，故不影响后面的公式(3.1)/结论，但作为定义不忠实、会误导形式化。
- should_be：其中 V=\overline K^{-1/2}⊗Φ^*(\overline{\ker d\pi_E})（\overline K 为反典范丛、即 K 的复共轭）。

**evidence 1** kind=`arxiv-tex`；ref=arXiv:1111.0691 工程副本 src.tex §3『By picking a spin structure…』（对应 PDF p.23 脚注8 前）

```text
{\cal V} ={\overline K}^{-1/2} \otimes \Phi^*(\overline{\textrm{ker} \, d\pi_E})
```

**evidence 2** kind=`arxiv-tex`；ref=arXiv:1111.0691 工程副本 src.tex §3（对应 PDF p.23『where K is the canonical bundle…』句）

```text
where $K$  is the canonical bundle of $\Sigma$ and $\overline K$ its complex-conjugate.
```

---
## 卡 9 · gaits04/concept/bun-bijection — verdict=pass / confidence=high

---
## 卡 10 · sy0255/concept/parabolic-category — verdict=issue / confidence=high

### issue 1：`definition.text`（major）

- card_says（去空白后为卡 raw 子串，已机检）：`Bun_G^{P-gen}（带在 X 一般点上有定义的 P-约化的 G-丛）上的一类 D-模构成的范畴`
- problem：原书 p.15 §1.4.1 的定义不是 Bun_G^{P-gen} 上任一类 D-模，而是关于适当定义的群胚 \bNP 等变的 D-模范畴（定义等变性的群胚与 Whittaker 情形 \bN 类似）；『一类』未给出这个核心条件，且后文一切（遗忘函子全忠实、图(1.1)拉回）都依赖它。原书还指出群胚 \bNP 的幂幺性质（unipotence property）才是遗忘函子全忠实的理由（卡 key_points[1] 简写成『因 N(P) 幂幺』）。
- should_be：I(G,P) 是 Bun_G^{P-gen} 上关于适当定义的群胚 \bNP 等变的 D-模范畴（该群胚的幂幺性使遗忘函子 I(G,P)→D-mod(Bun_G^{P-gen}) 全忠实）。

**evidence 1** kind=`arxiv-tex`；ref=arXiv:1302.2506v3 工程副本 wt_sy0255/…/work/src/s02.tex §1.4.1（PDF p.15）

```text
We define $\on{I}(G,P)$ to be the category of D-modules on $\Bun_G^{P\on{-gen}}$ that are equivariant
```

**evidence 2** kind=`arxiv-tex`；ref=同上，紧接下一行

```text
with respect to the appropriately defined groupoid.
```

**evidence 3** kind=`arxiv-tex`；ref=同上 §1.4.1（PDF p.15）遗忘函子全忠实的理由

```text
is actually fully faithful due to a unipotence property of the groupoid $\bNP$.
```

**evidence 4** kind=`pdf-text`；ref=wt_sy0255/…/work/src/pdfpage/p015.txt（印刷 p.15）§1.4.1

```text
is actually fully faithful due to a unipotence property of the groupoid
```

### issue 2：`key_points[3]`（major）

- card_says（去空白后为卡 raw 子串，已机检）：`通常的 Eisenstein 与常数项函子是 CT^enh_P 后接 (1.1) 的上水平箭头`
- problem：原文 p.16 只对通常常数项函子 CT_P 作此断言：『the functor CT_P is the composition of the functor CT^enh_P, followed by the restriction functor (the top horizontal arrow in the diagram (1.1))』。通常 Eisenstein 函子 Eis_P 不是 CT^enh_P 接限制得到的，而是由沿图 Bun_G ←^{p_P} Bun_P →^{q_P} Bun_M 的拉回–前推定义，源范畴是 D-mod(Bun_M)。卡把 CT_P 的分解错误地扩到『Eisenstein 与常数项函子』两者，并与自身 pitfalls[0]『Eis_P 的源范畴是 D-mod(Bun_M) 而不是 I(G,P)』矛盾。
- should_be：通常的常数项函子 CT_P 是 CT^enh_P 之后接 (1.1) 上水平箭头（沿 ı_P 的限制）；通常的 Eisenstein 函子 Eis_P 由沿 p_P:Bun_P→Bun_G、q_P:Bun_P→Bun_M 的拉回–前推定义，源范畴为 D-mod(Bun_M)，不是由 CT^enh_P 接限制得到。

**evidence 1** kind=`arxiv-tex`；ref=arXiv:1302.2506v3 工程副本 wt_sy0255/…/work/src/s02.tex §1.4.2（PDF p.16）

```text
For example, the functor $\on{CT}_P$ is the composition of the functor $\on{CT}^{\on{enh}}_P$, followed by
```

**evidence 2** kind=`pdf-text`；ref=wt_sy0255/…/work/src/pdfpage/p016.txt 第50–52行（印刷 p.16）

```text
For example, the functor CTP is the composition of the functor CTenh
```

**evidence 3** kind=`pdf-text`；ref=wt_sy0255/…/work/src/pdfpage/p016.txt 第24–30行（印刷 p.16）强化伴随式

```text
The category I(G, P) is related to the category
```

**evidence 4** kind=`arxiv-tex`；ref=同上 s02.tex §1.4.2 通常函子定义句

```text
defined by pull-push along the diagram
```

### issue 3：`verification.checks[2].url`（minor）

- card_says（去空白后为卡 raw 子串，已机检）：`https://arxiv.org/abs/1201.6343`
- problem：verification.checks[2] 条目名为『原始论文（E2）』并断言『本文 §6 给出拟定理 6.6.2』，但其 URL arXiv:1201.6343 是 Arinkin–Gaitsgory『Singular support of coherent sheaves, and the geometric Langlands conjecture』，不是本卡底本 Gaitsgory『Outline of the proof of the geometric Langlands conjecture for GL(2)』（arXiv:1302.2506；本卡 sources[0] 与拟定理 6.6.2 所在文均系后者）。verification 的该 URL 与 entry/断言不匹配，属陈旧/断链的核验线索。
- should_be：https://arxiv.org/abs/1302.2506（若该条实为引 [AG] 作旁证，则 entry 应改标为 [AG] 并删除『本文 §6 给出拟定理 6.6.2』的归属）。

**evidence 1** kind=`arxiv-abs`；ref=https://arxiv.org/abs/1201.6343 标题（2026-12-22 读取）

```text
Singular support of coherent sheaves, and the geometric Langlands conjecture
```

**evidence 2** kind=`arxiv-abs`；ref=https://arxiv.org/abs/1302.2506 标题（2026-12-22 读取）

```text
Outline of the proof of the geometric Langlands conjecture for GL(2)
```

---
## 卡 9 pass 的关键原文（PDF p.276 = 印刷 p.274，原书扫描 OCR 文本层）

来源：`Introduction_to_Langlands_program.pdf`（D. Gaitsgory, *Informal Introduction to Geometric Langlands*, in J. Bernstein & S. Gelbart (eds.), *An Introduction to the Langlands Program*, Birkhäuser 2004, Chapter 12, pp. 269–281），URL：https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/Introduction_to_Langlands_program.pdf （2026-12-22 下载到仓库外 temp；PDF 第276页页眉 `274  D. Gaitsgory`）。Springer 出版元数据：DOI 10.1007/978-0-8176-8226-2_12，firstpage 269 / lastpage 281。

OCR 文本层（`pdftotext -f 276 -l 276 -layout`；注意扫描件把花体 𝒦 识别成 X、把 / 识别成 j，页图目检为 𝒦 与 /）：
```text
274     D. Gaitsgory
2 Interpretation via vector bundles
2.1
A key observation for us is that the set GLn(X)\GLn(A)jGLn(O) can be rein-
terpreted in geometric terms:
   Let us denote by Bunn the set of isomorphism classes of rank n vector bundles
on our curve X. We claim that there is a natural bijection between Bunn and
G Ln(X)\G Ln(A)j G Ln (0).
   Indeed, given a vector bundle M, locally in the Zariski topology it is isomorphic
to the trivial bundle > a~n. Let us choose its trivialization M ® X::::::: xn at the
...
that is an element of GLn(A). The effect of changing the above trivializations
is the multiplication by an element of G Ln (X) on the left and by an element of
  TI GLn(I.:Jx) = GLn(O) on the right.
```
页图目检（120 dpi，`gaits_p276-276.png`）：页眉『274 D. Gaitsgory』；标题『2 Interpretation via vector bundles』『2.1』；正文为『A key observation for us is that the set GL_n(𝒦)\GL_n(𝔸)/GL_n(𝕆) can be reinterpreted in geometric terms: Let us denote by Bun_n the set of isomorphism classes of rank n vector bundles on our curve X. We claim that there is a natural bijection between Bun_n and GL_n(𝒦)\GL_n(𝔸)/GL_n(𝕆).』；随后是 Zariski 局部平凡、generic point 平凡化与各局部位平凡化、复合得 GL_n(𝔸) 元素、改平凡化左乘 GL_n(𝒦) 右乘 ∏GL_n(O_x)=GL_n(𝕆)。

中译 anchor（可 `grep -n`）：`08_source_code/SY02-13_Gaitsgory_几何朗兰兹非正式导论_中文译注/源码/chapters/ch12_sec2.tex` L3 `\ob{2.1}`、L4 关键观察、L6 断言、L8–15 构造与左右乘、L17–20 译注；cut 出的 L3–L20 与卡 definition/key_points 对应。

原书第274页另外核到的页内后文（OCR）：`2.2 Example` n=1 除子类=线丛同构类；`2.3` Hecke 对应；`2.4 Lemma`；均未被本卡错误引用（卡不涉）。

---
## 附：卡8 V 共轭横线的页图目检

将 `ggl17.pdf` p.23 以 `pdftoppm -f 23 -l 23 -r 150 -png` 渲染（`ggl17_p23-023.png`）：正文『…acting on sections of 𝒱 = K̄^{−1/2} ⊗ Φ^*(\overline{ker dπ_E})^8, where K is the canonical bundle of Σ and K̄ its complex-conjugate.』；p.23 脚注末亦印 `𝒱 = K̄^{−1/2} ⊗ Φ^*((\overline{ker dπ_E})`（共轭横线清楚可见）。`pdftotext` 文本层丢横线，故 text 层出现 `V = K −1/2 ⊗Φ∗(ker dπE)`；TeX 源码写作 `{\overline K}^{-1/2} \otimes \Phi^*(\overline{\textrm{ker} \, d\pi_E})`（见上卡8 evidence）。


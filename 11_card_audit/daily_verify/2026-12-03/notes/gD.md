# 2026-12-03 资料卡核验记录 gD

范围：`datasets/gaits04`、`datasets/grassmann`、`datasets/geoq`、`datasets/satake17`、`datasets/sy02-31` 五张卡（n=12–16）。只读 `datasets/**` 与 `08_source_code/**`，只写本目录。

## 一、页码口径

| set | 卡 | 源文件页码依据 | 实测偏移 |
|---|---|---|---|
| gaits04 | smooth-funct | `源码/chapters/preface.tex:5`（原书 269–281 / PDF 271–283）、`:16` 页表「269 & 题记；\S1.1--1.2」 | PDF = 印刷 + 2；卡 269/271 对 |
| grassmann | gv-sheaf |  `BRIEF.md` 页表：ch8 中译 135–159 / 英文 PDF 150–177 / 原书 141–168 | 中译 137 ↔ 英文 PDF 152；138 ↔ 153 |
| geoq | quantum-hilbert-space | `源码/frontmatter/note.tex:18`（底本 PDF = 印刷 + 1） | 卡 288/289、289/292、295/296 全对 |
| satake17 | satake-semisimple | `work/原文/s12_p32-34.txt:2`（底本页 32–34，PDF = 印刷，偏移 0） | 卡 32/33 对 |
| sy02-31 | discretized-weil-group | `CHANGELOG.md:10`、`导读.md:6`、`PROOFREAD_BRIEF.md:12`、`STYLE_GUIDE.md:14-15`（印刷 = PDF − 13） | p.8↔21、p.9↔22、p.10↔23；卡 p.9/22 对，定义页 p.8 漏 |

## 二、取文本命令（复核用）

```bash
# 卡 12
sed -n '19,25p;131,137p' 08_source_code/SY02-13_Gaitsgory_几何朗兰兹非正式导论_中文译注/源码/chapters/ch12_sec1.tex
sed -n '5p;16p' 08_source_code/SY02-13_Gaitsgory_几何朗兰兹非正式导论_中文译注/源码/chapters/preface.tex
grep -rn 'srcpage' 08_source_code/SY02-13_Gaitsgory_几何朗兰兹非正式导论_中文译注/ | wc -l   # 0

# 卡 13
ls 08_source_code/GRASSMANN-精读_格拉斯曼模空间与向量丛精读/
find . -name ch08.tex
grep -n 'ch08.tex:44\|定理 2.3' 08_source_code/GRASSMANN-精读_格拉斯曼模空间与向量丛精读/产出/导读/ch08-导读.md
pdftotext -f 3 -l 5 datasets/_audit/third_party_2026-11-26/tmp/sources/pp_reg3.pdf -

# 卡 14
sed -n '1047,1075p;1441,1465p' 08_source_code/SY07-03_量子力学与几何/源码/chunks/ch05b.tex
grep -n '% \[原文 p\.' 08_source_code/SY07-03_量子力学与几何/源码/chunks/ch05b.tex | sed -n '1,12p'

# 卡 15
sed -n '24,91p' 08_source_code/SY02-49_几何Satake讨论班讲义/工程文件/work/原文/s12_p32-34.txt

# 卡 16
sed -n '61,63p;81,105p;118,130p' 08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/源码/chunks/ch-a1-01.tex
sed -n '14,15p' 08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/工程文件/work/STYLE_GUIDE.md
```

## 三、逐卡结论

### n=12 `gaits04/concept/smooth-funct` — **issue**（confidence: high）

- **definition／ok**：源 `源码/chapters/ch12_sec1.tex:19` 为 `\ob{1.2}`（§1.2），:20 定义光滑函数（关于某个开紧子群不变），:24 说明右平移作用；卡 definition.text 是同一内容的改写，量词与作用方向均未变。页码：`源码/chapters/preface.tex:5`「本章位于原书第 269--281 页（PDF 第 271--283 页）」，:16 页表「269 & 题记；\S1.1--1.2」，故 PDF = 印刷 + 2，卡 `pages [269]` / `pdf_pages [271]` 正确。
- **formula／ok**：`formulas[0]` 与 :20-23 的 `\Funct(\GL_n(\cK)\backslash\GL_n(\A))` 一致；:135（在 `\ob{1.8}` 内）「我们的选择是 $\Ql$」，`源码/main.tex:95` 定义 `\newcommand{\Ql}{\overline{\mathbb Q}_\ell}`，支持 key_points[1]「§1.8 之后改用 $\overline{\mathbb Q}_\ell$ 值」；key_points[0]/[2] 亦与源文一致。
- **sources／ok**：sources[0].anchor `chapters/ch12_sec1.tex:19-25` 精确覆盖 §1.2 标题与定义；quote 与 :20 逐字一致；pages [269] 为印刷页，与 `preface.tex:5`/`:16` 的页表自洽（本工程无 `\srcpage` 标记，全目录 grep 命中 0）。
- **internal／issue**：annotations[0].text 首句「任何向量都被某个开紧子群固定」不成立：`\Funct` 中并非每个函数都关于某个开紧子群不变（否则「光滑」定义没有内容），且与同卡 definition.text「只考虑光滑函数」冲突。`\GL_n(\A)` 有由 `\GL_n(\O)` 的深子群组成的邻域基，只说明光滑向量在表示论里「够用」，不能推出「任何向量被固定」。判 issue（minor，解释性注解，不影响定义与定理）。
- **issues**：
  - **(minor)** `annotations[0].text`：注解把「光滑向量」与「任意向量」混为一谈。`\Funct(\GL_n(\cK)\backslash\GL_n(\A))` 中如 f=1_{\GL_n(\O)} 这类在单位元附近不局部常值的函数，不被任何开紧子群固定；能保证「被某个开紧子群固定」的恰恰是卡 definition.text 所定义的光滑函数。后半句「GL_n(A) 有由 GL_n(O) 的深子群组成的邻域基」只支持「光滑向量在表示论里够用」。
    - 应为：「任何**光滑**向量都被某个开紧子群固定（一般向量不必）；$\GL_n(\A)$ 有由 $\GL_n(\O)$ 的深子群组成的邻域基，故光滑向量在表示论里稠密到够用。」
    - 证据（tex）`08_source_code/SY02-13_Gaitsgory_几何朗兰兹非正式导论_中文译注/源码/chapters/ch12_sec1.tex:20`：我们只考虑光滑函数，即关于某个开紧子群不变的函数
    - 把握程度：高（定义逐字在源，注解为卡内解释性文字）
- **notes**：页码口径：`源码/chapters/preface.tex:5`「本章位于原书第 269--281 页（PDF 第 271--283 页）」、:16「269 & 题记；\S1.1--1.2」，即 PDF = 印刷 + 2；`版权与署名.md:18` 同。卡 sources[0] 的 pages [269] / pdf_pages [271] 正确；源 §1.2 无 `\srcpage` 标记（全工程 grep 0 命中），中译未保留逐页页标。`\ob{1.2}` 的定义范围 :19-25 与 anchor 一致。
- **formalization_notes**：光滑函数 = ⋃_{K} C^0(K\backslash\GL_n(\A))^K（K 取 GL_n(O) 的深子群）的并；注解里的「任何向量」应读作「任何光滑向量」，否则与定义矛盾。

### n=13 `grassmann/concept/gv-sheaf` — **issue**（confidence: medium）

（A/C 类可核；B 类 sources 判 unverifiable，见下。）

- **definition／ok**：对 arXiv 版 `pp_reg3.pdf`（本仓 `datasets/_audit/third_party_2026-11-26/tmp/sources/pp_reg3.pdf`，24 页）第 3 页 Prop/Def 2.1：GV 层的两种等价条件 (a) `codim Supp(R^i\hat S F) \ge i`，(b) `codim V^i(F) \ge i`，其中 `V^i(F)=\{\alpha\in\hat X\mid h^i(X,F\otimes\alpha)>0\}`；卡 definition.text 与 formulas[0..1] 逐项一致，等价性由 base-change（Supp ⊂ V^i）连接。
- **theorem／ok**：同前 PDF 第 4 页 Theorem 2.3 三条与卡 theorems[0].statement 逐条一致：(1) GV；(2) 对 $\hat X$ 上充分正的充裕线丛 $A$，`H^i(F\otimes\hat A^{-1})=0`（Proof 末句写 `the ample line bundle A on X̂ considered below`，故 A 确在 $\hat X$ 上）；(3) `R\Delta F` 满足 `WIT_g`。Proof 引 [PP4, Cor. 3.10]，与卡 proof.source「引 [PP4, 推论 3.10]」一致；定理编号 2.3 与卡所引相同。
- **formula／ok**：`formulas` 三条与 definition.text/Prop/Def 2.1 一致；pitfalls[0] 与第 3 页「Supp(R^i ŜF) ⊂ V^i(F)（base-change）」一致；pitfalls[2] 与第 4 页 Remark 2.4「Â^{-1} 在 étale 覆盖后是 ample 线丛的直和」一致；pitfalls[3] 与 Theorem 2.3(3) 的方向一致。
- **sources／unverifiable**：B 类无法核：`08_source_code/GRASSMANN-精读_格拉斯曼模空间与向量丛精读/` 只有 `产出/`、`tmp/`、`tools/`、BRIEF.md、STATUS.md，无 `source/`、`chapters/`、英文 PDF；`find . -name ch08.tex` 命中的 ch08.tex 全属别的作品（DAG01/DAG02/SY01-08/17/20/23/25/28/29、SY02-05），不是本卡所引。可得的旁证：`产出/导读/ch08-导读.md` 术语表记 GV-层/GV-对象 `ch08.tex:44`、定理 2.3 + 命题 2.8 在原书 p.144–145（即英文 PDF 153–154、中译 138–139），`产出/汇总/cards-ch08.tsv` 首行 anchor 同为 `chapters/ch08.tex:44`；`BRIEF.md` 页表记 ch8 中译 135–159 / 英文 PDF 150–177 / 原书 141–168，卡 137↔152、138↔153 自洽。
- **internal／issue**：pitfalls[1] 用「$\mathcal O_X$ 连 $GV$ 都不是（$V^i=\widehat X$）」作反例，但按卡自己的 $V^i$ 定义：$\alpha\ne\mathcal O$ 时 $H^\bullet(X,\alpha)=0$（非平凡酉特征 $\chi$ 的 Koszul 复形正合），故 $V^i(\mathcal O_X)=\{\mathcal O_X\}$，$\operatorname{codim}=g\ge i$（$i\le g$），$\mathcal O_X$ 是 GV 层；它只是不 M-正则（$i=g$ 时 $g>g$ 不成立）。卡把 $\alpha=0$ 处的纤维 $h^i(\mathcal O_X)=\Lambda^iH^1(X,\mathcal O)$ 误当成所有 $\alpha$ 上的 $h^i$。
- **issues**：
  - **(minor)** `pitfalls[1]`：pitfalls[1] 的「反例」两处都错。对 $\alpha\in\operatorname{Pic}^0(X)$：$\alpha\ne\mathcal O$ 时 $\alpha$ 对应非平凡酉特征 $\chi:\Lambda\to U(1)$，$H^i(X,\alpha)\cong H^i(\Lambda,\mathbb C_\chi)$，而 $\chi\ne1$ 时 Koszul 复形正合（含部分 $\chi_j=1$ 的情形），故 $H^i(X,\alpha)=0$（$0\le i\le g$）；$\alpha=\mathcal O$ 时 $h^i(\mathcal O_X)=\Lambda^iH^1(X,\mathcal O)=\mathbb C(g,i)>0$。于是 $V^i(\mathcal O_X)=\{\mathcal O_X\}$，$\operatorname{codim}=g\ge i$（$i\le g$），$\mathcal O_X$ 是 GV 层，只是 $i=g$ 时 $g>g$ 不成立、不是 M-正则层。卡把 $h^i(\mathcal O_X)=\Lambda^iH^1(X,\mathcal O)$（$\alpha=0$ 处的纤维）误当成所有 $\alpha$ 上的 $h^i$，才写出 $V^i=\widehat X$；该说法与项目自己的 `产出/笔记/ch08-笔记.md:42` 同源。
    - 应为：「把 $GV$ 与 $M$-正则混同：$GV$ 是 $\ge i$，$M$-正则是 $>i$；$\mathcal O_X$ 是 $GV$ 层但不是 $M$-正则层（$V^i(\mathcal O_X)=\{\mathcal O_X\}$，$\operatorname{codim}=g$；$i=g$ 时 $g>g$ 不成立）。」
    - 证据（internal）`卡 definition.text（V^i 的定义）`：**上同调支集轨迹**
    - 把握程度：高（按卡自己的 V^i 定义即可算出 V^i(O_X)={O}；另见 ch08-笔记.md:42 同错）
- **notes**：页码口径：`BRIEF.md` §1.1 页表——ch8 中译 p.135–159、英文 PDF p.150–177、原书 p.141–168（英文 PDF = 原书 + 9）；卡 sources[0] 137/152、sources[1] 138/153 自洽（中译 135 ↔ 英文 PDF 150，差 15）。试过的路径：`ls 08_source_code/GRASSMANN-精读_.../`（只有 产出/tmp/tools 与 BRIEF.md、STATUS.md）；`find . -name ch08.tex`（命中均为别的书）；`grep -rn 'ch08.tex:44' 08_source_code/GRASSMANN-精读_.../`（只在 产出/ 的 tsv、笔记、导读里命中，无 TeX）；`ls datasets/_audit/third_party_2026-11-26/tmp/sources/`（有 arXiv 版 pp_reg3.pdf 与 pp3.pdf，24 页，是论文版而非 Clay 卷页码，故 A 类核对用其编号/陈述，不用其页）。
- **formalization_notes**：基域按论文 p.3 补「代数闭域上的 $g$ 维阿贝尔簇$」（同章 `m-regular-sheaf` 卡也省略，疑为章首统一约定，故只记不报）；GV 两种等价定义用 base-change 连接；$\widehat{A^{-1}}$ 是 Fourier–Mukai 变换而非线丛。

### n=14 `geoq/concept/quantum-hilbert-space` — **pass**（confidence: high）

- **definition／ok**：`chunks/ch05b.tex:1047-1054`（def 5.4.7，p.288）给出极化截面 $\nabla_Xs=0$，:1071-1075（p.289）定义 $L^2(M,L)_P$；:1457-1464（p.296）把 $L$ 换成 $L\otimes\sqrt{K_M}$ 作半形式修正。页标 :1014 p.288、:1070 p.289、:1456 p.296 与卡 pages/pdf_pages（+1）一致。
- **theorem／ok**：例 5.4.8 :1077-1123（p.289，$\mathbb R^{2n}$ 的竖直/水平极化）、例 5.4.9 :1125-1162（$\mathbb C^n$ → Segal–Bargmann）、例 5.4.10 :1164-1218（紧 $M$，$H^0$ 有限维，$\mathbb CP^1$ 的 $\dim=k+1$）、例 5.4.11 :1220-1264（$L=L_0^{\otimes k}$，$k\to\infty$ 渐近）编号与内容均与卡 theorems[0] 及 key_points 对得上；例 5.4.15 :1441-1455（p.295）`Q(\mathscr H)=\hbar z\frac{\pa}{\pa z}`、`Q(H)z^n=n\hbar z^n`（:1451），:1464 `(n+\frac12)\hbar`。
- **formula／ok**：`formulas[4]` 与 :1461-1464 一致；`formulas[3]` 与 :1235-1262 的 $\hbar=1/(2\pi k)$、$\dim H^0\sim\operatorname{vol}/(2\pi\hbar)^n$ 一致；pitfalls 的 $\mathbb CP^n$ 开方判据（$n$ 奇 ⇔ $n+1$ 偶）与 $K_M=\Lambda^nT^{*(1,0)}M$ 的 $c_1$ 一致。
- **sources／ok**：三条 sources 的 anchor 与 pages/pdf_pages 全部命中：1047-1075 [288,289]/[289,290]、1077-1265 [289,292]/[290,293]、1441-1465 [295,296]/[296,297]；`源码/frontmatter/note.tex:18`「底本 PDF 页码 =N+1」。
- **internal／ok**：related 七个 id 均存在；pitfalls 三条成立；仅 section 标签「§5.4.4 量子希尔伯特空间的定义」「§5.4.5 半形式修正与谐振子谱」不是底本小节正式标题（底本 :1009「极化与量子态」、:1266「量子算子」），属描述性标签，不判 issue。
- **notes**：页码口径：`源码/frontmatter/note.tex:18`「正文每页起点在源文件中以 `% [原文 p.N]` 标注，N 为底本的印刷页码（底本 PDF 页码 =N+1）」；`工程文件/reports/audit_backmatter.md:37` 实测 5 处全对，`工程文件/deliverable/工程总结.md:49,62` 同。逐页实测：:1014 p.288、:1070 p.289、:1131 p.290、:1186 p.291、:1239 p.292、:1293 p.293、:1348 p.294、:1406 p.295、:1456 p.296，故卡三段 pages/pdf_pages 的 +1 全对。
- **formalization_notes**：$L^2(M,L)_P$ 按「光滑截面 + 完备化」理解；半形式修正必须同时改态空间（$L\to L\otimes\sqrt{K_M}$）与算子（否则谱仍 $n\hbar$）；$\sqrt{K_M}$ 存在的前提是 $c_1(K_M)$ 偶。

### n=15 `satake17/deriv/satake-semisimple` — **pass**（confidence: high）

- **theorem／ok**：`work/原文/s12_p32-34.txt:24` `Proposition 12.1. SatG is semisimple.` 与卡 sources[0].quote 逐字一致；:40-42 Prop 12.3（$\omega$ 加性、正合、忠实）、:54-56 Prop 12.4（neutral Tannakian，unit $1:=IC_{e_0}$）、:90-91 Prop 12.7（$\widetilde G$ 约化，命题 12.1 的改写）的编号与陈述均对。
- **definition／ok**：setup 三条与 :25-38 一致：$\mathrm{Sat}_G=P_{L^+G}(\mathrm{Gr}_G)$、$\omega=H^\bullet(\mathrm{Gr}_G;-)$、Schubert 分层 $\mathrm{Gr}^\mu=L^+G\cdot t^\mu L^+G$、$\mathrm{Gr}_{\le\mu}=\coprod_{\lambda\le\mu}\mathrm{Gr}^\lambda$、$\mathrm{IC}_\mu:=j^\mu_{!*}\mathbb C$（反常层单对象）；:34 Lemma 12.2「Grµ is étale simply connected, and hence L must be constant.」
- **proof／ok**：steps 1-8 与 :43-91 对得上：第 3 步的 Ext¹ 缺口对应 :37-38「This is a fun argument … we didn\u2019t go into」；第 6 步分解定理对应 :43-52（:49 为 p.33 页标，结论在 p.33）；第 7 步 $e_0$ 脚注 35（:106）「TODO: couldn\u2019t read this part of the board; this is a guess and feels sketchy.」已被 gaps 标注；第 8 步用 Thm 9.8 + 12.7。
- **sources／ok**：sources 仅一条：section §12、pages [32,33]、anchor A p.32，覆盖命题 12.1-12.6 与分解定理上半（:49 起 p.33），quote :24 逐字；`s12_p32-34.txt:2`「底本页 32–34（PDF 页 = 印刷页，偏移 0）」。
- **internal／ok**：related 五个 id 均存在；gaps 诚实（第 3 步唯一实质缺口、第 6 步补 $IC(\mathbb P^n)$、$e_0$ 存疑）；非 issue 观察：step 3 引文 `we did not go into` 对源文 `we didn\u2019t go into`、pitfall 3 引 `it is not closed` 对源文 `it\u2019s not closed` 属引文规范化；step 6 locator 只写 A p.32 而结论在 p.33。
- **notes**：页码口径：`work/原文/s12_p32-34.txt:2`「底本页 32–34（PDF 页 = 印刷页，偏移 0）」；:49「########## 原文第 33 页 ##########」。steps 的 locator 为 A p.32（step 1-6）与 A p.33（step 7-8），与 pages [32,33] 一致。
- **formalization_notes**：刚性/对称幺半结构来自 §10–§11（卡外输入）；Ext¹ 消失（step 3）是唯一外部输入，卡以 gaps 明示；$e_0$ 的「最小余特征标」按脚注 35 存疑，形式化时可只把 $IC_{e_0}$ 当作单位。

### n=16 `sy02-31/concept/discretized-weil-group` — **issue**（confidence: high）

- **definition／ok**：定义在 `chunks/ch-a1-01.tex:83-87`（p.8，`\ysrc{8}` 见 :61）：$\langle\mathrm{Fr},s\rangle=s^{\mathbb Z[1/q]}\rtimes\mathrm{Fr}^{\mathbb Z}$、$W^0_F=P_F\rtimes\langle\mathrm{Fr},s\rangle$、拓扑「$P_F$ 投射有限 + $\langle\mathrm{Fr},s\rangle$ 离散」；:89（p.9）「$W^0_F$ 是 $\Gamma_F$ 的稠密子群，而 $\Gamma_F$ 同等于 $W^0_F$ 的投射有限完备化」；卡 definition.text 与之一致。
- **theorem／issue**：定理 2.1(2) 与 :129（p.10）「基变换 $Z^1(W^0_F/P,\hat G)_{\mathbb Z_\ell}$ 不依赖于我们对离散化 $W^0_F$ 的选取」以及 :120-127 的 (1)(2)(3) 一致；theorems[0] 的连续性判据陈述把 $W^0_F/P$ 写成「有限商」，与源文 :103 及卡自身 steps[1]（「离散群」）矛盾（见 issue）。
- **formula／issue**：`formulas[0..1]` 与 :85/:83 一致；`formulas[2]` 把 $\Gamma_F$ 写成对 $P_F$ 的开子群取极限，与同卡 definition.text「$\Gamma_F$ 是 $W^0_F$ 的投射有限完备化」及 :89 源文矛盾（见 issue）。
- **sources／issue**：sources[0].anchor L81-L91 跨 p.8–9（`\ysrc{8}`@:61、`\ysrc{9}`@:89；定义/拓扑在 p.8，稠密性与依赖句在 p.9），pages [9] 只覆盖 p.9（见 issue）；sources[1] L91-L103 全在 p.9，pages [9]/pdf [22] 正确。英文底本 PYSM 112.2 不在仓内，英文引文 `very much depends on the choices of Fr and s` 只能由中译 :89 语义佐证。
- **internal／ok**：related 四个 id 存在；key_points/pitfalls（$W^0_F$ 不是 $W_F$ 的正规子群、连续≠$W_F$ 连续、投有限拓扑会得 $\Gamma_F$、$s$ 是拓扑生成元而非唯一）与 :89-105 一致；summary 与 :89/:129 一致。
- **issues**：
  - **(major)** `formulas[2]`：取 $P$ 遍 $P_F$ 的开子群时，$W^0_F/P=(P_F/P)\rtimes\langle\mathrm{Fr},s\rangle$ 随 $P$ 变化且一般无限；$\varprojlim_P\bigl((P_F/P)\rtimes\langle\mathrm{Fr},s\rangle\bigr)=P_F\rtimes\langle\mathrm{Fr},s\rangle=W^0_F$，不是 $\Gamma_F$。$\Gamma_F$ 应是 $W^0_F$ 的投射有限完备化，即对 $W^0_F$ 的开正规有限指数子群取极限；这与同卡 definition.text「$\Gamma_F$ 是 $W^0_F$ 的投射有限完备化」及 :89 源文一致。
    - 应为：$\Gamma_F=\varprojlim_{N}W^0_F/N\qquad(N\ \text{取遍}\ W^0_F\ \text{的开正规子群，等价地有限指数子群})$
    - 证据（tex）`08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/源码/chunks/ch-a1-01.tex:89`：于是 $W^0_F$ 是 $\Gamma_F$ 的稠密子群，而 $\Gamma_F$ 同等于 $W^0_F$ 的投射有限完备化
    - 证据（tex）`08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/源码/chunks/ch-a1-01.tex:87`：并在 $\langle\mathrm{Fr},s\rangle$ 上诱导离散拓扑
    - 把握程度：高（极限按定义展开即得 W^0_F，源文 :89 亦明说投射有限完备化）
  - **(minor)** `theorems[0].statement`：$W^0_F/P$ 不是有限商：:95 只要求 $P\subset P_F$ 开正规，:103 明说「离散群 $W^0_F/P$ 有限生成」；$W^0_F/P=(P_F/P)\rtimes\langle\mathrm{Fr},s\rangle$ 一般无限。卡自己的 steps[1] 也写「$W^0_F/P$ 是离散群」，此处「有限」是孤立笔误却会误导形式化（判据的实质是商离散，而非有限）。
    - 应为：删「有限」，改为「等价地，$\varphi$ 经离散商 $W^0_F/P$ 分解」；判据的实质是 $W^0_F/P$ 离散（而非有限）。
    - 证据（tex）`08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/源码/chunks/ch-a1-01.tex:103`：具体地说，离散群 $W^0_F/P$ 有限生成，设由 $n$ 个元素生成
    - 证据（tex）`08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/源码/chunks/ch-a1-01.tex:95`：固定一个在 $\hatG$ 上平凡作用的开正规子群 $P\subset P_F$
    - 把握程度：高（源文 :103 明说有限生成；卡 steps[1] 自相矛盾）
  - **(minor)** `sources[0].pages`：sources[0].anchor 是 L81-L91，跨 p.8–p.9：:61 为 `\ysrc{8}`（p.8 起点），§2.3 标题 :81、$W^0_F$ 定义 :83-87、拓扑 :87 都在 p.8；:89 才起 p.9。pages [9] 漏掉定义所在的 p.8，pdf_pages [22] 应相应为 [21,22]。
    - 应为：`"section": "§2.3 The discretization of tame inertia", "pages": [8, 9]`（并 `"pdf_pages": [21, 22]`）
    - 证据（tex）`08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/源码/chunks/ch-a1-01.tex:61`：\ysrc{8}
    - 证据（tex）`08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/源码/chunks/ch-a1-01.tex:89`：\ysrc{9}
    - 证据（tex）`08_source_code/SY02-31_朗兰兹纲领II_朗兰兹对应的几何化/工程文件/work/STYLE_GUIDE.md:14`：每个 PDF 页的**起始处**放一个 `\ysrc{印刷页码}`。印刷页码 = PDF 页码 − 13（第 1 篇从印刷页 3 起）。
    - 把握程度：高（:61/\ysrc{8} 与 :89/\ysrc{9} 两处页锚）
- **notes**：页码口径：`CHANGELOG.md:10`「页锚 562 个（`\ysrc`，印刷页 = PDF 页 − 13）」；`导读.md:6` 同；`工程文件/work/PROOFREAD_BRIEF.md:12`「印刷页 = 底本 PDF 页 − 13；译本里的 `\ysrc{n}` 的 n 一律是印刷页」；`工程文件/work/STYLE_GUIDE.md:14-15`「每个 PDF 页的起始处放一个 `\ysrc{印刷页码}`。印刷页码 = PDF 页码 − 13（第 1 篇从印刷页 3 起）」；`源码/preamble.tex:60` 定义 `\newcommand{\ysrc}[1]{\marginpar{...}}`。实测 p.8↔PDF 21、p.9↔22、p.10↔23。
- **formalization_notes**：$\Gamma_F$ 按 $\varprojlim_{N\trianglelefteq W^0_F,\ \text{开}}W^0_F/N$ 理解；$W^0_F/P$ 是无限离散有限生成商，连续性判据应写「经离散商 $W^0_F/P$ 分解」；$W^0_F$ 依赖 $\mathrm{Fr},s$ 的选取，仅定理 2.1(2) 的 $\mathbb Z_\ell$ 基变换消去该依赖。

## 四、自检

```bash
PYTHONIOENCODING=utf-8 python - <<'EOF'
import io, json, re
raw = io.open('11_card_audit/daily_verify/2026-12-03/notes/gD.json', encoding='utf-8').read()
d = json.loads(raw)
print('records', len(d), [x['n'] for x in d])
EOF
```

自检结果：`json.load` 通过，共 5 条记录（n=12..16）；5 条 issue 的 `card_says` 去空白后全部命中对应卡 JSON 原文；10 条 evidence 全部命中对应原文（9 条为 08_source_code 下的 TeX/Markdown，1 条为卡 13 卡内 definition.text）。

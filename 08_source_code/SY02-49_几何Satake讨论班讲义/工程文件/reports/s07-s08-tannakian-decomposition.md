# s07–s08 报告：中性 Tannakian 范畴（pp.20–22）与反常分解定理（pp.22–25）

文件：

- `源码/sections/s07-tannakian-neutral.tex`（底本 §7，10 月 13 日，pp.20–22，2630 汉字，181 行）
- `源码/sections/s08-decomposition.tex`（底本 §8，10 月 20 日，讲者 Yan，pp.22–25，2872 汉字，233 行）

## ① 论证要点

### §7 中性 Tannakian 范畴

1. **定理 7.1 的陈述与「谁是谁」（p.20）。** $(\cC,\otimes)$ 是刚性、Abel、$\CC$-线性的张量范畴，$\End(\mathbf 1)=\CC$，$\omega\colon\cC\to\Vect_{\CC}$ 是正合、忠实、线性的张量函子；结论是存在群 $G$ 使 $\cC\cong\Rep_{\CC}(G)$，且 $G\cong\Aut^{\otimes}(\omega)$。讲者的证明策略是把 $G$ 取成 $\Aut^{\otimes}(\omega)$，再证明 $\cC$ 是「$G$-表示」的范畴——严格说，是单子 $V\mapsto G\times V$ 上的代数范畴。
2. **玩具情形：Barr–Beck 与单子（p.20）。** 对 $\omega=\Res_e^G$，伴随 $\Ind_e^G\dashv\Res_e^G$ 给出单子 $T=\Res_e^G\Ind_e^G$，$T(V)\cong G\times V$；$\Rep_{\CC}(G)$ 恰是 $T$-代数范畴。这一步是全文的模型：一般情形下 $\omega$ 未必有左伴随，但 $T$ 仍然存在（作为 $\cC$ 上的自函子），定理就成了「$\cC$ 是 $T$-代数范畴」。
3. **两条约定：张量范畴 = 对称幺半 + 刚性（p.20–21）。** 术语表 7.2 交代：张量范畴指对称幺半范畴（并提醒有人只指幺半），刚性给出对偶 $V^*=\Hom_{\cC}(V,\mathbf 1)$、双重对偶同构与 $\Hom$ 的张量性，从而有内 Hom。这两条约定是后面所有构造（尤其 $\Hom(V,X)$ 与传输子）能写下来的前提。
4. **在 $\cC$ 内部模拟 $\Rep_G$ 的构造（pp.21–22）。** 先用 $\Vect_{\CC}^{\mathrm{s}}\subset\Vect_{\CC}$（对象取 $\CC^n$）把「$V\otimes X$」定义为 $\coprod_nX$，再把一般 $V$ 化到 $\CC^n$ 上（定义 7.4）；$\Hom(V,X):=V^{\vee}\otimes X$ 是余张量化（定义 7.5），引理 7.6 说 $F(\Hom(V,X))\cong\Hom_{\Vect}(V,FX)$；传输子 $(Y:W)$ 用核来定义（定义 7.7）。这套记号使 $\Hom(\omega X,X)$ 扮演了 $\Hom(\Ind\Res X,X)=G\times X$ 的角色。
5. **引理 7.8 与收尾（pp.21–22）。** 用 Noether/Artin 造出最大子对象 $P$ 与最小子对象 $P'$（都落在 $\Hom(\omega X,X)$ 里），并证明 $P=P'$——它对应正则表示 $G\subset G\times X$。令 $A:=\omega P$，则 $\langle X\rangle\cong\mathrm{Mod}_A$；定义 7.9 用余核实现 $P\otimes_AM$，$\omega$ 的正合性给出 $\omega(P\otimes_AM)\cong M$，于是 $\langle X\rangle\to\mathrm{Mod}_A$ 满、本质满、忠实，因而是等价；对 $X$ 取极限（$X'=X\oplus Z$ 使 $A'\to A$）得 $\cC\cong\mathrm{Mod}_A$，定理证完。全节只给思路，译文照实标「略证」。

### §8 反常分解定理

1. **光滑情形与 Deligne 定理（pp.22–23）。** $f\colon X\to Y$ 是光滑射影流形间的光滑映射，故是局部平凡纤维化、特别紧合，于是 $(R^if_*\QQ_X)_t\cong H^i(f^{-1}(t);\QQ)$。定理 8.1 说 $Rf_*\QQ_X$ 是形式型的：$Rf_*\QQ_X\cong\bigoplus_iR^if_*\QQ_X[-i]$，由此 $H^i(X)\cong\bigoplus_qH^{i-q}(Y;R^qf_*\QQ_X)$。证明走 Leray–Serre 谱序列：它在 $E_2$ 退化，于是 $H^k(X;\QQ_X)\twoheadrightarrow\Gamma(Y,R^kf_*\QQ_X)$，再用 $\pi_1(Y)$ 的单值作用取不变量把 $Y$ 的部分分出来。
2. **拓扑反例：为什么必须是代数几何（p.23）。** Hopf 纤维化 $\pi\colon S^3\to S^2$ 的纤维是 $S^1$，$R\pi_*\QQ_{S^3}$ 落在局部系统的导出范畴里，其心只是 $\Vect$（$S^2$ 单连通）；而 $\Ext^1(\QQ[-1],\QQ)\cong\Ext^2(\QQ,\QQ)=H^2(S^2;\QQ)\neq0$，故直像复形不分裂，纤维上同调 $\neq R^i\pi_*\QQ_{S^3}$。
3. **非光滑情形：把常值层换成 $\IC_X$（p.23）。** 只保留 $f$ 紧合，用反常上同调 ${}^p\cH^i$ 与 $Rf_*\IC_X$。定理 8.3：$Rf_*\IC_X\cong\bigoplus_i{}^p\cH^i(Rf_*\IC_X)[-i]$，且 ${}^p\cH^i(Rf_*\IC_X)=\bigoplus_\beta\IC_{S_\beta}(L_\beta)$，$Y=\coprod_\beta S_\beta$ 是闭光滑不可约分层、$L_\beta$ 是局部系统。另有观察 $\IC_X|_{X_0}\cong\QQ_{X_0}[\dim X_0]$（$X_0$ 光滑），以及把推论 6.21 推广到相对情形得到的硬 Lefschetz 定理 8.4（$\cup\eta^i$ 在 ${}^p\cH^{-i}$ 与 ${}^p\cH^{i}$ 间同构）。
4. **半小映射与「相关层」（p.24）。** 定义 8.6 取 $\dim X\times_YX=\dim X$；Chevalley 定理 8.7 保证 $\{\dim f^{-1}(y)\ge k\}$ 闭，命题 8.8 给出分层判据 $f$ 半小 $\iff\dim S_k+2k\le\dim X$（例 8.9：$\CC^m\subset\CC^n$ 的爆破半小 $\iff n-m\le2$）。$X$ 光滑 + $f$ 半小时 $Rf_*\QQ_X[\dim X]$ 反常，分解只剩相关层 $A_{\mathrm{rel}}$（定义 8.11）：$Rf_*\IC_X\cong\bigoplus_{\alpha\in A_{\mathrm{rel}}}\IC_{S_\alpha}(L_\alpha)$，并由此得 $\End_{\mathrm{Perv}(Y)}(Rf_*\QQ_X[\dim X])$ 半单（Schur + Wedderburn 式的结论）。
5. **Springer 消解作为范例（p.25）。** $SL_2$：$\cN=\{x\in\mathfrak{sl}_2\mid\det x=0\}$，$f\colon T^*\PP^1\to\PP^1$，由几个 stalk 即得 $f_*\QQ[-2]\cong\IC_{\cN}\oplus\IC_{\{0\}}$、$\End(\mathcal S)\cong\QQ[\ZZ/2]$。一般约化 $G$：$T^*G/B\to\cN$ 是矩映射，$\mathcal S=\pi_*\QQ[\dim T^*G/B]$ 满足 $\End(\mathcal S)\cong\QQ[W]$，从而 $\mathcal S\cong\bigoplus_{\rho\in\mathrm{Irr}W}\IC_{S_\rho}(\CC)\otimes V_\rho$——$W$ 的不可约表示实现在 Springer 消解纤维的上同调里；$SL_n$ 情形按分拆 $P$ 指标化，$\Hom(\IC(O_P),\mathcal S)\cong V_P$。

## ② 新增术语表

| 英文 | 译名 | 说明 |
| --- | --- | --- |
| monad | 单子 | glossary 未收；$T=\Res\circ\Ind$ |
| Barr–Beck theorem | Barr–Beck 定理 | 单子与代数的刻画定理，见 ④ |
| transporter | 传输子 | 底本 7.7 的临时术语 $(Y:W)$，随文直译 |
| cotensoring | 余张量化 | $\Hom(V,X):=V^{\vee}\otimes X$ |
| internal Hom | 内 Hom | 刚性张量范畴中 $\Hom(A,B)$ 的对象化 |
| $R$-point | $R$-点 | $\Hom^{\otimes}(F,G)(R)$，用以把 $\Hom^{\otimes}$ 写成群概形 |
| Deligne tensor product | Deligne 张量积 | 朴素张量积 $\cC\otimes_kR$ 的饱和 |
| essentially surjective | 本质满 | 等价函子的条件之一 |
| comodule | 余模 | $A^{\vee}$-余模与 $A$-模的对应 |
| formal (complex) | 形式型（复形） | 同构于 $\bigoplus_i\cH^i[-i]$ |
| perverse cohomology | 反常上同调 | ${}^p\cH^i$ |
| relevant (stratum) | 相关的（层） | $A_{\mathrm{rel}}$，见 Q15 |
| geometric origin | 几何起源 | 紧合映射前推常值层的直和项 |
| Springer sheaf | Springer 层 | $\mathcal S=\pi_*\QQ[\dim T^*G/B]$ |
| blow-up / exceptional divisor | 爆破 / 例外除子 | 例 8.5 |
| submersion | 淹没 | p.22「光滑映射」的复几何说法 |
| moment map | 矩映射 | $T^*G/B\to\mathfrak g^*$ 的辛几何身份 |
| sign rule (trivial / Koszul) | 符号规则（平凡 / Koszul） | 脚注 25 的对称结构 |
| regular representation | 正则表示 | 引理 7.8 中 $P=P'$ 的几何含义 |

## ③ 底本笔误

| # | 位置 | 原文 | 处理 |
| --- | --- | --- | --- |
| 1 | p.20 | 伴随公式左端作 $\Hom_{\Rep_G}(\Ind_e^G,\Ind_e^G V)$，漏印第一个 $V$（页面图 $\Ind_e^G$ 后直接逗号） | 补为 $\Hom_{\Rep_G}(\Ind_e^GV,\Ind_e^GV)$；右端首变元为 $V$，文义唯一 |
| 2 | pp.22–23 | 直像记号混用：$Rf^i_*\QQ_X$、$R^i_*\QQ_X$（p.23 同页另处作 $R^qf_*$、$R^kf_*$） | 统一订正为 $R^if_*$、$R^i\pi_*$ |
| 3 | p.24 | Thm 8.7 Chevalley 作「closed subvariety of $X$」 | 订正为 of $Y$：该集合 $\{y\in Y\mid\dim f^{-1}(y)\ge k\}$ 在 $Y$ 中 |
| 4 | p.23 | Thm 8.4 标题作「Harder Lefschetz theorem」 | 订正为「硬 Lefschetz」（页边与后文同误，属笔误） |
| 5 | p.24 | 例 8.5 末式第三项 $Rf_*\QQ_x[2]$，小写 $x$ | 页面图确印小写，照排；疑为 $X$ 之误，登记待核，不改动 |
| 6 | p.21 | 定义 7.4 中一般 $V$ 写 $V\otimes X:=\gamma(V)\otimes X$，而上文该等价函子记作 $c$ | 照排（同一函子的两种记法），加 `\yizhuw` 说明 |

## ④ 译注清单

- `\ofn`（原文脚注，s07 四则）：脚注 23「定理对任何域 $k$ 成立，但漂亮应用要求特征 $0$」；脚注 24「有些人用『张量范畴』只指幺半范畴」；脚注 25「这是数据：分次向量空间张量积的对称结构有平凡 / Koszul 两种符号规则」；脚注 26「（TODO：我不确定这里发生了什么。）」。
- `\ofn`（s08 两则）：脚注 27「作为流形 $X\cong\mathbb{CP}^2\#\mathbb{CP}^2$」；脚注 28「对 $W$ 可在正特征非模特征下工作；模特征下换成奇偶层」。
- `\yizhu`（有来源，2 处）：s07 定理 7.1 的证明思路处，说明 Barr–Beck 定理（来源：Mac Lane, *Categories for the Working Mathematician*, §VI.7）；s07 术语表 7.2 处，说明「张量范畴」歧义按 Deligne–Milne 的用法（来源：Deligne–Milne, *Tannakian Categories*, LNM 900 (1982), §2）。
- `\yizhuw`（无外部依据，7 处）：s07 四则——bingo 引语的语境；$\gamma$ 与 $c$ 记号不一；引理 7.8 证明末行 $(\omega X)^{\vee}\otimes V$ 按内 Hom 恒等式应为 $\otimes X$，且该证明本是速记（回应 Q14）；§7 通篇只给思路、不补证。s08 三则——定理 8.4 未交代 $L$（应为 $\PP^n$ 上丰沛线丛）；定义 8.11「相关」的含义；TODO 处 $L_\alpha$ 应为 $S_\alpha$ 上局部系统（回应 Q15）。
- 原文 `(TODO: …)` 一律译作「（TODO：…）」并保留原位：p.22 脚注 26、p.24 定义 8.11 后各一处。

## ⑤ 存疑

**0 条。** Q12（张量范畴歧义）以 `\yizhu` 引 Deligne–Milne 结清；Q14（引理 7.8 只给思路）照译并标注速记；Q15（$A_{\mathrm{rel}}$ 的 $L_\alpha$ 为 TODO）保留原文并加 `\yizhuw`。p.24 例 8.5 末项小写 $x$ 已按页面图照排并登记于 ③-5，不影响译文成立。

## ⑥ 自检结果

```
$ python 工程文件/tools/check_section.py s07 s08
[s07] OK (no ! errors)
[s08] OK (no ! errors)
```

- 汉字数：s07 2630，s08 2872，合计 5502（不含标点与公式；底本两节分别为 1599、1629 词，约 1.6–1.8 汉字/词）。
- 编号条目：s07 为 7.1–7.9（定理 7.1、术语表 7.2、定义 7.3–7.5、引理 7.6、定义 7.7、引理 7.8、定义 7.9，与底本一致，无跳号）；s08 为 8.1–8.12（定理 8.1、例 8.2、定理 8.3、定理 8.4、例 8.5、定义 8.6、定理 8.7、命题 8.8、例 8.9、例 8.10、定义 8.11、例 8.12）。全部用 `\numthm{...}` 紧贴 `\begin`。
- 页锚：s07 为 20、21、22（p.20 在节首，p.21 在「张量性」段前，p.22 在引理 7.8 前）；s08 为 22、23、24、25（p.22 在节首，因 §8 起于 p.22 末；p.23 在定理 8.1 前；p.24 在例 8.5 前；p.25 在「我们希望所有层都能这样出现」段前）。pp.20–25 每页各一次。
- 环境与体例：定理 / 命题 / 引理 / 定义 / 例；原文两处无编号 Remark 用 `\textbf{注。}`；两处 run-in 小标题用 `\textbf{非光滑情形。}`、`\textbf{半小映射。}`；显示公式一律 `\[ ... \]`，无 `$$`、无 `\bf/\rm`。
- 交叉引用：仅节内用 `\ref{thm:8.1}`、`\ref{thm:8.3}`、`\ref{ex:8.10}` 等；对命题 6.12、6.14 与推论 6.21 因 s06 尚是 stub、标签未知，按底本编号写文字引用。
- 编排说明：例 8.12 只包含 $SL_2$ 一段；其后「更一般地，设 $G$ 是约化群……」按新段落排（底本此处无环境边界可依，段落序号与原文一致）。
- **字数说明（供主控校准）：** 按 lead 的校准（逐句对应、不凑字），两节分别约 877、718 汉字/页，与 s04 报告所记的密度（约 635 字/页，且其作者亦说明 6500–8500 字须增写底本没有的内容）处于同一量级；如需加长，请明示允许的增写范围。

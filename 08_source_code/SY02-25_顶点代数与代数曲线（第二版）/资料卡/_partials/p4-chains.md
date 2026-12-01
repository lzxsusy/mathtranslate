# p4 论证链（Part IV：第 16–20 章 + 附录 A）

> 链中「(p.xxx)」为原书页；卡片 id 见 `p4-concepts.tsv` / `p4-statements.tsv`。

## 链 1 经典 Drinfeld–Sokolov 约化：从泊松流形到 oper 空间，再到量子 W-代数

**问题** 为什么「oper 空间上的函数环」既是经典 W-代数，又是量子 W-代数在 $k\to\infty$ 时的极限？约化究竟在哪一步发生，为什么约化完还剩一个泊松结构？

**起点** 泊松流形 $\hat\fg^*_1$ 及其上的顶点泊松结构 $\Sym'(v_1(\fg))$（p.271 起，§16.2–16.4）。这一步只提供「可约化的原料」：一个带 $LN_+$ 哈密顿作用的泊松空间。

**步骤**
1. **抽象的约化机制**（16.7.2，p.285）：对泊松代数 $P$ 与对合理想 $I$，取 $I/I^2$-不变元 $(P/I)^{I/I^2}$，它自动带泊松代数结构，称为 $P$ 被 $I$ 的哈密顿约化。要点是：$I$ 不是泊松理想，商 $P/I$ 一般不是泊松代数；必须再取不变元才回到泊松世界。
2. **把机制用到 DS 情形**（p.286）：按 $LN_+$ 的哈密顿作用、关于轨道 $\chi\in(L\fn_+)^*\simeq L\fn_-dt$ 约化 $\hat\fg^*_1$，这就是经典 Drinfeld–Sokolov 约化（`SY02-25.concept.classical-drinfeld-sokolov-reduction`）。
3. **算清商是什么**：引理 16.7.5 说 $LN_+$ 在 $\mu^{-1}(\chi)$ 上作用自由、商同构于 $L\mathfrak a_+$；命题 16.7.6（p.287）进一步把它认成去心圆盘上的 oper 空间 $\Op_\fg(D^\times)$——于是 oper 空间获得泊松结构。关键一步是 (16.7.1)：$\chi$ 的 $LB_+$-轨道同构于 $L\mathbf O$（$\mathbf O$ 是 $H=B_+/N_+$-主齐性空间），而 $LH$ 单传递作用，故 $\mu^{-1}(\chi)/LN_+\simeq\mu^{-1}(L\mathbf O)/LB_+$，右端按 §16.6.7 的 oper 描述即为 $\Op_\fg(D^\times)$。
4. **与经典 W-代数对齐**（16.8.4，p.289）：引理 16.8.1 说明 $\mathcal W_\infty(\fg)=H^0(C^\bullet_\infty(\fg))$ 是顶点泊松代数、其余上同调为零（证明 16.8.2 用「$\C[\mathbf k^{-1}]$-自由复形各特殊化除 $H^0$ 外消没 ⇒ 整体亦然」归约到子复形 $C^\bullet_{\mathbf k}(\fg)_0$）；再由推论 15.4.6 把 $\mathcal W_\infty(\fg)$ 等同于商 $\mathcal C(\fg)=\mathcal C'(\fg)/N_+[[t]]$ 上的函数环，最后经 $\mathcal C(\fg)\simeq\Op_\fg(D)$ 与 $\Aut\OO$-作用的比较，得到等变同构 $\mathcal W_\infty(\fg)\simeq\Fun\Op_\fg(D)$。
5. **量子侧接上**：量子 Drinfeld–Sokolov 约化（p.247）给出 BRST 复形 $(C^\bullet_k(\fg),d)$，其第 0 上同调是量子 W-代数 $\mathcal W_k(\fg)=\mathcal H^0_k(\fg)$（p.249）；$k\to\infty$ 的极限正是第 4 步的 $\mathcal W_\infty(\fg)$。

**收口** 16.7.2 提供约化的抽象机器，16.7.6 把约化的结果认成 oper 空间，16.8.4 把 oper 空间上的函数环认成经典 W-代数；三张卡串起来看，「经典与量子 DS 约化的比较」（§16.8 标题）其实是同一个 oper 空间在两边的两次现身。整条链只用一个几何对象 $\Op_\fg(D)$ 作支点，把「约化」与「极限」两件事变成同一件事。

**反事实** 若绕开 oper、直接算 $\mathcal W_k(\fg)$ 的生成元与关系，就要重走 §15.2 的 BRST 计算，既看不到 $W$-代数就是 oper 空间函数环这一事实，也无法解释为什么 $\mathcal W_\infty(\fg)$ 会带顶点泊松结构（只能靠引理 16.8.1 的复形论证硬证）。反过来，若只知 16.7.6 说「oper 空间是泊松流形」而不知 16.8.4 的 $\Aut\OO$-等变性，就会把它当成一个普通的泊松流形，丢掉与共形结构（$\Der\OO$ 作用、$\partial$）的全部联系——而正是这部分让 $\mathcal W_k(\fg)$ 成为顶点代数而不只是交换代数。

## 链 2 从 OPE 到因子化代数：手征代数如何整体地活在任何曲线上

**问题** 顶点代数只是真空上的级数（OPE），为什么能整体地放到任意光滑曲线 $X$ 上，还能在模空间上取共形块、最后变成手征 Hecke 代数？

**起点** 手征代数定义 19.3.2（p.339）：右 $\mathcal D$-模 $\mathcal A$ 加上 $\mu:\mathcal A\boxtimes\mathcal A(\infty\Delta)\to\Delta_!\mathcal A$，三条公理是斜对称、Jacobi 与单位。

**步骤**
1. **OPE 的层化**：$\mathcal{Y}^2$（定理 19.2.1，p.334）把 $Y(A,z-w)$ 写成 $D_x^2$ 上的截面；定理 19.3.3 说明对拟共形顶点代数 $V$，层 $\mathcal V^r$ 上的 $\mu=(\mathcal{Y}^2)^r$ 满足手征代数的三条公理。证明的三步正好是三条公理：单位来自真空公理 $Y(|0\rangle,z)=\Id$，斜对称来自 (19.1.3) 与引理 19.2.9，Jacobi 来自 $\omega_{X^3}$ 的 Cousin 消解 (19.3.1)（交错和 = 微分的平方 = 0）。
2. **换成层论语言**：定义 20.1.3（p.353）给因子化代数：$X^I$ 上的拟凝聚层 $\mathcal V_{X,I}$，只在点互不相同处要求黏合同构，另加单位截面 $1\in\mathcal V(X)$。
3. **两个范畴相等**：定理 20.2.5（p.356）断言因子化代数与手征代数等价。正向上取 $\mathcal V^r=\mathcal V\otimes\Omega_X$ 与短正合列 (20.2.1) 得 $\mu$；反向上取 $\mathcal A_2=\ker\mu$、$\mathcal V_2=\mathcal A_2\otimes\omega_{X^2}^{-1}$，用 $i_+i^!M\to M\to j_+j^!M$ 的典范三角还原黏合数据。这条等价说明「手征」并不是新东西，它就是 OPE 的层论形式。
4. **几何化到 Grassmann 簇**：定理 20.3.1（p.358）把 $\mathcal Gr$ 认成「$X$ 上的丛 + 补点上的平凡化」的模空间；定义 20.3.6（p.362）给因子化空间（把拟凝聚层换成 ind-概形、张量积换成笛卡儿积）；命题 20.3.7 说明 Beilinson–Drinfeld Grassmann 簇 $\mathcal Gr_{X,I}\to X^I$ 连同自然同构正是因子化空间。
5. **装进级别 $k$**：§20.5.6（p.372）取 $\mathcal{R}({}^LG)=\bigoplus_\lambda \mathrm{IC}_\lambda\otimes V_\lambda^*$ 与 $A_k(\fg)=\Gamma(\mathcal Gr,\mathcal{R}({}^LG)\otimes\mathcal L^{\otimes k})$，它是顶点代数，且按 §19.3 的手续给出任意 $X$ 上的手征代数 $A_k(\fg)_X^r$——这就是手征 Hecke 代数（`SY02-25.concept.chiral-hecke-algebra`）。

**收口** 链的骨架是「级数 → 层」：19.3.3 把 OPE 变成手征乘法，20.2.5 把因子化代数与手征代数划等号，20.3.7 把因子化这套公理装到 Grassmann 簇上，最后 20.5.6 用 $\Gamma(\mathcal Gr,-)$ 把几何 Satake 的 IC 层读成顶点代数。整条链没有一步需要重新定义 OPE，全部是「换载体、保结构」。

**反事实** 若停在手征代数（19.3.2），只能用 D-模语言谈局部的 $\mu$，Hecke 对应所需的两个投影 $h^\leftarrow,h^\rightarrow$ 与卷积张量积都无处安放——20.5.5 明确指出 $\mathcal H$ 上的张量积正是用 $\mathcal Gr_{X,2}$ 的因子化结构定义的。反过来，若只有因子化代数（20.1.3）而不接 20.2.5，就看不出它与顶点代数的关系，20.1.3 会退化成一堆抽象的黏合公理，无法解释为什么 $\mathcal V_2$ 该取 $\mathcal Y^2$ 的核。

## 链 3 模叠上的局部化与 Hecke 本征层：几何 Langlands 的入口

**问题** 共形块层在模叠上通常不是拟凝聚的，为什么仍然能在模叠上做整体的手征代数、乃至陈述几何 Langlands 猜想？

**起点** 两条口径约定：ch17a:50 声明「本章与下一章中，『模空间』指相应的模叠（在光滑拓扑下）」；ch17b:97 指出共形块层作为 $\OO$-模通常非拟凝聚。所以「层」这条路在模叠上会坏掉。

**步骤**
1. **换载体**：改用余不变量层——它总是拟凝聚的（ch17b:97–98）。这一步把「共形块」的对象从层换成余不变量，代价是要在扭 D-模的框架里工作。
2. **局部化**：定理 17.3.2（p.302）说 $\widetilde{\mathfrak M}_{g,1}$ 上带有 $\Der\KK$ 的传递作用，且与沿 $\widetilde{\mathfrak M}_{g,1}\to\mathfrak M_{g,1}$ 的纤维（$\Aut\OO$-轨道）相容；证明经 ind-群 $\Aut\KK$ 的右作用（由 $z$ 的像决定）与沿 $D_x^\times$ 的「重粘合」实现。传递性正是 Harish–Chandra 局部化能生效的原因：$\Der\KK$-等变的 D-模可以被压到曲线上的对象。
3. **Hecke 对应**：§20.5.1 的 Hecke 对应 $\mathcal Hecke=\{(\mathcal P,\mathcal P',x,\phi)\}$ 与两个投影给出 $H_\lambda(\mathcal F)=h^{\rightarrow}_!(h^{\leftarrow *}(\mathcal F)\otimes\mathrm{IC}_\lambda)$。
4. **本征性**：定义 20.5.2（p.371）把满足 $H_\lambda(\mathcal F)\simeq V^E_\lambda\boxtimes\mathcal F$（且与 ${}^LG$ 的张量积结构相容）的 D-模 $\mathcal F$ 称为以 $E$ 为本征值的 Hecke 本征层（`SY02-25.concept.hecke-eigensheaf`）。
5. **几何 Satake**：定理 20.5.4（p.371）给出 $\{\mathcal Gr$ 上 $G(\OO)$-等变 D-模$\}\simeq \mathrm{Rep}({}^LG)$，$\mathrm{IC}_\lambda\mapsto V_\lambda$；于是 20.5.6 的 $\mathcal{R}({}^LG)=\bigoplus_\lambda \mathrm{IC}_\lambda\otimes V_\lambda^*$ 就是 ${}^LG$ 表示范畴的交换环对象（正则表示 $\Fun{}^LG$）。
6. **扭与断言**：§20.5.7 取 $A_k(\fg)^r_{X,E}=E\times_{{}^LG}A_k(\fg)^r_X\simeq\bigoplus_\lambda \mathcal M^r_{\lambda,k}\otimes(V^E_\lambda)^*$，对其做局部化得 $\widetilde\Delta(A_k(\fg)^r_{X,E})$，断言它是 $\mathcal{M}_G(X)$ 上以 $E$ 为本征值的 Hecke 本征层；若能证其非零，就证明了几何 Langlands 猜想。

**收口** 链的主线是「坏掉的层 → 余不变量 → 局部化 → Hecke 算子 → 本征层」。注意 20.5.4（几何 Satake）与 17.3.2（局部化）各管一段：前者把 $\mathcal Gr$ 上的等变 D-模翻译成 ${}^LG$ 的表示，后者把 $\Der\KK$ 的作用变成曲线上的手征代数；两者在 20.5.6 的 $A_k(\fg)=\Gamma(\mathcal Gr,\mathcal R\otimes\mathcal L^{\otimes k})$ 处汇合，这正是「手征 Hecke 代数」这个名字的由来。

**反事实** 若坚持用共形块层在模叠上取截面，第一步就会卡住：层非拟凝聚，无法在 $\mathfrak M_{g,1}$ 上做拟凝聚层的运算（张量、推前、局部化都失去良定义）。若跳过 17.3.2 的传递性，只把 $\Der\KK$ 当成一个普通的李代数作用，就得不到「模叠上的 D-模 ↔ 曲线上的手征代数」这一对应，20.5.7 的局部化 $\widetilde\Delta$ 也就没有定义域。反过来，若只用 17.3.2 的局部化而不接 20.5.4，Hecke 算子 $H_\lambda$ 缺少 $\lambda\mapsto \mathrm{IC}_\lambda\mapsto V_\lambda$ 这条标号链，本征值 $V^E_\lambda$ 无从谈起。

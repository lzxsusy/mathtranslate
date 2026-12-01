# 摘录与导读

三段摘录对应这篇的三层结构：引言里的纲领（p.1）、主陈述（p.8）、证明策略（p.11）。均为译文摘要，不是逐字直译；英文原句见各卡片的 `sources.quote`。

[p.1] Ben-Zvi–Nadler 的出发点是：经典 Springer 理论把 Weyl 群的表示实现为幂零锥 $\mathcal N$ 与 Lie 代数 $\mathfrak g$ 上的反常层，而 Grothendieck–Springer 消解 $\mu_g:\tilde{\mathfrak g}\to\mathfrak g$ 是这一实现里「小映射」的典范例子——它限制到正则半单轨迹上恰是 $W$-覆叠。作者要把这套机器搬到椭圆曲线上：底流形换成度零半稳定的 $G$-丛模叠 $\Bun_G(E)$，消解换成 $B$-丛到 $G$-丛的诱导映射 $\mu_E:B_E\to G_E$，Weyl 群换成椭圆 Weyl 群 $W_E=(\pi_1(E)\otimes\Lambda_H)\rtimes W$。三条曲线（有理、尖点、结点、椭圆）被并列成一张表：$\mathfrak g$、$\mathfrak g$ 的对偶、$G$ 本身、$\Bun_G(E)$ 依次替换，而「小性」是贯穿始终的那条性质。作者的野心写在摘要里：椭圆 Weyl 群的（有限维）表示应当全嵌入 $\Bun_G(E)$ 上幂零支撑的反常层——这是几何 Langlands 在椭圆曲线上「很小但有意思」的一块。

[p.8] 主定理把两件事分开说。第一，$\mu_E:B_E\to G_E$ 是小映射（§2 的定义：可表、紧合、满，且对每个 $k>0$ 有 $\operatorname{codim}f(X_k)>2k$），证明推迟到 §4。第二，$\mu_E$ 限制到正则半单轨迹 $G^{\mathrm{rs}}_E$ 上退化为 $W$-覆叠 $H^r_E\to H^r_E/W$ 的拉回——也就是说，椭圆 Springer 消解在「非奇异」的地方只是一个 $W$-商，全部内容都在奇异轨迹上方。紧接着的推论给出层的版本：对 $H_E$ 上有限秩 $W$-等变局部系统 $L$，$S_{E,L}=\mu_{E!}\nu_E^*L$ 是其正则半单限制的中间扩张，且 $\operatorname{End}(S_{E,L})\cong\operatorname{End}_{\operatorname{Loc}(H_E)}(L)\rtimes\mathbb C[W]$，于是 $S_E$ 全忠实。这里的「不需要 Laumon 紧化」值得记住：在度零半稳定处，$B$-丛的度被诱导 $H$-丛的度钉死，$p_E$ 已经紧合，椭圆曲线把所有技术包袱都省掉了。

[p.11] §4 的证明策略只有两句，但决定了整篇的骨架。第一句：若 $f:X\to Y$ 紧合满，存在开子集 $V\subset Y$ 使 $f$ 在 $V$ 上有限，且 $f$ 在补集 $X'=X\setminus U$ 上（$U=X\times_YV$）半小，则 $f$ 整体小——因为有限映射的纤维是 0 维，不贡献 $k>0$ 的层，半小性只需在补集上验证。第二句：要证补集上半小，只需证交叉纤维 $Z=X'\times_{Y'}X'$ 的每个不可约分量维数不超过 $\dim Y$。对 $\mu_E$ 而言，补集是奇异轨迹，$Z_X=B_X\times_{G_X}B_X$ 的不可约分量被证明与 $W$ 一一对应、每个维数 0（Lemma 4.5），再用 $q_1$ 在分量上的等维纤维（Lemma 4.6）把维数控制接到 $\mu_E$ 的纤维上。最后一段转向奇异支撑：由于 Hitchin 映射经 $\mathfrak b^*\to\mathfrak h^*$ 分解，$S_{E,L}$ 的奇异支撑只能落在幂零锥内——这一步把「椭圆 Springer 层」和「整体幂零锥」锁在一起。

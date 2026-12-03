# hav04 资料卡全量清单

> 本文件由 `tools/make_taxonomy.py` 从 `index.jsonl` 生成，勿手改；改卡后先跑 `tools/build_index.py` 再跑本脚本。

共 **71 张**，`status` 全部为 `dev`，`rights` 全部为 `rewritten`。

## 轨道 × 类型

| 轨道 | 概念 | 推导 | 校订 | 例子 | 小计 |
|---|---:|---:|---:|---:|---:|
| A | 3 | 0 | 0 | 0 | 3 |
| 1 | 25 | 7 | 3 | 5 | 40 |
| 2 | 14 | 1 | 2 | 0 | 17 |
| 8 | 8 | 1 | 1 | 1 | 11 |

## 轨道 A｜跨篇基础：阿代尔、约化群、抛物子群、Hodge 结构

| id | 类型 | 标题 | 印刷页 |
|---|---|---|---|
| `hav04/concept/adele-ring-and-adelization` | 概念 | 阿代尔环与阿代尔化 | 7 |
| `hav04/concept/inner-twisting-local-invariants` | 概念 | 内扭与局部不变量 $\operatorname{inv}_v$ | 143 |
| `hav04/concept/parabolic-subgroup-levi-decomposition` | 概念 | 抛物子群与 Levi 分解 | 16 |

## 轨道 1｜第 1 章 迹公式导论

| id | 类型 | 标题 | 印刷页 |
|---|---|---|---|
| `hav04/concept/automorphic-representation-restricted-tensor-product` | 概念 | 自守表示与限制张量积 | 8–9 |
| `hav04/concept/cuspidal-automorphic-datum-x` | 概念 | 尖点自守数据 $\mathfrak X$：谱侧的「$\mathcal O$-类」 | 55–56 |
| `hav04/concept/cuspidal-spectrum-discrete-decomposition` | 概念 | 尖点函数与尖点谱的离散分解 | 55 |
| `hav04/concept/eisenstein-series-definition-and-convergence` | 概念 | Eisenstein 级数：形式定义、交织算子与收敛域 | 27 |
| `hav04/concept/gm-family-and-cm-operator` | 概念 | $(G,M)$-族与 Arthur 的 $c_M$ 算子：把加权轨道积分和加权特征标装进同一框架 | 79–80 |
| `hav04/concept/invariant-trace-formula-if` | 概念 | 不变迹公式：$I(f)$ 的几何展开与谱展开（定理 23.4） | 131–135 |
| `hav04/concept/invariant-trace-formula-k-groups` | 概念 | K-群上的不变迹公式 | 189 |
| `hav04/concept/lemma-8-2-parabolic-partition` | 概念 | 引理 8.2：标准抛物子群给出的 $G(\mathbb Q)\backslash G(\mathbb A)$ 划分 | 32 |
| `hav04/concept/positive-gm-orthogonal-set` | 概念 | 正 $(G,M)$-正交集：凸包示性函数的 Fourier 变换 | 80–81 |
| `hav04/concept/selberg-trace-formula-compact-quotient` | 概念 | 紧商空间的 Selberg 迹公式 | 3–5 |
| `hav04/concept/stable-conjugacy-k-groups` | 概念 | K-群的稳定共轭与拟分裂内扭 | 189 |
| `hav04/concept/stable-trace-formula` | 概念 | 稳定迹公式（推论 29.10(b)） | 198 |
| `hav04/concept/strong-approximation-finite-double-cosets` | 概念 | 强逼近与有限双陪集分解 | 7 |
| `hav04/concept/theorem-15-1-weighted-character-expansion` | 概念 | 定理 15.1：加权特征标展开与截断谱积分 | 70 |
| `hav04/concept/theorem-19-1-unipotent-geometric-expansion` | 概念 | 定理 19.1：幂幺几何展开与系数 $a^M(S,u)$ | 95 |
| `hav04/concept/theorem-20-5-paley-wiener-multiplier` | 概念 | 定理 20.5：Paley–Wiener 乘子与 $P^T(B,f)$ 多项式 | 103 |
| `hav04/concept/theorem-24-1-shimura-cohomology` | 概念 | 定理 24.1：志村簇上 Hecke 算子迹的几何展开 | 139 |
| `hav04/concept/theorem-25-1-dkv-transfer` | 概念 | 定理 25.1（DKV）：局部转移函数与温表示的单射 | 145 |
| `hav04/concept/theorem-26-1-base-change-gln` | 概念 | 定理 26.1：$GL(n)$ 的基变换 | 162 |
| `hav04/concept/theorem-7-2-langlands-eisenstein` | 概念 | 定理 7.2（Langlands）：Eisenstein 级数的解析延拓与谱分解 | 28 |
| `hav04/concept/truncated-eisenstein-inner-product-asymptotics` | 概念 | 截断 Eisenstein 级数内积的渐近公式（定理 21.1） | 109–111 |
| `hav04/concept/truncated-kernel-jt-functional` | 概念 | 截断核 $k^T$ 与泛函 $J^T(f)$ | 23 |
| `hav04/concept/truncation-operator-lambda-t` | 概念 | 截断算子 $\Lambda^T$：把 $L^2_{P\text{-}\mathrm{cusp}}$ 投影出来 | 58–60 |
| `hav04/concept/weighted-orbital-integral-jm` | 概念 | 加权轨道积分 $J_M(\gamma,f)$：把不变测度乘上 $v_M(x)$ | 87–89 |
| `hav04/concept/weighted-orbital-integral-vp` | 概念 | 加权轨道积分 $J_{\mathfrak o}(f)$ 与权函数 $v_P$ | 54–55 |
| `hav04/correction/p01a-quaternion-isomorphism-class-word-order` | 校订 | p.12 §3：四元数代数唯一性句的所属对象错位 | 12 |
| `hav04/correction/p01f-spectral-side-term` | 校订 | §30「谱边」应为「谱侧」 | 203 |
| `hav04/correction/p01f-subset-associated-clause` | 校订 | §30「它与连通分支」缺谓语，子集定义断了 | 204 |
| `hav04/deriv/conjugation-formula-for-j` | 推导 | 分布 $J$ 的共轭变换公式（定理 9.4） | 44–45 |
| `hav04/deriv/jt-polynomial-in-truncation-parameter` | 推导 | 定理 9.1：$J^T(f)$ 关于截断参数 $T$ 的多项式性 | 39–42 |
| `hav04/deriv/proposition-13-3-cancellation` | 推导 | 命题 13.3：部分截断算子的抵消性质 | 63 |
| `hav04/deriv/reduction-to-basic-identities` | 推导 | 稳定化定理的证明路线：归约到基本恒等式 | 197–198 |
| `hav04/deriv/regularizing-degenerate-weighted-orbital-integral` | 推导 | 退化 $\gamma$ 的加权轨道积分：用 $a\gamma$ 逼近并减去对数发散 | 90–93 |
| `hav04/deriv/tau-partition-identity-8-3` | 推导 | 推导 (8.3)：$\tau^P_{P_1}\widehat\tau_P$ 的抛物分块展开 | 34–35 |
| `hav04/deriv/theorem-23-4-proof-skeleton` | 推导 | 推导定理 23.4：不变迹公式的几何与谱展开 | 133 |
| `hav04/example/gl2-weighted-orbital-integral-gamma-one` | 例子 | $GL(2)$、$M=M_0$、$\gamma=1$ 的加权轨道积分 | 92 |
| `hav04/example/gln-o-classes-characteristic-polynomial` | 例子 | $GL(n)$ 的 $\mathcal O$-等价类与特征多项式 | 46 |
| `hav04/example/gln-satake-parameters` | 例子 | GL(n) 的非分歧表示与 Satake 参数 | 159 |
| `hav04/example/gln-standard-parabolic-partition` | 例子 | $GL(n)$ 的标准抛物子群与有序分拆 | 16 |
| `hav04/example/sl3-standard-parabolic-cones` | 例子 | SL(3) 的标准抛物子群：根锥与半群分解 | 22 |

## 轨道 2｜第 2 章 志村簇导论

| id | 类型 | 标题 | 印刷页 |
|---|---|---|---|
| `hav04/concept/abelian-type-shimura-variety` | 概念 | 本原阿贝尔型与阿贝尔型志村簇 | 297–298 |
| `hav04/concept/cm-field-and-cm-type` | 概念 | CM 域、CM 型与全虚元素 | 301–302 |
| `hav04/concept/cm-main-theorem` | 概念 | 复乘主定理 | 309 |
| `hav04/concept/connected-shimura-datum` | 概念 | 连通志村数据 $(G,D)$ 与算术局部对称簇 | 264–265 |
| `hav04/concept/hermitian-symmetric-domain` | 概念 | 厄米对称域：非紧型厄米对称空间 | 237–241 |
| `hav04/concept/hodge-type-shimura-variety` | 概念 | Hodge 型志村簇 | 287 |
| `hav04/concept/honda-tate-theorem` | 概念 | Honda–Tate 定理 | 326 |
| `hav04/concept/langlands-rapoport-conjecture` | 概念 | Langlands–Rapoport 猜想 | 338 |
| `hav04/concept/pel-datum-and-moduli` | 概念 | PEL 数据与 PEL 型志村簇 | 294–296 |
| `hav04/concept/reflex-field-and-reflex-norm` | 概念 | 反射域与反射范数 | 309 |
| `hav04/concept/shimura-datum-and-variety` | 概念 | 志村数据与志村簇 $\operatorname{Sh}(G,X)$ | 272–275 |
| `hav04/concept/shimura-taniyama-formula` | 概念 | 志村–谷山公式 | 306 |
| `hav04/concept/siegel-modular-variety` | 概念 | Siegel 模簇：辛空间 $\mathrm{GSp}(\psi)$ 的志村簇 | 284–286 |
| `hav04/concept/zero-dimensional-shimura-variety` | 概念 | 零维志村簇与连通分支的集合 | 278 |
| `hav04/correction/p02b-automorphisms-word-order` | 校订 | §10「各自同构」应为「自同构」 | 303 |
| `hav04/correction/p02b-nancago-note` | 校订 | 参考文献译注误判：Nancago 不是笔误 | 347 |
| `hav04/deriv/shimura-double-coset-decomposition` | 推导 | 引理 5.13：志村簇的双陪集分解与拓扑 | 274 |

## 轨道 8｜第 8 章 基本引理的陈述

| id | 类型 | 标题 | 印刷页 |
|---|---|---|---|
| `hav04/concept/compactified-jacobian-singular-curve` | 概念 | 紧化 Jacobian 簇与奇异曲线（酉群情形） | 611 |
| `hav04/concept/fundamental-lemma-statement` | 概念 | 基本引理的陈述：κ-轨道积分与稳定轨道积分相等 | 607 |
| `hav04/concept/hyperspecial-maximal-compact-subgroup` | 概念 | 超特殊极大紧子群 | 600 |
| `hav04/concept/lie-algebra-reduction` | 概念 | 李代数归约：把基本引理化到单位元附近的多项式恒等式 | 609 |
| `hav04/concept/tate-nakayama-isomorphism` | 概念 | Tate–Nakayama 同构 | 605–606 |
| `hav04/concept/topological-jordan-decomposition-descent` | 概念 | 拓扑 Jordan 分解与基本引理的下降 | 608–609 |
| `hav04/concept/transfer-factor-base-point` | 概念 | 转移因子与基点问题：基本引理表述中缺失的那一步 | 609 |
| `hav04/concept/unramified-endoscopic-group` | 概念 | 非分歧内窥群 | 601 |
| `hav04/correction/p08-different-ideal-term` | 校订 | §8.1「不同理想」应为「差积」 | 609 |
| `hav04/deriv/topological-jordan-descent` | 推导 | 基本引理的下降：拓扑 Jordan 分解如何把 $\gamma$ 化到幺幂情形 | 608–609 |
| `hav04/example/tate-nakayama-u1-computation` | 例子 | 例 5.4：$U_E(1)$ 的 Tate–Nakayama 计算与特征标 $\kappa$ | 605–606 |

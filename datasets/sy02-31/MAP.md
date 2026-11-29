# sy02-31 · 页码地图（印刷页 → 卡片）

由 `tools/gen_map.py` 从卡片 `sources[].pages` 生成；印刷页为底本页眉，
`pdf_pages = pages + 13`。同一张卡可覆盖多页，表中取最小页。

## §1 Dat：局部 Langlands 参数的模空间（pp.3–37）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.7 | `sy02-31/concept/framed-deformation-ring` 加框架形变环与形式邻域 | concept |
| p.9 | `sy02-31/concept/discretized-weil-group` 离散化 Weil 群 $W^0_F$ | concept |
| p.9 | `sy02-31/concept/z1-parameter-space` 局部 Langlands 参数的模空间 $Z^1$ | concept |
| p.11 | `sy02-31/concept/generalized-reductive-group-scheme` 广义约化群概形 | concept |
| p.11 | `sy02-31/concept/tame-parameter-scheme` 驯顺玩具模型 $X_{H,1}$ | concept |
| p.16 | `sy02-31/concept/connected-components-of-z1` $Z^1$ 的连通分支 | concept |
| p.18 | `sy02-31/deriv/reduction-to-tame-case` 归约到驯顺参数 | derivation |
| p.27 | `sy02-31/concept/coarse-moduli-quotient` 粗模空间与 GIT 商 | concept |
| p.33 | `sy02-31/concept/hom-scheme-finiteness` Hom-概形的有限性与 $\mathrm{Fr}$-赋值 | concept |
| p.34 | `sy02-31/concept/fs-comparison-map` 游历代数与 Bernstein 中心的比较 | concept |

## §2 Zhu：参数叠上的凝聚层（pp.39–123）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.41 | `sy02-31/concept/monoidal-derived-category` 幺半群的导出范畴 | concept |
| p.45 | `sy02-31/concept/derived-representation-space` 导出表示空间 $R_{\Gamma,M}$ | concept |
| p.51 | `sy02-31/concept/parameter-stack` 算术 Langlands 参数叠 | concept |
| p.57 | `sy02-31/concept/continuous-representation-space` 连续表示空间 $R^c_{\Gamma,M}$ | concept |
| p.70 | `sy02-31/concept/coherent-sheaf-parameter-stack` 参数叠上的凝聚层 | concept |
| p.79 | `sy02-31/concept/spectral-parabolic-induction` 谱抛物诱导 | concept |
| p.84 | `sy02-31/concept/global-parameter-stack` 整体 Langlands 参数叠 | concept |
| p.91 | `sy02-31/concept/derived-satake-isomorphism` 导出 Satake 同构 | concept |
| p.99 | `sy02-31/concept/coherent-springer-sheaf` 凝聚 Springer 层 | concept |
| p.102 | `sy02-31/concept/categorical-local-langlands` 范畴局部 Langlands 对应 | concept |
| p.111 | `sy02-31/concept/cohomology-shtuka-moduli` shtuka 模空间的上同调 | concept |

## §3 Fargues–Scholze：曲线上的丛模空间与 Langlands 纲领（pp.125–165）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.126 | `sy02-31/concept/artin-v-stack` Artin $v$-叠：$v$-拓扑、菱形与 $\mathrm{Bun}_G$ 的定义 | concept |
| p.129 | `sy02-31/concept/bun-g` $\mathrm{Bun}_G$：Fargues–Fontaine 曲线上的 $G$-丛叠 | concept |
| p.130 | `sy02-31/concept/hn-stratification` Harder–Narasimhan 分层与 $\mathrm{Bun}_G$ 的拓扑 | concept |
| p.138 | `sy02-31/concept/local-hecke-stack` 局部 Hecke 叠 $\mathcal Hck^I_G$ 与 $\mathrm{Bun}_G$ 的「好看图表」 | concept |
| p.144 | `sy02-31/concept/satake-category` Satake 范畴 $\mathrm{Sat}^I_G(\Lambda)$：有界、ULA、平坦反常 | concept |
| p.147 | `sy02-31/concept/geometric-satake-correspondence` 几何 Satake 对应：$\Rep_\Lambda({}^LG^I)\simeq\mathrm{Sat}^I_G(\Lambda)$ | concept |
| p.152 | `sy02-31/concept/spectral-action` Langlands 参数叠与谱作用 | concept |
| p.158 | `sy02-31/concept/categorical-geometric-langlands` 范畴几何化猜想：$\mathrm{Coh}_{Nilp}(\mathrm{LocSys}_{\widehat G})\simeq D_{lis}(\mathrm{Bun}_G)^{\omega}$ | concept |
| p.162 | `sy02-31/concept/arinkin-gaitsgory-singular-support` Arinkin–Gaitsgory 奇异支撑与 $\mathrm{Coh}_{Nilp}(\mathrm{LocSys}_{\widehat G})$ | concept |

## §4 Emerton–Gee–Hellmann：范畴 $p$-进 Langlands（pp.167–419）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.199 | `sy02-31/concept/banach-phi-gamma-stack` Banach $(\varphi,\Gamma)$-模叠 $\mathcal X_d$ | concept |
| p.199 | `sy02-31/deriv/banach-stack-construction` 从 $(\varphi,\Gamma)$-模构造叠 $\mathcal X_d$ | derivation |
| p.203 | `sy02-31/concept/robba-ring` Robba 环 $\mathcal R_F$ 与解析 $(\varphi,\Gamma)$-模 | concept |
| p.207 | `sy02-31/concept/analytic-phi-gamma-stack` 解析 $(\varphi,\Gamma)$-模叠 $\mathfrak X_d$ | concept |
| p.219 | `sy02-31/concept/de-rham-stack` de Rham 子叠与 $(\varphi,N)$-模模型 | concept |
| p.226 | `sy02-31/concept/drinfeld-compactification` Drinfeld 型紧化 $\overline{\mathfrak X}_P$ 与 $\widetilde{\mathfrak X}_P$ | concept |
| p.246 | `sy02-31/concept/categorical-p-adic-langlands` 范畴 $p$-进局部 Langlands 猜想：$\mathfrak A$ 与 $\mathfrak A^{\mathrm{rig}}_G$ | concept |
| p.266 | `sy02-31/concept/known-cases-categorical-ll` 范畴 $p$-进 Langlands 的已知情形 | concept |
| p.339 | `sy02-31/concept/c-group` $C$-群 ${}^cG$ 与 $L$-参数叠 $\XX_{G,F}$ | concept |
| p.340 | `sy02-31/concept/categorical-ll-ell-neq-p` $\ell\ne p$ 的范畴 Langlands 猜想 | concept |
| p.344 | `sy02-31/concept/shimura-cohomology-categorical` 志村簇上同调的范畴 Langlands 公式 | concept |
| p.351 | `sy02-31/concept/eigenvariety` 特征簇 $\mathcal E(G,K^p)$ 与局部化凝聚层 | concept |
| p.372 | `sy02-31/concept/semi-orthogonal-decomposition` 稳定 $\infty$-范畴的半正交分解（附录 A.8） | concept |
| p.375 | `sy02-31/concept/ind-coherent-sheaves` ind-凝聚层、pro-凝聚层与 $I$-进完备环上的模（附录 B） | concept |
| p.397 | `sy02-31/concept/smooth-representations-oo-g` 光滑表示与 $\OO[[G]]$-模：$D(\mathrm{sm}\,G)$ 的 $\infty$-范畴模型（附录 E） | concept |

## §5 Ben-Zvi–Chen–Helm–Nadler：凝聚与可构造局部 Langlands 之间（pp.421–470）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.421 | `sy02-31/concept/constructible-vs-coherent` 可构造层与凝聚层：局部 Langlands 对应的两种层论形式 | concept |
| p.427 | `sy02-31/concept/periodic-cyclic-sheaf` 周期循环层：把等变参数 $u$ 取逆 | concept |
| p.429 | `sy02-31/concept/jordan-decomposition-parameters` 圈的 Jordan 分解与等变局部化 | concept |
| p.430 | `sy02-31/concept/loop-space` 圈空间 $\mathcal L X$ 与惯性叠 | concept |
| p.431 | `sy02-31/concept/circle-action` 圈旋转：$S^1$-作用与等变参数 $u$ | concept |
| p.434 | `sy02-31/concept/koszul-duality` 圈空间上的 Koszul 对偶 | concept |
| p.439 | `sy02-31/concept/unipotent-parameter-stack` 幂幺 Langlands 参数叠 $\mathbb L^u_{q,G}$ | concept |
| p.440 | `sy02-31/concept/equivariant-sheaf-on-loop-space` 圈空间上的等变凝聚层与 Hecke 块 | concept |
| p.448 | `sy02-31/concept/soergel-conjecture` Soergel 猜想：可构造侧与凝聚侧的 Koszul 对偶 | concept |
| p.451 | `sy02-31/concept/twistor-geometric-langlands` 扭量几何 Langlands：$\mathbb L^\eta$ 与扭量线 | concept |

## §6 Feng–Harris：Langlands 对应中的导出结构（pp.471–568）

| 印刷页 | 卡片 | 类型 |
|---|---|---|
| p.475 | `sy02-31/concept/simplicial-commutative-ring` 单纯交换环（simplicial commutative ring） | concept |
| p.480 | `sy02-31/concept/cotangent-complex` 余切复形（cotangent complex） | concept |
| p.482 | `sy02-31/concept/derived-moduli-space` 导出模空间（derived moduli space） | concept |
| p.483 | `sy02-31/concept/hidden-smoothness` 隐藏光滑性（hidden smoothness） | concept |
| p.492 | `sy02-31/concept/hermite-shtuka` Hermite shtuka（Hermitian shtuka） | concept |
| p.493 | `sy02-31/concept/derived-special-cycle` 导出特殊闭链（derived special cycle） | concept |
| p.496 | `sy02-31/concept/higher-theta-function` 高阶 theta 函数（higher theta function） | concept |
| p.500 | `sy02-31/concept/derived-galois-deformation-ring` 导出伽罗瓦形变环 $\mathcal R^{\overline\rho}_{\mathcal O_F[1/S]}$ | concept |
| p.509 | `sy02-31/concept/derived-hecke-algebra` 导出 Hecke 代数 $\mathcal H(G(K),U;\Lambda)$ | concept |
| p.516 | `sy02-31/concept/coherent-cohomology-shimura` 志村簇的凝聚上同调 | concept |
| p.524 | `sy02-31/concept/venkatesh-conjecture` Venkatesh 的动机猜想 | concept |
| p.537 | `sy02-31/concept/hitchin-trace-conjecture` Hitchin 叠的迹猜想 | concept |

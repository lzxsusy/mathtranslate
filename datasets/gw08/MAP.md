# gw08 · 页码地图（印刷页 → 卡片）

由 `tools/gen_map.py` 从卡片 `sources[].pages` 生成；印刷页为底本页眉，
`pdf_pages = pages + 1`（底本 PDF 第 4 页 = 印刷页 3）。同一张卡可覆盖多页，表中取最小页。

## §1 引言（pp.3–4）

| 印刷页 | 轨道 | 卡片 | 类型 |
|---|---|---|---|
| p.4 | §1 | `gw08/concept/dirichlet-vacuum-moduli` Dirichlet 型边界条件下的真空模空间 | concept |
| p.4 | §1 | `gw08/concept/kramers-wannier-analogy` 与 Kramers–Wannier 对偶的类比：边界条件与缺陷 | concept |

## §2 半 BPS 边界条件（pp.5–30）

| 印刷页 | 轨道 | 卡片 | 类型 |
|---|---|---|---|
| p.5 | §2.1 | `gw08/concept/osp-boundary-superconformal` 边界超共形群：$PSU(4|4)$ 中的 $OSp(4|4)$ | concept |
| p.7 | §2.1 | `gw08/concept/b-operator-triple` B 算子三元组与 $\mathbf{16}=V_8\otimes V_2$ | concept |
| p.8 | §2.1 | `gw08/concept/half-bps-boundary-condition` 半 BPS 边界条件：超流法向分量与 $\varepsilon=v\otimes\varepsilon_0$ | concept |
| p.9 | §2.1 | `gw08/concept/neumann-boundary-condition` Neumann 型边界条件（$\gamma=0$） | concept |
| p.9 | §2.1 | `gw08/deriv/a-parameter-family` 由 $\varepsilon_0,\vartheta$ 推出 $a$ 参数族：(2.17) 与 (2.18) | derivation |
| p.10 | §2.1 | `gw08/concept/dirichlet-boundary-condition` Dirichlet 型边界条件（$\gamma=\infty$） | concept |
| p.10 | §2.1.1 | `gw08/concept/ns5-like-boundary-condition` NS5 型边界条件（$a=0$ 或 $\infty$） | concept |
| p.11 | §2.1.1 | `gw08/concept/d5-like-boundary-condition` D5 型边界条件（$a=\pm1$） | concept |
| p.11 | §2.1.1 | `gw08/concept/theta-angle-boundary-condition` 四维 $\theta$ 角与一般 $a$ 的边界条件 | concept |
| p.12 | §2.2 | `gw08/concept/involution-boundary-condition` 对合边界条件（$x^3$ 反射联合自同构 $\tau$） | concept |
| p.12 | §2.2 | `gw08/deriv/reflection-boundary-conditions` (2.22) 的推导：从联合反射到固定平面条件 | derivation |
| p.13 | §2.2 | `gw08/concept/reduced-gauge-symmetry` 约化规范对称的边界条件（任意子群 $H$） | concept |
| p.14 | §2.2.2 | `gw08/concept/boundary-global-symmetry` 边界整体对称 $K$ | concept |
| p.15 | §2.2.3 | `gw08/concept/central-element-boundary-condition` 中心元平移的边界条件 | concept |
| p.17 | §2.3 | `gw08/concept/boundary-hypermultiplet` 边界超多重态 $Z$ 与赋值同态 | concept |
| p.17 | §2.3.1 | `gw08/concept/infinite-dimensional-gauge-group` 无穷维规范群 $\hat G$ 与三维描述 | concept |
| p.19 | §2.3.2 | `gw08/concept/moment-map-boundary` 矩映射与 $\delta(y)\tilde X(0)$ 边界项 | concept |
| p.19 | §2.3.2 | `gw08/deriv/moment-map-computation` (2.30)(2.31) 的推导：矩映射与 $\delta(y)$ 项 | derivation |
| p.21 | §2.3.5 | `gw08/concept/fi-term-boundary` FI 项与平移的边界条件 | concept |
| p.23 | §2.4 | `gw08/concept/nahm-equations` Nahm 方程：$dX^1/dy=[X^2,X^3]$ 及循环置换 | concept |
| p.23 | §2.4 | `gw08/deriv/nahm-from-supersymmetry` 从 $\delta\Psi=0$ 推出 Nahm 方程 (2.40)(2.41) | derivation |
| p.24 | §2.4.1 | `gw08/concept/nahm-pole` Nahm 极点：$X^i(y)=t^i/y$ 与新的半 BPS 边界条件 | concept |
| p.26 | §2.5 | `gw08/concept/boundary-condition-triple` 半 BPS 边界条件的三元组 $(\rho,H,B)$ | concept |
| p.27 | §2.5.1 | `gw08/concept/brane-construction` 膜构造：$U(7)$ 例子中的 $\rho$、$F$、$H$ 与平移参数 | concept |
| p.29 | §2.6 | `gw08/concept/domain-wall` 域壁与折叠技巧：$G_1|G_2$ 化为 $G_1\times G_2$ 的边界条件 | concept |

## §3 Nahm 方程解的模空间（pp.30–72）

| 印刷页 | 轨道 | 卡片 | 类型 |
|---|---|---|---|
| p.30 | §3.1 | `gw08/concept/nahm-moduli-space` Nahm 方程解的模空间 $\mathcal M$ | concept |
| p.31 | §3.1 | `gw08/concept/hyperkahler-quotient-nahm` Nahm 模空间的超凯勒商构造 $\mathcal M=\mathcal W/\!/\!/\hat G$ | concept |
| p.31 | §3.1 | `gw08/deriv/hyperkahler-quotient-construction` 从 (3.2)(3.3) 构造超凯勒商 $\mathcal M=\mathcal W/\!/\!/\hat G$，并规范掉 $A$ 得 Nahm 方程 | derivation |
| p.33 | §3.2 | `gw08/concept/complex-nahm-equation` 复 Nahm 方程 $\mathcal D\mathcal X/\mathcal D y=0$ 与复规范群 $G_{\mathbb C}$ | concept |
| p.33 | §3.2 | `gw08/deriv/complex-orbit-identification` 从 $\mathcal D\mathcal X/\mathcal D y=0$ 推出 $\mathcal M\cong$ 共轭轨道闭包 | derivation |
| p.34 | §3.2.1 | `gw08/concept/conjugacy-class-complex-group` 复李群中共轭类的维数与半单/正则性 | concept |
| p.35 | §3.2.2 | `gw08/concept/nilpotent-cone` 幂零锥 $\mathcal N$：关掉对称性破缺后的模空间 | concept |
| p.38 | §3.2.4 | `gw08/concept/jacobson-morozov` Jacobson–Morozov 定理：幂零元都是某 $\mathfrak{su}(2)$ 嵌入的升算符 | concept |
| p.38 | §3.2.4 | `gw08/concept/nilpotent-orbit` 幂零轨道：Jordan 分拆、维数 $d-s$ 与次正则轨道 | concept |
| p.39 | §3.5 | `gw08/deriv/three-su2-orbits` 三种 $\mathfrak{su}(2)$ 嵌入对应的轨道维数与几何：主、次正则、极小 | derivation |
| p.40 | §3.3 | `gw08/concept/slodowy-slice` Slodowy 切片 $\mathcal S_{t_+}$ 与极点模空间 | concept |
| p.40 | §3.3 | `gw08/deriv/slodowy-intersection` 从权分解推出 Slodowy 切片与 $\dim\mathcal M_\rho=s-r$ | derivation |
| p.42 | §3.3.1 | `gw08/concept/regular-nilpotent-embedding` 正则幂零嵌入与单点真空 | concept |
| p.43 | §3.4 | `gw08/concept/d3-d5-system` $n$ 张 D3 膜横穿一张 D5 膜的系统 | concept |
| p.44 | §3.4 | `gw08/concept/jump-condition` 穿越 D5 膜的跳跃条件 | concept |
| p.46 | §3.4.1 | `gw08/concept/vacuum-uniqueness-d3-d5` 单张 D5 的真空唯一性 | concept |
| p.46 | §3.4.1 | `gw08/deriv/single-d5-vacuum-uniqueness` 单张 D5 真空唯一性的推导：$\det(z-(\mathcal X'-M))=z^n$ 与线性方程组 | derivation |
| p.48 | §3.4.2 | `gw08/concept/unfolding` 展开（unfolding）与 $U(n)\to U(n+1)$ 秩跳变 | concept |
| p.48 | §3.4.2 | `gw08/deriv/rank-jump-unfolding` 秩跳变展开的推导：$2n+1-n-(n+1)=0$ 与 $W\to\infty$ 极限 | derivation |
| p.52 | §3.4.3 | `gw08/concept/d3-ending-on-d5` D3 膜止于 D5 膜与 Nahm 极点 | concept |
| p.56 | §3.5 | `gw08/concept/general-nahm-pole` 一般类型的 Nahm 极点：任意 $\rho$ 与 D5 型边界条件 | concept |
| p.58 | §3.5.1 | `gw08/concept/non-increasing-ordering` 非升序排序：极点标准形与维数公式 (3.52) | concept |
| p.62 | §3.6 | `gw08/concept/general-boundary-moduli` 一般边界条件 $(\rho,H,B)$ 的真空模空间 (3.59) | concept |
| p.63 | §3.7 | `gw08/concept/y-infinity-deformation` 纳入 $\tilde Y_\infty\neq0$：破缺到极大环面后的真空模空间 | concept |
| p.66 | §3.8 | `gw08/concept/s-duality-boundary` S-对偶第一步：Neumann 对偶于主嵌入修正的 Dirichlet | concept |
| p.66 | §3.8 | `gw08/deriv/s-duality-gamma-matrix` S-对偶的 $\Gamma$ 矩阵与参数计数：为何主嵌入使真空模空间为零维 | derivation |
| p.67 | §3.9.1 | `gw08/concept/hyperkahler-lie-group` 李群的超凯勒类比：有限区间上的 Nahm 模空间 $\mathcal G_\ell$ | concept |
| p.71 | §3.9.3 | `gw08/concept/ns5-nahm-moduli` 含 NS5 膜的 Nahm 模空间：区间上的分片规范理论 | concept |

## §4 无洛伦兹不变性的超对称（pp.72–86）

| 印刷页 | 轨道 | 卡片 | 类型 |
|---|---|---|---|
| p.73 | §4.1 | `gw08/concept/flux-deformed-d3-d5` 通量形变的 D3-D5 系统 | concept |
| p.73 | §4.1 | `gw08/concept/lorentz-violating-supersymmetry` 破坏洛伦兹不变性的半 BPS 边界条件 | concept |
| p.76 | §4.2 | `gw08/concept/rotated-d3-ns5` 旋转的 D3-NS5 系统 | concept |
| p.77 | §4.2.1 | `gw08/concept/selfdual-three-form` 自对偶三形式 $q$ | concept |
| p.77 | §4.2.1 | `gw08/deriv/q-selfduality` 从 (4.20)–(4.26) 推出 q 的自对偶性与典范形式 | derivation |
| p.82 | §4.3 | `gw08/concept/canonical-coisotropic-brane` 典范余各向同性膜与三形式 (4.37) | concept |
| p.83 | §4.4 | `gw08/concept/null-subspace-half-bps` 零子空间表述与半 BPS 条件 | concept |
| p.84 | §4.4 | `gw08/deriv/null-subspace-equivalence` 零子空间表述与 §4.1–§4.3 边界条件的等价性 | derivation |
| p.85 | §4.4 | `gw08/concept/symmetric-tensor-q` q 作为对称张量：符号差、手征性与表示论 | concept |

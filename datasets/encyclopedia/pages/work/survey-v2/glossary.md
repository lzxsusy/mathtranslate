# 术语表（冻结）· 几何 Langlands 综述 v2

> 用法：动笔前通读；正文首次出现写「中文（English）」，其后只用中文/记号。与本表冲突的写法一律改成本表。改动本表需 lead 同意。
> 出处栏：T = `01_corpus_zh/数语规范/TERMS.tsv` 的标准译法；S = 本综述自定（已与 T 对齐或为新增）。

## 1. 核心对象

| 中文 | English / 记号 | 说明 | 出处 |
|---|---|---|---|
| 几何 Langlands 纲领 | geometric Langlands program | 研究领域（整块纲领） | T（既有） |
| 几何 Langlands 对应 | geometric Langlands correspondence | 具体的等价/猜想；页面主对象 | T（既有） |
| 自守侧 | automorphic side | `D(Bun_G)` 一侧；取 `DMod`/`IndCoh` 视版本 | T |
| 谱侧 | spectral side | `LocSys_Ĝ` 一侧 | T |
| 对偶群 | Langlands dual group, `Ĝ` | 由根数据换转得到；全页写 `Ĝ` | T |
| 自守层 | automorphic sheaf | `D(Bun_G)` 的对象（旧称「自守 D-模」亦可） | S |
| Hecke 特征层 | Hecke eigensheaf | `add^*F ≃ σ ⊠ F` + 相容性（CL23 定义 1.1.3） | T |
| Hecke 算子 / Hecke 函子 | Hecke operator / functor | 由 `Bun_G` 上的 Hecke 对应定义；交换性来自因子化 | T |
| 几何 Satake 等价 | geometric Satake equivalence | `Rep(Ĝ) ≃ Perv_{Gr_G}`（卷积），SCH26 定理 2.4 | T |
| 谱作用 | spectral action | `D_qc(LocSys_Ĝ)` 在 `D(Bun_G)` 上的作用，SCH26 定理 2.7 | T（T1749） |
| Beilinson 谱投影子 | Beilinson's spectral projector | `P: D(Bun_G) → D_Nilp(Bun_G)`，SCH26 注 7.1 | S |
| 几何类域论 | geometric class field theory | 秩一情形（Deligne），CL23 定理 1.1.5 | T（T0754） |
| 局部几何 Langlands | local geometric Langlands | 形式圆盘/去心圆盘版本；`KL(G)` 版猜想，CL23 猜想 1.4.1、SCH26 定理 11.4 | T |
| 量子几何 Langlands | quantum geometric Langlands | 扭 D-模版本，`κ ↔ −1/κ`；CL23 猜想 1.5.1 | S |
| 相对 Langlands | relative Langlands | 带 Hamilton 空间作用的版本；BZ26 §5.2 | S |
| 内窥 | endoscopy | 内窥性；几何内窥见 F09 §6.1 | T |

## 2. 空间与范畴

| 中文 | English / 记号 | 说明 | 出处 |
|---|---|---|---|
| `Bun_G` | moduli stack of `G`-bundles | 不译；光滑但不拟紧，保留记号 | T（T0210/T0211） |
| `LocSys_Ĝ` | stack of `Ĝ`-local systems | 不译；Betti/de Rham/étale 三版本 | S |
| 局部系统 | local system | 局部常值层/带平坦联络的丛 | T（T1121/T1123） |
| 导出叠 | derived stack | 谱侧的叠是导出的，底叠非光滑 | S |
| 拟凝聚层 | quasi-coherent sheaf, `QCoh` | | T |
| 凝聚层 / 凝聚复形 | coherent sheaf/complex, `Coh` | | T |
| 完美复形 | perfect complex, `Perf` | 紧对象；`Coh_0 ≃ Perf`（零奇异支撑） | T |
| 凝聚层导出范畴 | `IndCoh` | 对奇异叠比 `QCoh` 更正确 | S |
| 幂零奇异支撑子范畴 | `IndCoh_Nilp` | `IndCoh` 中奇异支撑落在整体幂零锥内的子范畴 | S |
| 奇异支撑 | singular support | AG15；SCH26 定理 3.4 的三条件之一 | T（T1712/T1713） |
| 整体幂零锥 | global nilpotent cone | `LocSys` 里的幂零锥；Hecke 特征层的谱参数落在其中 | T（T0789） |
| D-模 | D-module | de Rham 版自守侧的语言 | T |
| 半密度扭转 | half-density twist | 消除自对偶群中心歧义；`D(Bun_G)` 的约定 | T（T0824） |
| 六函子形式化 | six-functor formalism | `(−*,−_!)` 的抽象框架，SCH26 §3 | T（T1716/T1717） |
| Verdier 对偶 | Verdier duality | 紧对象上 `(−*,−_!)` 差一个对偶 | T（T2048/T2049） |
| 紧对象 / Ind-完备化 | compact object / Ind-completion | 谱侧 `IndCoh` 的紧对象是 `Coh`；`D_Nilp = Ind D^prim` | S |
| 1-affine | 1-affine | 谱作用的函子性条件，SCH26 命题 5.8 | S |

## 3. 证明机器

| 中文 | English / 记号 | 说明 | 出处 |
|---|---|---|---|
| 五部曲 | the five papers (GLC I–V) | 本页对 GLC I–V 的合称（编者用语，正文说明） | S |
| 粗 Langlands 函子 | coarse Langlands functor | `L_G` 的右伴随，SCH26 定义 9.2 | S |
| Whittaker 层 | Whittaker sheaf | `Whit(G)`；归一化主定理的锚 | S |
| Whittaker 系数 | Whittaker coefficient | 几何 Casselman–Shalika，SCH26 定理 9.6 | S |
| 常数项 / 尖点 | constant term / cusp | Eisenstein 与尖点保守性的语言 | T |
| Eisenstein 级数 | Eisenstein series | 第二伴随，SCH26 定理 10.1 | T（T0559） |
| Kac–Moody 局部化 | Kac–Moody localization | `KL(G) ≃ IndCoh(Op_Ĝ^monfree)`，SCH26 定理 11.4 | S |
| oper | oper | `Ĝ`-丛上的平坦联络+额外结构；不译 | T |
| shtuka | shtuka | 不译；带腿的模空间 `Sht^I`，SCH26 定义 5.5 | T（T1119） |
| Ran 空间 | Ran space | 不译；因子化结构的底座 | S |
| 因子化 | factorization | Hecke 交换性的来源，BZ26 §3.2 | S |
| 形式圆盘 / 去心形式圆盘 | formal disc `D` / punctured `D^×` | 局部版本 | S |
| 形式化 | formalization | Lean 等；目前只有 GL₁ 骨架 gap 卡 | S |
| 保守性 | conservativity | 尖点收尾的关键定理（FR25） | S |

## 4. 物理侧

| 中文 | English / 记号 | 说明 | 出处 |
|---|---|---|---|
| 规范场论 | gauge theory | 4d `N=4` 超对称 Yang–Mills | T（T0730） |
| 电磁对偶 / S-对偶 | electromagnetic / S-duality | 交换电与磁、`τ → −1/τ`；GNO 对偶群 = Langlands 对偶群 | T |
| 扭化 | topological twist | 得到一族 4d TQFT；参数 `Ψ` | S |
| 典范参数 | canonical parameter `Ψ` | 不是耦合常数，是理论的身份标签（KW06 §3） | S |
| Hitchin 模空间 / 纤维化 | Hitchin moduli space `M_H` / fibration | 超凯勒流形，复结构 `I,J,K` | T（T0891） |
| 超凯勒流形 | hyperkähler manifold | 三个复结构相容 | S |
| 镜像对称 | mirror symmetry | 二维 `B(J) ≃ A(K)`；F09 §5 | T（T1193） |
| 膜 | brane | A-膜/B-膜；本征膜（eigenbrane） | T |
| 本征膜 | eigenbrane | 线算子的本征对象 = Hecke 特征层的物理化身 | S |
| 线算子 | line operator | Wilson / 't Hooft；不译 | T（T1090） |
| Wilson 线 / 't Hooft 算子 | Wilson line / 't Hooft operator | 不译 | T（T0002） |
| 单极子冒泡 | monopole bubbling | Hecke 修改的物理实现（KW06 §10） | S |
| 仿射 Grassmann 簇 | affine Grassmannian `Gr_G` | 参数化一点的 Hecke 修改 | T（T0070） |
| GNO 对偶 | GNO duality | Goddard–Nuyts–Olive 磁对偶 | S |

## 5. 记号表（全页统一）

| 记号 | 含义 |
|---|---|
| `k` | 底域（char 0 或 char p≫0），代数闭 |
| `X` | `k` 上光滑射影连通曲线，亏格 `g` |
| `G` | `k` 上连通约化群（多数定理要求分裂、单连通；char p 另需非挠） |
| `Ĝ` | Langlands 对偶群（`G^∨` 的等价写法，全页用 `Ĝ`） |
| `Bun_G` | `G`-丛模叠；`D(Bun_G) := DMod(Bun_G)`（de Rham 版） |
| `LocSys_Ĝ` | `Ĝ`-局部系统叠（Betti/de Rham/étale 三版本，正文分别标） |
| `LocSys′` | char p 情形主定理中的开闭子叠（SCH26 定理 2.12） |
| `Hck` | Hecke 对应/叠；`Hck_x` 为 `x` 点处的版本 |
| `Gr_G` | 仿射 Grassmann 簇 `G(K)/G(O)` |
| `Op_Ĝ` | oper 模空间；`Op_Ĝ^monfree` 为形式圆盘版本 |
| `Whit(G)` | Whittaker 层范畴；`D_qc(*/Ĝ)_Ran ≃ Whit(G)`（SCH26 推论 9.7） |
| `KL(G)` | Kac–Moody 表示（临界水平）；`KL(G) ≃ IndCoh(Op_Ĝ^monfree)`（SCH26 定理 11.4） |
| `D_Nilp` | `IndCoh_Nilp(LocSys_Ĝ)`；`D_Nilp(Bun_G)` 为自守侧对应子范畴 |
| `Rep(Ĝ)` | `Ĝ` 的有限维代数表示（几何 Satake 用） |
| `Perv_{Gr}` | `Gr_G` 上的错致层（perverse sheaves） |

## 6. 易混与禁用

- **特征值**（eigenvalue），不写「本征值」；「本征膜」（eigenbrane）是特例，保留。
- 「Langlands」不写「朗兰兹」，除 front-matter aliases 与「朗兰兹纲领」这一固定栏目名外。
- 「Hitchin」「Weil」「Drinfeld」「Hecke」「Satake」「Whittaker」「Eisenstein」「Kac–Moody」「Verdier」「Beilinson」用拉丁字母。
- `IndCoh` 与 `QCoh` 不可互换；`IndCoh_Nilp` 不是 `IndCoh` 的笔误。
- `LocSys` 是叠不是概形；`Bun_G` 是叠不是簇。
- 「自守表示」与「自守层」：前者是数论对象，后者是 `D(Bun_G)` 的对象，别混。
- 「Hecke 特征层」与「Hecke 特征向量」：前者是层（谱参数是局部系统），后者是函数（谱参数是特征值）。
- 「五部曲」是本页编者用语；文献里说「the five papers」「GLC I–V」，不冒充原作者术语。

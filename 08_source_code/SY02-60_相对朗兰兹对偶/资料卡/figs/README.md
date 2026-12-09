# SY02-60《相对朗兰兹对偶》资料卡配图

三张图均为 **TikZ 自绘**，未截取、未嵌入底本 PDF（arXiv:2409.04677v1）的任何页图；
底本只用作文本核对（PDF 文本层在仓外临时目录读取，用后已删除，未入库）。
每图提供 `.tikz`（可重编源）、`.svg`（矢量）、`.png`（位图）三件，另保留编译产物 `.pdf` 供排版复用。

| 文件 | 尺寸（PNG） | 渲染 |
|---|---|---|
| `fig-spherical-duality.{tikz,svg,png,pdf}` | 3352 × 1599 | 300 dpi |
| `fig-plancherel.{tikz,svg,png,pdf}` | 3512 × 1538 | 360 dpi |
| `fig-local-global.{tikz,svg,png,pdf}` | 3210 × 1582 | 300 dpi |

三张 PNG 的短边均 ≥ 1400 px，四角像素均为纯白 (255, 255, 255)。
中文字体统一为 SimHei，数学与拉丁字母用 Computer Modern。

## 图 1 · fig-spherical-duality（超球对偶总览）

**对应卡片**：06-超球对偶总览

**画的是什么**：左右两栏对照。左栏「自守侧（automorphic）」自上而下为 G-簇 X、极化 M=T*X（含 Ψ）、
Bun_G 上的周期层 P_X；右栏「谱侧（对偶）」为对偶群 Ǧ、对偶哈密顿空间 M̌（由 S_X 构造，p105）、
Loc_Ǧ 上的 L-层 L_X̌。中间双向粗箭头即 §4 的对偶构造，图底一行列出三种等价表述。

**依据底本**（页码为 PDF 页序＝印刷页码）：
- p117，Expectation 5.2.1：*"There exists a bijection (G,M) ↔ (Ǧ,M̌), between isomorphism classes of anomaly-free hyperspherical (G,M) over C with anomaly-free hyperspherical (Ǧ,M̌) over C"*；同节随后说明 M 有 distinguished polarization M=T*(X,Ψ) 时，M̌ 由 §4 的步骤得到（"arises from (X,Ψ) via the procedure of §4"）。
- p10：*"The automorphic quantization of a favorable Hamiltonian G-variety is Langlands dual to the spectral quantization of a dual Hamiltonian Ǧ-variety M̌."*
- p111：*"the resulting symplectic Ǧ_X ⋊ Γ-representation S_X, and the resulting L G-Hamiltonian space M̌ are unique up to isomorphism."*

**核对结论**：一致（2026-12-09 核对后修正过两处措辞，见下）。左右栏的 (G,M) 与 (Ǧ,M̌)、周期层与 L-层、§4 构造均与 p117/p10/p111 相符。
  修正：① 左栏原标「自守侧（几何 Galois）」不确，已改为「自守侧（automorphic）」——几何 Galois／谱侧才是对偶侧；② 原写「M̌=T*X̌」过头了，已改为「M̌（由 S_X 构造，p105）」。依据：p105 的对偶构造式（源码 chunks/ch11.tex:22）给出的是 (S_X×(u/u₊)_f)×^{U_Ǧ_X}_{(ǧ_X+u)*}T*Ǧ，不是余切丛；底本源 spherical.tex:2692 亦明言「if the dual M̌ is polarized, M̌ = T*Y̌」——即只在极化情形才是某余切丛。
底部三种等价表述中，① 即 p10/p117 的哈密顿空间对偶；②「Hecke 范畴的等价（几何 Satake）」是卡片层面对底本 §13 几何 Satake 等价的概括；③「周期层 ↔ L-层」对应 §10–11 与 p330 的比较。②③ 属卡片框架用语，底本未在同一处并列成这三条。

**图注**：图 1　超球对偶总览：左为自守侧 (G, M=T*X, Ψ) 与周期层 P_X，右为谱侧 (Ǧ, M̌)（由 S_X 构造，p105）与 L-层 L_X̌，中间箭头即 §4 的对偶构造；图底列出三种等价说法。

## 图 2 · fig-plancherel（Plancherel 代数与测度）

**对应卡片**：08-Plancherel 代数与公式

**画的是什么**：顶部为 PL_X 按 Ǧ 的不可约表示 V 所作的直和分解；下方左框是 Plancherel 代数 PL_X
（Hecke 范畴中的代数对象），右框是 Plancherel 测度 μ（球函数的 Plancherel 公式）；中间箭头标
「Frobenius 迹 / 特征」与「(categorification)」，箭头下注明积分 ∫χ_V χ̄_W dμ 编码 Hecke 算子的内积。

**依据底本**：
- p179（§8.3）：*"We describe the Plancherel algebra as a direct sum PL_X = ⊕_V V ⊗ PL_X^{(V)} of multiplicity spaces for irreducible representations V of Ǧ"*
- p189：*"the Plancherel algebra categorifies the Plancherel measure."*
- p189：*"The Plancherel measure encodes the inner products of all Hecke operators applied to the basic vector, while the Plancherel algebra encodes the Hom spaces between all Hecke functors applied to the basic object."*

**核对结论**：一致（术语、分解式与「取迹 categorifies 测度」的关系均与 p179/p189 相符）。
一处表述方式说明：图中积分式 ∫χ_V χ̄_W dμ 是对 p189「inner products … applied to the basic vector」的示意记法，底本该处没有写出这条积分公式；「PL_X 为代数对象」的严格版本还依赖猜想 8.1.8（PL_X ≃ O_M̌，p330），图注按卡片体例从简，未标猜想依赖。

**图注**：图 2　Plancherel 代数按 Ǧ-表示分解 PL_X = ⊕_V V⊗PL_X^{(V)}；取 Frobenius 迹（特征）即得球函数的 Plancherel 测度 μ，故称「PL_X categorifies μ」。

## 图 3 · fig-local-global（一点 Hecke 交换图）

**对应卡片**：14-局部整体图表

**画的是什么**：一个交换方块，按底本式 (15.1)（p324）的原始方位绘制：上排几何 Langlands 等价 GL: AUT(Bun_G(Σ)) → QC^!(Loc_Ǧ(Σ))；
下排局部猜想（Conj. 7.5.1）: SHV(Bun_G^X(D,D*)) → QC^!(Loc_Ǧ^X(D,D*))；左竖自守侧 Θ_{X,x}（向上）、
右竖谱侧 L_{X̌,x}（向上）；方块中心写「周期层 ↦ L-层」，底部说明交换即局部—整体相容（Conjecture 15.2.3）。

**依据底本**：
- p322：*"the local categories (automorphic and spectral) provide Hecke constraints satisfied by the period and L-sheaves, and these constraints are intertwined by the local and global conjectures."*
- p330：*"the conjecture asserts that the identification of period and L-sheaves is linear with respect to the identification PL_X ≃ O_M̌ of Conjecture 8.1.8"*
- p324 式 (15.1)：方块四个范畴与两个竖直函子即取自此式；原文说明 *"in which the horizontal arrows are the equivalences of the local conjecture and geometric Langlands"*。

**核对结论**：一致（2026-12-09 核对，已按底本 (15.1) 的方位重绘：上排 GL、下排局部猜想、左竖 Θ、右竖 L；此前按任务书初稿排版为上排 Θ、右竖 GL，已修正）。另修正卡片引文节号一处：p322 的 factorizable 形式句子原文是 *"In §16 we introduce…"*，卡片已由 §15 改为 §16；§15 对应同页上一段的 one-point 形式，与本图相符。

**图注**：图 3　一点 Hecke 交换图（底本式 (15.1)，p324）：上排为几何 Langlands 等价 GL: AUT(Bun_G(Σ)) → QC^!(Loc_Ǧ(Σ))，下排为局部猜想（Conj. 7.5.1）；左竖自守侧 Θ_{X,x}、右竖谱侧 L_{X̌,x}，方块交换即局部—整体相容（Conj. 15.2.3，周期层 ↦ L-层）。

## 复现方法

```bash
cd 资料卡/figs
xelatex fig-spherical-duality.tikz
pdftocairo -svg -f 1 -l 1 fig-spherical-duality.pdf fig-spherical-duality.svg
pdftocairo -png -singlefile -r 300 fig-spherical-duality.pdf fig-spherical-duality

xelatex fig-plancherel.tikz
pdftocairo -svg -f 1 -l 1 fig-plancherel.pdf fig-plancherel.svg
pdftocairo -png -singlefile -r 360 fig-plancherel.pdf fig-plancherel

xelatex fig-local-global.tikz
pdftocairo -svg -f 1 -l 1 fig-local-global.pdf fig-local-global.svg
pdftocairo -png -singlefile -r 300 fig-local-global.pdf fig-local-global
```

（`fig-plancherel` 画面较扁，故 PNG 用 360 dpi 渲染，以保证短边 ≥ 1400 px。）

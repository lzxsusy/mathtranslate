# SY02-141 引言 ch05–ch06 独立语义 QA

审校对象：`工程文件/work/src_chunks/ch05.src.tex` ↔ `源码/chunks/ch05.tex`，`工程文件/work/src_chunks/ch06.src.tex` ↔ `源码/chunks/ch06.tex`。参照 `工程文件/work/术语冻结.md` 与 `工程文件/work/glossary.tsv`。全文逐段对照（非抽样）；只读核对，未改译文或其他文件，只新建本报告。

## 统计

**S = 0；G = 1；A = 4。**

## G 类（一般问题）

### G1　`espace caractéristique` 未按冻结译法，译成了「特征空间」

- 位置：译文 `ch06.tex` 第 159 行 ／ 源文 `ch06.src.tex` 第 243–244 行 ／ 原文 PDF p30。
- 源文：« … une décomposition spectrale (c'est-à-dire une décomposition en espaces propres généralisés, ou « espaces caractéristiques ») »
- 译文：「……谱分解（即分解为广义特征空间，或说“特征空间”）」
- 问题：`术语冻结.md` B 节明定 `espace propre généralisé` / `espace caractéristique` → **广义特征空间**，并特别说明「不译成『特征空间』以防与 eigen-space 混淆」；`glossary.tsv` 的 `espace caractéristique` 条也注「与 espace propre généralisé 同义」。译文把并列的第二个说法降成「特征空间」，既违反冻结术语，也与 `ch01.tex` 第 35 行已用的「广义特征空间（或“espace caractéristique”）」不一致。
- 建议改法：改为「（即分解为广义特征空间，或说 “espace caractéristique”）」，沿用 ch01 的处理（保留原词括注）；不要把 `espace caractéristique` 译作「特征空间」。不动公式。

## A 类（可选润色）

### A1　« est évidente » 译成「是自然的」

- 位置：译文 `ch05.tex` 第 13 行 ／ 源文 `ch05.src.tex` 第 25 行 ／ 原文 PDF p21。
- 源文：« Dans ce cas l'action des opérateurs de Hecke $T(f)$ sur … est évidente (et ne nécessite pas …) »
- 译文：「此时，Hecke 算子 $T(f)$ 在 … 上的作用是自然的（不需要……）」
- 问题：`évidente` 是「显然的、可直接看出」，译「自然的」易被读成 canonical/natural（后文另有真正的 « action naturelle »，已译「自然作用」）。属轻微措辞偏移，不影响命题内容。
- 建议改法：「……作用是显然的（可直接看出）……」。

### A2　「$\mc O_{E}$-光滑子层」语序易误读

- 位置：译文 `ch05.tex` 第 34 行 ／ 源文 `ch05.src.tex` 第 59 行 ／ 原文 PDF p22。
- 源文：« Il existe un unique sous-$\mc O_{E}$-faisceau lisse $\check{\mf G}\subset …$ sur $\Omega_0$ tel que … »
- 译文：「在 $\Omega_0$ 上存在唯一的 $\mc O_{E}$-光滑子层 $\check{\mf G}\subset …$，使得……」
- 问题：「$\mc O_{E}$-光滑子层」可被读成 "$\mc O_E$-smooth" 的复合定语；原意是「光滑的 $\mc O_E$-子层」（lisse 修饰 faisceau）。仅为可读性。
- 建议改法：「存在唯一的光滑 $\mc O_E$-子层」或「唯一的（光滑 $\mc O_E$-子层）」。

### A3　「相缠结」略拗口

- 位置：译文 `ch06.tex` 第 56 行 ／ 源文 `ch06.src.tex` 第 94–99 行 ／ 原文 PDF p28。
- 源文：« … pour toute application $\zeta:I\to J$ il entrelace $\chi_{\zeta}$ avec [Id] … »
- 译文：「……对任意映射 $\zeta:I\to J$，它使 $\chi_{\zeta}$ 与 …… 相缠结……」
- 问题：「相缠结」不是通顺的数学中文（`entrelacer` = intertwine / 使…缠结）。仅措辞。
- 建议改法：「它使 $\chi_{\zeta}$ 与 …… 缠结（即：与 … 相容）」，或「把 $\chi_{\zeta}$ 与 …… 缠结起来」；公式不动。

### A4　「等于乘以标量……的乘法」重复拗口

- 位置：译文 `ch06.tex` 第 65 行 ／ 源文 `ch06.src.tex` 第 111 行 ／ 原文 PDF p28。
- 源文：« c'est-à-dire par le produit par le scalaire $\s{\xi, (\sigma(\gamma_{i}))_{i\in I} \cdot x }=f((\sigma(\gamma_{i}))_{i\in I} )$ »
- 译文：「也就是说，它等于乘以标量 $\s{\xi, (\sigma(\gamma_{i}))_{i\in I} \cdot x }=f((\sigma(\gamma_{i}))_{i\in I} )$ 的乘法。」
- 问题：「等于乘以……的乘法」叠床架屋，读起来别扭。仅文字。
- 建议改法：「也就是说，它就是乘以标量 …… 的乘法。」或直接「……即乘以标量 ……」。

## 已核通过项

- **全量机械核对**（去注释、数学段空白归一化后逐块比较，不抽样）：
  - 数学段：ch05 224 段、ch06 158 段，源/译在出现次序上逐一完全相同（不是仅多重集相同）；行内/显示公式、上下标、算子名（`\restr`、`\Frob`、`\on`、`\isor` 等）无改动。
  - 结构：`\label` ch05 14 个、ch06 17 个，键与类型全同；`\...ref` 命令种类+键对 ch05 37、ch06 46 全部相同（即 `\ref`/`\eqref`/`\propref` 等没有被换类）；`\cite` ch05 2、ch06 5 全同；`\begin`/`\end` 环境 ch05 28/28、ch06 22/22，环境名序列相同。
  - 页锚：源文 `% ===== PDF PAGE` 的换页位置与译文 `\ysrc` 一致（ch05 5 条：22–26；ch06 4 条：27–30），未当成正文误加字词。
- **逐句语义对读**：遮住数学段后按句对齐，ch05 源 69 句对译 66 个句单元、ch06 源 47 句对译 48 个句单元，差异全部来自中文标点合并/切句；逐段确认**无漏句、无增句、无无据的数学断言**。
- **量词、否定、假设**逐句核对未发现增删：`pour tout`/`il existe`/`unique`/`seulement`/`ne…pas`/「quitte à augmenter」等均有对应；没有把条件/量词改强改弱。
- **ch05 内容**：Hecke 有限元定义与稳定性质；`lem-Hf-union-stab` 及证明（乘积闭点、Eichler–Shimura 包含、`\Omega_0` 上唯一光滑延拓、`\mf G` 的构造）；`cor-action-Hf-intro`；`rem-WeilF` 的 `FWeil` 定义与满态射 `morph-Weil-I-intro`；`prop2admise`；`H_{I,W}` 的定义与良定性论证；`\chi_\zeta` 的等变性及与复合相容；`prop-a-b-c` 的 a)、b)、c) 与证明（反证法部分）——均与源文一致。
- **ch06 内容**：巡游算子 `S_{I,W,x,\xi,(\gamma_i)}` 的复合定义（各步及 `\chi_{\zeta_I}^{\pm1}` 方向一致）；猜想性注 `descr-conj-HIW` 全程保留为猜想（「猜想」「应当」「\overset{?}{=}」）；`lem-intro-ptes-SIW` 的 p0–p3 四式（含 `{}^{t}u(\xi')`、`\gamma_i(\gamma'_i)^{-1}\gamma''_i` 等细节）；`observation-f-W-x-xi` 与 `f-W,x,xi`；`S_{I,f,(\gamma_i)}` 定义；`prop-SIf-i-ii-iii` (i)–(iv)；证明梗概的公式；`dec-nu-intro-intro` 谱分解——均一致。原文的「c'est-à-dire par le produit…」等口吻按原样保留，没有把猜想写成定理。
- **术语**：除此之外均合冻结——巡游算子、造腿算子／灭腿算子、可构造层、粗商、既约、特征标、群概形、位、函数域、分裂群、Langlands 参数、Arthur 参数等；`Hecke 有限`、`H_{I,W}`、`\mf{sp}^{*}` 等记号写法照源。
- 未另列「存疑」项；上列 A 条均为纯措辞，不影响数学。

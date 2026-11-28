# ch09 术语提案

本章术语基本沿用 `TERMINOLOGY.md` 冻结表（对应、对应范畴、对称幺半、右松弛/左松弛、直化/反直化、笛卡尔/余笛卡尔纤维化、扭曲箭头范畴、Segal 对象、可对偶、对偶化、卷积、单子、结合代数/交换代数…）。下列 6 条为表中尚无、或表中已有但本章用法需要补充说明者，供 lead 归并。

## 1. 半网格 / 网格（half-grid / grid）

- 用法：`Grid^{≥dgnl}(C)`、`Grid_n(C)`、`Grid^{>dgnl}(C)`（DAG 第 7 章自造，`([n]×[n])^{≥dgnl}` 上的函子）。
- 处理：**沿用第 7 章已定译名**「半网格」「网格」，记号保留英文直立写法 `\GRID`、`\GRIDpp`（″Grid），并配上标 `^{\DGNL}` 或 `^{\DGNLgt}`；`dgnl` 不译。
- 备注：该词已被缺口 **G-009** 覆盖（ch7 登记），本章不重复登记缺口。

## 2. 指标 (∞,1)-范畴（index (∞,1)-category）

- 出处：§4.7.1「Let I be an index (∞,1)-category」。
- 提案：**指标 (∞,1)-范畴**；「指标范畴」（index category）已是余极限/极限的通用说法，此处加 `(∞,1)` 限定以免与 1-范畴情形混。
- 理由：`I` 只承担"给纤维化编号"的角色（`D→I^{op}` 笛卡尔纤维化），不参与运算，译作"指标"最贴近。

## 3. 恒同映射（tautological map）

- 出处：§4.5.5「the diagonal map c→c×c and the tautological map c→∗」。
- 提案：**恒同映射**（tautological map），与「对角映射」并列。不用「重言映射」（生僻），也不用「典范映射」（c→∗ 在此是唯一的结构映射，用"恒同"点明它是该对象的常规定义映射）。
- 备选：若 lead 认为「恒同」易与 identity 混，可改「标准映射」。

## 4. 1-全（1-full）

- 出处：§4.7.3「full subspace … consisting of functors that satisfy the following conditions」虽未直接出现 1-full，但 §4.9.1 的「嵌入有左伴随」论证依赖 `Maps″↪Maps` 的 1-全性。
- 处理：表中已有「1-全子范畴」，本章沿用，不新增。

## 5. 卷积范畴（convolution category）

- 出处：导言 0.1.2「encodes the formation of convolution categories」。
- 提案：**卷积范畴**。「卷积」（convolution）已冻结；此处只是复合词，建议在表中给 `convolution` 条加一句：由 Segal 对象（范畴对象）经 `IndCoh` 得到的幺半结构统称卷积结构，其承载范畴称卷积范畴。

## 6. 结合代数 / 交换代数 与「代数」的简称

- 出处：§1.1、§4.4 全篇；原文在 `AssocAlg`/`ComAlg` 之外大量直接用「algebra」。
- 提案：**在上下文明示幺半范畴且不涉交换性时，`algebra` 径译「代数」**；只有与 `ComAlg` 对举时才写全「结合代数」。
- 理由：§4.4 的「c^1 获得自然的代数结构」若一律写「结合代数结构」，与 `AssocAlg(Corr(C))` 的严格用法重复且累赘；简称「代数」不引起歧义（该处已声明是非交换的幺半范畴）。

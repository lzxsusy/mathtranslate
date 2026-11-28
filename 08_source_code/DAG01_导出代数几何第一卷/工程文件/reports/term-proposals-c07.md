# c07 术语提案（第 7 章 形式群与李代数）

冻结表（`TERMINOLOGY.md`）已有：formal group 形式群、formal moduli problem 形式模问题、
formal vector prestack 形式向量预叠、cotangent complex 余切复形、square-zero extension 平方零扩张、
split square-zero extension 分裂平方零扩张、Lie algebra 李代数、Lie algebroid 李代数胚、
operad 算畴、co-operad 余算畴、co-algebra over a co-operad 余算畴上的余代数、
cocommutative Hopf algebra 余交换 Hopf 代数、cocommutative co-algebra 余交换余代数、
augmented associative algebra 增广结合代数、universal envelope 泛包络、primitive elements 本原元、
Chevalley functor Chev、Koszul duality Koszul 对偶、distribution 分布、deformation theory 形变理论、
pro-cotangent complex pro-余切复形、crystal 晶体、Weil restriction Weil 限制、prestack 预叠、stack 叠、
scheme 概形、morphism 态射、proper 紧合、étale 平展、smooth 光滑、flat 平坦、ind-proper ind-紧合、
inf-scheme inf-概形、ind-scheme ind-概形、nil-isomorphism 幂零同构、inf-spectrum inf-谱、切复形。
下表只列**冻结表未收**、本章新出现的词。

| # | 原文 | 本章译名 | 理由 / 出现处 | 建议入表 |
| --- | --- | --- | --- | --- |
| 1 | formal groupoid | 形式群胚 | `\FormGrpoid(\cY)`，§6.3.2–§6.3.4；形式群作用给出的群胚对象，与形式群并列 | 是 |
| 2 | action data / action data groupoid | 作用数据 / 作用数据群胚 | §6.1–§6.3：`\cH` 在 `\cY` 上的作用数据构成群胚；DAG 的固定说法 | 是 |
| 3 | Bar construction | Bar 构造 | `B^{\bullet}(\cH)`、`\Bar^{\bullet}`，§3.2、§5.1–§5.2；与 cocommutative 等并列，保留 Bar 英文 | 是 |
| 4 | enhanced（`(-)^{\mathrm{enh}}`） | 加强版（保留上标 enh） | `\Chev^{\mathrm{enh}}`、`\coChev^{\mathrm{enh}}`，§3.1–§3.3、§5.1；与第 6 章提案 10 一致，全章统一写 `^{\mathrm{enh}}` | 是 |
| 5 | split square-zero realization（RealSplitSqZ） | 分裂平方零扩张实现 | §3.7：`\RealSplitSqZ:\IndCoh(\cX)\to\Ptd((\PreStk_{\mathrm{laft}\text{-}\mathrm{def}})_{/\cX})`；与「分裂平方零扩张」区分：后者是对象，前者是实现函子 | 是 |
| 6 | relative tangent complex | 相对切复形 | `T(\cY/\cX)` 全章；切复形已收，相对版本需与余切复形对偶配套 | 是 |
| 7 | pointed (prestack / object) | 带点（预叠/对象） | `\Ptd(\FormMod_{/\cX})` 全章；不用「有点的」 | 是 |
| 8 | localization functor（Loc） | 局部化函子 | §6.3.3：`\Loc_{\fh,\cY/\cX}:=g^{\IndCoh}_*\circ(f/\cH)^{!}` | 是 |
| 9 | monad / monadic | 单子 / 单子的 | §5.1.6、§5.2；冻结表无 monad，第 6 章已用「单子」 | 是（补收） |
| 10 | augmentation ideal | 增广理想 | 第 6 章提案 11 已提；本章 §5.1 再次出现 | 是（补收） |
| 11 | Chevalley–Eilenberg | Chev 保持记号 | `\Chev` 不改写为「CE」，正文首次给「Chevalley（函子）」；与第 6 章一致 | 否（记号） |
| 12 | `{}^{<\infty}\Sch^{\mathrm{aff}}_{\mathrm{ft}}` | 照第一卷：`{}^{<\infty}\Sch^{\mathrm{aff}}_{\mathrm{ft}}` | §4.3.1、§4.3.2 出现 `<∞-Sch`；第一卷 `src/vol1/ch05/sec-05-03.tex` 的既有写法，不改 | 否（记号） |

## 写法约定（本章内统一）

- `enh` 一律写作上标 `^{\mathrm{enh}}`（不用第 6 章的 `\Chevenh`），`\Chev`、`\coChev` 各自 `\providecommand`，
  与 `\Grp`/`\Ptd`/`\LieAlg`/`\FormMod`/`\Distr`/`\Specinf`/`\freeLie`/`\oblvLie` 一起在文件顶端定义。
- 破折号连接的下标统一 `\mathrm{laft}\text{-}\mathrm{def}`、`\mathrm{aug,ind}\text{-}\mathrm{nilp}`，
  不写 `\mathrm{laft-def}`（会排成减号）。
- `\Bar` 是导言区已有的重音命令，禁用作 Bar 构造记号；本章用 `\BarC`（§5）与 `\mathrm{Bar}`（§3）。
- 方图中「同构」标签用 tikzcd 的 `"{\sim}"` 第二个标签实现，`[`、`]` 在标签里必须写 `\lbrack`/`\rbrack`。

# c08 术语提案（第 8 章 李代数胚）

冻结表（`TERMINOLOGY.md`）已有：Lie algebroid 李代数胚、classical Lie algebroid 经典李代数胚、
tangent / zero Lie algebroid 切 / 零李代数胚、Atiyah algebroid Atiyah 代数胚、anchor map 锚映射、
shifted anchor map 平移锚映射、formal moduli problem 形式模问题、formal groupoid 形式群胚、
inertia group 惯性群、inertia monad 惯性单子、infinitesimal inertial group 无穷小惯性群、
special monad 特殊单子、square-zero extension 平方零扩张、split square-zero extension 分裂平方零扩张、
monad 单子、operad 算畴。`IndCoh` / `QCoh` / `Ind` / `Pro` / `ppf` / `passable` 不译；
`ind-` / `inf-` / `pro-` 前缀保留英文。下表只列**冻结表未收**、本章新出现或需要明确的词。

| # | 原文 | 本章译名 | 理由 / 出现处 | 建议入表 |
| --- | --- | --- | --- | --- |
| 1 | broid | 胚（首次出现括注 broid） | DAG 自造词，由 Lie algebroid 截取；§5.6 一般范畴框架，§5.6.5 用它恢复李代数胚 | 是 |
| 2 | bra | 胸罩（括注 bra） | DAG 对 broid 的对偶所起的戏称；§5.6.4–§5.6.5。正文保留引号与英文，避免歧义 | 是 |
| 3 | Annul(F, γ) | 保持英文 `\Annul` | §6.3 的范畴记号，定义依赖 (F, γ)，不意译 | 否（记号） |
| 4 | universal enveloping algebra | 泛包络代数 | §4.2 全节；冻结表只有「universal envelope — 李代数的泛包络」，本章用全名，建议统一为「泛包络代数」 | 是 |
| 5 | Ω^fake | 保持英文记号 | §1.1、§2.2、§8.2；fake 是 DAG 自造的修饰，不译「伪」，以免与 pseudo- 混淆 | 否（记号） |
| 6 | inertia Lie algebra (inert_X) | 惯性李代数 | §1.3；`\inert_X` 是 `Inert^inf_X` 的李代数，区别于惯性群与惯性单子 | 是 |

## 写法约定（本章内统一）

- 李代数胚记号：`\cL`；自由/遗忘：`\freeLieAlgbroid`、`\oblvLieAlgbroid`、`\oblvLieAlgbroidT`；
  形式模问题：`\FormMod_{X/}`；形式群胚：`\FormGrpoid(X)`；平方零扩张：`\RealSqZ`、`\RealSplitSqZ`、`\SqZ`。
- 惯性对象：`\Inert`、`\Inert_X`、`\Inertinf_X`（无穷小）、`\inert_X`（李代数）。
- 单子：`M^{\Inert_X}`、`M^{\Inert^{\inf}_X}`、`M^{\inert_X}`、`M_{F,\gamma}`。
- 不译缩写：`IndCoh`、`QCoh`、`Perf`、`Vect`、`Grp`、`Spc`、`PreStk`、`FormMod`、`FormGrpoid`、
  `LieAlg`、`LieAlgbroid`、`AssocAlg`、`CocomCoalg`、`Ind`、`Pro`、`ppf`、`passable`。
- 人名保持英文：Atiyah、Lie、Koszul、Barr–Beck–Lurie、Grothendieck、Serre、Verdier、Gaitsgory–Rozenblyum。
- 「译者注」脚注只用于原文实质笔误/引用错误，共 4 处，见 `errata-c08.tsv`。

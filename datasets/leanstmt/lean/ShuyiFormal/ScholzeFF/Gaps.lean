/-
Scholze–Feng《局部 Langlands 对应的几何化》（Berkeley 课程，2021–2022 冬）陈述层转写：结构性缺口（gap）。

逐条列出讲稿中我们**不能**在现有 mathlib 上如实陈述的部分。每条只给类型骨架：
`opaque` 表示「对象本身缺」，`sorry` 表示「陈述写下了、证明缺」。
对应译文见 SY02-41《局部 Langlands 对应的几何化——Berkeley 讲义》。

2026-12-07（车道 B2 第一刀）：
- `localField` 从 `:= True` 换成 mathlib 真谓词（`IsNonarchimedeanLocalField` 的打包）；
- 其余 10 个占位（9 个 `:= PUnit` 的对象 + `reductiveGroup`）改成同签名的 `opaque`，
  逐条登记在 `datasets/leanstmt/gaps/ledger.jsonl`（缺什么 / 建议签名 / 讲稿页码）。

换算口径：本文件 `:= PUnit` 9 → 0、`:= True` 2 → 0。**缺口并没有变少**：`opaque` 只是拒绝伪造
（它给不出对象，只承认「这里缺一个对象」），真正的补洞要证下面三条定理，今天一条也没证。
-/
import Mathlib.AlgebraicGeometry.Scheme
import Mathlib.CategoryTheory.Monoidal.Braided.Basic
import Mathlib.NumberTheory.LocalField.Basic
import Mathlib.RingTheory.PicardGroup

set_option maxHeartbeats 800000
set_option linter.unusedVariables false

universe u v

namespace ScholzeFF.Gaps

/-! ### 假设

`E` 在本文件里始终是裸类型（`Type u`），域结构用存在量词绑定的实例给出；`G` 同理（`Type u`）。 -/

/-- **真定义**（不再是 `True`）：`E` 能成为非阿基米德局部域——存在域结构、赋值关系与拓扑，
使 `E` 在赋值拓扑下局部紧且赋值非平凡（mathlib 的 `IsNonarchimedeanLocalField`）。
由 mathlib 的实例可推出赋值离散、剩余域有限、`E` 完备（`Mathlib.NumberTheory.LocalField.Basic`）。

这是「存在一组赋值域结构使得……」，比「给定赋值域结构下……」（直接要求
`IsNonarchimedeanLocalField E` 作用在已声明的 `[Field E]` 上）弱一层；`E` 在这里没有别的载体，
只能这么写。 -/
def localField (E : Type u) : Prop :=
  ∃ (instField : Field E), letI := instField
  ∃ (instVal : ValuativeRel E), letI := instVal
  ∃ (instTop : TopologicalSpace E), letI := instTop
  IsNonarchimedeanLocalField E

/-- 缺口（台账 `scholzeff-g03`）：约化群。mathlib（`c0d611f4`）没有 `AlgebraicGroup`、
没有线性代数群、也没有约化性（unipotent radical 平凡）；只有抽象的根数据
（`RootSystem`、`RootPairing`）。对象不存在，故 `opaque`。 -/
opaque reductiveGroup (G : Type u) : Prop

/-! ### 缺口对象（`opaque`，逐条登记在 `gaps/ledger.jsonl`）

以下 9 个对象原先都以 `:= PUnit` 冒充，等于「任何类型都能顶替它」，陈述随之变成假命题骨架。
现在声明为 `opaque`：类型签名保留（三条定理与三张卡的 `lean.statement` 的声明头都不用改），
但 Lean 不再允许它归约为 `PUnit`——用错地方会直接报错，而不是悄悄地为真。 -/

/-- 缺口（台账 `scholzeff-g01`）：Fargues–Fontaine 曲线 `X_{C,E}`，即全完美化空间
`Spa(𝔹^+_{dR} ⊗ …)` 商掉 `φ^ℤ` 得到的 adic 空间（菱形）。mathlib 无 perfectoid 空间、
无菱形、无 adic 空间。 -/
opaque FarguesFontaineCurve (E : Type u) : Type

/-- 缺口（台账 `scholzeff-g01`）：FF 曲线上线丛同构类构成的 Picard 群。
mathlib 只有环上可逆模的 `CommRing.Pic R`（`Mathlib.RingTheory.PicardGroup.lean`），
没有概形或 adic 空间上的 Pic 群/层。 -/
opaque PicardGroup (E : Type u) : Type

/-- 缺口（台账 `scholzeff-g01`）：线丛本身（对象层）。mathlib 有 `SheafOfModules` 的雏形，
但没有概形上的拟凝聚层、可逆层、线丛 API。 -/
opaque LineBundle (E : Type u) : Type

/-- 缺口（台账 `scholzeff-g02`）：Weil 群 `W_E`，即 `Gal(Ē/E)` 与 Frobenius 生成的 `ℤ` 的
半直积。mathlib 只有绝对 Galois 群 `Field.absoluteGaloisGroup E`（自带 `Group` 与
`TopologicalSpace` 实例），没有 Weil 群，也没有「Weil 群 ↠ ℤ 的 Frobenius 提升」这套结构。 -/
opaque WeilGroup (E : Type u) : Type

/-- 缺口（台账 `scholzeff-g02`）：`GL_n(E)` 的超尖表示。mathlib 有抽象的 `Representation`、
`Representation.IsIrreducible` 与 `Rep`（幺半群表示范畴），但没有 p 进群的光滑表示、
尖性与超尖性。 -/
opaque SupercuspidalRep (E : Type u) : Type

/-- 缺口（台账 `scholzeff-g02`）：`W` 的有限维 `Λ`-表示范畴。这里不能直接用 mathlib 的
`Rep Λ W`：`W`（例如 `WeilGroup E`）是 `opaque` 对象，挂不上 `Group`/`Monoid` 实例。 -/
opaque RepresentationCategory (W : Type u) (Λ : Type v) : Type

/-- 缺口（台账 `scholzeff-g03`）：对偶群 `G^∨`（磁对偶/朗兰兹对偶）。mathlib 的 `RootSystem`
只有根格与 weight/coroot，没有「以对偶根为根系、对偶字符格为权格的约化群」这一构造。 -/
opaque DualGroup (G : Type u) : Type

/-- 缺口（台账 `scholzeff-g03`）：`Perv(Gr_G)`——完备化 Grassmann 簇上的 perverse sheaf
（对称幺半）范畴。mathlib 无 `ℓ`-adic 层、无 perverse `t`-结构、无 `∞`-范畴。 -/
opaque SatakeCategory (G : Type u) (Λ : Type v) : Type

/-- 缺口（台账 `scholzeff-g03`）：由张量范畴复原出的 Tannaka 群（对象层）。mathlib 有
`CategoryTheory.Monoidal` 一族定义，但没有 Tannaka 复原（纤维函子 → 群）的理论。 -/
opaque TannakaGroup (G : Type u) : Type

/-! ### G01 线丛分类（第 4 讲推论 4.14，原文 p.21）

$\\mathrm{Pic}(X_{C,E}) \\cong \\mathbb{Z}$，且 $\\mathcal{O}(D)\\cong\\mathcal{O}(\\deg D)$。
需要 Fargues–Fontaine 曲线的构造、等晶体与 Harder–Narasimhan 形式化；
mathlib 没有 $p$ 进几何与 perfectoid 空间这一层。 -/
theorem pic_ff_curve_is_int (E : Type u) (hE : localField E) :
    Nonempty (PicardGroup E ≃ ℤ) := by
  sorry

/-! ### G02 局部 Langlands 对应的典型情形（第 1 讲定理 1.9，原文 p.4）

$\\mathrm{GL}_n(E)$ 的超尖表示与 $W_E \\to \\mathrm{GL}_n(\\mathbb{C})$ 的不可约 $n$ 维表示之间存在"自然的"双射
（Laumon–Rapoport–Stuhler、Harris–Taylor、Henniart）。
需要 $p$ 进局部域上的超尖表示与 Weil 群表示的完整理论；mathlib 均无。 -/
theorem lrs_bijection (E : Type u) (hE : localField E) (n : ℕ) :
    Nonempty (SupercuspidalRep E ≃ RepresentationCategory (WeilGroup E) (Fin n)) := by
  sorry

/-! ### G03 几何 Satake 的 Tannaka 形式（第 21 讲定理 21.17，原文 p.117）

$(\\mathrm{Sat}_G(\\Lambda),\\star)$ 自然升级为对称幺半范畴，
$\\bigoplus_i H^i(\\mathrm{Gr}_{G,\\Spa\\eta},-)$ 成为纤维函子，其 Tannaka 群为 $\\widehat{G}$。
需要菱形的 étale 上同调、完备化 Grassmann 簇与 ULA 层的六函子形式化；
mathlib 没有 étale 上同调与 $\\infty$-范畴中的六函子。 -/
theorem geometric_satake_tannaka (G : Type u) (hG : reductiveGroup G) (Λ : Type v) :
    ∃ F : SatakeCategory G Λ → RepresentationCategory (DualGroup G) Λ,
      Nonempty (TannakaGroup G ≃ DualGroup G) := by
  sorry

end ScholzeFF.Gaps

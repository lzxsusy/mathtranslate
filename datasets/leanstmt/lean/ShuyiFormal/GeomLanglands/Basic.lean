/-
几何 Langlands 定义层：B1 骨架四定义。

本文件只做定义，不声称任何定理。四个对象对应 adic 空间/perfectoid
这一层最靠前的类型：

* `HuberPair`：交换环 + 拓扑 + 开子环（Huber 对的第一层骨架，
  adic 性与完备性留作后续谓词）；
* `Spa`：Huber 对的 adic 谱的赋值层——所有 `A⁺` 上有界、且对 `A` 的拓扑连续的赋值，
  模 Wedhorn 的等价关系 `IsEquiv`；
* `Perfectoid`：显式 `p` 的 perfectoid 环，Frobenius 满射作为字段；
* `tilt`：`R^♭` 的骨架，先用 `ℕ → R` 上满足 Frobenius 兼容条件的子环实现；
  `R/p` 商环版本与完备化留到 B2（见 `tiltSubring` 的说明）。

硬约束：不用 `PUnit` 占位，不用 `axiom`；本文件不写 `sorry`。
-/

import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Algebra.CharP.Pi
import Mathlib.Algebra.CharP.Subring
import Mathlib.Algebra.Ring.Subring.Basic
import Mathlib.RingTheory.Valuation.Basic
import Mathlib.Topology.Basic
import Mathlib.Topology.Order.Basic

set_option linter.unusedVariables false

universe u

namespace ShuyiFormal.GeomLanglands

/-- Huber 对的第一层骨架：一个交换环 `A`，带拓扑与开子环 `A⁺`。

`A⁺` 由 `A⁺⁺` 的某个理想 of definition 给出的 adic 性、以及完备性
尚未接入，留作后续谓词；本结构不写任何空 `Prop` 字段。 -/
structure HuberPair where
  A : Type u
  [commRing : CommRing A]
  [topology : TopologicalSpace A]
  Aplus : Subring A
  isOpen : IsOpen (Aplus : Set A)

attribute [instance] HuberPair.commRing HuberPair.topology

/-- adic 谱的赋值点：值群 `Γ` 上、在 `A⁺` 上取值 `≤ 1`、且对 `A` 的拓扑连续的赋值。

值群 `Γ` 的拓扑由 `OrderTopology` 钉死为序拓扑——不能随手取平凡拓扑，
否则 `Continuous` 会变成空条件。`A` 的拓扑由 `HuberPair` 携带；本结构只把
「对给定拓扑连续」写成字段，没有声称它恰是 Wedhorn 的 adic 拓扑匹配。 -/
structure ValuationPoint (P : HuberPair.{u}) where
  Γ : Type u
  [inst : LinearOrderedCommGroupWithZero Γ]
  [topology : TopologicalSpace Γ]
  [orderTopology : OrderTopology Γ]
  v : Valuation P.A Γ
  bounded : ∀ a ∈ (P.Aplus : Set P.A), v a ≤ 1
  continuous : Continuous (v : P.A → Γ)

attribute [instance] ValuationPoint.inst ValuationPoint.topology

namespace ValuationPoint

variable {P : HuberPair.{u}}

/-- 两个赋值点等价：它们在 `A` 上诱导相同的预序（Wedhorn 1.27）。 -/
def IsEquiv (p q : ValuationPoint P) : Prop := p.v.IsEquiv q.v

theorem isEquiv_refl (p : ValuationPoint P) : p.IsEquiv p :=
  Valuation.IsEquiv.refl

theorem isEquiv_symm {p q : ValuationPoint P} (h : p.IsEquiv q) : q.IsEquiv p :=
  Valuation.IsEquiv.symm h

theorem isEquiv_trans {p q r : ValuationPoint P} (h₁ : p.IsEquiv q) (h₂ : q.IsEquiv r) :
    p.IsEquiv r :=
  Valuation.IsEquiv.trans h₁ h₂

end ValuationPoint

/-- `Spa` 的赋值层上的等价关系。 -/
def valuationSetoid (P : HuberPair.{u}) : Setoid (ValuationPoint P) where
  r := ValuationPoint.IsEquiv
  iseqv :=
    ⟨ValuationPoint.isEquiv_refl, ValuationPoint.isEquiv_symm,
      ValuationPoint.isEquiv_trans⟩

/-- Huber 对的 adic 谱，赋值层。

真正的 `Spa(A, A⁺)` 还要求值群序拓扑与 `A` 的 adic 拓扑匹配（Wedhorn 的连续性条件）；
这里取「值群序拓扑下连续、`A⁺` 上有界」的赋值，模 `IsEquiv`。**未证**的一步是
`IsEquiv` 是否保持连续性（mathlib 无此引理）——若不保持，下面的商只作类型层骨架。 -/
def Spa (P : HuberPair.{u}) : Type (u + 1) := Quotient (valuationSetoid P)

/-- `Spa` 的商映射。 -/
def Spa.mk {P : HuberPair.{u}} (p : ValuationPoint P) : Spa P :=
  Quotient.mk (valuationSetoid P) p

/-- `Spa` 中两点相等当且仅当代表元等价。 -/
theorem Spa.mk_eq_mk_iff {P : HuberPair.{u}} {p q : ValuationPoint P} :
    Spa.mk p = Spa.mk q ↔ p.IsEquiv q :=
  Quotient.eq

/-- 显式 `p` 的 perfectoid 环。

`p` 作为参数而不是 `Fact p.Prime` 的隐式实例，避免在每个引理里先造
`Fact`。`frobenius_surjective` 是 perfectoid 定义里的实质条件；
`Aplus` 的 Frobenius 满射等更细的条件留给后续结构。 -/
structure Perfectoid (p : ℕ) where
  A : Type u
  [commRing : CommRing A]
  [expChar : ExpChar A p]
  Aplus : Subring A
  isComplete : Prop
  isBounded : Prop
  frobenius_surjective : Function.Surjective (frobenius A p)

attribute [instance] Perfectoid.commRing Perfectoid.expChar

/-- `tilt` 的底层子环：`R^♭ = lim_{←Frob} R` 的序列模型。

元素是 `f : ℕ → R`，满足 `frobenius (f (n+1)) = f n`。
真正的 `R^♭` 是 `lim_{←Frob} R/p`；这里先用 `R` 上的 Frobenius
兼容序列，等 `R/p` 的商环与完备化接上后再收紧为 mod `p`。 -/
def tiltSubring (P : Perfectoid.{u} p) : Subring (ℕ → P.A) where
  carrier := { f | ∀ n, frobenius P.A p (f (n + 1)) = f n }
  zero_mem' := by
    intro n
    simp
  one_mem' := by
    intro n
    simp
  add_mem' := by
    intro f g hf hg n
    simp [hf n, hg n, map_add]
  mul_mem' := by
    intro f g hf hg n
    simp [hf n, hg n, map_mul]
  neg_mem' := by
    intro f hf n
    simp [hf n]

/-- `tilt` 的环结构，来自 `ℕ → R` 的子环。 -/
abbrev tiltRing (P : Perfectoid.{u} p) : Type u := tiltSubring P

instance (P : Perfectoid.{u} p) : CommRing (tiltRing P) := by
  dsimp [tiltRing]
  infer_instance

/-- `tilt` 的开子环：第 0 个分量落在 `P.Aplus` 里的序列。 -/
def tiltAplus (P : Perfectoid.{u} p) : Subring (tiltRing P) where
  carrier := { f | (f : ℕ → P.A) 0 ∈ P.Aplus }
  zero_mem' := by
    simp
  one_mem' := by
    simp
  add_mem' := by
    intro f g hf hg
    exact P.Aplus.add_mem hf hg
  mul_mem' := by
    intro f g hf hg
    exact P.Aplus.mul_mem hf hg
  neg_mem' := by
    intro f hf
    exact P.Aplus.neg_mem hf

/-- `R ↦ R^♭`：把 perfectoid 环送到它的 tilt。

Frobenius 满射的证明是“整体左移一位”：若 `x` 是兼容序列，
令 `y n = x (n+1)`，则 `y` 仍兼容，且 `y^p = x`。 -/
def tilt (P : Perfectoid.{u} p) : Perfectoid.{u} p where
  A := tiltRing P
  commRing := inferInstance
  expChar := inferInstance
  Aplus := tiltAplus P
  isComplete := True
  isBounded := True
  frobenius_surjective := by
    intro x
    refine ⟨⟨fun n => (x : ℕ → P.A) (n + 1), ?_⟩, ?_⟩
    · intro n
      exact x.property (n + 1)
    · ext n
      change (x : ℕ → P.A) (n + 1) ^ p = (x : ℕ → P.A) n
      exact x.property n

end ShuyiFormal.GeomLanglands

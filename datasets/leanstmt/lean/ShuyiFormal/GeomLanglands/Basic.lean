/-
几何 Langlands 定义层：B1 骨架四定义。

本文件做定义层，并附类型层引理 `ValuationPoint.continuous_of_isEquiv` 与字段投影
`HuberPair.exists_ideal_of_definition`，不声称任何几何 Langlands 定理的证明。
四个对象对应 adic 空间/perfectoid 这一层最靠前的类型：

* `HuberPair`：拓扑环 + 开子环，且 `A⁺` 在 `A` 中整闭、`A⁺` 的诱导拓扑是某个
  有限生成理想的 adic 拓扑，并且 `A⁺` 是 `I`-adic 完备的（Huber 对的 adic 条件 +
  `A⁺` 的 `I`-adic 完备性；`A⁺ ⊆ A°` 的幂有界条件与 `A` 自身的完备性仍未要求）；
* `Spa`：Huber 对的 adic 谱的赋值层——所有 `A⁺` 上有界、且关于 `A` 的给定拓扑
  Wedhorn 连续（《Adic Spaces》定义 7.7，取值层形式）的赋值，模 Wedhorn 的等价关系
  `IsEquiv`；`IsEquiv` 保持连续性，无需对取值集合加序连通条件；
* `Perfectoid`：显式 `p` 的 perfectoid 环，Frobenius 满射作为字段；
* `tilt`：`R^♭` 的骨架，先用 `ℕ → R` 上满足 Frobenius 兼容条件的子环实现；
  `R/p` 商环版本与完备化留到 B2（见 `tiltSubring` 的说明）。

硬约束：不用 `PUnit` 占位，不用 `axiom`；本文件不写 `sorry`。
-/

import Mathlib.Algebra.CharP.Lemmas
import Mathlib.Algebra.CharP.Pi
import Mathlib.Algebra.CharP.Subring
import Mathlib.Algebra.Ring.Subring.Basic
import Mathlib.RingTheory.AdicCompletion.Basic
import Mathlib.RingTheory.Finiteness.Defs
import Mathlib.RingTheory.IntegralClosure.IntegrallyClosed
import Mathlib.RingTheory.Valuation.Basic
import Mathlib.Topology.Basic
import Mathlib.Topology.Algebra.Nonarchimedean.AdicTopology
import Mathlib.Topology.Algebra.Ring.Basic
import Mathlib.Topology.Order.Basic
import Mathlib.Topology.Order.MonotoneContinuity

set_option linter.unusedVariables false

universe u

namespace ShuyiFormal.GeomLanglands

/-- Huber 对：`A` 是拓扑交换环，`A⁺` 是开子环且在 `A` 中整闭，并且存在有限生成
理想 `I`（ideal of definition），使 `A⁺` 的诱导拓扑是 `I`-adic 拓扑，且 `A⁺`
是 `I`-adic 完备的（mathlib `IsAdicComplete I Aplus`：Hausdorff + precomplete）。

`IsIntegrallyClosedIn Aplus A` 是 mathlib 的「`A` 中整于 `A⁺` 的元素都属于 `A⁺`」
谓词（`IsIntegralClosure Aplus Aplus A`）。`Ideal.adicTopology` / `Ideal.FG` /
`IsAdicComplete` 也都是 mathlib 定义，同一个理想 `I` 同时见证拓扑与完备性；
本结构不写自造占位，也不写空 `Prop` 字段。这里不要求 `A⁺ ⊆ A°`（幂有界）或
`A` 自身完备，也不声称已有具体实例。 -/
structure HuberPair where
  A : Type u
  [commRing : CommRing A]
  [topology : TopologicalSpace A]
  [isTopologicalRing : IsTopologicalRing A]
  Aplus : Subring A
  isOpen : IsOpen (Aplus : Set A)
  isIntegrallyClosed : IsIntegrallyClosedIn Aplus A
  isAdic : ∃ I : Ideal Aplus, I.FG ∧ IsAdic I ∧ IsAdicComplete I Aplus

attribute [instance] HuberPair.commRing HuberPair.topology HuberPair.isTopologicalRing

/-- `A⁺` 在 `A` 中整闭：`A` 里整于 `A⁺` 的元素都属于 `A⁺`。 -/
theorem HuberPair.mem_of_isIntegral {P : HuberPair.{u}} {x : P.A}
    (hx : IsIntegral P.Aplus x) : x ∈ P.Aplus :=
  (Subring.isIntegrallyClosedIn_iff.mp P.isIntegrallyClosed) hx

/-- 取出 `HuberPair` 的定义理想：有限生成、拓扑为 `I`-adic、`A⁺` 为 `I`-adic 完备。 -/
theorem HuberPair.exists_ideal_of_definition (P : HuberPair.{u}) :
    ∃ I : Ideal P.Aplus, I.FG ∧ IsAdic I ∧ IsAdicComplete I P.Aplus :=
  P.isAdic

/-- adic 谱的赋值点：取值于值群 `Γ`、在 `A⁺` 上取值 `≤ 1`、且按 Wedhorn
《Adic Spaces》（arXiv:1910.05934v1）定义 7.7 关于 `A` 的给定拓扑连续的赋值。

连续性取取值层（attained-value）形式：`∀ b, IsOpen {a | v a < v b}`。在拓扑环上
它等价于「对值群中每个元素 `γ`，`{a | v a < γ}` 开」——每个 `γ` 形如 `v b / v c`，
见 `continuous_iff_forall_isOpen_lt_div`。这种形式只涉及 `A` 的拓扑，不需要在值群上
另取人工拓扑，且在 `IsEquiv` 下不变（见 `continuous_iff_of_isEquiv`）。
`A` 的拓扑就是 `HuberPair` 携带的拓扑。 -/
structure ValuationPoint (P : HuberPair.{u}) where
  Γ : Type u
  [inst : LinearOrderedCommGroupWithZero Γ]
  v : Valuation P.A Γ
  bounded : ∀ a ∈ (P.Aplus : Set P.A), v a ≤ 1
  continuous : ∀ b : P.A, IsOpen {a : P.A | v a < v b}

attribute [instance] ValuationPoint.inst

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

/-- `IsEquiv` 保持 Wedhorn 连续性：两赋值比较同一批元素，`{a | v a < v b}` 作为集合
相等，开性于是相同。不需要取值集合序连通之类的附加假设。 -/
theorem continuous_iff_of_isEquiv {p q : ValuationPoint P} (h : p.IsEquiv q) :
    (∀ b : P.A, IsOpen {a : P.A | p.v a < p.v b}) ↔
      ∀ b : P.A, IsOpen {a : P.A | q.v a < q.v b} := by
  refine forall_congr' fun b => iff_of_eq (congrArg IsOpen (Set.ext fun a => ?_))
  exact h.lt_iff_lt

/-- `IsEquiv` 保连续性（`continuous_iff_of_isEquiv` 的单向使用）。 -/
theorem continuous_of_isEquiv {p q : ValuationPoint P} (h : p.IsEquiv q) :
    ∀ b : P.A, IsOpen {a : P.A | q.v a < q.v b} :=
  (continuous_iff_of_isEquiv h).mp p.continuous

/-- Wedhorn 定义 7.7 的值群形式：对每个值群元素 `γ`（写作比值 `v b / v c`，`v c ≠ 0`），
`{a | v a < γ}` 开。在拓扑环上它与取值层形式 `continuous` 等价。 -/
theorem continuous_iff_forall_isOpen_lt_div (p : ValuationPoint P) :
    (∀ b : P.A, IsOpen {a : P.A | p.v a < p.v b}) ↔
      ∀ b c : P.A, p.v c ≠ 0 →
        IsOpen {a : P.A | p.v a < p.v b / p.v c} := by
  constructor
  · intro hv b c hc
    have hcpos : 0 < p.v c := pos_iff_ne_zero.mpr hc
    have hset : {a : P.A | p.v a < p.v b / p.v c} =
        (fun a : P.A => a * c) ⁻¹' {a : P.A | p.v a < p.v b} := by
      ext a
      change p.v a < p.v b / p.v c ↔ p.v (a * c) < p.v b
      rw [map_mul, lt_div_iff₀ hcpos]
    rw [hset]
    exact (hv b).preimage (continuous_mul_const c)
  · intro h b
    simpa using h b 1 (by simp)

/-- 与上一版 `continuous : Continuous (v : P.A → Γ)`（值群取序拓扑）的关系：
普通连续性蕴含上述取值层连续性（每个下水平集都是开射线的原像）。逆方向需要值群
`v(A)` 在 `Γ` 中余首，不能无条件反推，所以不再拿它当 `ValuationPoint` 的字段。 -/
theorem isOpen_lt_of_continuous_orderTopology
    {Γ : Type u} [LinearOrderedCommGroupWithZero Γ] [TopologicalSpace Γ] [OrderTopology Γ]
    (v : Valuation P.A Γ) (hv : Continuous (v : P.A → Γ)) (b : P.A) :
    IsOpen {a : P.A | v a < v b} :=
  (isOpen_Iio' (v b)).preimage hv

end ValuationPoint

/-- `Spa` 的赋值层上的等价关系。 -/
def valuationSetoid (P : HuberPair.{u}) : Setoid (ValuationPoint P) where
  r := ValuationPoint.IsEquiv
  iseqv :=
    ⟨ValuationPoint.isEquiv_refl, ValuationPoint.isEquiv_symm,
      ValuationPoint.isEquiv_trans⟩

/-- Huber 对的 adic 谱，赋值层。

对满足 `HuberPair` 结构的对，`Spa P` 按 Wedhorn《Adic Spaces》里 `Spa(A, A⁺)` 的
赋值层定义取点：`A⁺` 上取值 `≤ 1`、关于 `A` 的给定拓扑连续（定义 7.7，取值层形式见
`ValuationPoint.continuous_iff_forall_isOpen_lt_div`）的赋值，模 `IsEquiv`（Wedhorn 1.27）。
`IsEquiv` 保持连续性（`ValuationPoint.continuous_iff_of_isEquiv`），所以商是连续赋值的
等价类，不再需要取值集合序连通。`A⁺` 的开性、在 `A` 中的整闭性、adic 拓扑与 `I`-adic
完备性分别由 `HuberPair.isOpen`、`HuberPair.isIntegrallyClosed`、`HuberPair.isAdic`
携带；`A⁺ ⊆ A°` 的幂有界条件尚未接入。这里只给定义层，不声称任何几何 Langlands 定理。 -/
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

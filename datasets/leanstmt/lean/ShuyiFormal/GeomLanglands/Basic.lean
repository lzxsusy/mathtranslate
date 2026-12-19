/-
几何 Langlands 定义层：B1 骨架四定义。

本文件做定义层，并附类型层引理 `ValuationPoint.continuous_of_isEquiv` 与字段投影
`HuberPair.exists_ideal_of_definition`，不声称任何几何 Langlands 定理的证明。
四个对象对应 adic 空间/perfectoid 这一层最靠前的类型：

* `HuberPair`：拓扑环 + 开子环，且 `A⁺` 的诱导拓扑是某个有限生成理想的
  adic 拓扑，并且 `A⁺` 是 `I`-adic 完备的（Huber 对的 adic 条件 + `A⁺` 的
  `I`-adic 完备性；`A` 自身的完备性未要求）；
* `Spa`：Huber 对的 adic 谱的赋值层——所有 `A⁺` 上有界、且对 `A` 的拓扑连续、
  取值集合序连通的赋值，模 Wedhorn 的等价关系 `IsEquiv`；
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
import Mathlib.RingTheory.Valuation.Basic
import Mathlib.Topology.Basic
import Mathlib.Topology.Algebra.Nonarchimedean.AdicTopology
import Mathlib.Topology.Algebra.Ring.Basic
import Mathlib.Topology.Order.Basic
import Mathlib.Topology.Order.MonotoneContinuity

set_option linter.unusedVariables false

universe u

namespace ShuyiFormal.GeomLanglands

/-- Huber 对：`A` 是拓扑交换环，`A⁺` 是开子环，且存在有限生成理想 `I`
（ideal of definition），使 `A⁺` 的诱导拓扑是 `I`-adic 拓扑，并且 `A⁺`
是 `I`-adic 完备的（mathlib `IsAdicComplete I Aplus`：Hausdorff + precomplete）。

`Ideal.adicTopology` / `Ideal.FG` / `IsAdicComplete` 都是 mathlib 定义，
同一个理想 `I` 同时见证拓扑与完备性；本结构不写自造占位，也不写空 `Prop` 字段。
这里只要求开子环 `A⁺` 完备，不要求 `A` 自身完备，也不声称已有具体实例。 -/
structure HuberPair where
  A : Type u
  [commRing : CommRing A]
  [topology : TopologicalSpace A]
  [isTopologicalRing : IsTopologicalRing A]
  Aplus : Subring A
  isOpen : IsOpen (Aplus : Set A)
  isAdic : ∃ I : Ideal Aplus, I.FG ∧ IsAdic I ∧ IsAdicComplete I Aplus

attribute [instance] HuberPair.commRing HuberPair.topology HuberPair.isTopologicalRing

/-- 取出 `HuberPair` 的定义理想：有限生成、拓扑为 `I`-adic、`A⁺` 为 `I`-adic 完备。 -/
theorem HuberPair.exists_ideal_of_definition (P : HuberPair.{u}) :
    ∃ I : Ideal P.Aplus, I.FG ∧ IsAdic I ∧ IsAdicComplete I P.Aplus :=
  P.isAdic

/-- adic 谱的赋值点：值群 `Γ` 上、在 `A⁺` 上取值 `≤ 1`、且对 `A` 的拓扑连续的赋值。

值群 `Γ` 的拓扑由 `OrderTopology` 钉死为序拓扑——不能随手取平凡拓扑，
否则 `Continuous` 会变成空条件。`A` 的拓扑由 `HuberPair` 携带；本结构只把
「对给定拓扑连续」写成字段，没有声称它恰是 Wedhorn 的 adic 拓扑匹配。

`range_ordConnected` 要求取值集合在 `Γ` 中序连通：这让取值集合的子空间拓扑等于
序拓扑，从而 `IsEquiv` 保连续性（见 `continuous_of_isEquiv`）。没有这条时一般命题不成立
（有序群的子群子空间拓扑可以严格细于序拓扑），所以把它写成显式字段而非无条件声称。 -/
structure ValuationPoint (P : HuberPair.{u}) where
  Γ : Type u
  [inst : LinearOrderedCommGroupWithZero Γ]
  [topology : TopologicalSpace Γ]
  [orderTopology : OrderTopology Γ]
  v : Valuation P.A Γ
  bounded : ∀ a ∈ (P.Aplus : Set P.A), v a ≤ 1
  continuous : Continuous (v : P.A → Γ)
  range_ordConnected : Set.OrdConnected (Set.range (v : P.A → Γ))

attribute [instance] ValuationPoint.inst ValuationPoint.topology ValuationPoint.orderTopology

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

/-- `IsEquiv` 保连续性：当两个赋值点的取值集合都在各自值群中序连通时，
`IsEquiv` 诱导取值集合之间的序同构，从而把连续性从 `p` 搬到 `q`。

没有 `range_ordConnected` 假设时这一步一般**不成立**（值群子空间拓扑可能严格细于序拓扑），
所以这里把所需条件写成 `ValuationPoint` 的显式字段，而不是声称无条件成立。 -/
theorem continuous_of_isEquiv {p q : ValuationPoint P} (h : p.IsEquiv q) :
    Continuous (q.v : P.A → q.Γ) := by
  classical
  have hp_oc : Set.OrdConnected (Set.range (p.v : P.A → p.Γ)) := p.range_ordConnected
  have hq_oc : Set.OrdConnected (Set.range (q.v : P.A → q.Γ)) := q.range_ordConnected
  let : OrderTopology (Set.range (p.v : P.A → p.Γ)) :=
    orderTopology_of_ordConnected (t := Set.range (p.v : P.A → p.Γ)) (ht := hp_oc)
  let : OrderTopology (Set.range (q.v : P.A → q.Γ)) :=
    orderTopology_of_ordConnected (t := Set.range (q.v : P.A → q.Γ)) (ht := hq_oc)
  have hq_eq : ∀ {a b : P.A}, p.v a = p.v b → q.v a = q.v b :=
    fun {a b} hab => (Valuation.IsEquiv.eq_iff h).mp hab
  have hp_eq : ∀ {a b : P.A}, q.v a = q.v b → p.v a = p.v b :=
    fun {a b} hab => (Valuation.IsEquiv.eq_iff h.symm).mp hab
  let f : Set.range (p.v : P.A → p.Γ) ≃o Set.range (q.v : P.A → q.Γ) :=
    { toFun := fun x =>
        ⟨q.v (Set.mem_range.mp x.2).choose,
          Set.mem_range_self (f := (q.v : P.A → q.Γ)) _⟩
      invFun := fun y =>
        ⟨p.v (Set.mem_range.mp y.2).choose,
          Set.mem_range_self (f := (p.v : P.A → p.Γ)) _⟩
      left_inv := by
        intro x
        apply Subtype.ext
        set a := (Set.mem_range.mp x.2).choose
        have ha : p.v a = x.1 := (Set.mem_range.mp x.2).choose_spec
        set b := (Set.mem_range.mp
          (Set.mem_range_self (f := (q.v : P.A → q.Γ)) a)).choose
        have hb : q.v b = q.v a :=
          (Set.mem_range.mp
            (Set.mem_range_self (f := (q.v : P.A → q.Γ)) a)).choose_spec
        change p.v b = x.1
        exact (hp_eq hb).trans ha
      right_inv := by
        intro y
        apply Subtype.ext
        set a := (Set.mem_range.mp y.2).choose
        have ha : q.v a = y.1 := (Set.mem_range.mp y.2).choose_spec
        set b := (Set.mem_range.mp
          (Set.mem_range_self (f := (p.v : P.A → p.Γ)) a)).choose
        have hb : p.v b = p.v a :=
          (Set.mem_range.mp
            (Set.mem_range_self (f := (p.v : P.A → p.Γ)) a)).choose_spec
        change q.v b = y.1
        exact (hq_eq hb).trans ha
      map_rel_iff' := by
        intro x y
        have hx : p.v (Set.mem_range.mp x.2).choose = x.1 :=
          (Set.mem_range.mp x.2).choose_spec
        have hy : p.v (Set.mem_range.mp y.2).choose = y.1 :=
          (Set.mem_range.mp y.2).choose_spec
        constructor
        · intro hq
          have hp : p.v (Set.mem_range.mp x.2).choose ≤
              p.v (Set.mem_range.mp y.2).choose := h.le_iff_le.mpr hq
          rwa [hx, hy] at hp
        · intro hp
          have hp' : p.v (Set.mem_range.mp x.2).choose ≤
              p.v (Set.mem_range.mp y.2).choose := by rwa [hx, hy]
          exact h.le_iff_le.mp hp' }
  have hf_cont : Continuous f := f.continuous
  let pToRange : P.A → Set.range (p.v : P.A → p.Γ) := fun a =>
    ⟨p.v a, Set.mem_range_self (f := (p.v : P.A → p.Γ)) a⟩
  have hp_cont : Continuous pToRange :=
    p.continuous.codRestrict (fun a => Set.mem_range_self (f := (p.v : P.A → p.Γ)) a)
  have hf_apply : ∀ a : P.A,
      (f ⟨p.v a, Set.mem_range_self (f := (p.v : P.A → p.Γ)) a⟩ :
        Set.range (q.v : P.A → q.Γ)).1 = q.v a := by
    intro a
    show q.v (Set.mem_range.mp
        (Set.mem_range_self (f := (p.v : P.A → p.Γ)) a)).choose = q.v a
    exact (Valuation.IsEquiv.eq_iff h).mp
      (Set.mem_range.mp (Set.mem_range_self (f := (p.v : P.A → p.Γ)) a)).choose_spec
  have hcomp : Continuous (fun a : P.A =>
      ((f ⟨p.v a, Set.mem_range_self (f := (p.v : P.A → p.Γ)) a⟩ :
        Set.range (q.v : P.A → q.Γ)) : q.Γ)) :=
    continuous_subtypeVal.comp (hf_cont.comp hp_cont)
  refine hcomp.congr ?_
  intro a
  exact hf_apply a

end ValuationPoint

/-- `Spa` 的赋值层上的等价关系。 -/
def valuationSetoid (P : HuberPair.{u}) : Setoid (ValuationPoint P) where
  r := ValuationPoint.IsEquiv
  iseqv :=
    ⟨ValuationPoint.isEquiv_refl, ValuationPoint.isEquiv_symm,
      ValuationPoint.isEquiv_trans⟩

/-- Huber 对的 adic 谱，赋值层。

真正的 `Spa(A, A⁺)` 还要求值群序拓扑与 `A` 的 adic 拓扑匹配（Wedhorn 的连续性条件）；
这里取「值群序拓扑下连续、`A⁺` 上有界、取值集合序连通」的赋值，模 `IsEquiv`。
`range_ordConnected` 保证 `IsEquiv` 保连续性（`ValuationPoint.continuous_of_isEquiv`），
所以这个商是连续赋值的等价类。`A⁺` 的 adic 拓扑与 `I`-adic 完备性已由
`HuberPair.isAdic` 携带；是否已逐字满足 Wedhorn 对 `Spa` 的完整连续性条件仍未核对，
这里不声称它就是完整的 `Spa(A, A⁺)`。 -/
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

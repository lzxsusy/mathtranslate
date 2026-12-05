/-
GNO 1977（Goddard–Nuyts–Olive, "Gauge Theories and Magnetic Charge",
Nucl. Phys. B125 (1977) 1–28）陈述层转写：可落在 mathlib 上的离散/代数部分。

对应语料卡：datasets/leanstmt/cards/statements/gno1977-s01 .. s06。

注意：本文件只做"陈述层"（L1），不含证明工作量的创造性内容；
结构性缺口见 Gaps.lean。2026-12-05 起末尾多了一条**未建卡**的补充引理
（`weight_sum_condition`，见文件末尾 S07 的说明）。
-/
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Fourier.FiniteAbelian.PontryaginDuality
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.RingTheory.RootsOfUnity.Complex

set_option maxHeartbeats 800000

namespace GNO1977

/-!
### S01 整数权（式 (1.3) 的 U(1) 特例 / 权格的整数性）

GNO 的磁权 $p_i$ 在归一化后落在权格上；对 $U(1)$ 而言，"权"就是整数：
$\exp(2\pi i z) = 1 \iff z \in \mathbb{Z}$。
-/
theorem weight_integrality (z : ℂ) :
    Complex.exp (2 * (Real.pi : ℂ) * Complex.I * z) = 1 ↔ ∃ n : ℤ, z = (n : ℂ) := by
  rw [Complex.exp_eq_one_iff]
  constructor
  · rintro ⟨n, hn⟩
    refine ⟨n, ?_⟩
    have hne : (2 * (Real.pi : ℂ) * Complex.I) ≠ 0 := by
      simp [Real.pi_ne_zero]
    have h : (2 * (Real.pi : ℂ) * Complex.I) * z = (2 * (Real.pi : ℂ) * Complex.I) * (n : ℂ) := by
      rw [hn]; ring
    exact mul_left_cancel₀ hne h
  · rintro ⟨n, rfl⟩
    exact ⟨n, by ring⟩

/-!
### S02 狄拉克量子化条件（式 (1.3) 的 $U(1)$ 情形）

$\exp(4\pi i z) = 1 \iff 2z \in \mathbb{Z}$，即电荷与磁荷乘积取半整数，
这正是 GNO 式 (1.3) $\exp(4\pi i eG) = 1$ 在 $U(1)$ 上的形式。
-/
theorem dirac_quantization (z : ℂ) :
    Complex.exp (4 * (Real.pi : ℂ) * Complex.I * z) = 1 ↔ ∃ n : ℤ, 2 * z = (n : ℂ) := by
  rw [Complex.exp_eq_one_iff]
  constructor
  · rintro ⟨n, hn⟩
    refine ⟨n, ?_⟩
    have hne : (2 * (Real.pi : ℂ) * Complex.I) ≠ 0 := by
      simp [Real.pi_ne_zero]
    have h : (2 * (Real.pi : ℂ) * Complex.I) * (2 * z) =
        (2 * (Real.pi : ℂ) * Complex.I) * (n : ℂ) := by
      have h1 : (2 * (Real.pi : ℂ) * Complex.I) * (2 * z) =
          4 * (Real.pi : ℂ) * Complex.I * z := by ring
      rw [h1, hn]
      ring
    exact mul_left_cancel₀ hne h
  · rintro ⟨n, hn⟩
    refine ⟨n, ?_⟩
    rw [← hn]
    ring

/-!
### S03 $SU(N)$ 中心元（磁权和的模 $N$ 条件）

若 $k \in \mathbb{Z}$，则 $\zeta = \exp(2\pi i k/N)$ 满足 $\zeta^N = 1$：
这是 $SU(N)$ 的权格中 $\sum_i p_i \equiv 0 \pmod N$ 的单变量原型。
-/
theorem center_element_pow (N : ℕ) (hN : N ≠ 0) (k : ℤ) :
    (Complex.exp (2 * (Real.pi : ℂ) * Complex.I * (k : ℂ) / N)) ^ N = 1 := by
  rw [← Complex.exp_natCast_mul]
  have h : (N : ℂ) * (2 * (Real.pi : ℂ) * Complex.I * (k : ℂ) / N) =
      2 * (Real.pi : ℂ) * Complex.I * (k : ℂ) := by
    field_simp
  rw [h]
  simpa [mul_assoc, mul_comm, mul_left_comm] using Complex.exp_int_mul_two_pi_mul_I k

/-!
### S04 对偶群与原群同阶

磁对偶群 $H^\vee = \operatorname{Hom}(H, U(1))$ 与原群同阶（GNO §4–5 的有限群情形）。
-/
theorem dual_card {α : Type*} [AddCommGroup α] [Fintype α] :
    Fintype.card (AddChar α ℂ) = Fintype.card α :=
  AddChar.card_eq

/-!
### S05 双对偶 $(H^\vee)^\vee \cong H$（式 (1.6) 的有限阿贝尔情形）

GNO 式 (1.6)：$(H^\vee)^\vee = H$。对有限阿贝尔群由 Pontryagin 双对偶给出。
-/
theorem double_dual (n : ℕ) [NeZero n] :
    Nonempty (ZMod n ≃+ AddChar (AddChar (ZMod n) ℂ) ℂ) :=
  ⟨AddChar.doubleDualEquiv⟩

/-!
### S06 Weyl 反射 $p \mapsto -p$ 保持量子化条件

秩 1 情形 Weyl 群 $S_2$ 把磁权 $p$ 送到 $-p$；量子化条件
$\exp(4\pi i z) = 1$ 在这个反射下不变。
-/
theorem magnetic_weight_neg (z : ℂ) :
    Complex.exp (4 * (Real.pi : ℂ) * Complex.I * z) = 1 ↔
      Complex.exp (4 * (Real.pi : ℂ) * Complex.I * (-z)) = 1 := by
  have hneg : 4 * (Real.pi : ℂ) * Complex.I * (-z) = -(4 * (Real.pi : ℂ) * Complex.I * z) := by
    ring
  rw [hneg, Complex.exp_neg, inv_eq_one]

/-!
### S07（补充引理，未建卡）SU(N) 权格条件：对角矩阵行列式为 1，当且仅当 $\sum p_i \equiv 0 \pmod N$

`s03` 卡的原文陈述里记了矩阵层面的半句：「SU(N) 的权格中
$\sum p_i \equiv 0 \pmod N$，等价于 $\mathrm{diag}(\zeta^{p_1},\dots,\zeta^{p_N})$ 落在 SU(N) 里」，
该卡备注也指出「矩阵层面『落在 SU(N) 里』需行列式为 1」。这里补上它的 Lean 证明。

注意：GNO 1977 的 CERN 影印件不在本机，原文页未能复核，故**暂不建卡**
（建卡要求 `natural_language.en` 能在原文核到）；本引理只作证明层补充。
-/

/-- 整数指数的乘法—加法桥：$\prod_i a^{f_i} = a^{\sum_i f_i}$（$a \neq 0$）。 -/
lemma prod_zpow_eq_sum {ι : Type*} [DecidableEq ι] (a : ℂ) (ha : a ≠ 0)
    (s : Finset ι) (f : ι → ℤ) :
    s.prod (fun i => a ^ f i) = a ^ s.sum f := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert x s hx ih =>
      rw [Finset.prod_insert hx, Finset.sum_insert hx, ih, zpow_add₀ ha]

/-- 对角矩阵 $\mathrm{diag}(\zeta^{p_1},\dots,\zeta^{p_N})$（$\zeta$ 为本原 $N$ 次单位根）
的行列式为 1，当且仅当 $\sum p_i$ 被 $N$ 整除。 -/
theorem weight_sum_condition (N : ℕ) [NeZero N] (ζ : ℂ) (hζ : IsPrimitiveRoot ζ N)
    (p : Fin N → ℤ) :
    Matrix.det (Matrix.diagonal (fun i => ζ ^ p i)) = 1 ↔ (N : ℤ) ∣ ∑ i, p i := by
  rw [Matrix.det_diagonal, prod_zpow_eq_sum ζ (hζ.ne_zero (NeZero.ne N)),
    hζ.zpow_eq_one_iff_dvd]

/-- 具体实例：$\zeta = \exp(2\pi i k/N)$，$k$ 与 $N$ 互素（本原性由 mathlib 给出）。 -/
theorem weight_sum_condition_exp (N : ℕ) [NeZero N] (k : ℤ) (hk : IsCoprime k N)
    (p : Fin N → ℤ) :
    Matrix.det (Matrix.diagonal (fun i =>
        Complex.exp (2 * Real.pi * Complex.I * (k / N)) ^ p i)) = 1 ↔
      (N : ℤ) ∣ ∑ i, p i :=
  weight_sum_condition N _ (Complex.isPrimitiveRoot_exp_of_isCoprime k N (NeZero.ne N) hk) p

end GNO1977

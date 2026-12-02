/-
  Frenkel–Witten, "Geometric Endoscopy and Mirror Symmetry",
  arXiv:0710.5939v3 (2008) —— 陈述层形式化（缺口 GAP）。

  本文件只记录定理 7.1 的**语句形状**：在 §7 的设定下，(7.8) 的受限张量积
  是 SL₂(A_F) 的自守表示，当且仅当非分裂点集合 S 的基数为偶数。

  **这不是对定理 7.1 的形式化。** `IsAutomorphic` 是不透明占位谓词；真正的
  陈述需要 adele 环、自守表示、局部 L-包、受限张量积与 Hecke 特征标，这些
  在 Mathlib 中都没有。文件末尾的 `sorry` 只用于让缺口陈述通过语法检查。

  纪律：本文件的声明只是占位签名，不构成“已形式化的命题”；卡片
  `verification.status` 必须为 `gap`，`gaps[].reason` 必须写清缺口。
-/
set_option autoImplicit false

namespace FW08.Gaps

/-- 占位：受限张量积 $\bigotimes'_{x\in C}\pi_x$ 是 $SL_2(\mathbb{A}_F)$ 的自守表示。

真实定义需要：函数域 $F$ 的 adele 环 $\mathbb{A}_F$、$SL_2(\mathbb{A}_F)$ 的
自守表示、局部表示 $\pi_x$ 与受限张量积。Mathlib 没有这些对象。 -/
opaque IsAutomorphic {α : Type} : List α → Prop

/-- 定理 7.1（奇偶判据）的语句形状。

`S` 是 §7 中“非分裂且 $K_x=K''_x$”的有限点集；这里用 `List α` 只记录其
基数。结论 `IsAutomorphic S ↔ S.length % 2 = 0` 是原定理的奇偶骨架，不是
对原定理的忠实形式化。 -/
theorem automorphic_iff_even {α : Type} (S : List α) :
    IsAutomorphic S ↔ S.length % 2 = 0 := by
  sorry

end FW08.Gaps

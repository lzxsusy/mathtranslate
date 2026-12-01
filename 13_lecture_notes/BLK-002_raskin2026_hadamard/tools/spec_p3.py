"""SPEC_RANGES for Hadamard 2026 p3 (第 3 讲, 02:06:59, cid 36678993563).

Read off the p3 transcript against 源码/sections/s02-cusp.tex (§2.1 常数项与尖点)
and s05-whittaker.tex (§5.1 Whittaker 系数, §5.2 范畴化几何 Langlands).

p3 开头并不直接讲 §2.1: 前半场用 Eisenstein 级数 (常数项函子的左伴随) 作动机,
接 Drinfeld--Gaitsgory 第二伴随的证明 outline, 中间穿插 Zastava/除子等讲义未写的
几何; 约 68 分钟起是 Raskin--Joachim 的紧生成定理与 AG 代数 (最后讲 §5.2 的
tempered 子范畴). 锚点按 p1 先例钉到最近的小节, 不改写讲义.

这是第一段 (0--5400 s, 会话上限): 表覆盖到 seg 151, 次日全量跑可原样复用。
page 口径: tex 的 \\srcpage +1。§2.1 = p7, §5.1 = p16, §5.2 = p18。
"""
W = 'raskin_glc/'
WHIT = W + 'concept/whittaker-coefficient'
COEFF = W + 'concept/coefficient-functor'
CATGL = W + 'concept/categorical-geometric-langlands'
CUSP = W + 'concept/cuspidal-sheaf'

# seg-range -> (section, anchor, kind, page, cards, confidence)
SPEC_RANGES = [
    (0, 2, '2.1', 'def:ct', 'definition', 7, [], 'high'),
    (3, 5, '2.1', 'def:ct', 'construction', 7, [], 'high'),
    (6, 14, '2.1', 'thm:second-adjoint', 'motivation', 7, [], 'medium'),
    (15, 15, '2.1', 'def:cuspidal', 'definition', 7, [CUSP], 'high'),
    (16, 20, '2.1', 'thm:second-adjoint', 'theorem', 7, [], 'high'),
    (21, 24, '5.2', 'rem:cohnilp', 'definition', 18, [CATGL], 'medium'),
    (25, 29, '2.1', 'thm:second-adjoint', 'remark', 7, [], 'medium'),
    (30, 30, '5.2', 'thm:action-factors', 'remark', 18, [CATGL], 'medium'),
    (31, 39, '2.1', None, 'aside', 7, [], 'medium'),
    (40, 44, '2.1', 'thm:second-adjoint', 'proof', 7, [], 'high'),
    (45, 49, '2.1', 'thm:second-adjoint', 'remark', 7, [], 'medium'),
    (50, 53, '5.2', 'thm:action-factors', 'construction', 18, [CATGL], 'medium'),
    (54, 59, '5.2', 'thm:action-factors', 'construction', 18, [CATGL, COEFF], 'high'),
    (60, 64, '2.1', 'thm:second-adjoint', 'proof', 7, [], 'high'),
    (65, 70, '2.1', 'thm:second-adjoint', 'remark', 7, [], 'medium'),
    (71, 74, '2.1', 'thm:second-adjoint', 'proof', 7, [], 'medium'),
    (75, 80, '2.1', 'thm:second-adjoint', 'remark', 7, [], 'medium'),
    (81, 82, '5.2', None, 'aside', 18, [], 'medium'),
    (83, 85, '5.2', 'thm:action-factors', 'remark', 18, [CATGL], 'medium'),
    (86, 90, '5.2', 'thm:action-factors', 'construction', 18, [CATGL, COEFF], 'high'),
    (91, 98, '5.2', 'thm:action-factors', 'remark', 18, [CATGL], 'medium'),
    (99, 104, '2.1', 'thm:second-adjoint', 'remark', 7, [], 'medium'),
    (105, 113, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
    (114, 124, '5.2', 'thm:categorical-ultimate', 'theorem', 18, [CATGL], 'high'),
    (125, 135, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
    (136, 137, '5.1', 'def:whittaker0', 'remark', 16, [WHIT], 'medium'),
    (138, 145, '5.2', 'thm:categorical-ultimate', 'definition', 18, [CATGL], 'high'),
    (146, 148, '5.2', 'thm:LG', 'theorem', 18, [CATGL], 'high'),
    (149, 149, '5.2', 'thm:categorical-ultimate', 'remark', 18, [CATGL], 'medium'),
    (150, 151, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
]

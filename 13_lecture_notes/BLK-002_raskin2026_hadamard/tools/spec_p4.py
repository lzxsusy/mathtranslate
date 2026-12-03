"""SPEC_RANGES for Hadamard 2026 p4 (第 4 讲, 02:00:33, cid 36751150012).

第 4 讲开场板书即写 "Goal: outline the proof of dR GLC, uses some input from the
theory of KM localization"。整场围绕源码 s05-whittaker.tex §5.2（范畴化几何
Langlands）的 rem:proof 展开：先回顾 AG 的构造与 de Rham 侧整体截面只有标量的
特征，再列三条输入（eta 是 nice morphism、AG_irred 是 perfect complex、带正则
奇点的平坦联络），随后用 Whittaker 系数函子的 exact 性证 AG_irred 是向量丛
（§5.1），再用局部上同调 / Cohen--Macaulay 得 eta 是 iso。约 76 分钟起转一般
代数几何：quasi-smooth 叠的 Lefschetz 数与 Krull 维数、virtual dimension，为
第二段估计可约局部系统的余维与单连通性做准备；结尾是致谢。

第一段只做 0--5400 s（块 0--87, seg 0--143）。表覆盖全讲，第二段（块 88--117,
seg 144--192）的块在 --until 5400 时被跳过。

page 口径: tex 的 \\srcpage +1。§5.1 = p16, §5.2 = p18。
"""
W = 'raskin_glc/'
WHIT = W + 'concept/whittaker-coefficient'
COEFF = W + 'concept/coefficient-functor'
CATGL = W + 'concept/categorical-geometric-langlands'
CUSP = W + 'concept/cuspidal-sheaf'

# seg-range -> (section, anchor, kind, page, cards, confidence)
SPEC_RANGES = [
    (0, 1, '5.2', 'rem:proof', 'motivation', 18, [], 'high'),
    (2, 3, '5.2', None, 'aside', 18, [], 'medium'),
    (4, 7, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
    (8, 9, '5.2', 'thm:action-factors', 'motivation', 18, ['raskin_glc/concept/categorical-geometric-langlands'], 'medium'),
    (10, 13, '5.2', 'thm:LG', 'construction', 18, ['raskin_glc/concept/categorical-geometric-langlands'], 'high'),
    (14, 14, '5.2', 'rem:proof', 'remark', 18, [], 'high'),
    (15, 20, '5.2', None, 'aside', 18, [], 'medium'),
    (21, 24, '5.2', 'rem:proof', 'theorem', 18, [], 'high'),
    (25, 26, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
    (27, 27, '5.2', None, 'aside', 18, [], 'medium'),
    (28, 29, '5.2', 'thm:action-factors', 'remark', 18, ['raskin_glc/concept/categorical-geometric-langlands'], 'medium'),
    (30, 31, '5.2', None, 'aside', 18, [], 'medium'),
    (32, 34, '5.2', 'rem:proof', 'proof', 18, [], 'high'),
    (35, 36, '5.1', 'def:whittaker0', 'remark', 16, ['raskin_glc/concept/whittaker-coefficient'], 'high'),
    (37, 38, '5.2', 'rem:cohnilp', 'remark', 18, ['raskin_glc/concept/categorical-geometric-langlands'], 'high'),
    (39, 40, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
    (41, 45, '5.2', None, 'aside', 18, ['raskin_glc/concept/cuspidal-sheaf'], 'medium'),
    (46, 52, '5.2', 'thm:action-factors', 'construction', 18, ['raskin_glc/concept/categorical-geometric-langlands'], 'high'),
    (53, 54, '5.2', 'rem:proof', 'remark', 18, [], 'high'),
    (55, 58, '5.1', 'def:whittaker0', 'construction', 16, ['raskin_glc/concept/whittaker-coefficient'], 'high'),
    (59, 60, '5.1', 'thm:coeff-ff', 'construction', 16, ['raskin_glc/concept/whittaker-coefficient', 'raskin_glc/concept/coefficient-functor'], 'high'),
    (61, 64, '5.1', 'thm:coeff-ff', 'theorem', 16, ['raskin_glc/concept/whittaker-coefficient', 'raskin_glc/concept/coefficient-functor'], 'high'),
    (65, 67, '5.1', 'thm:coeff-ff', 'construction', 16, ['raskin_glc/concept/whittaker-coefficient'], 'medium'),
    (68, 70, '5.2', 'thm:action-factors', 'construction', 18, ['raskin_glc/concept/categorical-geometric-langlands'], 'high'),
    (71, 74, '5.2', 'thm:action-factors', 'proof', 18, ['raskin_glc/concept/categorical-geometric-langlands'], 'high'),
    (75, 75, '5.2', None, 'aside', 18, [], 'medium'),
    (76, 77, '5.2', 'rem:proof', 'remark', 18, [], 'high'),
    (78, 84, '5.2', None, 'aside', 18, ['raskin_glc/concept/cuspidal-sheaf'], 'medium'),
    (85, 87, '5.2', 'rem:proof', 'theorem', 18, [], 'high'),
    (88, 89, '5.2', 'rem:proof', 'proof', 18, [], 'high'),
    (90, 90, '5.2', None, 'aside', 18, [], 'medium'),
    (91, 96, '5.2', 'rem:proof', 'proof', 18, [], 'high'),
    (97, 98, '5.2', None, 'aside', 18, [], 'medium'),
    (99, 100, '5.2', 'rem:cohnilp', 'construction', 18, ['raskin_glc/concept/categorical-geometric-langlands'], 'high'),
    (101, 101, '5.2', 'rem:proof', 'theorem', 18, [], 'high'),
    (102, 103, '5.2', None, 'aside', 18, [], 'medium'),
    (104, 110, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
    (111, 113, '5.2', 'rem:cohnilp', 'construction', 18, ['raskin_glc/concept/categorical-geometric-langlands'], 'high'),
    (114, 125, '5.2', 'rem:proof', 'proof', 18, [], 'high'),
    (126, 127, '5.2', None, 'aside', 18, [], 'medium'),
    (128, 145, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (146, 159, '5.2', 'rem:proof', 'proof', 18, [], 'high'),
    (160, 170, '5.2', 'rem:proof', 'proof', 18, [], 'high'),
    (171, 185, '5.2', 'rem:proof', 'proof', 18, [], 'high'),
    (186, 191, '5.2', 'rem:proof', 'proof', 18, [], 'medium'),
    (192, 192, '5.2', None, 'aside', 18, [], 'high'),
]

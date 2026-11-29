"""SPEC_RANGES for Hadamard 2026 p2 (第 2 讲，01:47:46, cid 36656514640).

Read off the p2 transcript against 源码/sections/s05-whittaker.tex (§5.1 Whittaker
系数, §5.2 范畴化几何 Langlands) plus the opening recap of §1.1/§4.1.  This is
the *first 90-minute segment*: the session cap keeps blocks with t0 < 5400 s, so
the table also covers the blocks just after the cut (for a later full run the
tail of the table is reused as is).

page 口径同 p1: tex 的 \\srcpage +1。§5.1 = p16, §5.2 = p18。
"""
W = 'raskin_glc/'
WHIT = W + 'concept/whittaker-coefficient'
COEFF = W + 'concept/coefficient-functor'
EIGEN = W + 'concept/hecke-eigensheaf'
CATGL = W + 'concept/categorical-geometric-langlands'
FOUR = W + 'concept/fourier-deligne-transform'

# seg-range -> (section, anchor, kind, page, cards, confidence)
SPEC_RANGES = [
    (0, 3, '1.1', 'sec:1.1', 'motivation', 3, [], 'high'),
    (4, 6, '4.1', 'def:hecke-functor', 'motivation', 12, [], 'high'),
    (7, 8, '5.2', None, 'aside', 18, [], 'medium'),
    (9, 11, '5.2', 'sec:5.2', 'definition', 18, [CATGL], 'high'),
    (12, 15, '5.2', 'ex:ev-loc', 'construction', 18, [CATGL], 'high'),
    (16, 19, '5.2', 'ex:ev-loc', 'definition', 18, [CATGL], 'high'),
    (20, 23, '5.2', 'ex:ev-loc', 'construction', 18, [CATGL], 'high'),
    (24, 25, '5.2', None, 'aside', 18, [], 'medium'),
    (26, 32, '5.2', 'thm:categorical-1', 'remark', 18, [CATGL], 'medium'),
    (33, 38, '5.2', 'thm:action-factors', 'theorem', 18, [CATGL], 'high'),
    (39, 44, '5.2', 'thm:loc-adjoint', 'remark', 18, [], 'medium'),
    (45, 45, '5.2', 'thm:action-factors', 'theorem', 18, [], 'high'),
    (46, 48, '5.2', 'thm:action-factors', 'remark', 18, [], 'high'),
    (49, 52, '5.2', 'rem:cohnilp', 'definition', 18, [CATGL], 'high'),
    (53, 53, '5.2', 'rem:cohnilp', 'remark', 18, [CATGL], 'medium'),
    (54, 58, '5.2', None, 'aside', 18, [], 'medium'),
    (59, 63, '5.2', 'rem:cohnilp', 'construction', 18, [CATGL], 'high'),
    (64, 75, '5.2', 'thm:categorical-1', 'remark', 18, [CATGL], 'medium'),
    (76, 87, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
    (88, 107, '5.1', 'def:whittaker0', 'definition', 16, [WHIT, COEFF], 'high'),
    (108, 109, '5.1', None, 'aside', 16, [], 'medium'),
    (110, 115, '5.1', 'def:normalized', 'definition', 16, [WHIT, EIGEN], 'high'),
    (116, 119, '5.1', 'ex:gm-whittaker', 'example', 16, [FOUR], 'high'),
    (120, 121, '5.1', 'def:normalized', 'remark', 16, [WHIT], 'high'),
    (122, 132, '5.1', 'eq:5.1', 'construction', 16, [WHIT, COEFF], 'medium'),
    (133, 139, '5.2', 'cor:coeff-factors', 'construction', 18, [CATGL, COEFF], 'high'),
    (140, 145, '5.2', 'thm:LG', 'theorem', 18, [CATGL], 'high'),
    (146, 156, '5.2', 'thm:LG', 'remark', 18, [CATGL], 'medium'),
    (157, 165, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
    (166, 167, '5.2', None, 'aside', 18, [], 'high'),
]

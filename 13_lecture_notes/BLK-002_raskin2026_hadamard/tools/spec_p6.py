# -*- coding: utf-8 -*-
"""SPEC_RANGES for Hadamard 2026 p6 (第 6 讲, 02:11:41, cid 36844864971).

第 6 讲是六讲的收尾，讲义正文（§1–§5）没有对应章节：Arthur 参数的谱侧显式化、
excursion 代数、L_E 线束与 Gerbe 构造都是讲者 2026 年的新工作（与 Dennis Gaitsgory、
Vincent Lafforgue 合作）。因此全部块按 §5.2「范畴化的几何 Langlands 等价」登记
（page 18，与 p5 同口径），锚点取最近的相关 entry：

* thm:categorical-ultimate —— 开场回顾正特征 GLC 等价、右端显式化的定理；
* rem:concrete —— 具体侧的过滤（幂零轨道、Arinkin--Gaitsgory、Frobenius 迹）；
* thm:LG —— 局部系统 / Whittaker / Eisenstein 的语言与定义；
* rem:proof —— 构造（Ger_E、Clifford 代数、Preygel 的 MF、Heisenberg 扩张）。

第一段（0–5400 s，块 0–83，seg 0–146）是本讲主体：定理 1（整体截面集中在 0 度、
reduced、O→ω 单射）、IndCoh_Nilp 按幂零轨道过滤、Arthur SL_2 与 H_E、L_E 与
Γ(LocSys_arith,ω) ≅ Γ(LocSys_{H_E},L_E) 的两块分解、fake automorphic forms、
Ramanujan / Sp_4。第二段（5400 s 之后，块 84–127）是 Eisenstein/常数项问答、
L_E 的构造细节（Ger_E、正交丛、Heisenberg）、以及与 Ben-Zvi--Venkatesh 相关的问答。
"""
W = 'raskin_glc/'
CAT = W + 'concept/categorical-geometric-langlands'
HEC = W + 'concept/hecke-eigensheaf'
WHI = W + 'concept/whittaker-coefficient'

ULT = 'thm:categorical-ultimate'
CON = 'rem:concrete'
LG = 'thm:LG'
PRF = 'rem:proof'

# (seg0, seg1, section, anchor, kind, page, cards, confidence)
SPEC_RANGES = [
    # ---- 开场回顾：正特征 GLC 与右端显式化的目标 ----
    (0, 2, '5.2', ULT, 'motivation', 18, [CAT], 'high'),
    (3, 3, '5.2', ULT, 'theorem', 18, [CAT], 'high'),
    (4, 5, '5.2', ULT, 'theorem', 18, [CAT], 'high'),
    (6, 7, '5.2', ULT, 'remark', 18, [], 'medium'),
    (8, 9, '5.2', None, 'aside', 18, [], 'medium'),
    # ---- 定理 1：整体截面、O→ω、Poincaré 函数、excursion 代数 ----
    (10, 11, '5.2', ULT, 'motivation', 18, [CAT], 'high'),
    (12, 14, '5.2', ULT, 'construction', 18, [CAT], 'high'),
    (15, 16, '5.2', ULT, 'motivation', 18, [CAT], 'medium'),
    (17, 18, '5.2', ULT, 'motivation', 18, [], 'medium'),
    (19, 20, '5.2', None, 'aside', 18, [], 'medium'),
    (21, 22, '5.2', ULT, 'construction', 18, [CAT], 'high'),
    (23, 24, '5.2', ULT, 'construction', 18, [], 'high'),
    (25, 25, '5.2', None, 'aside', 18, [], 'medium'),
    (26, 27, '5.2', ULT, 'theorem', 18, [CAT], 'high'),
    (28, 28, '5.2', ULT, 'remark', 18, [], 'medium'),
    (29, 30, '5.2', ULT, 'theorem', 18, [], 'high'),
    (31, 32, '5.2', ULT, 'theorem', 18, [], 'high'),
    (33, 34, '5.2', ULT, 'construction', 18, [], 'high'),
    (35, 37, '5.2', ULT, 'theorem', 18, [], 'high'),
    (38, 39, '5.2', ULT, 'construction', 18, [CAT], 'high'),
    (40, 40, '5.2', ULT, 'construction', 18, [], 'high'),
    (41, 41, '5.2', ULT, 'theorem', 18, [], 'high'),
    # ---- IndCoh_Nilp 的过滤：Arinkin--Gaitsgory、幂零轨道、Frobenius 迹 ----
    (42, 43, '5.2', CON, 'construction', 18, [CAT], 'high'),
    (44, 45, '5.2', CON, 'definition', 18, [], 'high'),
    (46, 47, '5.2', None, 'aside', 18, [], 'medium'),
    (48, 49, '5.2', CON, 'remark', 18, [], 'medium'),
    (50, 50, '5.2', CON, 'construction', 18, [], 'high'),
    (51, 51, '5.2', CON, 'construction', 18, [], 'high'),
    (52, 52, '5.2', CON, 'remark', 18, [], 'medium'),
    (53, 53, '5.2', CON, 'construction', 18, [], 'high'),
    (54, 55, '5.2', LG, 'definition', 18, [], 'medium'),
    (56, 57, '5.2', LG, 'remark', 18, [], 'medium'),
    (58, 59, '5.2', CON, 'construction', 18, [], 'high'),
    (60, 61, '5.2', CON, 'remark', 18, [], 'high'),
    (62, 63, '5.2', CON, 'construction', 18, [], 'high'),
    (64, 65, '5.2', None, 'aside', 18, [], 'medium'),
    (66, 67, '5.2', CON, 'remark', 18, [], 'medium'),
    (68, 69, '5.2', CON, 'construction', 18, [], 'high'),
    (70, 70, '5.2', CON, 'construction', 18, [], 'high'),
    (71, 71, '5.2', CON, 'construction', 18, [], 'high'),
    (72, 72, '5.2', CON, 'construction', 18, [], 'high'),
    (73, 73, '5.2', None, 'aside', 18, [], 'medium'),
    (74, 75, '5.2', None, 'aside', 18, [], 'medium'),
    (76, 77, '5.2', None, 'aside', 18, [], 'medium'),
    # ---- Arthur SL_2、H_E、L_E：定理与两块的分解 ----
    (78, 79, '5.2', CON, 'construction', 18, [], 'high'),
    (80, 81, '5.2', CON, 'definition', 18, [], 'high'),
    (82, 83, '5.2', CON, 'construction', 18, [HEC], 'high'),
    (84, 85, '5.2', CON, 'construction', 18, [HEC], 'high'),
    (86, 87, '5.2', CON, 'construction', 18, [HEC], 'high'),
    (88, 89, '5.2', CON, 'construction', 18, [], 'high'),
    (90, 91, '5.2', CON, 'construction', 18, [], 'high'),
    (92, 92, '5.2', PRF, 'remark', 18, [], 'medium'),
    (93, 94, '5.2', PRF, 'remark', 18, [], 'medium'),
    (95, 96, '5.2', PRF, 'remark', 18, [], 'medium'),
    (97, 99, '5.2', PRF, 'remark', 18, [], 'medium'),
    (100, 100, '5.2', None, 'aside', 18, [], 'medium'),
    (101, 102, '5.2', CON, 'definition', 18, [], 'high'),
    (103, 103, '5.2', CON, 'construction', 18, [], 'high'),
    (104, 105, '5.2', CON, 'construction', 18, [], 'high'),
    (106, 107, '5.2', CON, 'theorem', 18, [], 'high'),
    (108, 109, '5.2', CON, 'theorem', 18, [], 'high'),
    (110, 110, '5.2', CON, 'theorem', 18, [], 'high'),
    (111, 112, '5.2', CON, 'construction', 18, [], 'high'),
    (113, 114, '5.2', CON, 'remark', 18, [], 'medium'),
    (115, 116, '5.2', CON, 'remark', 18, [], 'medium'),
    (117, 119, '5.2', None, 'aside', 18, [], 'medium'),
    (120, 120, '5.2', CON, 'remark', 18, [], 'medium'),
    (121, 122, '5.2', None, 'aside', 18, [], 'medium'),
    (123, 124, '5.2', CON, 'construction', 18, [], 'high'),
    (125, 126, '5.2', CON, 'construction', 18, [], 'high'),
    (127, 128, '5.2', CON, 'construction', 18, [], 'high'),
    (129, 129, '5.2', None, 'aside', 18, [], 'medium'),
    (130, 130, '5.2', CON, 'remark', 18, [], 'medium'),
    (131, 133, '5.2', None, 'aside', 18, [], 'medium'),
    (134, 134, '5.2', None, 'aside', 18, [], 'medium'),
    (135, 135, '5.2', CON, 'construction', 18, [], 'high'),
    (136, 136, '5.2', CON, 'theorem', 18, [], 'high'),
    (137, 138, '5.2', None, 'aside', 18, [], 'medium'),
    (139, 140, '5.2', CON, 'remark', 18, [], 'high'),
    (141, 141, '5.2', CON, 'remark', 18, [], 'medium'),
    (142, 142, '5.2', CON, 'remark', 18, [], 'medium'),
    (143, 144, '5.2', CON, 'theorem', 18, [], 'high'),
    (145, 145, '5.2', CON, 'remark', 18, [], 'medium'),
    (146, 146, '5.2', CON, 'remark', 18, [], 'medium'),
    # ---- 第二段：Eisenstein/常数项问答 + L_E 的构造 + 收尾问答 ----
    (147, 148, '5.2', None, 'aside', 18, [], 'medium'),
    (149, 150, '5.2', None, 'aside', 18, [], 'medium'),
    (151, 152, '5.2', LG, 'definition', 18, [WHI], 'high'),
    (153, 154, '5.2', LG, 'definition', 18, [WHI], 'high'),
    (155, 156, '5.2', LG, 'remark', 18, [], 'medium'),
    (157, 157, '5.2', LG, 'remark', 18, [], 'medium'),
    (158, 159, '5.2', LG, 'remark', 18, [], 'medium'),
    (160, 161, '5.2', None, 'aside', 18, [], 'medium'),
    (162, 162, '5.2', None, 'aside', 18, [], 'medium'),
    (163, 163, '5.2', None, 'aside', 18, [], 'medium'),
    (164, 164, '5.2', None, 'aside', 18, [], 'medium'),
    (165, 165, '5.2', None, 'aside', 18, [], 'medium'),
    (166, 166, '5.2', None, 'aside', 18, [], 'medium'),
    (167, 168, '5.2', None, 'aside', 18, [], 'medium'),
    # 构造：IndCoh 过滤 → gerbe-twisted QCoh → Frobenius trace
    (169, 170, '5.2', PRF, 'construction', 18, [CAT], 'high'),
    (171, 171, '5.2', PRF, 'construction', 18, [], 'high'),
    (172, 173, '5.2', PRF, 'construction', 18, [], 'high'),
    (174, 174, '5.2', PRF, 'construction', 18, [], 'high'),
    (175, 176, '5.2', PRF, 'construction', 18, [], 'high'),
    (177, 178, '5.2', PRF, 'construction', 18, [], 'high'),
    (179, 180, '5.2', PRF, 'construction', 18, [], 'high'),
    (181, 182, '5.2', PRF, 'construction', 18, [], 'high'),
    (183, 184, '5.2', PRF, 'construction', 18, [], 'high'),
    (185, 185, '5.2', PRF, 'construction', 18, [], 'high'),
    (186, 186, '5.2', PRF, 'construction', 18, [], 'high'),
    (187, 188, '5.2', PRF, 'construction', 18, [], 'high'),
    (189, 190, '5.2', PRF, 'construction', 18, [], 'high'),
    (191, 192, '5.2', PRF, 'construction', 18, [], 'high'),
    (193, 193, '5.2', PRF, 'construction', 18, [], 'high'),
    (194, 195, '5.2', PRF, 'construction', 18, [], 'high'),
    (196, 197, '5.2', PRF, 'construction', 18, [], 'high'),
    (198, 199, '5.2', PRF, 'construction', 18, [], 'high'),
    (200, 201, '5.2', PRF, 'construction', 18, [], 'high'),
    (202, 203, '5.2', None, 'aside', 18, [], 'medium'),
    (204, 204, '5.2', None, 'aside', 18, [], 'medium'),
    (205, 205, '5.2', None, 'aside', 18, [], 'medium'),
    (206, 206, '5.2', None, 'aside', 18, [], 'medium'),
    (207, 208, '5.2', None, 'aside', 18, [], 'medium'),
    (209, 209, '5.2', None, 'aside', 18, [], 'medium'),
    (210, 211, '5.2', None, 'aside', 18, [], 'medium'),
    (212, 212, '5.2', None, 'aside', 18, [], 'medium'),
    (213, 214, '5.2', None, 'aside', 18, [], 'medium'),
    (215, 216, '5.2', None, 'aside', 18, [], 'medium'),
    (217, 217, '5.2', None, 'aside', 18, [], 'medium'),
]

"""SPEC_RANGES for Hadamard 2026 p5 (第 5 讲, 02:14:04, cid 36776249857).

第 5 讲是六讲中的倒数第二讲，内容不在讲义正文的几何 GLC 谱系里：开场 Q&A
（约 0--90 s）先回答 derived Satake，随后整场转入正特征 p 与算术一侧：

* 设 k 代数闭、char p，层一律 Qbar-l 层；DG 大类、Lurie 张量积、对偶性与 trace
  （Hochschild 型）——约 1--10 分钟搭好语言；
* AGK--RRV 定理（约 11--26 分钟）：Shv_Nilp 的 self-duality，coevaluation 由
  delta! 常数层与 Hecke 右伴随（谱投影）给出，"miraculous duality"；
* Frobenius trace 同构于 G(F_q) 上紧支撑函数（Grothendieck 函数--层对应的范畴
  化，约 27--44 分钟），其中用到 Shtuka 上同调局部常值（讲者念作 Kang--Zhui，
  实为 V. Lafforgue 的 excursion operators 论证）；
* 谱侧（约 45--64 分钟）：LocSys_restricted 的 Frobenius 不动点 = 算术局部系统
  栈；Beraldo--Lin--Reeves 的 unramified 自守 = 整体截面定理；"caveman" 版整体
  Langlands；excursion algebra 与局部--整体相容；
* 与 D. Gaitsgory 合作的正特征 GLC（约 65--118 分钟）：Witt 向量形变、
  specialization（近似 nearby cycles）函子、Hecke 相容、Shv_Nilp(char 0) 到
  Shv_Nilp(char p) 全忠实、本质像 = IndCoh_Nilp(LocSys_{G∨,restricted}')；
* 证明思路：Poincare 层 specialization、ULA、Zastava spaces / local models、
  对偶函子与 Kunneth、Beilinson projector、miraculous 与 Verdier 对偶之别。

第一段只做 0--5400 s（块 0--84, seg 0--144）。表覆盖全讲 128 块，第二段（块
85--127, seg 145--213）在 --until 5400 时被跳过。

page 口径: tex 的 \\srcpage +1，全讲都挂在 §5.2 = p18（Q&A 与正特征新内容按同一
节登记，锚点取最近的相关 entry；讲义本身没有的正特征定理 confidence 记 medium
以上者只有明确陈述的主定理）。
"""
W = 'raskin_glc/'
CAT = W + 'concept/categorical-geometric-langlands'
HEC = W + 'concept/hecke-eigensheaf'
SAT = W + 'concept/geometric-satake'

# seg-range -> (section, anchor, kind, page, cards, confidence)
SPEC_RANGES = [
    (0, 1, '5.2', None, 'aside', 18, [], 'medium'),
    (2, 3, '5.2', 'thm:categorical-ultimate', 'motivation', 18, [CAT], 'high'),
    (4, 5, '5.2', 'thm:categorical-ultimate', 'construction', 18, [CAT], 'high'),
    (6, 6, '5.2', 'thm:categorical-ultimate', 'construction', 18, [], 'medium'),
    (7, 8, '5.2', None, 'aside', 18, [], 'medium'),
    (9, 9, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
    (10, 10, '5.2', 'rem:proof', 'construction', 18, [], 'medium'),
    (11, 12, '5.2', 'rem:proof', 'construction', 18, [CAT], 'high'),
    (13, 14, '5.2', 'rem:proof', 'construction', 18, [], 'medium'),
    (15, 16, '5.2', 'rem:proof', 'construction', 18, [], 'high'),
    (17, 17, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
    (18, 19, '5.2', 'thm:categorical-ultimate', 'theorem', 18, [CAT], 'high'),
    (20, 21, '5.2', 'thm:categorical-ultimate', 'remark', 18, [CAT], 'high'),
    (22, 23, '5.2', None, 'aside', 18, [], 'medium'),
    (24, 25, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (26, 27, '5.2', 'thm:categorical-ultimate', 'theorem', 18, [CAT], 'high'),
    (28, 28, '5.2', 'thm:categorical-ultimate', 'construction', 18, [CAT], 'high'),
    (29, 30, '5.2', 'thm:categorical-ultimate', 'construction', 18, [CAT], 'high'),
    (31, 31, '5.2', 'thm:categorical-ultimate', 'construction', 18, [CAT], 'high'),
    (32, 33, '5.2', 'thm:categorical-ultimate', 'construction', 18, [CAT], 'high'),
    (34, 34, '5.2', None, 'aside', 18, [], 'medium'),
    (35, 36, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
    (37, 38, '5.2', 'rem:proof', 'remark', 18, [], 'high'),
    (39, 39, '5.2', None, 'aside', 18, [], 'medium'),
    (40, 40, '5.2', None, 'aside', 18, [], 'medium'),
    (41, 42, '5.2', 'rem:proof', 'construction', 18, [], 'medium'),
    (43, 44, '5.2', 'rem:proof', 'remark', 18, [], 'high'),
    (45, 46, '5.2', 'rem:concrete', 'construction', 18, [], 'high'),
    (47, 47, '5.2', 'rem:concrete', 'theorem', 18, [], 'high'),
    (48, 49, '5.2', None, 'aside', 18, [], 'medium'),
    (50, 51, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (52, 53, '5.2', 'rem:concrete', 'construction', 18, [], 'high'),
    (54, 55, '5.2', 'rem:concrete', 'theorem', 18, [CAT], 'high'),
    (56, 57, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (58, 59, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (60, 60, '5.2', None, 'aside', 18, [], 'medium'),
    (61, 62, '5.2', 'rem:proof', 'remark', 18, [], 'medium'),
    (63, 64, '5.2', 'rem:proof', 'remark', 18, [], 'high'),
    (65, 66, '5.2', None, 'aside', 18, [], 'medium'),
    (67, 67, '5.2', 'rem:proof', 'construction', 18, [], 'high'),
    (68, 68, '5.2', 'rem:proof', 'construction', 18, [], 'high'),
    (69, 70, '5.2', 'rem:proof', 'construction', 18, [], 'high'),
    (71, 71, '5.2', 'rem:proof', 'remark', 18, [], 'high'),
    (72, 73, '5.2', 'rem:proof', 'construction', 18, [], 'medium'),
    (74, 75, '5.2', None, 'aside', 18, [], 'medium'),
    (76, 77, '5.2', 'thm:LG', 'motivation', 18, [CAT], 'high'),
    (78, 79, '5.2', 'thm:LG', 'construction', 18, [], 'high'),
    (80, 81, '5.2', 'thm:LG', 'definition', 18, [CAT], 'high'),
    (82, 83, '5.2', None, 'aside', 18, [], 'medium'),
    (84, 85, '5.2', 'thm:LG', 'definition', 18, [CAT], 'high'),
    (86, 87, '5.2', 'thm:LG', 'theorem', 18, [], 'high'),
    (88, 89, '5.2', 'thm:LG', 'theorem', 18, [CAT], 'high'),
    (90, 91, '5.2', 'thm:LG', 'remark', 18, [CAT], 'high'),
    (92, 92, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (93, 94, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (95, 96, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (97, 98, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (99, 100, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (101, 101, '5.2', None, 'aside', 18, [], 'medium'),
    (102, 102, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (103, 104, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (105, 105, '5.2', 'rem:concrete', 'construction', 18, [], 'high'),
    (106, 107, '5.2', 'rem:concrete', 'construction', 18, [], 'high'),
    (108, 108, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (109, 109, '5.2', None, 'aside', 18, [], 'medium'),
    (110, 111, '5.2', 'thm:categorical-ultimate', 'theorem', 18, [CAT], 'high'),
    (112, 113, '5.2', 'thm:categorical-ultimate', 'construction', 18, [], 'high'),
    (114, 115, '5.2', 'thm:categorical-ultimate', 'construction', 18, [], 'high'),
    (116, 117, '5.2', 'thm:categorical-ultimate', 'theorem', 18, [], 'high'),
    (118, 119, '5.2', 'thm:categorical-ultimate', 'construction', 18, [CAT], 'high'),
    (120, 121, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (122, 122, '5.2', 'thm:categorical-ultimate', 'construction', 18, [CAT], 'high'),
    (123, 123, '5.2', None, 'aside', 18, [], 'medium'),
    (124, 124, '5.2', 'thm:categorical-ultimate', 'construction', 18, [], 'high'),
    (125, 125, '5.2', 'thm:categorical-ultimate', 'construction', 18, [], 'high'),
    (126, 126, '5.2', 'thm:categorical-ultimate', 'construction', 18, [], 'high'),
    (127, 128, '5.2', 'thm:categorical-ultimate', 'construction', 18, [], 'high'),
    (129, 130, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (131, 132, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'high'),
    (133, 134, '5.2', 'thm:action-factors', 'theorem', 18, [HEC, SAT], 'high'),
    (135, 136, '5.2', 'thm:categorical-ultimate', 'theorem', 18, [CAT], 'high'),
    (137, 138, '5.2', 'thm:categorical-ultimate', 'construction', 18, [], 'high'),
    (139, 140, '5.2', 'rem:concrete', 'remark', 18, [], 'medium'),
    (141, 142, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (143, 144, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (145, 146, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (147, 147, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (148, 149, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (150, 151, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (152, 152, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (153, 154, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (155, 156, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (157, 158, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (159, 159, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (160, 160, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (161, 161, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (162, 162, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (163, 163, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (164, 165, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (166, 167, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (168, 169, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (170, 171, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (172, 173, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (174, 175, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (176, 177, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (178, 179, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (180, 181, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (182, 183, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (184, 184, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (185, 187, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (188, 188, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (189, 190, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (191, 191, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (192, 192, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (193, 195, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (196, 196, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (197, 197, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (198, 199, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (200, 200, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (201, 201, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (202, 204, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (205, 206, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (207, 207, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (208, 208, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (209, 209, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (210, 210, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (211, 211, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
    (212, 213, '5.2', 'thm:categorical-ultimate', 'remark', 18, [], 'medium'),
]

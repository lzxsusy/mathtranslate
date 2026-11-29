# -*- coding: utf-8 -*-
import json, os, io

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cards', 'concepts')

def W(d):
    p = os.path.join(OUT, d['id'].split('/')[-1] + '.json')
    with io.open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print('wrote', p)

cards = []

cards.append({
 "id": "ggl05/concept/wild-ramification",
 "type": "concept",
 "title": "野分歧：高阶极点与不可去的极部数据",
 "aliases": ["wild ramification", "野分歧", "irregular singularity"],
 "track": "C",
 "summary": "野分歧指 Φ=(A,φ) 在分歧点以 1/|z|^n（n>1）发散；只有留数 T1 与局部坐标无关，T2..Tn 依赖坐标，故 (n−1)r 个极部参数不是拓扑数据，必须用 Stokes 矩阵补足。",
 "question": "为什么野分歧不能像驯分歧那样只靠留数（单值性）刻画，而必须额外带上 Stokes 矩阵？",
 "pitfalls": [
   "「只有 T1 是拓扑的」不等于「T2..Tn 没有意义」：它们标定 surface operator 的奇异性，只是在拓扑场论里可被等单值形变移动。",
   "n 是极点阶数，不是分歧指数；判断「野」的标准是增长快于 1/|z|（n>1），驯分歧（n=1）也允许任意高阶的有界项。",
   "阿贝尔 ansatz 足够一般不是循环论证：dΦ+Φ²=0 的奇异项必须两两交换，这是代数事实，与 Hitchin 方程的解是否存在无关。"
 ],
 "related": ["ggl05/concept/wild-hitchin-moduli", "ggl05/concept/stokes-rays-sectors", "ggl05/concept/generalized-monodromy-space"],
 "sources": [
  {"text": "A", "section": "§1", "pages": [3, 3], "anchor": "A p.3 §1 野分歧的极部展开 (1.1)",
   "quote": "T1, being the residue of the holomorphic differential A, is independent of the choice of local parameter"},
  {"text": "A", "section": "§1", "pages": [2, 2], "anchor": "A p.2 §1 驯分歧与野分歧的判据",
   "quote": "the relevant singular behavior of Hitchin's equations can be modeled"},
  {"text": "C", "section": "Biquard–Boalch, Wild nonabelian Hodge theory on curves, arXiv:math/0111098, 摘要", "pages": [1, 1],
   "anchor": "C p.1 BB 摘要：固定极部的模空间",
   "quote": "we establish a correspondence between integrable connections with irregular singularities, and Higgs bundles"}
 ],
 "rights": "rewritten",
 "status": "draft",
 "provenance_note": "极部展开 (1.1)、T1 的坐标不变性、n>1 的判据均出自 p002–p003 原文（A）；(n−1)r 的计数见 (2.39)。外部核对：Biquard–Boalch 固定极部的表述与本文 §3.2 的「固定 α,u1..un」一致。A 2 条 / C 1 条。",
 "definition": {
  "text": "在分歧点 p 附近取局部坐标 z（z=0 为 p）。规范场与 Higgs 场合成 Φ=(A,φ)，其中 A=A+iφ 是平坦联络。若在最坏的规范下 A_z 的极点阶为 n，即 A_z=T_n/z^n+…+T_1/z+B（T_i∈g_C，B 在 0 处正则），则称 p 处有阶 n 的奇点：n=1 为驯分歧（tame ramification），n>1 为野分歧（wild ramification）。极部系数 T_1 是 A 的留数，与局部坐标的选取无关；T_2,…,T_n 依赖 z 的重新标定，因此不是拓扑数据。",
  "notation": "A_z=\\frac{T_n}{z^n}+\\cdots+\\frac{T_1}{z}+B,\\quad T_i\\in\\mathfrak g_{\\mathbb C},\\quad \\Phi=(A,\\varphi)"
 },
 "key_points": [
  "野分歧的局部模型由 Biquard–Boalch [8]（依 Sabbah [32]）给出：固定极部之后，Hitchin 方程的解空间是超凯勒流形，这使「野」情形仍可用 Hitchin 纤维化与镜像对称处理。",
  "奇异性强于 1/|z| 时 dΦ+Φ²=0 要求奇异部分两两交换，故可同时对角化，阿贝尔 ansatz 因此在局部足够一般；非阿贝尔部分是整体效应，在 p 附近被指数压低。",
  "T_1 与坐标无关、T_2..T_n 与坐标有关，这一分裂在计数上留下痕迹：n·dim G_C 个极部参数中，广义单值性只解释 ĉ_n=n dim G−(n−1)r 个，余下 δ_n=(n−1)r 个是非拓扑的。",
  "驯分歧（n=1）的极部只有 T_1，故局部数据就是留数，单值性完全刻画奇点；野分歧必须再加上 2n−2 个 Stokes 矩阵。"
 ],
 "formulas": [
  "A_z=\\frac{T_n}{z^n}+\\cdots+\\frac{T_1}{z}+B",
  "\\Phi=(A,\\varphi),\\qquad d\\Phi+\\Phi^2=0\\ \\Rightarrow\\ [T_i,T_j]=0\\ (i,j\\ge 2)",
  "\\delta_n=(n-1)r"
 ],
 "theorems": [
  {"name": "极部中只有留数是坐标不变量",
   "statement": "在 z=0 处极点阶为 n 的连接 A，其极部系数 T_1 是 A 的留数，与局部坐标的选取无关；而 T_2,…,T_n 在 z→cz 的重新标定下改变，因此不给出弯折（bending）意义下的局部不变量。",
   "proof": {"status": "complete", "steps": [
     {"no": 1, "text": "T_1 是 A 沿小圆周的积分（留数）除以 2πi，圆周的选取与坐标无关，故 T_1 不变。", "why": "留数是同调不变量，这是全纯微分留数定理的直接推论。"},
     {"no": 2, "text": "在 z→cz 下 A_z dz 的极部系数按 c^{k-1} 缩放：T_k→c^{k-1}T_k（k≥2），故 k≥2 的系数随 c 改变。", "why": "这正说明 T_2..T_n 依赖坐标，只有 c=1 时不变。"}
   ]}}
 ]
})

cards.append({
 "id": "ggl05/concept/stokes-rays-sectors",
 "type": "concept",
 "title": "Stokes 射线与 Stokes 扇区",
 "aliases": ["Stokes rays", "Stokes 射线", "Stokes sectors"],
 "track": "C",
 "summary": "Stokes 射线是使 (qi−qj)/z^{n−1} 落在负虚轴的射线，共 2(n−1) 条；它们把去心圆盘切成 2n−2 个宽 π/(n−1) 的扇区，每个扇区内有唯一满足标准渐近的基本解。",
 "question": "为什么 Stokes 射线的总数是 2(n−1) 而不是 n−1？",
 "pitfalls": [
   "每条无序对 {i,j} 只给 n−1 条射线，但两条方向相反的射线（来自 (i,j) 与 (j,i)）相差 π/(n−1) 的旋转，故总数才是 2(n−1)；只数 |qi−qj| 会漏掉一半。",
   "扇区宽度取 π/(n−1) 是为了让边界不是 Stokes 射线；实际用的 S_α 比 S⁰_α 略宽（(2.27) 前一句），否则相邻扇区没有交集、无法比较两组解。",
   "原文 §2.4 首句写「2n−1 additional sectors」是笔误：随后列出的只有 S⁰_2,…,S⁰_{2n−2}（共 2n−3 个），且下一段用 α=1,…,2n−2 表示总扇区数。"
 ],
 "related": ["ggl05/concept/stokes-matrices", "ggl05/concept/wild-ramification", "ggl05/deriv/stokes-monodromy-product"],
 "sources": [
  {"text": "A", "section": "§2.2", "pages": [8, 8], "anchor": "A p.8 §2.2 Stokes 射线的定义",
   "quote": "is a ray in the complex plane along which (qi-qj)/zn-1 takes values on the negative imaginary axis"},
  {"text": "A", "section": "§2.4", "pages": [11, 11], "anchor": "A p.11 §2.4 扇区覆盖去心圆盘",
   "quote": "The sectors S are wide enough to give a covering of the punctured disc"}
 ],
 "rights": "rewritten",
 "status": "draft",
 "provenance_note": "射线定义、图 1（n=4 的 6 条射线）、扇区构造与 (2.26) 均出自 p008–p011（A）。「2n−1 additional」按 E3 订正为 2n−3；订正依据是本篇内部列表与 Boalch 的射线计数（见 notes 外部来源表）。A 2 条。",
 "definition": {
  "text": "设 A_z 已通过对角化写成 (2.9)，对角元为 R_j(z)=q_{jn}/z^n+…+q_{j1}/z。type (ij) 的 Stokes 射线指使 (q_i−q_j)/z^{n−1} 取负实数值的射线。每条有序对 (i,j) 给 n−1 条，共 2(n−1) 条，相邻两条夹角 π/(n−1)。取一个宽度 π/(n−1)、边界不是 Stokes 射线的扇区 S⁰_1，绕原点旋转整数倍即得 S⁰_2,…,S⁰_{2n−2}，它们覆盖去心圆盘。",
  "notation": "\\frac{q_i-q_j}{z^{n-1}}\\in\\mathbb R_{<0};\\qquad \\theta_b-\\theta_a\\le\\frac{\\pi}{n-1}"
 },
 "key_points": [
  "扇区的最大宽度由 [36]（Wasow）Theorem 12.3 给出：θ_b−θ_a≤π/(n−1)；取等号时两条边界都是 Stokes 射线，故构造 S⁰_α 时须略窄。",
  "在每个 S⁰_α 内，存在唯一一组 Ψ_{j,α}（j=1..N）满足标准渐近 Ψ_j∼h_j exp(Q_j)；这是「渐近条件」而非微分方程本身挑选解，故依赖扇区。",
  "跨过 Stokes 射线时渐近展开仍然收敛，但系数会跳变——这正是必须在每条射线上放一个跳跃矩阵（Stokes 矩阵）的原因。",
  "射线只依赖 Q 的首项 q_{jn}（即极点阶与主部），与低阶项和正则部分无关；这与「Stokes 矩阵却编码全部系数」形成对照。"
 ],
 "formulas": [
  "\\frac{q_i-q_j}{z^{n-1}}\\in\\mathbb R_{<0}",
  "2(n-1)\\ \\text{rays},\\qquad 2n-2\\ \\text{sectors of width }\\frac{\\pi}{n-1}"
 ],
 "theorems": [
  {"name": "扇区划分的计数",
   "statement": "极点阶为 n 的奇点，其 Stokes 射线共 2(n−1) 条，把去心圆盘分成 2n−2 个最大宽度 π/(n−1) 的扇区。",
   "proof": {"status": "sketch", "steps": [
     {"no": 1, "text": "把 q_i−q_j 的首项写成 a_{ij}z^{-(n-1)}；(q_i−q_j)/z^{n−1}=a_{ij} 为常数，故射线方向由 a_{ij} 的辐角决定。", "why": "这解释了为什么射线数只依赖主部。"},
     {"no": 2, "text": "固定有序对 (i,j)，a_{ij}z^{-(n−1)} 取负实值的解在圆周上有 n−1 个，间隔 2π/(n−1)。", "why": "z↦z^{-(n-1)} 是 n−1 重覆盖。"},
     {"no": 3, "text": "有序对 (i,j) 与 (j,i) 的 a 相差一个相位，射线族整体旋转 π/(n−1)，故总数 2(n−1)。", "why": "这给出正确的重数，且与图 1 的 n=4 例（6 条）一致。"}
   ], "gap_note": "「有序对总数为 2(n−1)」是按图 1 与 (2.17) 的宽度反推的；原文 p008 只说明「对每条有序对 (i,j)，(q_i−q_j)/z^{n−1} 有 n−1 条射线」，没有逐句写求和过程。"}}
 ]
})

cards.append({
 "id": "ggl05/concept/stokes-matrices",
 "type": "concept",
 "title": "Stokes 矩阵（Stokes 乘子）",
 "aliases": ["Stokes matrices", "Stokes multipliers", "Stokes 乘子"],
 "track": "C",
 "summary": "跨过相邻扇区，同一族标准渐近解只差一个对角为 1 的三角矩阵 M_α；这 2n−2 个 Stokes 矩阵连同 Q 是奇点的完全局部不变量，且只在共同对角共轭下确定。",
 "question": "为什么把 A 形式对角化、或写出形式解 Y，仍不足以决定奇点的局部等价类？",
 "pitfalls": [
   "Stokes 矩阵不是单值性矩阵：绕一圈的单值性 = exp(−2πiT1) 乘全部 Stokes 矩阵之积（(2.29)），漏掉形式单值性因子只剩下「跳变」，不是单值性。",
   "它们只在共同对角矩阵共轭下确定：M_α→S M_α S^{-1}（S∈T_C）不改变数据，故数参数时必须减掉 r 个。",
   "每个 M_α 的对角为 1，且 α 为奇数时上三角、偶数时下三角；把三角方向写反不改变同构类，但会改变与单值性公式的配套关系。"
 ],
 "related": ["ggl05/concept/stokes-rays-sectors", "ggl05/deriv/stokes-monodromy-product", "ggl05/concept/generalized-monodromy-space"],
 "sources": [
  {"text": "A", "section": "§2.4", "pages": [11, 11], "anchor": "A p.11 §2.4 Stokes 矩阵的定义",
   "quote": "The matrices M are known as Stokes matrices (or Stokes multipliers)"},
  {"text": "A", "section": "§2.4", "pages": [12, 12], "anchor": "A p.12 §2.4 单值性为 Stokes 矩阵之积",
   "quote": "the product of Stokes matrices M2n-2M2n-1 ... M1"}
 ],
 "rights": "rewritten",
 "status": "draft",
 "provenance_note": "(2.28) 的定义、三角方向、共同对角共轭的自由度出自 p011（A）；(2.29) 的乘积与尺度数出自 p012。本条含两处订正：E1（M_{2n−1} 越界，应为 M_{2n−2}⋯M_1）、E5（附录 (A.2)–(A.5) 指数分母应为 n−1）。A 2 条。",
 "definition": {
  "text": "取 §2.4 的扇区 S_α（α=1,…,2n−2）与基本解矩阵 Y_α=(Ψ_{1,α} … Ψ_{N,α})。相邻扇区上两组解满足同一渐近条件，故差一个常数矩阵：Y_{α+1}=Y_α M_α。M_α 的对角元全为 1；α 为奇数时上三角（(2.24) 成立），α 为偶数时下三角（(2.26) 成立）。这些 M_α 称为 Stokes 矩阵或 Stokes 乘子。",
  "notation": "Y_{\\alpha+1}=Y_\\alpha M_\\alpha,\\qquad (M_\\alpha)_{ii}=1"
 },
 "key_points": [
  "Stokes 矩阵与 Q（等价地：极点阶与极部系数）合起来是奇点的完全局部不变量：两处奇点若 Stokes 矩阵与 Q 相同，则存在保持形式的规范变换把两个联络等同（(2.31)(2.32)，p013）。",
  "逆命题（任意给定 Stokes 矩阵与 Q 都存在相应奇点）由 [2]（Balser–Jurkat–Lutz）依 [33]（Sibuya）给出。",
  "它们编码的不只是奇异部分：附录 A 的三角例子 (A.1) 中，Stokes 乘子 (A.7) 是对 h(t) 的全系数积分，故正部分系数也被记录。",
  "计数：一对相邻 Stokes 矩阵给 dim G_C−r 个参数，n−1 对，加上 T_1 的 r 个、减去 T_C 共轭的 r 个，共 c_n=(n−1)(dim G_C−r) 个。"
 ],
 "formulas": [
  "Y_{\\alpha+1}=Y_\\alpha M_\\alpha",
  "\\widehat M=\\exp(-2\\pi iT_1)\\,M_{2n-2}M_{2n-3}\\cdots M_1",
  "c_n=(n-1)(\\dim G_{\\mathbb C}-r)"
 ],
 "theorems": [
  {"name": "Stokes 矩阵 + Q 是完全局部不变量",
   "statement": "两个阶 n 的奇点若给出相同的 Q 与相同的 Stokes 矩阵（在同一扇区标号下），则它们在保持 (2.9) 形式的规范变换下局部等价；反之局部等价的奇点给出相同的 Stokes 数据（up to 共同对角共轭）。",
   "proof": {"status": "sketch", "steps": [
     {"no": 1, "text": "设 A 与 Ã 有相同的 Stokes 矩阵与 Q，令 Y_α、Ỹ_α 为各自的基本解，则 g=Y_α Ỹ_α^{-1} 与 α 无关。", "why": "因为跨越扇区时两者用同一个 M_α，差一个常数矩阵。"},
     {"no": 2, "text": "由 Y、Ỹ 的渐近展开 (2.21) 相同，得 g=1+O(z)，且在 0 处可去。", "why": "这给出保持形式的规范变换。"},
     {"no": 3, "text": "逆命题用 [2] 的构造：给定 Q 与 Stokes 数据可拼出唯一（up to 全纯共轭）的联络。", "why": "这是 [2] 依 [33] 的结论，原文未证明。"}
   ], "gap_note": "逆命题（存在性）在 p013 只以「[2] 依 [33]」一句带过，本文未给证明；步骤 3 因此不是 A 级论证。"}}
 ]
})

cards.append({
 "id": "ggl05/concept/generalized-monodromy-space",
 "type": "concept",
 "title": "广义单值性空间 Y* 与 Y*(T1)",
 "aliases": ["generalized monodromy", "广义单值性", "Y*(T1)"],
 "track": "C",
 "summary": "把基本群表示的元素与全部局部数据（T1 与 Stokes 矩阵）一起参数化，得到只依赖拓扑的数据空间 Y*；固定 T1 后它是辛流形，维数 (2g−2)dimG+n(dimG−r)，辛结构不依赖 T2..Tn。",
 "question": "Y*(T1) 的辛结构为什么可以不依赖 T2..Tn，尽管 T2..Tn 本身随局部坐标改变？",
 "pitfalls": [
   "Y* 的拓扑性只到「数据与关系式 (2.36)」为止：形式单值性指数 T1 本身依赖复结构与坐标，故只有 Y*（而非其上的辛形式）是纯拓扑的。",
   "必须固定 T1 才能定义 Ω：不固定时 δA 仍有 1/z 项，积分 −(i/4π)∫Tr δA∧δA 不收敛；固定 T1 后 δA 正则，Ω 才有意义。",
   "辛结构不依赖 T2..Tn 是 Boalch [9] 的定理（Theorems 7.1、7.3），不是形式推导的结果；复结构仍依赖 T1，两者不可混为一谈。"
 ],
 "related": ["ggl05/concept/stokes-matrices", "ggl05/concept/wild-hitchin-moduli", "ggl05/deriv/monodromy-dimension-count"],
 "sources": [
  {"text": "A", "section": "§2.6", "pages": [14, 14], "anchor": "A p.14 §2.6 单值性与局部数据的关系式 (2.36)",
   "quote": "The monodromy data Ui, Vj, and W, together with the local data at the singularity, obey one relation"},
  {"text": "A", "section": "§2.8", "pages": [17, 17], "anchor": "A p.17 §2.8 辛结构不依赖 T2..Tn",
   "quote": "the symplectic structure of Y*(T1) does not depend on T2, ..., Tn"}
 ],
 "rights": "rewritten",
 "status": "draft",
 "provenance_note": "(2.33)–(2.36) 的数据与关系式出自 p013–p014（A）；辛形式 (2.40) 与「不依赖 T2..Tn 属 [9]」出自 p016–p017。含订正 E1、E2（(2.29)/(2.36) 的乘积与因子 i）。A 2 条。",
 "definition": {
  "text": "设 C 为亏格 g 的紧 Riemann 面，p 处有阶 n 的奇点。Y 是 C 上 G_C-平坦联络的模空间（一个基本群表示，模共轭）。把表示的元素 U_i,V_j,W 与 p 处的局部数据（形式单值性指数 T_1 及 2n−2 个 Stokes 矩阵）一起参数化，并要求它们满足一条关系（(2.36)），所得空间记 Y*。进一步固定 T_1，得子空间 Y*(T1)；在其上辛形式 Ω=−(i/4π)∫_C Tr δA∧δA 收敛且非退化。",
  "notation": "\\Omega=-\\frac{i}{4\\pi}\\int_C\\mathrm{Tr}\\,\\delta A\\wedge\\delta A"
 },
 "key_points": [
  "Y* 与复结构无关：元素个数、所在子群与关系式 (2.36) 都与 C 的复结构无关；唯一的复结构痕迹是 T_1 的指数依赖 Q。",
  "维数：dim Y*(T1)=(2g−2)dim G_C+ĉ_n−r=(2g−2)dim G_C+n(dim G_C−r)；SL(2,C) 时为 6g−6+2n。",
  "Y*(T1) 作为复辛流形不依赖 T_2..T_n（[9]）；这使「对偶应当与等单值形变交换」成为自然猜测，而不是「除以等单值形变」。",
  "当 T_2..T_n 变动时 Y* 是 t_C^{reg} 上平坦丛的纤维，整体有单值性，给出辫群 B(G) 的作用。"
 ],
 "formulas": [
  "\\dim Y^*(T_1)=(2g-2)\\dim G_{\\mathbb C}+n(\\dim G_{\\mathbb C}-r)",
  "\\dim Y^*(T_1)=6g-6+2n\\quad (G_{\\mathbb C}=SL(2,\\mathbb C))",
  "1=U_1V_1U_1^{-1}V_1^{-1}\\cdots U_gV_gU_g^{-1}V_g^{-1}\\,W\\widehat M W^{-1}"
 ],
 "theorems": [
  {"name": "辛结构对 T2..Tn 的无关性（Boalch）",
   "statement": "Y*(T1) 上的全纯辛形式 Ω 不依赖 T_2,…,T_n 的取值，也不依赖 C 的复结构；但它依赖 T_1。",
   "proof": {"status": "gap", "steps": [
     {"no": 1, "text": "Ω 的定义 (2.40) 只用 δA，固定 T1 后 δA 在 p 处正则，积分收敛。", "why": "这使 Ω 有意义，但不解释无关性。"},
     {"no": 2, "text": "无关性等价于说：沿 T_2..T_n 方向的哈密顿向量场生成的变换保持 Ω，这正是等单值形变方程的内容。", "why": "把几何问题化为经典等单值方程。"}
   ], "gap_note": "本文只引用 [9] 的 Theorems 7.1、7.3 并指出 [37][28][11] 有替代证明，未给出证明；p017 说 §4 的量子场论论证「会给出与 [9] 相似的论证」，但那是物理论证。"}}
 ]
})

cards.append({
 "id": "ggl05/concept/wild-hitchin-moduli",
 "type": "concept",
 "title": "野分歧 Hitchin 模空间 M_H",
 "aliases": ["wild Hitchin moduli space", "野分歧 Hitchin 模空间", "MH(α,u1..un)"],
 "track": "C",
 "summary": "固定 α 与 u1..un，把具 (3.11) 型非正则奇异的 (A,φ) 模掉至 z^n 阶为 T-值的规范群，得超凯勒流形 M_H；复结构 I 下是极点阶 n 的 Higgs 丛，J 下是非正则奇异平坦丛。",
 "question": "同一个超凯勒流形，为什么在复结构 I 下是 Higgs 丛、在复结构 J 下却是带 Stokes 数据的平坦丛？",
 "pitfalls": [
   "奇异部分取 t_C 值（阿贝尔）不是因为野情形真的阿贝尔，而是 Hitchin 方程迫使非对角部分比任何幂次更快地消失（见 ggl05/concept/nearly-abelian-structure）。",
   "φ 与 A 的极部系数并不字面相同：φ 展开成 dz/2·Σu_k/z^k，而 Biquard–Boalch 的约定是 A_z 的极部 θ=ΣT_k dz/z^k 且 T_k=½A_k（k≥2），差因子 1/2 只是两套系数记号的换算。",
   "M_H 作为复辛流形不依赖 u2..un 与 β，但作为复流形依赖 T1=−i(α−iγ)；把这两句话混起来会得出「M_H 不依赖 α」的错误结论。"
 ],
 "related": ["ggl05/concept/nearly-abelian-structure", "ggl05/concept/wild-ramification", "ggl05/deriv/borel-halving"],
 "sources": [
  {"text": "A", "section": "§3.2", "pages": [20, 20], "anchor": "A p.20 §3.2 超凯勒商构造",
   "quote": "space Wp has a natural hyper-Kahler structure, and Gp acts on Wp preserving this"},
  {"text": "A", "section": "§3.2", "pages": [21, 21], "anchor": "A p.21 §3.2 复结构 I 与 J 下的两种解读",
   "quote": "The result of [8] is to construct MH as a hyper-Kahler manifold, which can be"},
  {"text": "C", "section": "Biquard–Boalch, arXiv:math/0111098, Thm 0.2", "pages": [2, 2],
   "anchor": "C p.2 BB Thm 0.2 固定极部的模空间超凯勒",
   "quote": "We prove that they carry hyperKahler metrics"}
 ],
 "rights": "rewritten",
 "status": "draft",
 "provenance_note": "(3.11) 型奇异、G_p、超凯勒商与 I/J 两种解读出自 p020–p021（A）；(3.5) 的 Higgs 场与 (3.9)(3.10) 的标准形出自 p019–p020。外部核对：BB Thm 0.2（超凯勒）与 Thm 0.1（T_i=½A_i）见 notes 外部来源表。A 2 条 / C 1 条。",
 "definition": {
  "text": "令 E→C 是光滑 G-丛，p∈C 附近取坐标 z。固定 α∈t 与 u_1,…,u_n∈t_C（u_n 正则）。W_p 是满足 (3.11) 型奇异的 (A,φ) 对构成的空间，G_p 是在 |z|^n 以上取 T-值的规范群。Hitchin 方程 F−φ∧φ=0、Dφ=D⋆φ=0 的左端恰是 W_p 的超凯勒矩映射，故商 M_H=W_p//G_p 是超凯勒流形。",
  "notation": "M_H=M_H(G,C)=W_p /\\!\\!/\\, G_p,\\qquad \\dim M_H=2(g-1)\\dim G+n(\\dim G-r)"
 },
 "key_points": [
  "复结构 I：M_H 是 Higgs 丛模空间，Higgs 场的极部为 φ=dz/2(u_n/z^n+…+u_1/z)+…（(3.5)），极点阶 n；绕 p 的 T-规范变换 r^{iα} 把 ∂_A 化为标准 ∂。",
  "复结构 J：M_H 是带非正则奇异的平坦丛模空间，A_z=u_n/z^n+…+u_2/z^2−i(α−iγ)/z（(3.9)），其极部即 (2.9) 的标准形，T_1=−i(α−iγ)，T_k=u_k（k>1）。",
  "Hitchin 纤维化：复结构 I 下 Tr φ² 的极点阶为 2n，前 n 个系数由极部定，其余依赖正则部分；底空间 B≅C^{3g−3+n}，纤维（SL(N)）是谱曲线的 Prym 簇，且是 (B,A,A) 型膜。",
  "M_H(G,C) 在复结构 J 下的镜像是 M_H(^L G,C)（辛结构取 ω_K）：Hitchin 纤维是 special Lagrangian 环面，故 SYZ 纤维化即四维 N=4 电磁对偶。"
 ],
 "formulas": [
  "\\varphi=\\frac{dz}{2}\\left(\\frac{u_n}{z^n}+\\cdots+\\frac{u_1}{z}\\right)+\\frac{d\\bar z}{2}\\left(\\frac{\\bar u_n}{\\bar z^n}+\\cdots+\\frac{\\bar u_1}{\\bar z}\\right)",
  "A_z=\\frac{u_n}{z^n}+\\cdots+\\frac{u_2}{z^2}-i\\frac{\\alpha-i\\gamma}{z},\\qquad T_1=-i(\\alpha-i\\gamma),\\ T_k=u_k",
  "\\dim M_H=2(g-1)\\dim G+n(\\dim G-r)"
 ],
 "theorems": [
  {"name": "M_H 的超凯勒结构与两种复结构",
   "statement": "固定 α,u_1,…,u_n（u_n 正则）后，M_H 是超凯勒流形；在复结构 I 下它参数化极点阶 n 的 Higgs 丛，在复结构 J 下参数化具 (2.9) 型非正则奇异的平坦丛。",
   "proof": {"status": "sketch", "steps": [
     {"no": 1, "text": "把 (A,φ) 的空间 W_p 看成无穷维超凯勒流形，Hitchin 方程左端是其超凯勒矩映射。", "why": "这使超凯勒商构造可用。"},
     {"no": 2, "text": "取超凯勒商 W_p//G_p，得有限维超凯勒流形 M_H。", "why": "超凯勒商自动继承三个复结构与三个 Kähler 形式。"},
     {"no": 3, "text": "在复结构 I 下把 (A,φ) 等同于 (∂̄_A, φ)，即 Higgs 丛；在 J 下把 A=A+iφ 等同于平坦联络。", "why": "这是 Hitchin 方程 F−φ∧φ=0、Dφ=D⋆φ=0 分别等价于 Higgs 条件与平坦性的直接改写。"}
   ], "gap_note": "有限维超凯勒商的构造归功于 [8]（Biquard–Boalch），本文只是引用；步骤 3 的两种等效解读在 p021 有陈述但未逐项验证。"}}
 ]
})

for d in cards:
    W(d)

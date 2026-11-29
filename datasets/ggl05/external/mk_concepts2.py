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
 "id": "ggl05/concept/nearly-abelian-structure",
 "type": "concept",
 "title": "近阿贝尔结构：非对角分量比任何幂次都快地消失",
 "aliases": ["nearly abelian structure", "近阿贝尔结构"],
 "track": "C",
 "summary": "野奇点的强奇异性使 Hitchin 方程的非对角部分比任何幂次更快地衰减（SU(2)：f∼exp(−4|w|/((n−1)|z|^{n−1}))），因此在 z=0 附近阿贝尔 ansatz 已足够一般。",
 "question": "在非阿贝尔规范理论里，凭什么只用一个 t_C-值的阿贝尔 ansatz 就能给出野奇点的局部模型？",
 "pitfalls": [
   "衰减是指数级的，但只在 z→0 的局部成立；整体上非对角分量仍存在（全局单值性、Stokes 矩阵都来自它），不能说「野情形就是阿贝尔理论」。",
   "指数里的系数 4|w|/(n−1) 可以自洽验证：由线性化方程得 c²(n−1)²=16|w|²，故 c=4|w|/(n−1)；漏掉 (n−1) 会让 n→∞ 时衰减速度判断出错。",
   "对非 SU(2) 的一般 G，要求的是「非对角部分在 z=0 正则且被 Hitchin 方程压低」；原文的论证是逐阶的（先线性化，再说明非线性修正更小），不是一次到位的严格定理。"
 ],
 "related": ["ggl05/concept/wild-hitchin-moduli", "ggl05/concept/wild-ramification", "ggl05/deriv/nearly-abelian-decay"],
 "sources": [
  {"text": "A", "section": "§3.2.1", "pages": [22, 22], "anchor": "A p.22 §3.2.1 非线性效应在野奇点附近极小",
   "quote": "In a sense, this is the secret of wild ramification."},
  {"text": "A", "section": "§3.2", "pages": [21, 21], "anchor": "A p.21 §3.2 Hitchin 方程左端作矩映射",
   "quote": "left hand side of Hitchin's equations"}
 ],
 "rights": "rewritten",
 "status": "draft",
 "provenance_note": "线性化方程 (3.12)–(3.15)、SU(2) 的 (3.16)–(3.20) 与「the secret of wild ramification」均出自 p021–p022（A）。指数系数 c=4|w|/(n−1) 我按 WKB 重算过一遍（provenance B，见 deriv/nearly-abelian-decay）。A 2 条。",
 "definition": {
  "text": "取 A、φ 的奇异部分为 t_C-值，并要求非对角部分在 z=0 处正则。以 SU(2) 为例，把 φ_z 写成 −diag(w,−w)/z^n 加非对角修正；Hitchin 方程线性化后，非对角分量 f 满足 (−∂_z∂_z̄+4|w|²/|z|^{2n})f=0，其解在 z→0 时按 exp(−4|w|/((n−1)|z|^{n−1})) 衰减，比任何幂次 z^N 都快。因此「非对角项在 0 处正则」与「非对角项被方程压成指数小」自洽，阿贝尔 ansatz 给出的是足够一般的局部模型。",
  "notation": "\\left(-\\frac{\\partial^2}{\\partial z\\,\\partial\\bar z}+\\frac{4|w|^2}{|z|^{2n}}\\right)f=0,\\qquad f\\sim\\exp\\left(-\\frac{4|w|}{(n-1)|z|^{n-1}}\\right)"
 },
 "key_points": [
  "这一步是全文的地基：它把非阿贝尔问题局部降为阿贝尔问题，从而使 (3.2) 的 ansatz 与 Biquard–Boalch 的固定极部构造可以对接。",
  "量子版本在 §4.4：因为非对角部分衰减得快，把 u_k 当作与拓扑无关的参数只需 {Q,V_k} 型全导数项即可，非阿贝尔修正不影响拓扑场论。",
  "同一机制在 §6.2 的非半单情形失效：那里 u_n 不正则半单，Hitchin 方程不再迫使非对角部分指数小，才需要双覆盖 (6.8) 与半整数幂 (6.12)。",
  "衰减速度随 n 增大而变慢（分母 (n−1)），n→1⁺ 时退化为驯分歧的 r^{−0} 行为，故「野」的效应不是「更快消失」而是「奇异项本身不可去」。"
 ],
 "formulas": [
  "\\left(-\\frac{\\partial^2}{\\partial z\\partial\\bar z}+\\frac{4|w|^2}{|z|^{2n}}\\right)f=0",
  "f\\sim\\exp\\left(-\\frac{4|w|}{(n-1)|z|^{n-1}}\\right)"
 ],
 "theorems": [
  {"name": "非对角分量的指数衰减",
   "statement": "在阿贝尔奇异部分 −diag(w,−w)/z^n 附近，SU(2) Hitchin 方程的非对角分量 f 在 z→0 时按 exp(−4|w|/((n−1)|z|^{n−1})) 衰减。",
   "proof": {"status": "sketch", "steps": [
     {"no": 1, "text": "把 A、φ 分成对角部分与 δA、δφ，保留方程中线性项，得 f 的二维方程。", "why": "非线性项的阶高于线性项（见步骤 3）。"},
     {"no": 2, "text": "用 WKB 试解 exp(−c|z|^{-(n-1)}) 代入，得 c²(n−1)²=16|w|²，即 c=4|w|/(n−1)。", "why": "这一步给出指数系数，且与 (3.20) 一致。"}
   ], "gap_note": "非线性项严格小于线性项这一步，原文只用「非线性效应在野奇点附近极小」一句带过（p022），没有给出逐阶估计；一般 G 的情形同样只作说明。"}}
 ]
})

cards.append({
 "id": "ggl05/concept/wild-surface-operator",
 "type": "concept",
 "title": "野分歧 surface operator 与量子参数",
 "aliases": ["surface operator with wild ramification", "野分歧面算子"],
 "track": "A",
 "summary": "沿余维二子流形 D 放置 (3.25) 型奇异场，得半 BPS 的野分歧 surface operator；其量子参数为 α∈T、η∈^LT、u1..un，S 对偶交换 (α,η) 并令 u_k→|τ|u_k*。",
 "question": "野分歧 surface operator 的参数里，哪些是真正量子化的（拓扑/全纯）参数，哪些只是可被等单值形变移走的标签？",
 "pitfalls": [
   "α 只在模 Λ_cochar 的意义下有定义：沿 D 的奇异 T-规范变换可把 α 平移一个余根格，故真正的全纯信息是绕 D 的 holonomy exp(−2πα)∈T。",
   "η 取值在 ^L T=t^∨/Λ_char，而不是 t；把它当成 t 里的普通参数会漏掉 Weyl 群的整格作用，也会算错 (3.27) 的对偶。",
   "u_2..u_n 在拓扑场论中可被 {Q,V_k} 移除，但这不表示它们没有物理意义：它们标定 surface operator 的奇异性（「这个算子是什么」），只是不改变拓扑不变量。"
 ],
 "related": ["ggl05/concept/wild-hitchin-moduli", "ggl05/concept/isomonodromy-flat-connection", "ggl05/concept/affine-deformation-dmodules"],
 "sources": [
  {"text": "A", "section": "§3.3", "pages": [25, 25], "anchor": "A p.25 §3.3 surface operator 保留半数超对称",
   "quote": "the surface operators defined by the above construction preserve half of the supersymmetry"},
  {"text": "A", "section": "§3.4", "pages": [26, 26], "anchor": "A p.26 §3.4 量子参数的完整集合",
   "quote": "The complete set of quantum parameters of our surface operator are thus"},
  {"text": "C", "section": "Gukov–Witten, hep-th/0612073, eq (2.25)", "pages": [15, 15],
   "anchor": "C p.15 GW eq(2.25) S 对偶交换 α 与 η",
   "quote": "S : (α, η) → (η, −α)"}
 ],
 "rights": "rewritten",
 "status": "draft",
 "provenance_note": "(3.23)–(3.25) 与半 BPS 性质出自 p025（A）；量子参数与 (3.26)(3.27) 出自 p026–p027。外部核对：Gukov–Witten eq (2.25) 印刷 p.15 逐字相同；eq (2.2)(2.11) 与本文 (3.4)(3.5) 一致。A 2 条 / C 1 条。",
 "definition": {
  "text": "在 GL 扭化的 N=4 超杨–米尔斯理论中，取余维二子流形 D⊂M，法丛 N 上取局部参数 z（z=0 沿 D）。固定 α∈t、u_1,…,u_n∈t_C（u_n 正则），要求场在 D 附近取 (3.25) 的奇异形式（A=αdθ+…，φ=dz/2·Σu_k/z^k+c.c.+…，省略号在 z→0 有界）。这样定义的算子是半 BPS 的 surface operator；α、η（沿 D 的 θ-角）与 u_k 是其量子参数。",
  "notation": "\\alpha\\in T,\\quad \\eta\\in{}^L T=\\mathfrak t^\\vee/\\Lambda_{char},\\quad u_1,\\ldots,u_n\\in\\mathfrak t_{\\mathbb C}"
 },
 "key_points": [
  "半 BPS 的机制：奇异部分是 Hitchin 方程的解，故 (3.23) 的左端在 D 附近非奇异，作用量有限；M=R⁴、D=R² 时保留一半超对称。",
  "u_n 正则半单是全文的主要假设（§1–§5）；放松到半单见 §6.1，非半单（Z₂ 结构群、半整数幂）见 §6.2。",
  "对偶作用：^Lu_k=|τ|u_k*（(3.26)），(α,η)→(η,−α)（(3.27)，与 GW (2.25) 逐字一致）；^Lτ=−1/n_g τ。",
  "沿 D 的结构群从 G 降到 T（或 Levi L）：这正是把面算子看成「在 D 上插入一个奇异的 T-丛」的图像，η 就是该 T-丛的 θ-角。"
 ],
 "formulas": [
  "A=\\alpha\\,d\\theta+\\cdots,\\qquad \\varphi=\\frac{dz}{2}\\left(\\frac{u_n}{z^n}+\\cdots+\\frac{u_1}{z}\\right)+\\mathrm{c.c.}+\\cdots",
  "{}^{L}u_k=|\\tau|\\,u_k^{*},\\qquad (\\alpha,\\eta)\\mapsto(\\eta,-\\alpha),\\qquad \\tau=\\frac{\\theta}{2\\pi}+\\frac{4\\pi i}{g^2}"
 ],
 "theorems": [
  {"name": "野分歧 surface operator 的超对称与有限作用量",
   "statement": "由 (3.25) 的奇异场定义的 surface operator 保持半数超对称，且其作用量有限。",
   "proof": {"status": "complete", "steps": [
     {"no": 1, "text": "奇异部分满足 Hitchin 方程，故 (3.23) 左端（作用量的平方和）在 z→0 有界。", "why": "这使作用量积分收敛。"},
     {"no": 2, "text": "只取 (1,0) 部分的超对称变换在 Hitchin 方程解上为零，故保留一半超对称。", "why": "Hitchin 方程恰是 4d 半 BPS 条件的 2d 约化。"}
   ]}}
 ]
})

cards.append({
 "id": "ggl05/concept/isomonodromy-flat-connection",
 "type": "concept",
 "title": "等单值形变作为参数空间上的平坦联络",
 "aliases": ["isomonodromic deformation", "等单值形变", "辫群作用"],
 "track": "B",
 "summary": "要求单值性与全部 Stokes 矩阵都不随参数变，可解出唯一的一阶演化方程；量子场论里这对应参数空间 X 上一族 TFT 与一个平坦联络，其单值性给出辫群 B(G) 的作用。",
 "question": "为什么「保持 Stokes 矩阵不变」足以唯一确定极部参数 u_k(s) 的演化，而不需要额外的可积性条件？",
 "pitfalls": [
   "是「普通单值性 + Stokes 矩阵都不变」，不是「只保持共轭类不变」：后者的模空间更大，对应的方程也不唯一。",
   "(4.31)/(4.32) 里的 ln r 项与 du_k/ds 项不是规范选择，而是保证 F=0 所必需；删掉它们就不再是平坦联络。",
   "平坦联络作用在「TFT 的态空间」上，而不是直接在 M_H 上；两侧的单值性群（B(G)）相同，但作用的对象不同。"
 ],
 "related": ["ggl05/concept/generalized-monodromy-space", "ggl05/concept/wild-surface-operator", "ggl05/deriv/stokes-monodromy-product"],
 "sources": [
  {"text": "A", "section": "§4.4.3", "pages": [33, 33], "anchor": "A p.33 §4.4.3 参数空间上的平坦联络",
   "quote": "we have a flat connection on this family of topological field theories"},
  {"text": "A", "section": "§4.4.3", "pages": [33, 33], "anchor": "A p.33 §4.4.3 辫群 B(G) 的定义",
   "quote": "The fundamental group of X is called the braid group of G"},
  {"text": "A", "section": "§4.6", "pages": [37, 37], "anchor": "A p.37 §4.6 与经典等单值联络的关系",
   "quote": "reformulate in terms of differential geometry the classic isomonodromy connection"}
 ],
 "rights": "rewritten",
 "status": "draft",
 "provenance_note": "X 的定义、平坦联络与 B(G) 出自 p033（A）；(4.31)(4.32) 的时间依赖 ansatz 与「由初值唯一决定」出自 p036–p037；「普通单值性与 Stokes 矩阵都 s-无关」引 [9]。A 3 条。",
 "definition": {
  "text": "取 M=Σ×C，W=S¹×C，D=R×L，考虑沿 D 有奇异的 N=4 场，并要求参数 u_2,…,u_n 与 β 随 s∈R 变化。等单值形变指：要求绕 p 的单值性表示与全部 Stokes 矩阵都与 s 无关，从而解出 u_k(s)、β(s) 的一阶方程（(4.32)）。在拓扑场论一侧，参数空间 X={u_2..u_n∈t_C, β∈t, u_n 正则} 上每点有一个 TFT，改变参数只差一个 {Q,V_k} 全导数项，故得到 X 上一族 TFT 与一个平坦联络。",
  "notation": "X=\\{u_2,\\ldots,u_n\\in\\mathfrak t_{\\mathbb C},\\ \\beta\\in\\mathfrak t,\\ u_n\\ \\text{regular}\\},\\qquad \\pi_1(X)=B(G)"
 },
 "key_points": [
  "π₁(X)=B(G) 只因「u_n 必须正则」而复杂：若把 u_n 固定成对角矩阵，X 可缩，单值性就平凡；辫群来自 u_n 的特征值可交换（碰撞）的奇异轨迹。",
  "经典侧：(4.32) 加上 F=0 就是 [9]（Boalch）对等单值联络的微分几何重述；解由初值唯一决定，故是平坦联络而非任意流。",
  "量子侧：{Q,V_k}=0 的论证说明 u_k、β 是「无关参数」，故态空间随参数只差同构，这给出平坦联络；β 依赖 s 时的 ln r 项由 (4.36) 的 δ-函数源产生。",
  "该平坦联络与 B(G)=B(^L G) 的等同，是 §5.5.1 中「野情形的新对称性」的来源；但它把特征膜映到无穷多不同平坦丛，故不是拓扑对称。"
 ],
 "formulas": [
  "\\varphi=\\frac{dz}{2}\\left(\\frac{u_n}{z^n}+\\cdots+\\frac{u_2}{z^2}\\right)-\\frac{ds}{2}\\left(\\frac{du_n}{ds}\\frac{1}{(n-1)z^{n-1}}+\\cdots+\\frac{du_2}{ds}\\frac{1}{z}\\right)+\\mathrm{c.c.}+\\beta\\frac{dr}{r}-\\gamma\\,d\\theta+(\\ln r)\\frac{d\\beta}{ds}ds",
  "V_k=\\frac{\\pi}{2e^2(k-1)!}\\int\\mathrm{Tr}\\,u_k\\,D_z^{k-1}\\hat\\eta"
 ],
 "theorems": [
  {"name": "等单值形变 = 参数空间上的平坦联络",
   "statement": "在 u_n 保持正则半单的区域内，参数 (u_2,…,u_n,β)↦\n曲面 operator 的 TFT 给出一族拓扑场论，其上有一个平坦联络；其单值性给出辫群 B(G) 在态空间上的作用。",
   "proof": {"status": "sketch", "steps": [
     {"no": 1, "text": "把 u_k、β 的时间依赖写成 {Q,V_k} 与 β 的源项，路径积分对参数的连续形变不变。", "why": "这说明不同参数下的 TFT 由同一条路径连接。"},
     {"no": 2, "text": "路径无关性 ⟺ 平坦性；局部平凡化由 {Q,…} 给出，和乐由 π₁(X)=B(G) 给出。", "why": "这是「族 + 平坦联络」的标准论证。"},
     {"no": 3, "text": "在经典极限下，同一族由 (4.32)+F=0 描述，即 [9] 的等单值方程。", "why": "这把物理论证与经典定理对上。"}
   ], "gap_note": "「路径积分对参数连续形变不变」在 p034–p035 只是说明，未作正则化论证；(4.32) 的「一阶方程由初值唯一决定」也未逐项验证，只引 [9]。"}}
 ]
})

cards.append({
 "id": "ggl05/concept/affine-deformation-dmodules",
 "type": "concept",
 "title": "仿射形变 T*M^{n}(u) 与 twisted D-模",
 "aliases": ["affine deformation", "仿射形变", "twisted D-module"],
 "track": "E",
 "summary": "M_H 可写成 T*M^{n}(u) 的仿射辛形变；β=0 时 A-模型里的典范余各向同性膜把 A-膜送到作用在 K^{1/2}⊗L 上的 D-模，而 L 的第一陈类只由 γ 决定。",
 "question": "为什么野分歧的几何 Langlands 对偶给出的不是普通 D-模，而是 twisted（带「线丛」L）的 D-模？",
 "pitfalls": [
   "L 不是真线丛：其过渡函数只闭到复常数 exp(c)，c 的 Čech 类等于 [Ω_I]；只有 η 的格平移才给出真线丛 L_x，从而 D-模层在 Morita 意义下等价。",
   "「仿射形变」不能与 T*M^{n} 自然等同：纤维差一个严格上三角的极部，只有给定 ϕ0 才能等同，这正是它叫「仿射」而不是「同构」的原因。",
   "复解析范畴对 u_2..u_n 不依赖，代数范畴只在无穷小意义下不依赖；原文对 D-模侧的等单值含义明说「我不知道答案」，只给猜想。"
 ],
 "related": ["ggl05/concept/wild-surface-operator", "ggl05/deriv/borel-halving", "ggl05/concept/isomonodromy-flat-connection"],
 "sources": [
  {"text": "A", "section": "§5.1.1", "pages": [42, 42], "anchor": "A p.42 §5.1.1 仿射形变的定义",
   "quote": "Now we are going to define an affine deformation of this cotangent bundle"},
  {"text": "A", "section": "§5.3.1", "pages": [47, 47], "anchor": "A p.47 §5.3.1 两个 twisted D-模层 Morita 等价",
   "quote": "operators acting respectively on L and on L ⊗N, are Morita equivalent, meaning"}
 ],
 "rights": "rewritten",
 "status": "draft",
 "provenance_note": "(5.8)–(5.11) 的仿射形变、典范余各向同性膜与 D-模词典出自 p042–p047（A）；c1(L)=0⊕(−iγ*)（(5.19)）与 Morita 等价出自 p046–p047。A 2 条。",
 "definition": {
  "text": "M^{n} 是 C 上结构群降到 Borel B、到 n 阶的 G_C-丛模空间；T*M^{n} 的点是 (E,ϕ)，ϕ 的极部 n-值（严格上三角、极点阶至多 n）。给定 u_1..u_n∈t_C，仿射形变 T*M^{n}(u) 要求 ϕ 的极部取 b-值、其对角（t_C）部分恰等于 u；纤维是 C^n。在复结构 I 下 M_H(u) 与 T*M^{n}(u) 在高余维外相同，故 M_H 是它的仿射辛形变。",
  "notation": "\\pi:M_H(\\vec u)\\to T^*M^{\\{n\\}}(\\vec u),\\qquad c_1(L)=0\\oplus(-i\\gamma^*)"
 },
 "key_points": [
  "为什么是 Borel 而不是 T_C：结构群降到 T_C 给出 n(dim G−r) 个参数，恰是需要维数的两倍（(5.7)）；Borel 的余维是 (dim G−r)/2，减半后正好吻合（(5.4)）。",
  "典范余各向同性膜 B_c.c. 只在 [ω_J]=0（β=0）时存在，其 Chan–Paton 线丛曲率正比于 ω_J；(B_c.c.,B) 弦的环层是作用在 K^{1/2}⊗L 上的 twisted D-模。",
  "L 的「第一陈类」c_1(L)=0⊕(−iγ*) 与 u_2..u_n 无关：它只由 γ=Im u_1 决定；η 的加入把 c_1 换成 η+i(Im τ)γ*，这正是 (5.19) 与 S 对偶的接口。",
  "Morita 等价（D_L 与 D_{L⊗N}，N 真线丛）解释了为什么 η 的整格平移不改变 D-模层：物理上它只是把线丛张量掉一个真线丛。"
 ],
 "formulas": [
  "T^*M^{\\{n\\}}(\\vec u):\\ \\mathrm{polar\\ part\\ of}\\ \\phi\\in\\mathfrak b,\\ \\mathrm{diag}=\\vec u",
  "c_1(L)=0\\oplus(-i\\gamma^*),\\qquad c_1(L)\\mapsto\\eta+i(\\mathrm{Im}\\,\\tau)\\gamma^*"
 ],
 "theorems": [
  {"name": "A-膜到 twisted D-模的翻译",
   "statement": "在 β=0 的 A-模型（辛形式 ω_K）中，典范余各向同性膜 B_c.c. 与任意 A-膜 B 的弦环层，是底流形上作用在 K^{1/2}⊗L 的 D-模层；L 的类由 γ 决定，且与 u_2..u_n 无关。",
   "proof": {"status": "sketch", "steps": [
     {"no": 1, "text": "写出 ω_I 的极部（(5.15)），δϕ 项为恰当形式，故 [ω_I] 只由 α、β、γ 决定。", "why": "这给出 L 的上同调类。"},
     {"no": 2, "text": "仿射辛形变由上闭 1-形式 ϕ_{αβ} 的 Čech 类分类，其类等于 [Ω_I]；把过渡函数只闭到 exp(c) 即得「线丛」L。", "why": "这是一般理论：辛形变的分类空间是 H¹(Ω¹_cl)。"},
     {"no": 3, "text": "β=0 时 Ω_I=ω_J+iω_K 的类为 0⊕(−iγ*)，故 c_1(L)=0⊕(−iγ*)。", "why": "这解释了 D-模为什么是 twisted 的。"}
   ], "gap_note": "「(B_c.c.,B) 的环层 = K^{1/2}⊗L 上的 D-模」在 p044–p045 只作陈述，依赖 Kapustin–Witten 的膜–层词典，本文未证；步骤 2 的分类定理也只引用。"}}
 ]
})

for d in cards:
    W(d)

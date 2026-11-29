# -*- coding: utf-8 -*-
import json, os, io

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cards', 'derivations')

def W(d):
    p = os.path.join(OUT, d['id'].split('/')[-1] + '.json')
    with io.open(p, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print('wrote', p)

def common(**kw):
    d = {
     "type": "derivation",
     "rights": "rewritten",
     "status": "draft",
    }
    d.update(kw)
    return d

cards = []

cards.append(common(
 id="ggl05/deriv/stokes-monodromy-product",
 title="单值性 = 形式单值性 × 全部 Stokes 矩阵之积",
 aliases=["Stokes 乘积公式", "(2.29) 的推导", "monodromy from Stokes matrices"],
 track="C",
 summary="由 Q_j 的 ln z 项定出形式单值性，再用 Y_{α+1}=Y_αM_α 逐扇区堆叠绕一圈，得 (2.29)；由此数参数得 c_n=(n−1)(dimG−r)。",
 question="绕奇点一圈的单值性，为什么等于形式单值性 exp(−2πiT1) 乘上全部 2n−2 个 Stokes 矩阵之积？",
 pitfalls=[
  "矩阵乘法次序不能随意：Y_{α+1}=Y_αM_α 是右乘，故绕一圈得 M_1M_2⋯M_{2n−2}；而 (2.29) 写成 M_{2n−2}⋯M_1，是因为 M̂ 约定为「绕圈后 Y 的变换」而 Y 的列是解，两个次序相差一次反序，不能把 (2.29) 直译成左乘。",
  "形式单值性因子是 exp(−2πiT1)，指数里的 i 来自 Q_j 的 ln z 项系数 q_{j1}=T1 的 j 分量；漏掉 i 就变成实的缩放，不是幺正和乐。",
  "原文 (2.29) 印作 M_{2n−2}M_{2n−1}⋯M_1，其中 M_{2n−1} 越界（只定义了 M_1..M_{2n−2}），以 E1 订正。"
 ],
 related=["ggl05/concept/stokes-matrices", "ggl05/concept/stokes-rays-sectors", "ggl05/deriv/monodromy-dimension-count"],
 sources=[
  {"text": "A", "section": "§2.4", "pages": [12, 12], "anchor": "A p.12 eq(2.29) 单值性乘积公式", "quote": "the product of Stokes matrices M2n-2M2n-1 ... M1"},
  {"text": "A", "section": "§2.4", "pages": [12, 12], "anchor": "A p.12 eq(2.30) 广义单值性的参数个数", "quote": "A pair M, M+1 of successive Stokes matrices depends on dim GC - r complex parameters"}
 ],
 provenance_note="五个步骤：1、2、3、5 直接来自 p007–p012 的原文（A）；步骤 4 的乘积次序是我按 (2.28) 重排的（B），因为原文 (2.29) 的下标有误（E1）。本条含订正 E1。A 2 条。",
 goal="从 (2.9) 的形式对角形与扇区构造出发，推出绕 p 一圈的单值性分解式 (2.29)，并用它数出广义单值性的参数个数 (2.30)。",
 setup=[
  "A_z 已化成标准形 (2.9)：T_1,…,T_n 对角，B 在 0 处正则；对角元 R_j(z)=q_{jn}/z^n+…+q_{j1}/z。",
  "定义 Q_j(z)=q_{jn}/((n−1)z^{n−1})+⋯+q_{j1}(−ln z)，满足 dQ_j/dz=−R_j（(2.12)）。",
  "扇区 S_α（α=1,…,2n−2）与基本解 Y_α=(Ψ_{1,α}…Ψ_{N,α})，跨扇区 Y_{α+1}=Y_αM_α（(2.28)）。",
  "Ψ 的渐近形式 Ψ_j∼h_j exp(Q_j)（(2.15)(2.18)）。"
 ],
 steps=[
  {"no": 1, "text": "写出 (2.9) 与 (2.12)，确认 Q_j 的对数项系数是 −q_{j1}，其余项是 z 的负幂。",
   "why": "这一步决定了绕圈时 exp(Q_j) 只可能因 ln z 项而变，正幂项单值。",
   "locator": "A p.7 eq(2.9)(2.12)", "provenance": "A"},
  {"no": 2, "text": "令 z→e^{2πi}z：ln z→ln z+2πi，故 exp(Q_j)→exp(Q_j)·exp(−2πi q_{j1})；以 T_1=diag(q_{j1}) 记之，得形式单值性 exp(−2πiT_1)。",
   "why": "这正是把「Q 的对数项」翻译成「单值性因子」的一步，也是 (2.29) 的第一个因子。",
   "locator": "A p.8 §2.2 形式单值性指数", "provenance": "A"},
  {"no": 3, "text": "在每条非 Stokes 射线的扇区上取满足标准渐近的唯一解 Y_α；跨相邻扇区时两者只差常数矩阵 M_α，其对角为 1、按 α 奇偶取上/下三角。",
   "why": "这给出沿圆周逐段拼接的跳跃数据。",
   "locator": "A p.11 eq(2.28)", "provenance": "A"},
  {"no": 4, "text": "绕一圈回到原扇区：Y 必须换成单值性矩阵作用后的自身，把 (2.28) 从 α=1 叠到 α=2n−2 得积 M_1M_2⋯M_{2n−2}，与形式单值性合并即 (2.29)（按原文约定写成 exp(−2πiT_1)M_{2n−2}M_{2n−3}⋯M_1）。",
   "why": "这是把「局部跳跃」拼成「整体和乐」的关键，乘积次序由此确定。",
   "locator": "A p.12 eq(2.29)", "provenance": "B"},
  {"no": 5, "text": "数参数：每对相邻 Stokes 矩阵给 dim G_C−r 个，共 n−1 对；加 T_1 的 r 个，减 T_C 共轭的 r 个，得 c_n=(n−1)(dim G_C−r)。",
   "why": "这是 (2.30)，也是后面 (2.35) 与 (2.41) 的维数基础。",
   "locator": "A p.12 eq(2.30)", "provenance": "A"}
 ],
 result="\\widehat M=\\exp(-2\\pi iT_1)\\,M_{2n-2}M_{2n-3}\\cdots M_1,\\qquad c_n=(n-1)(\\dim G_{\\mathbb C}-r)",
 gaps=["步骤 4 的乘积次序：原文 (2.29) 与 p012 的文字都印作 M_{2n−2}M_{2n−1}⋯M_1，但正文只定义了 M_1..M_{2n−2}（(2.28) 中 α=1..2n−2），故按 E1 改为 M_{2n−2}M_{2n−3}⋯M_1；我没有找到 Witten 本人对次序约定的独立说明，次序这一点属我按 (2.28) 的重排（B）。",
       "「M_α 只在共同对角共轭下确定」这一步（数参数时要减 r）原文只作陈述，未讨论若 T_C 作用有固定点时维数是否仍成立。"]
))

cards.append(common(
 id="ggl05/deriv/monodromy-dimension-count",
 title="局部参数计数：ĉ_n 与 dim Y*(T1)",
 aliases=["维数计数", "(2.35)(2.41) 的推导", "parameter count"],
 track="C",
 summary="从极部的 n·dimG 个参数出发，扣掉广义单值性解释不了的 (n−1)r 个坐标依赖参数，得 ĉ_n=n dimG−(n−1)r 与 dim Y*(T1)；SL(2) 时化为 6g−6+2n。",
 question="广义单值性数据到底解释了多少个局部参数，剩下的自由度为什么正好是 (n−1)r？",
 pitfalls=[
  "减掉的 r 有两个来源、不能混：一个是固定 T_1（定义 Y*(T1) 时减 r），另一个是模掉 T_C 的共同对角共轭（数 c_n 时减 r）；(2.41) 里两个都出现。",
  "ĉ_n=n dimG−(n−1)r 里的 (n−1)r 不是「被减掉的」，而是「广义单值性解释不了的那部分」：恰恰是 T_2..T_n 的坐标依赖性。",
  "对 SL(2,C) 要代 r=1、dim G=3，得 6g−6+2n；若误用 dim G_C−1=2 当 r 会得 6g−6+4n。"
 ],
 related=["ggl05/concept/generalized-monodromy-space", "ggl05/deriv/stokes-monodromy-product", "ggl05/deriv/borel-halving"],
 sources=[
  {"text": "A", "section": "§2.6", "pages": [14, 14], "anchor": "A p.14 eq(2.35) 广义单值性的参数总数", "quote": "The monodromy data Ui, Vj, and W, together with the local data at the singularity, obey one relation"},
  {"text": "A", "section": "§2.8", "pages": [17, 17], "anchor": "A p.17 eq(2.41) Y*(T1) 的维数", "quote": "the dimension of Y*(T1) is less than that of Y* by r, the rank of G"}
 ],
 provenance_note="(2.35)(2.37)(2.38)(2.39)(2.41)(2.42) 均出自 p014–p017（A）；第 4 步的代数整理（把 ĉ_n 代入 (2.37)）是我复算的（B）。A 2 条。",
 goal="解释 eikonal 局部数据「为什么」只有 ĉ_n 个参数是拓扑的，并从 (2.35)(2.37) 推出 dim Y*(T1) 的公式 (2.41)。",
 setup=[
  "A_z 的极部有 n 个系数 T_1,…,T_n，每个 dim G_C 个参数，共 n·dim G_C 个（(2.38)）。",
  "广义单值性数据 = T_1 的指数（r 个） + 2n−2 个 Stokes 矩阵（c_n 个），总数 ĉ_n=dim G+c_n（(2.35)）。",
  "Y* 的维数 = dim Y + ĉ_n（(2.37)），其中 dim Y=(2g−2)dim G_C（(2.34)）。",
  "固定 T_1 定义 Y*(T1)，维数再减 r。"
 ],
 steps=[
  {"no": 1, "text": "数极部：T_1,…,T_n 各取 g_C 中任意元素，共 n·dim G_C 个复参数。",
   "why": "这是局部数据的总量，(2.39) 要从它里减。", "locator": "A p.15 eq(2.38)", "provenance": "A"},
  {"no": 2, "text": "数广义单值性：T_1 给 r 个，2n−2 个 Stokes 矩阵按每对给 dim G_C−r 个、共 n−1 对，合计 c_n+dim G=ĉ_n=n dim G−(n−1)r。",
   "why": "这给出「拓扑数据解释得了多少」。", "locator": "A p.14 eq(2.35)", "provenance": "A"},
  {"no": 3, "text": "作差：δ_n=n dim G−ĉ_n=(n−1)r，这部分是 T_2..T_n 依赖坐标选择的结果，不是拓扑不变量。",
   "why": "这是「野分歧为什么需要 Stokes 数据」的定量版：局部参数比拓扑数据多 (n−1)r 个。", "locator": "A p.15 eq(2.39)", "provenance": "A"},
  {"no": 4, "text": "代入 (2.37)：dim Y*=(2g−2)dim G+ĉ_n；再固定 T_1 减 r，得 dim Y*(T1)=(2g−2)dim G+n(dim G−r)。",
   "why": "把局部计数与整体模空间接上。", "locator": "A p.17 eq(2.41)", "provenance": "B"},
  {"no": 5, "text": "代入 SL(2,C)：dim G=3,r=1，得 6g−6+2n，与 (2.42) 一致。",
   "why": "这是最简单的数值检查，也说明 n 每增加 1 只多 2 个参数。", "locator": "A p.17 eq(2.42)", "provenance": "A"}
 ],
 result="\\hat c_n=n\\dim G_{\\mathbb C}-(n-1)r,\\qquad \\delta_n=(n-1)r,\\qquad \\dim Y^*(T_1)=(2g-2)\\dim G_{\\mathbb C}+n(\\dim G_{\\mathbb C}-r)",
 gaps=["步骤 4 的代数整理是我做的（B），原文 (2.41) 直接给出结果；我用它验算了 SL(2,C) 与一般 G 两种情形，均吻合。"]
))

cards.append(common(
 id="ggl05/deriv/nearly-abelian-decay",
 title="非对角分量的 WKB 衰减",
 aliases=["(3.19)(3.20) 的推导", "nearly abelian WKB"],
 track="C",
 summary="把 Hitchin 方程在阿贝尔解附近线性化，非对角分量满足带 1/|z|^{2n} 位势的二维方程；WKB 给出 f∼exp(−4|w|/((n−1)|z|^{n−1}))，即比任何幂次都快地衰减。",
 question="非对角分量在野奇点附近到底衰减得多快，为什么这足以让阿贝尔 ansatz 成为足够一般的局部模型？",
 pitfalls=[
  "位势是 4|w|²/|z|^{2n}，不是 4|w|²/|z|^n：指数里出现 1/|z|^{n−1} 而不是 1/|z|^{n−1} 的平方，全因这一指数 2n。",
  "WKB 只给指数阶：c 的符号要选衰减的那一支，选成增长支就得到矛盾的「非对角项发散」结论，从而误判阿贝尔 ansatz 不合法。",
  "这一步只对「奇异部分已对角化且 u_n 正则半单」成立；§6.2 的非半单情形（Z₂ 结构群）不满足，故那里需要双覆盖与半整数幂。"
 ],
 related=["ggl05/concept/nearly-abelian-structure", "ggl05/concept/wild-hitchin-moduli", "ggl05/concept/wild-ramification"],
 sources=[
  {"text": "A", "section": "§3.2.1", "pages": [22, 22], "anchor": "A p.22 eq(3.19)(3.20) 非对角分量的方程与衰减", "quote": "In a sense, this is the secret of wild ramification."},
  {"text": "A", "section": "§3.2", "pages": [21, 21], "anchor": "A p.21 §3.2 Hitchin 方程左端作矩映射", "quote": "left hand side of Hitchin's equations"}
 ],
 provenance_note="(3.12)–(3.18) 与 (3.19)(3.20) 出自 p021–p022（A）；步骤 3 的 WKB 计算（c²(n−1)²=16|w|²）是我复算的（B），它给出与 (3.20) 相同的系数 4|w|/(n−1)。A 2 条。",
 goal="说明为什么在阿贝尔奇异部分附近，非对角分量会被 Hitchin 方程压成指数小，从而阿贝尔 ansatz 是足够一般的局部模型。",
 setup=[
  "取 SU(2) 情形，奇异部分 φ_z∼−diag(w,−w)/z^n，w≠0。",
  "把 A、φ 写成对角部分 + 非对角扰动，δφ_z 的非对角元记为 f。",
  "Hitchin 方程 F−φ∧φ=0、Dφ=D⋆φ=0 线性化，只保留 f 的最低阶项。"
 ],
 steps=[
  {"no": 1, "text": "写出 (3.2) 的阿贝尔 ansatz（φ 取 t_C 值），确认它是 Hitchin 方程的精确解。",
   "why": "线性化必须在一个精确解附近做，否则扰动方程不自洽。", "locator": "A p.19 eq(3.2)", "provenance": "A"},
  {"no": 2, "text": "线性化 Hitchin 方程，得 f 满足 (−∂_z∂_z̄+4|w|²/|z|^{2n})f=0。",
   "why": "这是全部后续估计的出发点。", "locator": "A p.22 eq(3.19)", "provenance": "A"},
  {"no": 3, "text": "用 WKB 试解 f=exp(−c|z|^{−(n−1)})：主导项给 c²(n−1)²|z|^{−2n}=4|w|²|z|^{−2n}，故 c=4|w|/(n−1)。",
   "why": "这给出 (3.20) 的系数，并可自洽检验。", "locator": "A p.22 eq(3.20)", "provenance": "B"},
  {"no": 4, "text": "因指数衰减快于任何 |z|^N，非对角项对极部系数无贡献；故「非对角部分正则」的假设与 Hitchin 方程相容，阿贝尔 ansatz 足够一般。",
   "why": "这是 p022 的结论「非线性效应极小」的定量形式。", "locator": "A p.22 §3.2.1 结论", "provenance": "A"}
 ],
 result="\\left(-\\frac{\\partial^2}{\\partial z\\partial\\bar z}+\\frac{4|w|^2}{|z|^{2n}}\\right)f=0\\ \\Rightarrow\\ f\\sim\\exp\\left(-\\frac{4|w|}{(n-1)|z|^{n-1}}\\right)",
 gaps=["原文对「非线性项严格小于线性项」只有一句说明，未给逐阶估计；一般 G 的情形也未写出线性化方程，只是宣称类似。",
       "步骤 3 只得到指数阶，不含前因子；前因子对「比任何幂次快」的结论无影响。"]
))

cards.append(common(
 id="ggl05/deriv/borel-halving",
 title="为什么是 Borel 而非 T_C：维数减半",
 aliases=["(5.4)(5.7) 的核对", "Borel 约化的维数"],
 track="E",
 summary="M_H 需要 (g−1)dimG+(n/2)(dimG−r) 维；结构群降到 T_C 给 n(dimG−r)，恰为两倍；降到 Borel（余维 (dimG−r)/2）才吻合。",
 question="为什么 D-模一侧的底流形取 Borel 约化的 M^{n}，而不是结构群降到 T_C 的 M^{[n]}？",
 pitfalls=[
  "不是「两种取法都行、只是习惯不同」：T_C 约化给出两倍维数，多出来的正是对偶侧（主对角上方）的 n 阶极点，必须丢掉一半。",
  "Borel 的余维是 (dim G−r)/2，不是 (dim G−r)：因为正根数 = (dim G−r)/2；把余维记错会让「减半」看起来差因子 2。",
  "M^{n} 与 T*M^{n} 的 n-值极部（(5.9)(5.10)）必须成对出现：A-模型用 n-值，对偶侧用主对角上方的 n 阶极点，两者维数才相等。"
 ],
 related=["ggl05/concept/affine-deformation-dmodules", "ggl05/concept/wild-hitchin-moduli", "ggl05/deriv/monodromy-dimension-count"],
 sources=[
  {"text": "A", "section": "§5.1", "pages": [40, 40], "anchor": "A p.40 eq(5.3)(5.4) M_H 与目标流形的维数", "quote": "the dimension of the space of Higgs bundles with poles of order at most n"},
  {"text": "A", "section": "§5.1", "pages": [41, 41], "anchor": "A p.41 eq(5.7) T_C 约化给出两倍维数", "quote": "twice as big as the dimension we want"}
 ],
 provenance_note="(5.3)(5.4)(5.6)(5.7)(5.8) 出自 p040–p042（A）；步骤 4 的维数换算（dim B=(dim G+r)/2）是我补的（B）。A 2 条。",
 goal="核对 M_H 的维数与「D-模底流形应当取多大」之间的匹配，说明为什么必须把结构群降到 Borel 而不是 T_C。",
 setup=[
  "M_H(u) 的维数 (5.3)：2(g−1)dim G+n(dim G−r)。",
  "目标：一个复流形，其（复）维数应为 M_H 的一半，即 (5.4)：(g−1)dim G+(n/2)(dim G−r)。",
  "M^{[n]}：结构群降到 T_C、到 z^n 阶的丛模空间。",
  "M^{n}：结构群降到 Borel B、到 z^n 阶的丛模空间。"
 ],
 steps=[
  {"no": 1, "text": "记下 (5.3)：dim M_H=2(g−1)dim G+n(dim G−r)。",
   "why": "这是需要被「开平方」的对象。", "locator": "A p.40 eq(5.3)", "provenance": "A"},
  {"no": 2, "text": "记下 (5.4)：目标维数 (g−1)dim G+(n/2)(dim G−r)，其 n 的系数是 dim G−r 的一半。",
   "why": "这说明每个阶数只该贡献一半的极部参数。", "locator": "A p.40 eq(5.4)", "provenance": "A"},
  {"no": 3, "text": "算 M^{[n]} 的维数 (5.7)：(g−1)dim G+n(dim G−r)，恰是 (5.4) 的两倍，故 T_C 约化太大。",
   "why": "这直接排除 T_C 方案。", "locator": "A p.41 eq(5.7)", "provenance": "A"},
  {"no": 4, "text": "改用 Borel：dim B=r+(dim G−r)/2，故余维 (dim G−r)/2，换成 B 约化后维数正好减半，等于 (5.4)。",
   "why": "这解释了「为什么恰好是 Borel」而不是别的抛物子群。", "locator": "A p.41–42 eq(5.8)", "provenance": "B"},
  {"no": 5, "text": "一致性：T*M^{n}(u) 的纤维是 C^n（严格上三角极部可被 B-值规范变换消去），故 M_H(u) 与 T*M^{n}(u) 在高余维外维数相同。",
   "why": "这闭合了从 M_H 到 D-模底流形的维数链条。", "locator": "A p.43 eq(5.11)", "provenance": "A"}
 ],
 result="\\dim M^{\\{n\\}}=(g-1)\\dim G+\\frac{n}{2}(\\dim G-r)=\\tfrac12\\dim M_H(\\vec u),\\qquad \\mathrm{codim}\\,B=\\frac{\\dim G-r}{2}",
 gaps=["步骤 4 的 dim B=(dim G+r)/2 是我按根空间分解补的（B），原文只写「Borel 的余维是 (dim G−r)/2」。",
       "「高余维外同构」(5.11) 依赖稳定性条件，原文未界定例外集的余维。"]
))

for d in cards:
    W(d)

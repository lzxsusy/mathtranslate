# -*- coding: utf-8 -*-
"""重写 chunks.json 为 10 块分节方案，并生成/签署 10 张译前契约卡。"""
import json, os

work = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(os.path.dirname(work))

PLAN = [("ch01", 1, 5), ("ch02", 5, 10), ("ch03", 10, 17), ("ch04", 17, 25),
        ("ch05", 25, 34), ("ch06", 34, 36), ("ch07", 37, 44), ("ch08", 44, 52),
        ("ch09", 52, 58), ("ch10", 58, 61)]

chunks = []
for cid, a, b in PLAN:
    chars = 0
    for n in range(a, b + 1):
        p = os.path.join(work, "pages", f"p{n:03d}.txt")
        if os.path.exists(p):
            chars += len(open(p, encoding="utf-8", errors="replace").read())
    chunks.append({"id": cid, "from": a, "to": b, "chars": chars,
                   "tokens": int(chars / 3.65)})
json.dump(chunks, open(os.path.join(work, "chunks.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

C = {}
C["ch01"] = dict(
    sec="§1 范畴 $\\mathcal{O}$ 的基础", pages="p001–p005", paras="1.1–1.20",
    topic="从半单李代数出发定义 Verma 模与范畴 $\\mathcal{O}$，并给出 $\\mathcal{O}$ 的三个基本封闭性",
    asserts=[
        "引理 1.3：$M_\\lambda\\simeq U(\\mathfrak{g})\\otimes_{U(\\mathfrak{b})}\\mathbb{C}^\\lambda$",
        "推论 1.4：$v_\\lambda$ 在 $U(\\mathfrak{n}^-)$ 上自由生成 $M_\\lambda$",
        "命题 1.6 / 推论 1.7：$\\mathfrak{h}$ 在 $M_\\lambda$ 上局部有限、半单，且各权重数有限",
        "命题 1.9：$\\mathfrak{sl}_2$ 情形 $M_l$ 不可约当且仅当 $l\\notin\\mathbb{Z}^{\\ge 0}$",
        "定理 1.11 / 引理 1.12：$M_\\lambda$ 有唯一不可约商 $L_\\lambda$，且 $\\lambda\\ne\\lambda'$ 时 $L_\\lambda\\not\\simeq L_{\\lambda'}$",
        "引理 1.14 / 1.15：Verma 模属 $\\mathcal{O}$，$\\mathcal{O}$ 对子模与商模封闭",
        "引理 1.17：$U(\\mathfrak{n})$ 在 $\\mathcal{O}$ 的每个对象上局部幂零",
        "命题 1.18：每个对象是有限个 $M_\\lambda$ 的商（全文最常被引的一条）",
        "推论 1.19 / 1.20：权空间有限维；每个对象都有非零映射 $M_\\lambda\\to M$",
    ],
    defs=["范畴 $\\mathcal{O}$（1.13）：三个条件的合取，不能省任意一条",
          "Verma 模（1.2）：定义用泛性质，1.3 给出显式实现",
          "权、正根集 $\\Delta^+$、正锥 $Q^+$、半正元素 $\\rho$（1.1 一次给全）",
          "反支配权（$\\lambda$ 反支配：$-\\lambda$ 支配）"],
    notations=["$\\mathfrak{b}\\subset\\mathfrak{g}$ 固定 Borel，$\\mathfrak{n}$ 为其幂幺根；$\\mathfrak{b}^-,\\mathfrak{n}^-$ 为相反者",
               "$\\check\\alpha$ 表示余根，$\\langle\\lambda,\\check\\alpha\\rangle$ 是配对，不是内积",
               "$M^\\vee$ 在 §1 尚未出现，不要提前引入",
               "段落号与定理号共用计数器：1.1 是正文段、1.3 是引理，排版上都要手写"],
    depends="无（这是全篇第一块，只依赖 $\\mathfrak{sl}_2$ 的标准材料）",
    formulas="1.1（$U(\\mathfrak{g})\\simeq U(\\mathfrak{n}^-)\\otimes U(\\mathfrak{h})\\otimes U(\\mathfrak{n})$）照抄重排",
    notdo="不引入 BGG 互反律、不引入 D-模、不谈局部化；$\\mathfrak{sl}_2$ 的具体计算只按原文给出的做，不额外推广",
    downstream="ch02 需要：$Z(\\mathfrak{g})$ 在 $M_\\lambda$ 上的作用纯量（2.12 的前提）；ch03 需要：1.18 的「有限个 Verma 模之商」；ch04 需要：1.3、1.4 的权分解",
)
C["ch02"] = dict(
    sec="§2 Chevalley 与 Harish-Chandra 同构", pages="p005–p010", paras="2.1–2.17",
    topic="证明 $Z(\\mathfrak{g})\\simeq Fun(\\mathfrak{h}^*)^W$，并引入点作用使同构 $W$-等变",
    asserts=[
        "定理 2.3（Chevalley）：$\\varphi_{cl}:Fun(\\mathfrak{g})\\to Fun(\\mathfrak{h})^W$ 是同构",
        "引理 2.4 / 2.5：$b_{\\lambda,n}$ 张成 $Fun(\\mathfrak{h})^W\\cap Sym^n(\\mathfrak{h}^*)$，且 $a_{\\lambda,n}|_{\\mathfrak{h}}$ 的计算",
        "定理 2.6：$Fun(\\mathfrak{h})^W$ 是 $r=\\dim\\mathfrak{h}$ 个生成元的多项式代数（Chevalley–Shephard–Todd）",
        "定理 2.8：$Fun(G)^G\\to Fun(H)^W$ 是同构（群版本）",
        "引理 2.10 / 2.11：$Z(\\mathfrak{g})$ 的定义与它在 $M_{univ}$ 中的像落在某个子空间",
        "推论 2.12：$a\\in Z(\\mathfrak{g})$ 在 $M_\\lambda$ 上按 $\\lambda(a)$ 纯量作用",
        "定理 2.14（Harish-Chandra）：$\\varphi:Z(\\mathfrak{g})\\xrightarrow{\\sim}Fun(\\mathfrak{h}^*)^W$",
        "引理 2.15：$\\langle\\lambda+\\rho,\\check\\alpha_i\\rangle$ 有关的权变换引理（被 §3 引理 3.13 引用）",
        "引理 2.17：两个正滤过空间之间映射的滤过性判据（§2 末的技术工具）",
    ],
    defs=["中心 $Z(\\mathfrak{g})$（2.9）：与所有 $x\\in\\mathfrak{g}$ 交换的元素",
          "$M_{univ}$：$\\mathfrak{g}$ 在 $U(\\mathfrak{g})$ 上通过左乘/右乘的双模，用来定义 $\\varphi$",
          "点作用（2.13）：$w\\cdot\\lambda=w(\\lambda+\\rho)-\\rho$，与平移作用 $w\\lambda$ 严格区分"],
    notations=["$\\varphi$ 是 Harish-Chandra 同构，$\\varphi_{cl}$ 是 Chevalley 同构，两者不可混写",
               "$w\\cdot\\lambda$ 用中心点，$w\\lambda$ 不用点：全文靠这个区分",
               "$\\varpi$ 是 $\\mathfrak{h}^*\\to\\mathfrak{h}^*\\!/\\!/W$ 的投影（此处只出现，正式用在 §3）"],
    depends="ch01 的 1.3、1.18 与权分解；$M_\\lambda$ 上 $\\mathfrak{h}$ 的纯量作用是 2.12 的关键",
    formulas="2.1–2.3（$\\varphi_{cl}$ 的定义与两个交换图）用 tikz-cd 重排；其余照抄",
    notdo="不证 Chevalley–Shephard–Todd 的一般形式，只按原文用对称多项式的初等生成元；不引入 Springer 对应",
    downstream="ch03 需要 2.14 与 $\\varpi$；ch04 的平移函子直接用 2.13 的点作用；ch09 的扭曲用 2.14 的特征",
)
C["ch03"] = dict(
    sec="§3 范畴 $\\mathcal{O}$ 的进一步性质", pages="p010–p017", paras="3.1–3.22",
    topic="用中心把 $\\mathcal{O}$ 拆成分块，证有限长度，并建立反演对偶",
    asserts=[
        "命题 3.2：$Z(\\mathfrak{g})$ 在 $\\mathcal{O}$ 的每个对象上通过一个有限维商作用",
        "推论 3.3：$\\mathcal{O}=\\bigoplus_\\chi\\mathcal{O}_\\chi$ 的直和分解",
        "引理 3.4：有限群作用在仿射簇上的引理（分块的技术前提）",
        "命题 3.5：$L_\\mu$ 是 $M_\\lambda$ 的子商则 $\\mu\\in W\\cdot\\lambda$",
        "定理 3.6：$\\mathcal{O}$ 的每个对象有有限长度",
        "定义 3.8 / 定理 3.9：支配权的定义，及其与「所对应模有限维」的等价",
        "命题 3.10：支配区与 Singular 区的分块性质（§4 反复引用其 (1)）",
        "命题 3.12：$\\mathcal{O}_\\chi$ 在特定条件下不可分解",
        "引理 3.15 / 定理 3.16：$M\\in\\mathcal{O}\\Rightarrow M^\\vee\\in\\mathcal{O}$",
        "命题 3.17：$L_\\lambda^\\vee\\simeq L_\\lambda$",
        "引理 3.19 / 定理 3.20 / 命题 3.21：对偶 Verma 模的刻画与 $\\mathfrak{n}^+$-模同构",
        "定理 3.22：$Ext^2$ 的消没（供 §4 用）",
    ],
    defs=["分块 $\\mathcal{O}_\\chi$：$Z(\\mathfrak{g})$ 通过 $\\chi$ 作用的子范畴",
          "反演对偶（3.14）：$M^\\vee$ 的构造与它在 $\\mathfrak{g}$-模上的结构",
          "对偶 Verma 模 $M_\\lambda^\\vee$（3.18）：$M_\\lambda$ 的反演对偶"],
    notations=["$\\chi$ 是 $\\mathfrak{h}^*\\!/\\!/W$ 中的点，写作 $\\chi=\\varpi(\\lambda)$",
               "$M^\\vee$ 与线性对偶 $M^*$ 不是一回事：$M^\\vee$ 是「对偶后重新装配 $\\mathfrak{g}$-作用」",
               "3.13 引用的是 §2 的引理 2.15，编号不重排"],
    depends="ch02 的定理 2.14 与点作用；ch01 的 $L_\\lambda$ 唯一性",
    formulas="3.1–3.9 照抄；3.2、3.3 的直和分解要写清楚是「作为 $\\mathfrak{g}$-模」的直和",
    notdo="不讲 Kazhdan–Lusztig 猜想、不讲 Hecke 代数作用；有限长度只按原文的归纳证，不引入最高权范畴的一般理论",
    downstream="ch04 需要：命题 3.10(1)、定理 3.22（$Ext^2$ 消没）、定理 3.16/3.17（对偶）",
)
C["ch04"] = dict(
    sec="§4 $\\mathcal{O}$ 中的投射对象", pages="p017–p025", paras="4.1–4.28",
    topic="证 $\\mathcal{O}$ 有足够多投射、投射对象带标准滤过，并证明 BGG 互反律与平移函子的性质",
    asserts=[
        "定理 4.2：$\\mathcal{O}$ 有足够多投射对象",
        "定义 4.3 / 定理 4.4：投射对象都带标准滤过",
        "引理 4.5 / 4.6：$M_{\\mu,n}$ 与标准滤过的直和项仍带标准滤过",
        "推论 4.7：满射 $M\\to M_\\mu$ 的核仍带标准滤过",
        "命题 4.9：$Ext^i(M_\\lambda,M_\\mu^\\vee)$ 的计算（$i=0$ 时为一维）",
        "命题 4.10 / 引理 4.11：$M\\in\\mathcal{O}$ 的两个等价条件",
        "命题 4.13：$\\mathcal{O}$ 的形式性质（把上述讨论公理化）",
        "定理 4.16（BGG 互反律）：$\\mathrm{mult}(M_\\mu,P_\\lambda)=[L_\\lambda:M_\\mu^\\vee]$",
        "引理 4.17 / 4.18：带标准滤过对象的 $\\mathrm{Hom}$ 计算与 $Ext$ 判据",
        "命题 4.20：$[L_\\mu:M_{w\\cdot\\mu}]$ 在 $w\\in W$ 下的值",
        "定理 4.21 / 4.22：$\\dim M$ 与「好」滤过的选取无关；若干等价条件",
        "引理 4.24 / 4.25：$M_\\lambda\\otimes V$ 的滤过性质",
        "定理 4.26：平移函子 $T_{\\chi_1,V,\\chi_2}$ 的精确性/伴随性",
        "引理 4.27：互为伴随的精确函子之间的引理",
        "命题 4.28：$\\Xi_\\lambda$ 不可分解且 $\\Xi_\\lambda\\simeq P_{w_0\\cdot\\lambda}$",
    ],
    defs=["标准滤过（4.3）：商依次同构于 $M_\\mu$ 的滤过，重数记 $\\mathrm{mult}(M_\\mu,M)$",
          "投射对象 $P_\\lambda$：$M_\\lambda$ 的投射覆盖",
          "平移函子（4.23）：$T_{\\chi_1,V,\\chi_2}=\\mathrm{pr}_{\\chi_2}\\circ(-\\otimes V)\\circ\\mathrm{pr}_{\\chi_1}$"],
    notations=["$\\mathrm{mult}(M_\\mu,M)$ 与 $[M:M_\\mu]$ 在原文混用，统一译为「重数 $\\mathrm{mult}$」并在首现处说明",
               "$\\cdot$ 仍是点作用：$w\\cdot\\mu$ 出现在 4.20、4.28",
               "p018/p023 引用的「命题 3.10」按原编号保留，括注其实际内容"],
    depends="ch03 的 3.10(1)、3.16、3.17、3.22；ch02 的点作用",
    formulas="4.1–4.4 照抄；4.16 的公式在文本层断裂，按 p022 图像重建",
    notdo="不引入 Koszul 对偶、不做 Soergel 双模；BGG 互反律只按原文的两条引理推，不换成「标准滤过 + 对偶」的浓缩证明",
    downstream="ch06 的 5.20 要用「$\\mathcal{O}$ 有足够多投射」；ch09 的定理 9.16 直接是平移函子的等价性",
)
C["ch05"] = dict(
    sec="§5 前半：D-模的基础", pages="p025–p034", paras="5.1–5.11",
    topic="定义 $D(X)$ 与 D-模，建立 $\\varphi_*,\\varphi^*,\\varphi^!$ 与 Kashiwara 定理",
    asserts=[
        "命题 5.2 / 5.3：$D(X)$ 的定义与「由 $\\mathcal{O}_X$ 与 $T_X$ 生成」",
        "命题 5.5：局部化 $D(X_f)=\\mathcal{O}_{X_f}\\otimes_{\\mathcal{O}_X}D(X)$",
        "命题 5.6 之后的 5.6：D-模的定义（左/右模的约定）",
        "引理 5.8：$\\varphi^*$ 与 $\\varphi^!$ 的关系（差一个 $\\omega$ 扭转）",
        "定理 5.9：$\\varphi^!$ 给出右 D-模范畴的等价",
        "引理 5.10：两个 Abel 范畴之间函子的引理（供 5.9 用）",
        "5.11：Kashiwara 定理——奇异簇上的 D-模可视为某光滑簇上的「支集在 $X$ 上」的 D-模",
    ],
    defs=["$D(X)$：$X$ 上微分算子层，$D(X)=\\mathcal{O}_X\\rtimes T_X$（5.1 的写法）",
          "左/右 D-模：右模等价于左模张 $\\omega_X$，原文在此处固定约定",
          "$\\varphi_*,\\varphi^*,\\varphi^!$：前推、拉回、反常拉回（! 拉回）",
          "Kashiwara 定理（5.11）：奇异簇上 D-模范畴 $\\simeq$ 光滑环境里支集落在该簇的 D-模"],
    notations=["$X$ 一律指光滑仿射代数簇（5.1、5.6 各强调一次），非仿射情形到 §6 才放开",
               "$\\omega_X$ 是规范丛，$\\varphi^!$ 与 $\\varphi^*$ 的差别就在它",
               "原文 5.6 编号与 5.6 小节标题重合，注意区分「段落号」与「小节」"],
    depends="ch01–ch04 完全不用；本块从零起，只需交换代数与层论的基础",
    formulas="5.1–5.4 照抄；5.9 的等价陈述要写清定义域与值域",
    notdo="不讲 perverse 层、不讲 Riemann–Hilbert、不做 D-模的六函子形式化；Kashiwara 定理只陈述不证",
    downstream="ch06 直接接 5.12；ch07 的 6.15–6.18 需要 5.20 的伴随表与 5.11 的奇异簇语言",
)
C["ch06"] = dict(
    sec="§5 后半：O-凝聚 D-模、开嵌入、de Rham 复形", pages="p034–p036", paras="5.12–5.20",
    topic="补齐 §5 的技术件：凝聚性、开嵌入的伴随、de Rham 复形与函子总表",
    asserts=[
        "命题 5.13：作为 $\\mathcal{O}_X$-模凝聚的 D-模局部自由",
        "引理 5.15：开嵌入 $j$ 的 $j^*$ 有右伴随",
        "命题 5.16：对 $M\\in D(X)\\text{-mod}$ 有正合三角（开嵌入的局部化序列）",
        "引理 5.18：拟凝聚层上的左 D-模结构 $\\Leftrightarrow$ 平坦联络",
        "5.19：相对 de Rham 复形与直接像 $\\varphi_*$ 的关系",
        "5.20：函子与伴随的总表（$\\varphi_*\\dashv\\varphi^!$ 等），§6–§8 全部依赖它",
    ],
    defs=["$\\mathcal{O}$-凝聚 D-模：作为 $\\mathcal{O}_X$-模凝聚的 D-模（5.12）",
          "de Rham 复形 $dR(M)$：$M\\to\\Omega^1\\otimes M\\to\\cdots$",
          "相对 de Rham 复形：对 $\\varphi:Y\\to X$ 的版本（5.19）"],
    notations=["本块**不写 `\\section`**：它是 §5 的后半，接着 ch05 排",
               "5.13 说「局部自由」，5.12 说「凝聚」，两者不可互换",
               "5.20 的总表要逐行核对箭头方向，这是全篇最容易排错的地方"],
    depends="ch05 的 5.1–5.11 全部（尤其 5.11 与 5.9）",
    formulas="5.5 之后无新编号公式；5.20 的表用 tabular 重排，不裁图",
    notdo="不引入导出范畴的抽象语言，只按原文的「复形」层级写；不讨论 $\\mathcal{O}$-凝聚的判别准则",
    downstream="ch07 的 6.3、6.15、6.18 需要 5.20 的伴随关系；ch08 的 8.6 需要 5.13",
)
C["ch07"] = dict(
    sec="§6 局部化理论", pages="p037–p044", paras="6.1–6.24",
    topic="证明 Beilinson–Bernstein 局部化定理的 (1)–(4)，并陈述 Kostant 定理",
    asserts=[
        "引理 6.2：$G$-等变拟凝聚层与「带 $\\mathfrak{g}$-作用 + 相容性」的等价",
        "命题 6.3：$G$-等变拟凝聚层范畴的刻画",
        "引理 6.5 / 命题 6.6：$D(X)$ 作为 $X\\times X$ 上的拟凝聚层是 $G$-等变的",
        "引理 6.7 / 6.8：仿射开子集与 $\\xi\\in\\mathfrak{g}$ 的作用公式",
        "命题 6.10：$a_l,a_r:U(\\mathfrak{g})\\to\\Gamma(G,D(G))$ 是同构（左/右不变微分算子）",
        "推论 6.11 / 6.12 / 6.13：两个同构的推论；$Z(\\mathfrak{g})$ 在 $a_l,a_r$ 下的像相同",
        "引理 6.14：$\\xi,u,f$ 的作用交换公式",
        "引理 6.16：$\\mathrm{Hom}_{\\mathfrak{g}}(M,\\Gamma(X,\\mathcal{F}))\\simeq\\mathrm{Hom}_{D(X)}(\\mathcal{F}\\otimes M,\\mathcal{F})$ 型同构",
        "定理 6.18（局部化定理）：(1) $\\Gamma$ 右导出精确；(2) $\\Gamma$ 与 $L$ 互逆；(3) 在分块上等价；(4) 与中心特征的关系",
        "命题 6.21：$M\\in\\mathfrak{g}\\text{-mod}$ 时 $\\Gamma$ 的纤维的显式计算",
        "引理 6.23：光滑（不必仿射）簇上的技术引理",
        "定理 6.24（Kostant）：$\\Gamma$ 与 $L$ 互逆的定量版本",
    ],
    defs=["局部化函子 $\\Gamma(\\mathcal{F})=\\mathcal{F}(X)$ 带 $\\mathfrak{g}$-作用（6.15）",
          "$a_l,a_r$：$U(\\mathfrak{g})$ 嵌入 $\\Gamma(G,D(G))$ 的左右两个同态（6.9）",
          "$G$-等变 D-模（6.1 之后的设定）：$\\mathfrak{g}$-作用与 $\\mathcal{O}_X$-结构相容"],
    notations=["定理 6.18 是一个定理带四条断言，**不拆成四条定理**",
               "$X$ 在 6.17 之后专指旗簇 $G/B$，之前的 $X$ 是任意光滑簇",
               "6.19 的「modulo (2) and (3)」是推理顺序，不是条件假设"],
    depends="ch06 的 5.20 总表与 5.13；ch05 的 5.11；ch04 的「足够多投射」用于 (3)",
    formulas="6.1–6.5 照抄；6.18 的四条断言用 enumerate；6.10 的交换图用 tikz-cd",
    notdo="不证 (1) 的完整导出范畴版本（原文只给仿射情形的论证）；不引入 D-模的六函子形式化；Kostant 定理此处只陈述，证明推到 §7",
    downstream="ch08 补 (3) 的精确性与忠实性；ch09 的定理 9.8 是 6.18 的扭曲版本；ch10 的 10.3 是 6.18 的逆命题",
)
C["ch08"] = dict(
    sec="§7 Kostant 定理的两个证明；§8 等变 D-模", pages="p044–p052", paras="7.1–7.19、8.1–8.8",
    topic="证 Kostant 定理（两个证明），并补 6.18(3) 的精确性与忠实性",
    asserts=[
        "命题 7.2 / 推论 7.3：$\\varphi_{cl}:\\mathfrak{g}\\to\\mathfrak{h}/\\!/W$ 平坦",
        "推论 7.4：$U(\\mathfrak{g})$ 作为 $Z(\\mathfrak{g})$-模平坦",
        "引理 7.6：Grothendieck 变更的方块交换图",
        "命题 7.8 / 推论 7.9：$\\varphi_{cl}:\\mathfrak{g}_{reg}\\to\\mathfrak{h}_{reg}/W$ 光滑",
        "定理 7.11：幂零锥 $\\mathcal{N}$ 由有限条 $G$-轨道组成",
        "定理 7.13 / 7.15：$\\Gamma$ 与 $L$ 互逆的等价的定量版本",
        "命题 7.18 / 引理 7.19：$G$ 在 $\\mathfrak{g}$ 上的轨道，$\\dim St=2\\dim(G/B)$",
        "引理 8.2：$\\xi\\mapsto a^\\flat(\\xi)$ 是 Lie 代数同态",
        "引理 8.5：principal bundle 情形下的 D-模引理",
        "8.6：定理 6.18(3) 中精确性陈述的证明",
        "引理 8.8：用 Lie 代数上同调证忠实性",
    ],
    defs=["正则元素 $\\mathfrak{g}_{reg}$：$\\dim\\mathfrak{g}^x=\\mathrm{rank}$ 的点所成开集（7.7）",
          "Grothendieck 变更（7.5）：$\\mathfrak{g}_{reg}\\to\\mathfrak{h}_{reg}/W$ 的有限平坦变更",
          "等变 D-模（8.1）：$G$ 在 $X$ 上作用时带相容 $\\mathfrak{g}$-作用的 D-模",
          "$a^\\flat$（8.1 之后）：等变情形下单参数子群给出的作用"],
    notations=["本块有**两个 `\\section`**：§7 与 §8，段落号各自从 1 起编（7.1、8.1）",
               "$\\mathfrak{g}_{reg}$ 与 $\\mathfrak{g}^{reg}$ 在原文混用，统一为下标"],
    depends="ch07 的 6.18、6.24；ch06 的 5.13、5.20",
    formulas="7.1–7.2、8.1 照抄；7.6 与 7.8 的方块图用 tikz-cd",
    notdo="不证 Chevalley–Shephard–Todd；不引入 Slodowy 切片；8.6–8.7 的证明按原文的两条路线写，不合并",
    downstream="ch09 需要 8.6 的精确性结论与 8.3 的 principal bundle 设定（9.1 会引用「命题 8.4」——原文引号失准，见疑点清单 16）",
)
C["ch09"] = dict(
    sec="§9 扭曲 D-模", pages="p052–p058", paras="9.1–9.17",
    topic="把局部化定理推广到扭曲 D-模，并推出平移函子是等价、Borel–Weil–Bott",
    asserts=[
        "引理 9.2：$\\lambda$ 为整权时的基本引理",
        "9.4：整扭曲情形的设定",
        "命题 9.5：$\\mathcal{O}_X$-模 $L_\\lambda$ 自然带 $D(X)_\\lambda$-模结构",
        "定理 9.8（扭曲局部化）：$D(X)_\\lambda\\text{-mod}$ 与 $\\mathcal{O}_\\chi$ 的等价",
        "命题 9.11：$\\Gamma$ 的纤维在扭曲情形的计算",
        "命题 9.13：定理 9.8 的两条技术断言",
        "定理 9.16：平移函子 $T_\\mu$ 是等价",
        "定理 9.17（BBW）：$\\lambda$ 支配时 $H^i(X,L_\\lambda)=0\\ (i>0)$ 且 $\\Gamma(X,L_\\lambda)$ 为不可约对象",
    ],
    defs=["扭曲 D-模 $D(X)_\\lambda$：由中心特征/权 $\\lambda$ 决定的 $\\mathcal{O}_X$-代数扭曲（9.1–9.3）",
          "整扭曲（9.4）：$\\lambda$ 为整权的情形，此时 $L_\\lambda$ 是线丛",
          "$L_\\lambda$：与 $\\lambda$ 相伴的 $\\mathcal{O}_X$-模（线丛或挠层）"],
    notations=["$D(X)_\\lambda$ 的下标 $\\lambda$ 是权，不是分块指标",
               "9.1 引用的「命题 8.4」在原文中不存在，照译原编号并加译注",
               "$\\lambda$ 与 $\\chi=\\varpi(\\lambda)$ 的关系同 §3"],
    depends="ch07 的 6.18；ch08 的 8.6；ch04 的平移函子 4.23–4.26",
    formulas="9.1–9.4 照抄；9.8、9.16、9.17 是本节三个承重陈述，编号必须准确",
    notdo="不引入 Beilinson–Drinfeld 的 chiral 语言；不讨论非整扭曲的一般情形（原文只给整权）",
    downstream="ch10 的 10.1 直接用 9.8 的扭曲局部化；10.3 是 6.18 的逆",
)
C["ch10"] = dict(
    sec="§10 (对偶) Verma 模的识别", pages="p058–p061", paras="10.1–10.9",
    topic="在几何侧识别 $M_\\lambda$ 与 $M_\\lambda^\\vee$：局部化函子在哪些 D-模上取值",
    asserts=[
        "引理 10.2：$\\mathfrak{h}$ 在 $\\mathcal{O}'$ 的对象上的作用",
        "命题 10.3：$\\mathcal{F}\\in D(X)\\text{-mod}$ 时 $\\Gamma(X,\\mathcal{F})$ 属 $\\mathcal{O}'$",
        "10.4–10.5：命题 10.3 的证明，及 $w\\in W$ 时 $X_w$ 的定义",
        "定理 10.6：$\\Gamma$ 的像与 $M_\\lambda$/$M_\\lambda^\\vee$ 的对应",
        "引理 10.7 / 10.8：$ch$ 映射的构造与单射性",
        "命题 10.9：最终的识别结论",
    ],
    defs=["$\\mathcal{O}'$：$\\mathcal{O}$ 中 $\\lambda+\\rho$ 支配的那一块（10.1–10.2）",
          "$X_w$：旗簇上的 Schubert 型子簇（10.5），与 $w\\in W$ 对应",
          "$ch$：特征映射（10.7 前后），用于证单射"],
    notations=["$\\mathcal{O}'$ 带撇，不与 $\\mathcal{O}$ 混用",
               "本块是全文最后一节，段落号 10.1–10.9，其中 10.4、10.5 是证明段而非陈述"],
    depends="ch09 的 9.8；ch07 的 6.18；ch04 的对偶 Verma 模",
    formulas="10.1 照抄；10.6 的陈述在文本层被拆开，按 p059 图像重建",
    notdo="不做 §11（原文到此结束）；不补写总结或展望",
    downstream="无（全文结束）；资料卡 01-结果清单 从这里取最后两条结论",
)

cdir = os.path.join(work, "contracts")
os.makedirs(cdir, exist_ok=True)
for c in chunks:
    d = C[c["id"]]
    L = []
    L.append(f"# 译前契约 {c['id']}（p{c['from']:03d}–p{c['to']:03d}）")
    L.append("")
    L.append(f"> {d['sec']}；段落号 {d['paras']}；约 {c['tokens']:,} tok。")
    L.append("> 规则：不允许「见原文」；本卡冻结本块的接口，动笔前只审这张卡。")
    L.append("")
    L.append(f"- 块范围: p{c['from']:03d}–p{c['to']:03d}（约 {c['tokens']:,} tok）")
    L.append(f"- 一句话主题: {d['topic']}")
    L.append("- 本块断言清单（可独立检查的结论，一条一行）:")
    for a in d["asserts"]:
        L.append(f"  - {a}")
    L.append("- 关键定义（本块首次出现的概念；已同步进 work/definitions.tsv）:")
    for x in d["defs"]:
        L.append(f"  - {x}")
    L.append("- 记号约定（易混、易漏，尤其是原文默认省略的）:")
    for x in d["notations"]:
        L.append(f"  - {x}")
    L.append("- 前提与依赖（上一块给了什么、本块必须接受的假设）:")
    L.append(f"  - {d['depends']}")
    L.append("- 公式与图清单（编号 → 处理方式：重排/照抄/裁图）:")
    L.append(f"  - {d['formulas']}")
    L.append("- 明确不做的（本块不展开、不引入的概念——防路线漂移）:")
    L.append(f"  - {d['notdo']}")
    L.append("- 下游接口（下一块需要本块产出什么）:")
    L.append(f"  - {d['downstream']}")
    L.append("- 状态: 已审")
    L.append("- 审阅: lead 2026-11-30（通读笔记 + 逐页骨架核对后签署）")
    open(os.path.join(cdir, f"{c['id']}.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

print("chunks:", len(chunks), "contracts:", len(os.listdir(cdir)))

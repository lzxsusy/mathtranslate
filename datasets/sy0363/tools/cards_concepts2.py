# -*- coding: utf-8 -*-
"""sy0363 概念卡数据（二）：NHC、吹胀链、可收缩判据、装饰。"""

from cards_concepts import BOOK, PAGE_NOTE, ROOT, CK, src

CARDS = []

# --------------------------------------------------------------------------- 5
CARDS.append({
    "id": "sy0363/concept/non-higgsable-cluster",
    "type": "concept",
    "track": "§2",
    "title": "不可希格斯化簇（NHC）",
    "aliases": ["non-Higgsable cluster", "NHC", "maximally Higgsed phase"],
    "summary": "NHC 是最大希格斯化后仍不能被希格斯掉的规范代数所支撑的曲线构型，由刚性 −n 曲线经 −1 曲线粘成树。",
    "question": "什么曲线构型在最大希格斯相下仍强制携带规范代数，能携带哪些代数？",
    "definition": {
        "text": "在最大希格斯化相（激活所有可能的超多重态真空期望值）中，仍不能被希格斯掉的规范代数所支撑的曲线构型，称为不可希格斯化簇（non-Higgsable cluster，NHC）。此时非阿贝尔规范对称性只能由刚性曲线支撑：曲线是 $\\mathbb{P}^{1}$，自交数为 $-n<0$，局部几何为 $\\mathcal{O}(-n)\\to\\mathbb{P}^{1}$；这些簇只与自交数为 $-1$ 的曲线相交。单曲线 NHC 的规范代数完全由 $n$ 决定；多曲线 NHC 只有 $3,2$、$3,2,2$、$2,3,2$ 三种。",
        "notation": "$n$：曲线自交数的绝对值（构型串中的数字）；$\\mathfrak{g}_{\\Sigma}$：曲线 $\\Sigma$ 上的规范代数；$\\mathfrak{h}_{0}$：$3,2,2$ 中不承载代数的中间曲线的 Kodaira 型 $(\\operatorname{ord}f,\\operatorname{ord}g)=(1,1)$。",
    },
    "key_points": [
        "单曲线表 (2.3)：$n=3,4,5,6,7,8,12$ 分别给 $\\mathfrak{su}(3),\\mathfrak{so}(8),\\mathfrak{f}_{4},\\mathfrak{e}_{6},\\mathfrak{e}_{7},\\mathfrak{e}_{7},\\mathfrak{e}_{8}$；$n=1,2$ 没有规范对称性（p.6）。",
        "多曲线表 (2.5) 只有 $3,2$（$\\mathfrak{g}_{2}\\oplus\\mathfrak{su}(2)$）、$3,2,2$（$\\mathfrak{g}_{2}\\oplus\\mathfrak{sp}(1)$）、$2,3,2$（$\\mathfrak{su}(2)\\oplus\\mathfrak{so}(7)\\oplus\\mathfrak{su}(2)$）三种（p.7）。",
        "$n=9,10,11$ 仍是 $\\mathfrak{e}_{8}$，但带小瞬子：$g_{3}(z^{\\prime})$ 的零点标出瞬子位置，吹胀这些零点得到一条 $-12$ 曲线加 $12-n$ 条 $-1$ 曲线（p.6）。",
        "用 $-1$ 曲线粘两个 NHC 时要求 $\\mathfrak{g}_{(1)}\\oplus\\mathfrak{g}_{(2)}\\subset\\mathfrak{e}_{8}$；例如 $-6$ 曲线可接带 $\\mathfrak{su}(3)$ 的 $-3$，但不能接带 $\\mathfrak{g}_{2}$ 的 $-3$（p.7）。",
        "$3,2,2$ 中间的 $-2$ 曲线也承载规范代数 $\\mathfrak{sp}(1)$，因此“自交数 $-2$ 的曲线一定没有规范代数”是错的（p.7）。",
    ],
    "formulas": [
        r"n=3,4,5,6,7,8,12\ \longmapsto\ \mathfrak{su}(3),\mathfrak{so}(8),\mathfrak{f}_{4},\mathfrak{e}_{6},\mathfrak{e}_{7},\mathfrak{e}_{7},\mathfrak{e}_{8}",
        r"y^{2}=x^{3}+g_{3}(z^{\prime})z^{5}",
        r"\mathfrak{g}_{(1)}\oplus\mathfrak{g}_{(2)}\subset\mathfrak{e}_{8}",
    ],
    "pitfalls": [
        "“不可希格斯化”指不能通过希格斯机制消去，不是“非希格斯”；该项目前尚无外部中译依据（BRIEF §4 只列英文），Lead 冻结前按《工程文件/术语表.md》用“不可希格斯化簇”（疑点清单 C1/F9）。",
        "不要以为只有 $n\\ge3$ 的曲线才有规范代数：$3,2,2$ 中间的 $-2$ 曲线带 $\\mathfrak{sp}(1)$，它之所以带代数，是因为邻线已有奇异纤维并把奇异性施加过来（p.7）。",
        "$n=7$ 与 $n=8$ 都给 $\\mathfrak{e}_{7}$，但 $n=7$ 还带半个 $\\mathbf{56}$；只记“都給 e7”会丢掉这条区别（(2.3)，p.6）。",
    ],
    "related": [
        "sy0363/concept/gluing-condition",
        "sy0363/concept/blowup-chain",
        "sy0363/concept/e-string",
    ],
    "sources": [
        src("§2 来自 F-理论的 6D 理论（NHC 定义）", [5], [6],
            "Such configurations of curves can be decomposed into a set of “non-Higgsable clusters” which only intersect curves with self-intersection −1.",
            ROOT + "/源码/sections/chunk_02.tex:25-25"),
        src("§2（单曲线表与消失阶）", [6], [7],
            "When n > 2, there is a gauge symmetry, and the minimal order of vanishing of f, g and ∆ along Σ is dictated by n.",
            ROOT + "/源码/sections/chunk_02.tex:31-40"),
        src("§2（多曲线表与 sp(1)）", [7], [8],
            "We label the symmetry algebra for the middle −2 curve as sp(1) rather than su(2) because it arises in a different way in F-theory.",
            ROOT + "/源码/sections/chunk_02.tex:49-59"),
    ],
    "rights": "rewritten",
    "status": "dev",
    "verification": {
        "status": "source-verified",
        "checked_on": CK,
        "checks": [
            {"entry": "底本 PDF p.6（印刷 p.5）NHC 定义", "asserts": "分解为 NHC、只与 −1 曲线相交；最大希格斯相定义。", "verdict": "supports"},
            {"entry": "底本 PDF p.7（印刷 p.6）表 (2.3)", "asserts": "$n=3,4,5,6,7,8,12$ 的代数与超多重态内容。", "verdict": "supports"},
            {"entry": "底本 PDF p.8（印刷 p.7）表 (2.5)", "asserts": "三种多曲线簇与 sp(1) 的说明。", "verdict": "supports"},
        ],
    },
    "provenance_note": "据底本 §2 重写；表 (2.3)(2.5) 逐行对照 PDF p.7–8，中文定名状态见《工程文件/术语表.md》。",
})

# --------------------------------------------------------------------------- 6
CARDS.append({
    "id": "sy0363/concept/blowup-chain",
    "type": "concept",
    "track": "§4",
    "title": "吹胀链、吹落与端点",
    "aliases": ["blow-up", "blow-down", "blowup chain", "endpoint"],
    "summary": "在底上吹胀交点每次让相邻曲线自交数各加一并插入 −1 曲线；反复吹落 −1 曲线得到端点。",
    "question": "吹胀与吹落怎样改变曲线构型的自交数，为什么吹胀次数有 12 的上限？",
    "definition": {
        "text": "对曲线构型 $\\mathcal{C}=x_{1}\\cdots x_{r}$（数字为自交数取负）吹胀两条曲线 $\\Sigma_{i},\\Sigma_{i+1}$ 的交点：两者自交数各加一，中间插入一条新的 $-1$ 曲线；吹胀 $j$ 次后 $x^{(j)}=x+j$（式 (4.8)），并要求 $x^{(j)}\\le 12$。反方向是吹落一条 $-1$ 曲线 $E$：删去 $E$，与它相交的曲线自交数 $n\\to n-1$，曲线类 $[\\Sigma]\\to[\\Sigma]+[E]$（式 (4.1)(4.2)）。反复吹落所有 $-1$ 曲线直到构型不含 $-1$，所得构型称为端点 $\\mathcal{C}_{\\text{end}}$，对应底 $B_{\\text{end}}$。",
        "notation": "$x$ 与 $x^{(j)}$：自交数的绝对值与吹胀 $j$ 次后的值；$E$：被吹落的 $-1$ 曲线；上标 $(j)$ 是次数，不是幂。",
    },
    "key_points": [
        "上标 $(j)$ 是吹胀次数，不是幂：$x^{(j)}=x+j$（式 (4.8)；疑点清单 A13）。",
        "天花板 $12$ 来自 Zariski 分解：$-n$ 曲线的系数 $\\alpha_{n}=(n-2)/n$，当 $n>12$ 时 $\\alpha_{n}>5/6$，无论再怎样吹胀都得不到非奇异 F-理论模型；$n=12$ 是饱和值（附录 B，p.37–39）。",
        "§6 还有第二种吹胀：在曲线的光滑点（非交点）吹，$x\\to x+1$ 并长出一条 $-1$ 挂在侧面，例如 $414\\to4151$（p.30–31）。",
        "端点例子包括底 $B=\\mathbb{C}^{2}$ 与 NHC 本身；极小消解从端点反向吹胀，是唯一的（p.13–14）。",
    ],
    "formulas": [
        r"x^{(j)}=x+j",
        r"[\Sigma]\to[\Sigma]+[E],\qquad [\Sigma_{\text{new}}]^{2}=-(n-1)",
        r"\alpha_{n}=\frac{n-2}{n},\qquad \alpha_{n}>\frac{5}{6}\iff n>12",
    ],
    "pitfalls": [
        "吹落 $\\ne$ 同时收缩：吹落是逐条删去 $-1$ 曲线，同时收缩（contract）是把整族曲线一次缩到一点，判据是邻接矩阵正定（附录 B，疑点 C2）。",
        "原文 (3.13) 把 $1221\\to121\\to11$ 压成 $1221\\to11$ 一步，缺少 $121$；按规则逐步做应补出这一步（疑点清单 E4）。",
        "$(12)$ 是单条自交数 $-12$ 的曲线，不是两条曲线 $1,2$；$314$、$414$ 同理是链而非整数（表 1 题注；疑点 A2）。",
    ],
    "related": [
        "sy0363/concept/contraction-criterion",
        "sy0363/concept/c2-orbifold-classification",
        "sy0363/deriv/blowdown-13131",
    ],
    "sources": [
        src("§4 极小模型的分类，(4.1)(4.2)", [12], [13],
            "When we do this, the self-intersection of the remaining curves intersecting each such −1 curve will also shift.",
            ROOT + "/源码/sections/chunk_04.tex:71-79"),
        src("§4，(4.8) 与吹胀上界", [14], [15],
            "Each such blowup shifts the self-intersection of the original curve, so after j blowups, the self-intersection will be −x(j) where:",
            ROOT + "/源码/sections/chunk_04.tex:123-128"),
        src("§4 端点定义", [13], [14],
            "We shall refer to this as the “endpoint” of a configuration of curves, C →... →Cend, and the corresponding base as Bend.",
            ROOT + "/源码/sections/chunk_04.tex:81-81"),
    ],
    "rights": "rewritten",
    "status": "dev",
    "verification": {
        "status": "source-verified",
        "checked_on": CK,
        "checks": [
            {"entry": "底本 PDF p.13–14（印刷 p.12–13）式 (4.1)(4.2)", "asserts": "[Σ]→[Σ]+[E]，自交数变为 −(n−1)。", "verdict": "supports"},
            {"entry": "底本 PDF p.15（印刷 p.14）式 (4.8)", "asserts": "x(j)=x+j 且 x(j)≤12。", "verdict": "supports"},
            {"entry": "底本 PDF p.39–40（印刷 p.38–39）附录 B", "asserts": "Zariski 系数 αn=(n−2)/n>5/6 ⇔ n>12。", "verdict": "supports"},
        ],
    },
    "provenance_note": "据底本 §4 与附录 B 重写；(4.1)(4.2)(4.8) 对照 PDF p.13–15，12 上限的算术取附录 B。",
})

# --------------------------------------------------------------------------- 7
CARDS.append({
    "id": "sy0363/concept/contraction-criterion",
    "type": "concept",
    "track": "§3",
    "title": "邻接矩阵正定与同时收缩",
    "aliases": ["adjacency matrix", "positive definite", "simultaneous contraction"],
    "summary": "一组负自交曲线能同时缩到一点，当且仅当邻接矩阵 A_ij=−(Σi·Σj) 正定（Mumford–Grauert–Artin）。",
    "question": "怎样判断一个曲线构型能否同时收缩成一个六维 SCFT 的奇异点？",
    "definition": {
        "text": "设 $\\Sigma_{1},\\dots,\\Sigma_{r}$ 是复曲面 $B$ 上的紧复曲线。定义邻接矩阵 $A_{ij}=-(\\Sigma_{i}\\cap\\Sigma_{j})$，其中交数按交点重数计。Mumford 证明：若这些曲线能收缩到一点（光滑或奇异），则 $-(\"相交矩阵\")$ 正定；Grauert 证明反之：$A$ 正定则可收缩到解析奇点；Artin 补充 rationality 条件。因此在本文中，“能同时收缩”与“$A$ 正定”是同一件事，这也是 §4 全部排除论证的判据。",
        "notation": "$\\Sigma_{i}$：紧复曲线；$(\\Sigma_{i}\\cap\\Sigma_{j})$：交数；$A$：邻接矩阵；$\\alpha_{n}=(n-2)/n$：$-n$ 曲线在 Zariski 分解中的系数。",
    },
    "key_points": [
        "式 (3.1) 与附录 B 的 (B.1) 是同一个矩阵，只是分别用 $\\cap$ 与 $\\cdot$ 写交数（p.8 脚注；疑点清单 A7）。",
        "反例：两条 $-1$ 曲线相交时 $A=\\begin{pmatrix}1&-1\\\\-1&1\\end{pmatrix}$，行列式为 0，不正定，故不能同时收缩（p.8）。",
        "$A$ 正定蕴涵构型无闭环、成树、正常交叉、曲线都是有理曲线；反之，环或三线共点都会让 $f,g$ 沿曲线消失阶过高（附录 B，p.39）。",
        "若 $-K_{B}$ 的 Zariski 分解负部有系数 $>5/6$，则不存在非奇异 F-理论模型；对 $-n$ 曲线这等价于 $n>12$（p.37–39）。",
    ],
    "formulas": [
        r"A_{ij}=-(\Sigma_{i}\cap\Sigma_{j}),\qquad A\ \text{正定}",
        r"\alpha_{n}=\frac{n-2}{n},\qquad \alpha_{n}>\frac{5}{6}\iff n>12",
    ],
    "pitfalls": [
        "$A$ 的定义带负号：相交矩阵负定才等价于 $A$ 正定；把 $A$ 当成相交矩阵会得到相反的判据（p.8、p.37）。",
        "“正定”是整族曲线能否同时收缩的判据，不是单条曲线能否吹落的判据；单条 $-1$ 曲线总可以吹落，哪怕整族不能同时收缩（p.12–13）。",
        "ADE 的 $-2$ 链本身正定，但仿射 D 型图不正定，因此不能作为端点；这是 §4.3 排除两个三价顶点的最后一步（p.22）。",
    ],
    "related": [
        "sy0363/concept/blowup-chain",
        "sy0363/concept/non-higgsable-cluster",
        "sy0363/deriv/blowdown-13131",
    ],
    "sources": [
        src("§3 6D SCFT 的构造单元，(3.1)", [8], [9],
            "Introducing the adjacency matrix: Aij = −(Σi ∩Σj), this requires Aij to be positive definite, i.e., all eigenvalues must be positive [31–33].",
            ROOT + "/源码/sections/chunk_03.tex:14-16"),
        src("附录 B 可收缩曲线构型的约束，(B.1)", [37], [38],
            "Mumford [31] showed that if those curves can contract to a point (smooth or singular), then the negative of the intersection matrix Aij = −(Σi · Σj) is positive definite.",
            ROOT + "/源码/sections/chunk_11.tex:27-41"),
    ],
    "rights": "rewritten",
    "status": "dev",
    "verification": {
        "status": "source-verified",
        "checked_on": CK,
        "checks": [
            {"entry": "底本 PDF p.9（印刷 p.8）式 (3.1)", "asserts": "A 正定 ⇔ 可同时收缩；两条 −1 相交为反例。", "verdict": "supports"},
            {"entry": "底本 PDF p.38（印刷 p.37）式 (B.1)", "asserts": "Mumford 的必要性、Grauert 的充分性、Artin 的 rationality 条件。", "verdict": "supports"},
            {"entry": "底本 PDF p.40（印刷 p.39）", "asserts": "环、三线共点被排除；树、正常交叉、有理曲线。", "verdict": "supports"},
        ],
    },
    "provenance_note": "据底本 §3 与附录 B 重写；(3.1)(B.1) 对照 PDF p.9、p.38，正定判据与 12 上限的关系取附录 B。",
})

# --------------------------------------------------------------------------- 8
CARDS.append({
    "id": "sy0363/concept/decoration-tuning",
    "type": "concept",
    "track": "§6",
    "title": "装饰（decoration）与调节（tuning）",
    "aliases": ["decoration", "tuning", "decorated curve", "non-minimal gauge algebra"],
    "summary": "在极小模型上把某条曲线的 Kodaira–Tate 纤维调得更奇异，等于用更高阶规范代数装饰该曲线，得到非极小理论。",
    "question": "怎样从极小 6D SCFT 系统生成非极小理论，装饰与额外吹胀各自对应什么？",
    "definition": {
        "text": "给定端点构型，可以在某条曲线上提高 $f$、$g$、$\\Delta$ 的消失阶，使 Kodaira–Tate 纤维更奇异；这称为用规范代数装饰（decorate）该曲线，相应的纤维型称为被调节（tuned）过的。例如 A 型 $(2,0)$ 的 $2\\cdots2$ 构型可以保持不装饰，也可以每条曲线都装 $\\mathfrak{su}(m)$（式 (6.1)）。超过极小奇异型后，粘合条件不再是被 $-1$ 曲线分开的两个代数之和嵌入 $\\mathfrak{e}_{8}$，而是嵌入某个父代数（如 $\\mathfrak{so}(m)\\oplus\\mathfrak{so}(n)\\subset\\mathfrak{so}(m+n)$）。",
        "notation": "$\\mathcal{C}_{\\text{generic}}$：未装饰构型；$\\mathcal{C}_{\\text{tuned}}$：调节后的构型；$\\mathfrak{su}(m)$：装饰用的规范代数；$\\operatorname{ord}_{\\Sigma}(f,g,\\Delta)$：消失阶。",
    },
    "key_points": [
        "原文自陈 “by abuse of notation”：装饰时并没有真的“有”那个代数，只是用它若消解会给出的规范对称性来标号（p.30；疑点清单 B10）。",
        "两条加料途径是额外吹胀（物理上多带 E-弦理论）与装饰（更奇异纤维），二者通常相互关联（p.29–30）。",
        "超过极小奇异型后还需要额外的相容条件；作者明说完整条件“值得将来完整给出”（p.30）。",
        "T-brane 数据属于希格斯分支：它引入质量标度与七膜通量，但不改变 IR 不动点的规范代数（p.29 脚注）。",
    ],
    "formulas": [
        r"\mathcal{C}_{\text{generic}}=\underbrace{2\cdots2}_{N}\quad\text{vs}\quad \mathcal{C}_{\text{tuned}}=\underbrace{\mathfrak{su}(m)\cdots\mathfrak{su}(m)}_{N}",
        r"\mathfrak{so}(m)\oplus\mathfrak{so}(n)\subset\mathfrak{so}(m+n)",
    ],
    "pitfalls": [
        "“装饰”不是文风上的修饰：它指提高消失阶、换更奇异的 Kodaira–Tate 纤维（p.30；疑点清单 C4）。",
        "不能在任何情形都套 $\\mathfrak{e}_{8}$ 粘合条件：它只对最大希格斯相（极小奇异型）成立，超过后要换成父代数条件（p.30）。",
        "把 tuning 译成“微调”会与 fine-tuning 混淆；本项目统一用“调节/调节过的”（《工程文件/术语表.md》）。",
    ],
    "related": [
        "sy0363/concept/non-higgsable-cluster",
        "sy0363/concept/gluing-condition",
        "sy0363/concept/tensor-higgs-branch",
    ],
    "sources": [
        src("§6 对极小模型的补充", [29], [30],
            "Now, it is sometimes possible to make the Kodaira-Tate fiber more singular on a given curve, i.e., by increasing the order of vanishing of f, g and ∆ over a given curve.",
            ROOT + "/源码/sections/chunk_08.tex:97-108"),
        src("§6 式 (6.1) 与粘合条件的升级", [30], [31],
            "Note that if the Kodaira-Tate fiber is more singular than the generic model with a given base, then the gluing condition will not involve a product algebra inside of e8. Rather, it will involve a product contained in a parent simple gauge algebra.",
            ROOT + "/源码/sections/chunk_09.tex:1-42"),
    ],
    "rights": "rewritten",
    "status": "dev",
    "verification": {
        "status": "source-verified",
        "checked_on": CK,
        "checks": [
            {"entry": "底本 PDF p.31（印刷 p.30）式 (6.1)", "asserts": "C_generic 与 C_tuned 的对比；by abuse of notation。", "verdict": "supports"},
            {"entry": "底本 PDF p.31（印刷 p.30）", "asserts": "超过极小奇异型后粘合条件改为父代数条件。", "verdict": "supports"},
            {"entry": "底本 PDF p.30（印刷 p.29）脚注", "asserts": "T-brane 数据 = 移到希格斯分支，不改 IR 不动点。", "verdict": "supports"},
        ],
    },
    "provenance_note": "据底本 §6 重写；(6.1) 与父代数段落对照 PDF p.31，术语“装饰/调节”从《工程文件/术语表.md》。",
})

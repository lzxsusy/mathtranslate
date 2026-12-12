# -*- coding: utf-8 -*-
"""sy0363 概念卡数据（三）：张量/希格斯分支、粘合条件、完备性猜想、吹落复算。"""

from cards_concepts import BOOK, PAGE_NOTE, ROOT, CK, src

CARDS = []

# --------------------------------------------------------------------------- 9
CARDS.append({
    "id": "sy0363/concept/tensor-higgs-branch",
    "type": "concept",
    "track": "§4",
    "title": "张量分支、希格斯分支与本文的“库仑分支”",
    "aliases": ["tensor branch", "Higgs branch", "Coulomb branch", "maximally Higgsed"],
    "summary": "六维 (1,0) 理论有张量分支与希格斯分支；本文的“库仑分支”即后来文献的张量分支，“最大希格斯化”是希格斯分支的 generic point。",
    "question": "本文的“库仑分支”“最大希格斯化”与今天所说的张量/希格斯分支是什么关系？",
    "definition": {
        "text": "六维 $(1,0)$ 超共形场论的模空间有两类分支：张量分支的标量来自张量多重态，几何上是底上紧曲线的体积（Kähler 形变）；希格斯分支的标量来自超多重态，几何上是复结构形变。本文没有使用 “tensor branch” 一词：它用 “Coulomb branch” 指底中所有消解都完成之后的相（即后来文献的张量分支），用 “maximally Higgsed” 指所有超多重态 VEV 都打开、规范代数最小的相（希格斯分支的 generic point）。",
        "notation": "$\\mathcal{C}_{\\text{sing}}$：吹落后的奇异构型；$N$：底 $B_{N}$ 上紧曲线的条数，每条曲线贡献一个张量多重态；与 §5 作为族参数的 $N$ 不是同一个量。",
    },
    "key_points": [
        "全文 “tensor branch” 出现 0 次；“Coulomb branch” 出现 3 次，其中 1 处实质使用（p.12），另 2 处在同一脚注（p.8）讨论五维紧化；其余语境一律说库仑分支（PDF 全文 grep）。",
        "本文的库仑分支句子是：“在底中所有消解都完成之后，我们到达了某个 6D SCFT 的库仑分支”（p.12）。",
        "在吹胀后的相中，底 $B_{N}$ 有 $N$ 个张量多重态，规范多重态由各曲线上的 Kodaira–Tate 奇异型决定（p.34）。",
        "“最大希格斯化”= 激活所有超多重态 VEV；此后非阿贝尔规范对称性只能支撑在刚性曲线上（p.5）。",
        "T-brane 数据属于希格斯分支，引入质量标度但不改变 IR 不动点（p.29 脚注）。",
    ],
    "formulas": [
        r"\#\{\text{tensor multiplets}\}=\#\{\text{compact curves in }B_{N}\}",
        r"\text{tensor branch}\ \leftrightarrow\ \text{Kähler deformations},\qquad \text{Higgs branch}\ \leftrightarrow\ \text{complex structure deformations}",
    ],
    "pitfalls": [
        "不要把本文的“库仑分支”理解成四维理论的库仑分支：在六维，底上曲线的体积对应张量分支；本文自己也用脚注把“纤维的吹胀不属于库仑分支”单独说明（p.8）。",
        "“张量分支”是后世文献的术语，不是本文用词；翻译时不能把它塞回原文（原文 0 次），只在译注里对照。",
        "“最大希格斯化”不等于“没有规范群”：最大希格斯化后仍可能保留不可希格斯化簇的规范代数（p.5–6）。",
    ],
    "related": [
        "sy0363/concept/f-theory-six-dim-limit",
        "sy0363/concept/non-higgsable-cluster",
        "sy0363/concept/decoration-tuning",
    ],
    "sources": [
        src("§4 极小模型的分类（库仑分支）", [12], [13],
            "After all resolutions in the base have been performed, we have reached the Coulomb branch of some 6D SCFT.",
            ROOT + "/源码/sections/chunk_04.tex:69-69"),
        src("§2（最大希格斯化）", [5], [6],
            "In the maximally Higgsed phase, i.e., after activating all possible hypermultiplet vevs, it is possible to classify the resulting models in terms of the geometry of the base B [21].",
            ROOT + "/源码/sections/chunk_02.tex:25-25"),
        src("§7 经由吹落的流（张量多重态计数）", [34], [35],
            "In the blown up phase, the F-theory model defined by (fN , gN ) has N tensor multiplets.",
            ROOT + "/源码/sections/chunk_10.tex:25-25"),
    ],
    "rights": "rewritten",
    "status": "dev",
    "verification": {
        "status": "source-verified",
        "checked_on": CK,
        "checks": [
            {"entry": "PDF 全文 grep", "asserts": "tensor branch = 0 次；Coulomb branch = 3 次；Higgs branch = 2 次（T-brane 脚注）。", "verdict": "supports"},
            {"entry": "底本 PDF p.13（印刷 p.12）", "asserts": "“we have reached the Coulomb branch of some 6D SCFT”。", "verdict": "supports"},
            {"entry": "底本 PDF p.35（印刷 p.34）", "asserts": "吹胀后相有 N 个张量多重态。", "verdict": "supports"},
        ],
    },
    "provenance_note": "据底本 §2、§4、§7 重写；正文术语按原文（库仑分支/最大希格斯化），张量分支作为译注对照写入 key_points，不替换原文。",
})

# --------------------------------------------------------------------------- 10
CARDS.append({
    "id": "sy0363/concept/gluing-condition",
    "type": "concept",
    "track": "§2",
    "title": "粘合条件 g₁⊕g₂⊂e₈",
    "aliases": ["gluing condition", "gauging", "e8 subalgebra"],
    "summary": "用 −1 曲线粘两个 NHC 时，最大希格斯相下的相容条件是两条曲线上的规范代数直和嵌入 e₈。",
    "question": "为什么两个 NHC 不能任意粘在一起，粘合条件的数学形式是什么？",
    "definition": {
        "text": "设 $\\mathcal{C}_{(1)}$、$\\mathcal{C}_{(2)}$ 是两个不可希格斯化簇，引入一条 $-1$ 曲线同时与 $\\mathcal{C}_{(1)}$ 中的曲线 $\\Sigma_{(1)}$、$\\mathcal{C}_{(2)}$ 中的曲线 $\\Sigma_{(2)}$ 相交，得到 $\\mathcal{C}_{\\text{new}}=(\\mathcal{C}_{(1)},1,\\mathcal{C}_{(2)})$（式 (2.6)）。在最大希格斯相下，相容性要求两条曲线上的规范代数满足 $\\mathfrak{g}_{(1)}\\oplus\\mathfrak{g}_{(2)}\\subset\\mathfrak{e}_{8}$；附录 C 通过枚举 $-1$ 曲线能接哪些 Kodaira 型来逐案验证。",
        "notation": "$\\mathcal{C}_{(1)},\\mathcal{C}_{(2)}$：待粘合的簇；$1$：粘合用的 $-1$ 曲线；$\\mathfrak{g}_{(1)},\\mathfrak{g}_{(2)}$：两条被粘曲线上的规范代数。",
    },
    "key_points": [
        "$-1$ 曲线接 0 条或 1 条曲线时条件自动满足；接 2 条时相当于判别式轨迹的两支相撞，需要重新分析（p.39）。",
        "由于整族曲线必须同时可收缩，每条 $-1$ 曲线至多接两条曲线，且交数都是 1（p.39）。",
        "每个 NHC 曲线的规范代数都是 $\\mathfrak{e}_{8}$ 的子代数，因此单侧总能嵌入 $\\mathfrak{e}_{8}$（p.39）。",
        "例：$-6$ 曲线可接带 $\\mathfrak{su}(3)$ 的 $-3$，但不能接带 $\\mathfrak{g}_{2}$ 的 $-3$，因为 $\\mathfrak{e}_{6}\\oplus\\mathfrak{g}_{2}\\not\\subset\\mathfrak{e}_{8}$；改接 $-5$ 才行，因为 $\\mathfrak{f}_{4}\\oplus\\mathfrak{g}_{2}\\subset\\mathfrak{e}_{8}$（p.7）。",
    ],
    "formulas": [
        r"\mathcal{C}_{\text{new}}=(\mathcal{C}_{(1)},1,\mathcal{C}_{(2)})",
        r"\mathfrak{g}_{(1)}\oplus\mathfrak{g}_{(2)}\subset\mathfrak{e}_{8}",
        r"\mathfrak{f}_{4}\oplus\mathfrak{g}_{2}\subset\mathfrak{e}_{8},\qquad \mathfrak{e}_{6}\oplus\mathfrak{g}_{2}\not\subset\mathfrak{e}_{8}",
    ],
    "pitfalls": [
        "该条件只对最大希格斯相（极小 Kodaira 型）成立；超过极小奇异型后要换成“嵌入某个父代数”，例如 $\\mathfrak{so}(m)\\oplus\\mathfrak{so}(n)\\subset\\mathfrak{so}(m+n)$（p.30）。",
        "不能凭“都是例外群”猜包含关系：$\\mathfrak{f}_{4}\\oplus\\mathfrak{f}_{4}\\not\\subset\\mathfrak{e}_{8}$，而 $\\mathfrak{f}_{4}\\oplus\\mathfrak{g}_{2}\\subset\\mathfrak{e}_{8}$；§4 的排除论证正靠这类逐条判定（p.20；疑点清单 B4）。",
        "$\\mathfrak{sp}(1)$ 与 $\\mathfrak{su}(2)$ 是同一个代数但两种 F-理论实现，粘合表里分开列；混用会导致 Kodaira 型对不上（附录 C，p.40；疑点清单 B1）。",
    ],
    "related": [
        "sy0363/concept/non-higgsable-cluster",
        "sy0363/concept/decoration-tuning",
        "sy0363/concept/e-string",
    ],
    "sources": [
        src("§2（粘合构造与条件）", [7], [8],
            "Algebraically, this requires the combined gauge algebra g(1) ⊕g(2) ⊂e8 (as we verify in Appendix C).",
            ROOT + "/源码/sections/chunk_02.tex:61-67"),
        src("附录 C 最大希格斯化情形下的粘合条件", [39], [40],
            "The “gluing condition” which we would like to verify states that the direct sum of the Lie algebras gΣj must be a subalgebra of e8.",
            ROOT + "/源码/sections/chunk_12.tex:1-19"),
    ],
    "rights": "rewritten",
    "status": "dev",
    "verification": {
        "status": "source-verified",
        "checked_on": CK,
        "checks": [
            {"entry": "底本 PDF p.8（印刷 p.7）式 (2.6)", "asserts": "Cnew=(C(1),1,C(2))；要求 g(1)⊕g(2)⊂e8。", "verdict": "supports"},
            {"entry": "底本 PDF p.40（印刷 p.39）附录 C 开头", "asserts": "粘合条件的正式陈述；每条 −1 至多接两条曲线。", "verdict": "supports"},
            {"entry": "底本 PDF p.41–42（印刷 p.40–41）(C.1)–(C.4)", "asserts": "按 (ord f, ord g) 逐案验证粘合。", "verdict": "supports"},
        ],
    },
    "provenance_note": "据底本 §2 与附录 C 重写；(2.6) 与 (C.1) 对照 PDF p.8、p.40–41，包含关系取疑点清单 B4 的复核。",
})

# --------------------------------------------------------------------------- 11
CARDS.append({
    "id": "sy0363/conjecture/completeness",
    "type": "conjecture",
    "track": "§8",
    "title": "六维 SCFT 完备性猜想",
    "aliases": ["completeness conjecture", "full list of 6D SCFTs"],
    "summary": "猜想：本文由 F-理论奇异极限构造的极小理论加 E-弦与装饰，给出全部六维 SCFT；作者明确说这仍是猜想。",
    "question": "本文的分类是否已经证明穷尽了所有六维超共形场论？",
    "definition": {
        "text": "猜想（原文 §8）：所有六维超共形场论都可由 F-理论在非紧底 $\\mathbb{C}^{2}/\\Gamma$（$\\Gamma\\subset U(2)$ 离散子群）上的奇异极限得到；更一般地，极小理论加若干 E-弦理论与曲线装饰生成全部 6D SCFT。作者在摘要与结论中都把它写成猜想：摘要作 “we conjecture that our construction provides a full list”，结论作 “it is tempting to conjecture that our method generates the full list of 6D SCFTs”。",
        "notation": "$\\mathbb{C}^{2}/\\Gamma$：极小理论的端点底；E-弦与装饰：两种加料操作。",
    },
    "key_points": [
        "已证明的是极小 6D SCFT 的分类（§4 的排除论证 + §5 的穷举）；非极小理论只给出构造方法（§6），没有分类定理。",
        "作者列举的已知六维 SCFT 例子都被包含，作者据此说“值得猜想”方法完整（p.36）。",
        "猜想本身未被证明；作者原话是“看看这是否成立会很有意思”（p.36），不是断言。",
        "大 $N$ 极限、紧化到低维、模空间各分支的完整刻画都被列为未来方向（p.36）。",
    ],
    "theorems": [
        {
            "name": "猜想（完备性；原文 §8 未编号）",
            "statement": "所有六维超共形场论都可由 F-理论在非紧底 $\\mathbb{C}^{2}/\\Gamma$（$\\Gamma\\subset U(2)$ 离散子群）上的奇异极限得到；极小理论加 E-弦理论与曲线装饰生成完整列表。",
            "proof": {"status": "none"},
            "source": "§8 p.36（PDF p.37）；摘要与 §1 亦作 conjecture",
        }
    ],
    "pitfalls": [
        "把猜想当定理：原文用 “tempting to conjecture”，不是“已证明完整”；BRIEF §6 的交付说明也要求标为猜想。",
        "把“极小理论已分类”当成“全部 6D SCFT 已分类”：非极小情形只给了构造，且作者说完整相容条件尚待给出（p.30）。",
        "把摘要的 “we conjecture” 译成“我们证明”：摘要原句只承诺构造给出完整列表是一个猜想。",
    ],
    "related": [
        "sy0363/concept/generalized-ade-family",
        "sy0363/concept/decoration-tuning",
        "sy0363/concept/c2-orbifold-classification",
    ],
    "sources": [
        src("§8 结论", [36], [37],
            "Based on this, it is tempting to conjecture that our method generates the full list of 6D SCFTs.",
            ROOT + "/源码/sections/chunk_10.tex:65-82"),
        src("§1 引言（完备性表述）", [3], [4],
            "In fact in this way we obtain all the known 6D SCFTs that we are aware of and we conjecture that this construction leads to the full list.",
            ROOT + "/源码/sections/chunk_01.tex:48-48"),
    ],
    "rights": "rewritten",
    "status": "dev",
    "verification": {
        "status": "source-verified",
        "checked_on": CK,
        "checks": [
            {"entry": "底本 PDF p.37（印刷 p.36）§8", "asserts": "“tempting to conjecture that our method generates the full list”。", "verdict": "supports"},
            {"entry": "底本 PDF p.4（印刷 p.3）§1 末段", "asserts": "“we conjecture that this construction leads to the full list”。", "verdict": "supports"},
            {"entry": "底本 PDF p.1 摘要", "asserts": "“we conjecture that our construction provides a full list”；摘要页无印刷页脚，故不单列页码。", "verdict": "supports"},
        ],
    },
    "provenance_note": "据底本 §8、§1 与摘要重写；类型按规范取 conjecture，proof.status=none，避免把猜想升格为定理。",
})

# --------------------------------------------------------------------------- 12
CARDS.append({
    "id": "sy0363/deriv/blowdown-13131",
    "type": "derivation",
    "track": "§3",
    "title": "13131 的吹落复算与不正定",
    "aliases": ["13131", "blowdown chain", "non-positive-definite"],
    "summary": "逐次吹落 13131 得到自交数 0 的曲线，故其邻接矩阵不正定、不能同时收缩。",
    "question": "为什么构型 13131 不能作为 F-理论的端点？",
    "goal": "证明 $\\mathcal{C}=13131$ 的邻接矩阵 $A$ 不正定（$\\det A=0$），并用吹落链说明其几何含义。",
    "setup": "构型串 $x_{1}\\cdots x_{r}$ 表示一条 $\\mathbb{P}^{1}$ 链，$x_{i}$ 表示自交数取负；邻接矩阵 $A_{ij}=-(\\Sigma_{i}\\cdot\\Sigma_{j})$，对链即对角元 $x_{i}$、次对角元 $-1$。吹落规则由 (4.1)(4.2)：删去一条 $-1$ 曲线 $E$ 后，与它相交的曲线自交数 $n\\to n-1$。",
    "steps": [
        {"no": 1, "text": "写出 $A$：对角 $(1,3,1,3,1)$，次对角全为 $-1$。", "why": "邻接矩阵定义 $A_{ij}=-(\\Sigma_{i}\\cap\\Sigma_{j})$；相邻曲线交数 1，故次对角 $-1$。"},
        {"no": 2, "text": "计算得 $\\det A=0$，特征值为 $0,\\ 2-\\sqrt{2},\\ 1,\\ 2+\\sqrt{2},\\ 4$，零向量 $\\propto(1,1,2,1,1)$。", "why": "直接代入行列式/特征多项式；零特征值给出 $Av=0$，故 $A$ 半正定而非正定。"},
        {"no": 3, "text": "吹落中间的 $-1$ 曲线：两条邻线自交数 $3\\to2$，得 $1221$。", "why": "(4.1)(4.2)：吹落 $-1$ 使相邻曲线自交数减 1。"},
        {"no": 4, "text": "再吹落左端 $-1$：邻线 $2\\to1$，得 $121$；继续吹落得 $11$，最后得 $0$。", "why": "每步删去一条 $-1$、邻线减 1；$11$ 中两条 $-1$ 相交时 $A=\\begin{pmatrix}1&-1\\\\-1&1\\end{pmatrix}$ 已不正定。"},
        {"no": 5, "text": "终点是自交数 $0$ 的单曲线，$A=(0)$ 不正定；与原构型 $\\det A=0$ 一致。", "why": "自交数 0 的曲线不能收缩为负定构型；这与 (3.12)(3.13) 的“矛盾”一致。"},
    ],
    "result": "$\\det A=0$，$A$ 不正定；吹落链 $13131\\to1221\\to121\\to11\\to0$ 每步行列式均为 0，终点是自交数 $0$ 的曲线。因此 $13131$ 不能同时收缩，不能作为 F-理论端点。",
    "gaps": [
        "原文 (3.13) 把 $1221\\to121\\to11$ 压成 $1221\\to11$ 一步；本卡按 (4.1)(4.2) 补出 $121$ 一步，结论不变（疑点清单 E4）。",
        "吹落链只给几何直观；“不能同时收缩”的严格判据仍是附录 B 的邻接矩阵正定，本卡用 $\\det A=0$ 补上这一步。",
    ],
    "related": [
        "sy0363/concept/contraction-criterion",
        "sy0363/concept/blowup-chain",
    ],
    "sources": [
        src("§3.4 繁多的底，(3.12)(3.13)", [12], [13],
            "However, the seemingly rather similar configuration: C = 13131 (3.12) does not have a positive definite adjacency matrix.",
            ROOT + "/源码/sections/chunk_04.tex:44-58"),
        src("§4 极小模型的分类，(4.1)(4.2)", [12], [13],
            "For a −n curve that abuts a −1 curve, a blowdown of the −1 curve shifts the self-intersection as n →(n −1).",
            ROOT + "/源码/sections/chunk_04.tex:71-79"),
    ],
    "rights": "rewritten",
    "status": "dev",
    "verification": {
        "status": "source-verified",
        "checked_on": CK,
        "checks": [
            {"entry": "底本 PDF p.13（印刷 p.12）(3.13)", "asserts": "13131→1221→11→0，矛盾。", "verdict": "supports"},
            {"entry": "数值复算", "asserts": "det A=0，特征值 {0, 0.586, 1, 3.414, 4}；零向量 ∝(1,1,2,1,1)。", "verdict": "supports"},
            {"entry": "底本 PDF p.38（印刷 p.37）附录 B", "asserts": "可同时收缩 ⇔ 邻接矩阵正定。", "verdict": "supports"},
        ],
    },
    "provenance_note": "按 (4.1)(4.2)(3.13) 逐步复算并补出原文省略的 121 一步；数值由 numpy 独立核验（见工程文件/入库报告.md）。",
})

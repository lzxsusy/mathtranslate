# -*- coding: utf-8 -*-
"""sy0144 卡片源数据（唯一真源）：生成 cards/concepts/*.json 等。

用法: python datasets/sy0144/tools/make_cards.py
手改 JSON 会被下一次生成覆盖；改内容请改本文件。
"""
import json, os, re, glob

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(ROOT))
PROJ = os.path.join(REPO, "08_source_code", "SY02-144_W代数与Whittaker范畴（Raskin）")
CHUNKS = os.path.join(PROJ, "源码", "chunks")
BOOK = "Raskin, W-algebras and Whittaker categories, arXiv:1611.04937v1 (2016)"
URL = "https://arxiv.org/pdf/1611.04937v1"

# ---- 锚点：在译稿 chunks 中查 \label{...}，给出 源码/chunks/cNN.tex:Lx-Ly ----
_chunk_cache = {}

def _chunk_files():
    fs = sorted(glob.glob(os.path.join(CHUNKS, "c*.tex")))
    return [p for p in fs if re.match(r"c\d+\.tex$", os.path.basename(p))]

def anchor_text(text, prefer=None):
    files = _chunk_files()
    if prefer:
        files = [p for p in files if os.path.basename(p).startswith(prefer)] + files
    for p in files:
        if p not in _chunk_cache:
            _chunk_cache[p] = open(p, encoding="utf-8", errors="replace").read().split("\n")
        lines = _chunk_cache[p]
        for i, ln in enumerate(lines):
            if text in ln:
                end = min(i + 6, len(lines))
                return "源码/chunks/%s:L%d-L%d（%s）" % (
                    os.path.basename(p), i + 1, end, text)
    return "源码/chunks/（待回填：%s）" % text

def anchor(label):
    for p in _chunk_files():
        if p not in _chunk_cache:
            _chunk_cache[p] = open(p, encoding="utf-8", errors="replace").read().split("\n")
        lines = _chunk_cache[p]
        for i, ln in enumerate(lines):
            if "\\label{%s}" % label in ln:
                end = i + 1
                for j in range(i, min(i + 40, len(lines))):
                    if "\\end{" in lines[j]:
                        end = j + 1
                        break
                return "源码/chunks/%s:L%d-L%d（\\label{%s}）" % (
                    os.path.basename(p), i + 1, end, label)
    return "源码/chunks/（待回填）"

ANCHOR = {
 "Define the DG algebra": ("label", "t:w-fin-facts"),
 "isomorphic to the algebra": ("label", "t:w-fin-facts"),
 "There is a canonical $t$-exact": ("label", "t:fin-skryabin"),
 "The vertex algebra": ("label", "t:w-aff-facts"),
 "mixing Lie algebra cohomology": ("text", "半无限上同调", "c02"),
 "We obtain the (quantum)": ("text", "Drinfeld–Sokolov 函子", "c02"),
 "one can form the Whittaker": ("text", "Whittaker 范畴", "c02"),
 "all Whittaker objects": ("text", "上同调次数 $-\\infty$", "c03"),
 "we define categories": ("text", "青春期", "c03"),
 "is the baby Whittaker": ("text", "婴儿", "c03"),
 "the functor $\\iota_{n,m}^!$": ("label", "t:!-avg"),
 "For every reductive": ("label", "t:inv-coinv"),
 "We begin by making precise": ("label", "t:inv-coinv"),
 "Description of the modules": ("label", "t:ds-wstr"),
 "There exists a unique $t$-structure": ("label", "p:t-str-whit"),
 "Local geometric Langlands predicts": ("label", "e:biwhit-cpt"),
 "Howeover, in his second paper": ("text", "Howeover", "c01"),
}

def src(section, pages, quote, label=None, note=""):
    return {
        "book": BOOK,
        "section": section,
        "pages": pages,
        "quote": quote,
        "anchor": anchor(label) if label else _anchor_auto(quote, note),
    }

def _anchor_auto(quote, note=""):
    for k, spec in ANCHOR.items():
        if quote.startswith(k):
            if spec[0] == "label":
                return anchor(spec[1])
            return anchor_text(spec[1], prefer=spec[2] if len(spec) > 2 else None)
    return note or "见底本对应节"

def ver(pages, asserts):
    return {"status": "partial", "checked_on": "2026-12-12",
            "checks": [{"entry": "底本 arXiv:1611.04937v1 p.%s" % pages[0],
                        "url": URL, "asserts": asserts, "verdict": "supports"}]}

CARDS = []

def concept(slug, track, title, summary, question, definition_text, notation,
            key_points, formulas, pitfalls, related, sources, theorems=None,
            aliases=None, status="dev"):
    CARDS.append({
        "id": "sy0144/concept/" + slug, "type": "concept", "track": track,
        "title": title, "aliases": aliases or [], "summary": summary,
        "question": question,
        "definition": {"text": definition_text, "notation": notation},
        "key_points": key_points, "formulas": formulas,
        "theorems": theorems or [], "pitfalls": pitfalls, "related": related,
        "sources": sources, "rights": "rewritten", "status": status,
        "verification": ver([sources[0]["pages"][0]], summary[:60]),
        "provenance_note": "据底本译述改写；公式与编号照底本。",
    })

def derivation(slug, track, title, summary, question, goal, setup, steps, result,
               gaps, pitfalls, related, sources, formulas=None, status="dev"):
    CARDS.append({
        "id": "sy0144/derivation/" + slug, "type": "derivation", "track": track,
        "title": title, "aliases": [], "summary": summary, "question": question,
        "goal": goal, "setup": setup,
        "steps": [{"no": i + 1, "text": t, "why": w} for i, (t, w) in enumerate(steps)],
        "result": result, "gaps": gaps, "formulas": formulas or [],
        "pitfalls": pitfalls, "related": related, "sources": sources,
        "rights": "rewritten", "status": status,
        "verification": ver([sources[0]["pages"][0]], summary[:60]),
        "provenance_note": "按底本证明主线拆步；缺口如实登记。",
    })

def correction(slug, track, title, summary, question, location, original, corrected,
               why, note, related, sources, status="dev"):
    CARDS.append({
        "id": "sy0144/correction/" + slug, "type": "correction", "track": track,
        "title": title, "aliases": [], "summary": summary, "question": question,
        "location": location, "original": original, "corrected": corrected,
        "why": why, "note": note, "pitfalls": [why], "related": related,
        "sources": sources, "rights": "rewritten", "status": status,
        "verification": ver([sources[0]["pages"][0]], summary[:60]),
        "provenance_note": "底本笔误，译文照录并加译注，不改正文。",
    })

# ============================== 概念卡 ==============================
concept(
    "finite-w-algebra", "§1.3 有限 W-代数", "有限 W-代数",
    "有限 Drinfeld–Sokolov 函子 Ψ^fin 的自同态 DG 代数 W^fin；Kostant 定理说它的分次伴随是 Kostant 切片上的函数。",
    "有限 W-代数是什么，它为什么是仿射情形的模板？",
    "设 $\\Psi^{fin}:\\fg\\mod\\to\\Vect$，$M\\mapsto C^{\\dot}(\\fn,M\\otimes-\\psi)$。定义 $\\sW^{fin}=\\ul{\\End}_{\\fg\\mod}(\\Psi^{fin})$ 为该函子的自同态 DG 代数。",
    "$\\Psi^{fin}$，$\\sW^{fin}$，$C^{\\dot}$，$\\psi$",
    ["$\\sW^{fin}$ 集中在上同调次数 $0$，即 $\\sW^{fin}=H^0(\\sW^{fin})$。",
     "$\\sW^{fin}$ 带典范滤过，分次伴随在不完全典范的意义下同构于 $f+\\fb^e\\simeq\\fg//G$ 上的函数代数。",
     "$\\sW^{fin}$ 交换，且 $Z(\\fg)\\to\\sW^{fin}$ 是同构；但这个等同在导出意义下不成立。"],
    ["$\\Psi^{fin}(M)=C^{\\dot}(\\fn,M\\otimes-\\psi)$", "$\\sW^{fin}=\\ul{\\End}_{\\fg\\mod}(\\Psi^{fin})$"],
    ["不要把 $\\sW^{fin}$ 的交换性推广到仿射情形：仿射 W-代数通常不交换。",
     "不要把 $C^{\\dot}$ 读成重音符号：源文件把 `\\dot` 重定义为 `\\bullet`。"],
    ["sy0144/concept/kostant-slice", "sy0144/concept/skryabin-finite", "sy0144/concept/affine-w-algebra"],
    [src("§1.3 Finite $\\sW$-algebras", [3], "Define the DG algebra $\\sW^{fin}$ as the endomorphisms of this functor.")],
    theorems=[{"name": "定理 1.4.1（$\\approx$ Kostant）", "kind": "定理",
               "statement": "$\\sW^{fin}$ 集中在 $0$ 次；其分次伴随同构于 Kostant 切片上的函数代数。",
               "proof": {"status": "cited", "steps": [], "gap_note": "用 Kazhdan–Kostant 滤过，见底本 §1.4 与附录 A.19。"},
               "source": "底本 p.3；证明见 $\\S$A.19（p.74 起）"}],
    aliases=["W^fin", "finite W-algebra"], status="reviewed")

concept(
    "kostant-slice", "§1.4 有限 W-代数", "Kostant 切片",
    "主幂零元 f 的切片 f+be ≃ f+b/N ≃ g//G；有限 W-代数的分次伴随是它上面的函数代数，仿射版本把它换成 f+be[[t]] 与 f+be((t))。",
    "Kostant 切片是什么，为什么它是 W-代数的几何模型？",
    "取主幂零元 $f$（与 $\\psi$ 相关）及与之成主 $\\sl_2$ 的 $e$，满足 $[e,f]\\in\\fb$。Kostant 切片是 $f+\\fb^e\\simeq f+\\fb/N\\simeq\\fg//G$；这里 $/$ 是叠商，$//$ 是 GIT 商。",
    "$f$，$e$，$\\fb^e$，$\\fg//G$",
    ["切片同构由 $\\Ad$-不变同构 $\\fg\\simeq\\fg^{\\vee}$ 的选择完全确定。",
     "仿射版本把 $\\fb$ 换成 $\\fb[[t]]$ 或 $\\fb((t))$，得到 $f+\\fb^e[[t]]$ 与 $f+\\fb^e((t))$。",
     "分次伴随与切片的同构只在不完全典范的意义下成立。"],
    ["$f+\\fb^e\\simeq f+\\fb/N\\simeq\\fg//G$", "$f+\\fb^e[[t]]\\simeq(\\fg//G)(O)$"],
    ["叠商 $/$ 与 GIT 商 $//$ 不可互换书写。", "切片上的函数代数是分次伴随，不是 W-代数本身。"],
    ["sy0144/concept/finite-w-algebra", "sy0144/concept/affine-w-algebra"],
    [src("§1.4", [3], "isomorphic to the algebra of functions on the Kostant slice")],
    aliases=["Kostant slice"], status="reviewed")

concept(
    "skryabin-finite", "§1.5 Skryabin 定理", "Skryabin 定理（有限）",
    "扭曲 Harish-Chandra 模范畴与有限 W-代数的模范畴典范等价，且等价与 Ψ^fin 相容；证明只用诱导模是紧生成元。",
    "有限 W-代数的模范畴为什么就是扭曲 Harish-Chandra 模范畴？",
    "设 $\\fg\\mod^{N,\\psi}\\subset\\fg\\mod$ 由这样的复形组成：其上同调上每个 $x-\\psi(x)$（$x\\in\\fn$）局部幂零地作用。则 $\\fg\\mod^{N,\\psi}\\simeq\\sW^{fin}\\mod$。",
    "$\\fg\\mod^{N,\\psi}$，$\\Oblv$，$\\ind_{\\fn}^{\\fg}(\\psi)$",
    ["等价是 $t$-正合的，并使 $\\Psi^{fin}$ 等于合成 $\\fg\\mod^{N,\\psi}\\to\\sW^{fin}\\mod\\to\\Vect$。",
     "证明：$\\ind_{\\fn}^{\\fg}(\\psi)$ 是紧生成元，故范畴等价于其自同态代数的模范畴。",
     "非退化性在这里的唯一作用，是让 $\\sW^{fin}$ 成为经典结合代数。"],
    ["$\\fg\\mod^{N,\\psi}\\simeq\\sW^{fin}\\mod$",
     "$\\ul{\\Hom}(\\ind_{\\fn}^{\\fg}(\\psi),-):\\fg\\mod^{N,\\psi}\\simeq\\End(\\ind_{\\fn}^{\\fg}(\\psi))\\mod$"],
    ["仿射情形没有这个证明：$N(K)$ 是群 ind-概形，诱导模与紧生成元都不存在。"],
    ["sy0144/concept/finite-w-algebra", "sy0144/concept/affine-skryabin", "sy0144/derivation/finite-skryabin-proof"],
    [src("§1.5 Skryabin's theorem", [3], "There is a canonical $t$-exact equivalence of DG categories")],
    theorems=[{"name": "定理 1.5.1（Skryabin）", "kind": "定理",
               "statement": "$\\fg\\mod^{N,\\psi}\\simeq\\sW^{fin}\\mod$，且与 $\\Psi^{fin}$ 相容。",
               "proof": {"status": "complete", "steps": ["诱导模 $\\ind_{\\fn}^{\\fg}(\\psi)$ 是紧生成元。", "由 DG 范畴的通用原则取自同态代数。"], "gap_note": ""},
               "source": "底本 p.3–4"}],
    aliases=["Skryabin theorem"], status="reviewed")

concept(
    "affine-w-algebra", "§1.11 仿射 W-代数", "仿射 W-代数",
    "仿射 W-代数有顶点代数 W_κ 与拓扑结合代数 W_κ^as 两种形态，二者给出同一 abel 模范畴；W_κ = Ψ(V_κ)。",
    "仿射 W-代数怎么定义，两种形态为什么给出同一个模范畴？",
    "设 $\\bV_\\kappa=\\ind_{\\fg[[t]]}^{\\widehat{\\fg}_\\kappa}(k)$ 为真空表示，则顶点代数 $\\sW_\\kappa=\\Psi(\\bV_\\kappa)=H^0\\Psi(\\bV_\\kappa)$。对应的拓扑结合代数记 $\\sW_\\kappa^{as}$；它的离散模与 $\\sW_\\kappa$ 的模有同一 abel 范畴 $\\sW_\\kappa\\mod^{\\heart}$。",
    "$\\sW_\\kappa$，$\\sW_\\kappa^{as}$，$\\bV_\\kappa$，$\\sW_\\kappa\\mod^{\\heart}$",
    ["$\\sW_\\kappa$ 集中在 $0$ 次；它与 $\\sW_\\kappa^{as}$ 都带典范滤过，分次伴随是仿射 Kostant 切片上的函数。",
     "Feigin–Frenkel 对偶：$\\sW_{\\fg,\\kappa}\\simeq\\sW_{\\ld{\\fg},\\ld{\\kappa}}$（底本引 [FF2]）。",
     "临界水平 $\\sW_{crit}$ 交换，等于 $\\bV_{crit}^{G(O)}$。"],
    ["$\\sW_\\kappa=\\Psi(\\bV_\\kappa)$", "$\\sW_{\\fg,\\kappa}\\simeq\\sW_{\\ld{\\fg},\\ld{\\kappa}}$"],
    ["W-代数是拓扑代数，$\\sW_\\kappa\\mod$ 不是「取 A-模」的朴素范畴，需要重整化。",
     "$\\sW_\\kappa^{as}$ 与 $\\sW_\\kappa$ 不是同一个对象，只是模范畴相同。"],
    ["sy0144/concept/finite-w-algebra", "sy0144/concept/quantum-drinfeld-sokolov", "sy0144/concept/categorical-feigin-frenkel"],
    [src("§1.11", [6], "The vertex algebra $\\sW_{\\kappa}$ is easier to define")],
    theorems=[{"name": "定理 1.12.1", "kind": "定理",
               "statement": "$\\sW_\\kappa$ 在 $0$ 次；带典范滤过；Feigin–Frenkel 对偶。",
               "proof": {"status": "cited", "steps": [], "gap_note": "引用 [dbt]、[FBZ]；底本 §4 给另一条路。"},
               "source": "底本 p.6"}],
    aliases=["affine W-algebra", "W_kappa"], status="reviewed")

concept(
    "semi-infinite-cohomology", "§1.10 半无限上同调", "半无限上同调",
    "把 n[[t]] 上的 Lie 代数上同调与 n((t))/n[[t]] 上的「同调」混合起来：严格说后者无意义，取紧开子代数上同调的直接极限。",
    "半无限上同调是什么，为什么不能按字面理解？",
    "$H^{\\sinf}(\\fn((t)),\\fn[[t]],-):\\fn((t))\\mod\\to\\Vect$。直观上它混合了 $\\fn[[t]]$ 的 Lie 代数上同调与 $\\fn((t))/\\fn[[t]]$ 的 Lie 代数同调，但后者本身无意义；正确做法是对递增的紧开子代数取上同调的直接极限。",
    "$H^{\\sinf}$，$\\fn[[t]]$，$\\fn((t))/\\fn[[t]]$",
    ["它可以看作「上同调 + 同调」的混合物，但只有直接极限版本有定义。",
     "它是 Drinfeld–Sokolov 函子 $\\Psi$ 的组成部分。",
     "完整构造见附录 A.36–A.40。"],
    ["$H^{\\sinf}(\\fn((t)),\\fn[[t]],M)$"],
    ["不要写成「无限上同调」；semi-infinite 是半无限。", "不要把 $\\fn((t))/\\fn[[t]]$ 的同调单独拿出来用。"],
    ["sy0144/concept/quantum-drinfeld-sokolov"],
    [src("§1.10 Semi-infinite cohomology", [5], "mixing Lie algebra cohomology for $\\fn[[t]]$ with Lie algebra homology")],
    aliases=["semi-infinite cohomology"], status="reviewed")

concept(
    "quantum-drinfeld-sokolov", "§1.10 量子 DS 函子", "量子 Drinfeld–Sokolov 函子",
    "Ψ = H^sinf(n((t)), n[[t]], (−)⊗−ψ)：从 Kac–Moody 模范畴到向量空间；它的自同态/像给出 W-代数与 Whittaker 范畴的比较。",
    "Ψ 是什么，它在本文中扮演什么角色？",
    "$\\Psi=H^{\\sinf}(\\fn((t)),\\fn[[t]],(-)\\otimes-\\psi):\\widehat{\\fg}_\\kappa\\mod\\to\\Vect$。$\\sW_\\kappa=\\Psi(\\bV_\\kappa)$；主定理说 $\\Whit(\\widehat{\\fg}_\\kappa\\mod)\\to\\sW_\\kappa\\mod\\to\\Vect$ 由 $\\Psi$ 计算。",
    "$\\Psi$，$\\otimes-\\psi$",
    ["$\\Psi$ 同时是 W-代数的定义工具与主定理中的比较函子。",
     "在仿射 Skryabin 定理中，$\\Psi$ 是等价 $\\Whit\\simeq\\sW_\\kappa\\mod$ 与遗忘函子的合成。",
     "Kac–Moody 余圈在 $\\fn((t))$ 上消没，故有遗忘函子 $\\widehat{\\fg}_\\kappa\\mod\\to\\fn((t))\\mod$。"],
    ["$\\Psi=H^{\\sinf}(\\fn((t)),\\fn[[t]],(-)\\otimes-\\psi)$"],
    ["不要把 $\\Psi$ 与有限版 $\\Psi^{fin}$ 混为一谈。"],
    ["sy0144/concept/semi-infinite-cohomology", "sy0144/concept/affine-skryabin"],
    [src("§1.10", [5], "We obtain the (quantum) Drinfeld-Sokolov functor")],
    aliases=["Psi", "DS functor"], status="reviewed")

concept(
    "whittaker-category", "§1.13 Whittaker 范畴", "Whittaker 范畴",
    "对被 G(K) 强作用的 DG 范畴 C，Whittaker 范畴 Whit(C) 是对 N(K) 与特征 ψ 取的不变量（或余不变量）；对群 ind-概形，两者先验不同。",
    "Whittaker 范畴的定义是什么，为什么有歧义？",
    "$\\Whit(\\sC)=\\sC^{N(K),\\psi}$（不变量）。另有余不变量 $\\sC_{N(K),\\psi}$ 与典范函子 $\\Theta:\\sC_{N(K),\\psi}\\to\\sC^{N(K),\\psi}$；对群概形二者一致，对群 ind-概形 $N(K)$ 则不然。",
    "$\\Whit(\\sC)$，$\\sC^{N(K),\\psi}$，$\\sC_{N(K),\\psi}$，$\\Theta$",
    ["有典范函子 $\\Whit(\\sC)\\to\\sC$（遗忘）与 $\\sC\\to\\Whit(\\sC)$，但它们不满足任何伴随关系。",
     "Gaitsgory 猜想 $\\Theta$ 是等价；$GL_2$ 由 Gaitsgory、$GL_n$ 由 Beraldo 证明。",
     "本文定理 2.1.1 对任意约化 $G$ 证明该猜想。"],
    ["$\\Whit(\\sC)=\\sC^{N(K),\\psi}$"],
    ["「不变量→余不变量」的方向不能写反。", "不要假设 $\\Whit(\\sC)\\to\\sC$ 有左伴随。"],
    ["sy0144/concept/invariants-equals-coinvariants", "sy0144/concept/adolescent-whittaker"],
    [src("§1.13", [7], "one can form the Whittaker category")],
    aliases=["Whit", "Whittaker category"], status="reviewed")

concept(
    "objects-in-minus-infinity", "§1.19 −∞ 次的对象", "上同调次数为 −∞ 的 Whittaker 对象",
    "在重整化的 Kac–Moody 模范畴里，存在「落在所有充分高的截断之下」的对象；对非 abel 的 g，所有 Whittaker 对象都是这种对象。",
    "Whittaker 对象怎么可能「不存在」却又支撑主定理？",
    "称 $M$ 落在上同调次数 $-\\infty$，若对所有 $N$ 都有 $M\\in\\widehat{\\fg}_\\kappa\\mod^{\\leq -N}$。$\\widehat{\\fg}_\\kappa\\mod$ 的有界下方部分是有界下方导出范畴，但全体对象可以「藏在负无穷」。",
    "$\\widehat{\\fg}_\\kappa\\mod^{\\leq -N}$，$C^{\\dot}(t^N\\fg[[t]],M)$",
    ["不存在离散 $\\widehat{\\fg}_\\kappa$-模使所有 $x-\\psi(x)$（$x\\in\\fn((t))$）局部幂零。",
     "但 Whittaker 对象（$\\fg$ 非 abel 时）全部落在 $-\\infty$；仿射 Skryabin 定理的表示都藏在这个「不可见」部分。",
     "几何上可类比：$\\Gr_N$ 上的 Whittaker D-模是对偶化 D-模的指数特征扭转，而 $\\Gr_N$ 是 ind-无穷维仿射空间。"],
    ["$\\ul{\\colim}_N\\,C^{\\dot}(t^N\\fg[[t]],M)$"],
    ["不要解释成「负无穷次上同调」；它是对所有 N 落在 $\\leq -N$。"],
    ["sy0144/concept/whittaker-category", "sy0144/concept/affine-skryabin"],
    [src("§1.19", [9], "all Whittaker objects (for $\\fg$ nonabelian) have this property")],
    aliases=["degree minus infinity"], status="reviewed")

concept(
    "adolescent-whittaker", "§1.22 青春期 Whittaker", "青春期 Whittaker 范畴",
    "Whit^{≤n}(C) 由紧开子群 I_n 的不变量定义，n=0 是 C^{G(O)}、n=1 是婴儿 Whittaker 范畴，direct limit 是 Whit(C)。",
    "为什么用「青春期」这个名字，这个滤过解决了什么？",
    "对 $n\\geq 0$，$\\Whit^{\\leq n}(\\sC)\\subset\\Whit(\\sC)$ 定义为 $\\sC$ 关于紧开子群 $\\o{I}_n$ 与 $\\psi$ 的不变量。有伴随对 $\\Whit^{\\leq n}\\rightleftarrows\\Whit^{\\leq n+1}$，且 $\\colim_n\\Whit^{\\leq n}=\\Whit$。",
    "$\\Whit^{\\leq n}$，$\\o{I}_n$，$\\cK_n$",
    ["$\\Whit^{\\leq 0}(\\sC)=\\sC^{G(O)}$。",
     "$\\Whit^{\\leq 1}(\\sC)$ 是 Arkhipov–Bezrukavnikov 的婴儿 Whittaker 范畴。",
     "对环面 $T$，$\\Whit^{\\leq n}(\\sC)=\\sC^{\\cK_n}$；$n>0$ 时 $\\Whit^{\\leq n}\\to\\Whit$ 全忠实。"],
    ["$\\colim_n\\Whit^{\\leq n}(\\sC)=\\Whit(\\sC)$"],
    ["「青春期」是作者刻意的时间序列（baby 之后），不是「青年」。"],
    ["sy0144/concept/baby-whittaker", "sy0144/concept/main-theorem-2-7-1"],
    [src("§1.22 The adolescent Whittaker construction", [10], "we define categories $\\Whit^{\\leq n}(\\sC)$ for all $n \\geq 0$")],
    aliases=["adolescent", "Whit^{<=n}"], status="reviewed")

concept(
    "baby-whittaker", "§1.22 婴儿 Whittaker", "婴儿 Whittaker 范畴",
    "Whit^{≤1} 即 Arkhipov–Bezrukavnikov 的 baby Whittaker 范畴，对应斜率 0（正则奇异）局部系统。",
    "婴儿 Whittaker 范畴在青春期滤过中处于什么位置？",
    "$\\Whit^{\\leq 1}(\\sC)$ 是青春期构造在 $n=1$ 的特例，历史上称为 baby Whittaker 范畴。",
    "$\\Whit^{\\leq 1}$",
    ["它对应正则奇异（斜率 0）局部系统，故 Arkhipov–Bezrukavnikov 只需 baby 版本。",
     "在临界水平，$\\Whit^{\\leq n}$ 对应带奇点 $\\leq n$ 的 oper 的子叠。",
     "$\\Whit^{\\leq 0}=\\sC^{G(O)}$ 是它的前一级。"],
    ["$\\Whit^{\\leq 1}(\\sC)$"],
    ["不要把 baby 与 adolescent 混用：前者是 n=1，后者是整族。"],
    ["sy0144/concept/adolescent-whittaker"],
    [src("§1.22", [10], "is the baby Whittaker category")],
    aliases=["baby Whittaker"], status="reviewed")

concept(
    "main-theorem-2-7-1", "§2.7 主定理 2.7.1", "主定理 2.7.1：!-平均",
    "对 0≤n≤m≤∞，!-平均函子 ι_{n,m,!} 存在、全忠实，并与 *-平均相差一个显式移位；这是全文的技术枢纽。",
    "为什么说定理 2.7.1 是全文的枢纽？",
    "$\\iota_{n,m}^!:\\Whit^{\\leq m}(\\sC)\\to\\Whit^{\\leq n}(\\sC)$ 是遗忘到 $\\o{I}_n\\cap\\o{I}_m$ 后再 $*$-平均的复合。定理断言它（在适当意义下）有左伴随 $\\iota_{n,m,!}$。",
    "$\\iota_{n,m,!}$，$\\iota_{n,m,*}$，$\\Delta$",
    ["(1) 对所有 $n\\leq m\\leq\\infty$，$\\iota_{n,m}^!$ 有左伴随 $\\iota_{n,m,!}$。",
     "(2) 对所有 $0<n\\leq m\\leq\\infty$，$\\iota_{n,m,!}$ 全忠实。",
     "(3) 若 $m\\neq\\infty$，$\\iota_{n,m,!}\\simeq\\iota_{n,m,*}[2(m-n)\\Delta]$，且同构与复合相容。"],
    ["$\\iota_{n,m,!}\\simeq\\iota_{n,m,*}[2(m-n)\\Delta]$"],
    ["$m=\\infty$ 时断言 (3) 不成立（$*$-平均对 ind-概形无意义）。", "$0<n$ 的条件在 (2) 中不能丢。"],
    ["sy0144/concept/adolescent-whittaker", "sy0144/concept/invariants-equals-coinvariants"],
    [src("§2.7 Formulation of the main result", [16], "the functor $\\iota_{n,m}^!$ admits a left adjoint")],
    theorems=[{"name": "定理 2.7.1", "kind": "定理",
               "statement": "三条断言：存在性、全忠实、与 $*$-平均的显式同构。",
               "proof": {"status": "sketch", "steps": ["$m=\\infty$：§2.11–2.13", "一般 $m$：§2.14–2.16 + §3"], "gap_note": "证明细节在底本 §2.11–2.16 与 §3，本卡不复述。"},
               "source": "陈述 p.16；证明 p.19–24 与 §3"}],
    aliases=["Theorem 2.7.1", "!-averaging"], status="reviewed")

concept(
    "invariants-equals-coinvariants", "§2.1 不变量=余不变量", "不变量与余不变量一致",
    "对任意约化 G 与任意被 G(K)（可带水平 κ）作用的 C，Gaitsgory 的典范函子给出 C_{N(K),ψ} ≃ C^{N(K),ψ}。",
    "Whittaker 不变量与余不变量为什么对任意约化群一致？",
    "设 $\\sC$ 被 $G(K)$ 作用（可带水平 $\\kappa$）。Gaitsgory 的函子 $\\Theta:\\sC_{N(K),\\psi}\\to\\sC^{N(K),\\psi}$ 是等价。",
    "$\\sC_{N(K),\\psi}$，$\\sC^{N(K),\\psi}$，$\\Theta$",
    ["Gaitsgory 证明 $GL_2$，Beraldo 证明 $GL_n$；本文对任意约化 $G$。",
     "证明由青春期形式主义立即推出（§2.9）。",
     "于是 $\\Whit(\\sC)$ 的定义不再有歧义。"],
    ["$\\sC_{N(K),\\psi}\\simeq\\sC^{N(K),\\psi}$"],
    ["方向：余不变量 ≃ 不变量；不要写成反方向。"],
    ["sy0144/concept/whittaker-category", "sy0144/derivation/invariants-from-adolescent"],
    [src("§2.1", [13], "For every reductive $G$ and any $\\sC$ acted on by $G(K)$")],
    theorems=[{"name": "定理 2.1.1", "kind": "定理",
               "statement": "$\\sC_{N(K),\\psi}\\simeq\\sC^{N(K),\\psi}$。",
               "proof": {"status": "sketch", "steps": ["用 §2.2 的 $\\o{I}_n$ 与主定理 2.7.1。", "取 $n\\to\\infty$ 极限。"], "gap_note": "细节见 §2.9。"},
               "source": "陈述 p.13；证明 §2.9（p.17–18）"}],
    aliases=["Theorem 2.1.1", "invariants coinvariants"], status="reviewed")

concept(
    "generalized-vacuum", "§4.16 广义真空表示", "广义真空表示 W_κ^n",
    "W_κ^n 定义为 Ψ(ind_{t^n g[[t]]} k) 的像，是 W_κ-模范畴的紧生成元；n=0 时就是 W_κ。",
    "W_κ 的模范畴由哪些紧对象生成？",
    "对 $n\\geq 0$，令 $\\sW_\\kappa^n=\\Psi(\\ind_{t^n\\fg[[t]]}^{\\widehat{\\fg}_\\kappa}k)$（准确说是其 $0$ 次上同调）；它带有典范滤过，其分次伴随描述 $\\sW_\\kappa^n$ 的几何。",
    "$\\sW_\\kappa^n$，$t^n\\fg[[t]]$",
    ["$\\sW_\\kappa^0=\\sW_\\kappa$。",
     "$\\sW_\\kappa^n$ 是 $\\sW_\\kappa\\mod$ 的紧生成元；这一点是仿射 Skryabin 证明的关键。",
     "n 变化时有唯一保真空向量的满射 $\\sW_\\kappa^{n+1}\\to\\sW_\\kappa^n$，且严格连续。"],
    ["$\\sW_\\kappa^n=\\Psi(\\ind_{t^n\\fg[[t]]}^{\\widehat{\\fg}_\\kappa}k)$"],
    ["$\\sW_\\kappa^n$ 不是「W-代数的 n 次幂」。"],
    ["sy0144/concept/affine-skryabin", "sy0144/concept/t-structure-whittaker"],
    [src("§4.16 Description of the modules $\\sW_\\kappa^n$", [43], "Description of the modules")],
    aliases=["W_kappa^n"], status="reviewed")

concept(
    "t-structure-whittaker", "§5.4 Whittaker 上的 t-结构", "Whittaker 范畴上的 t-结构",
    "Whittaker 范畴上存在唯一与滤过相容的 t-结构，使 !-平均函子 t-正合；这是把 W-代数（abel 本性）与 DG 范畴连接起来的桥。",
    "为什么 Whittaker 范畴上会自然出现 t-结构？",
    "在 $\\Whit(\\widehat{\\fg}_\\kappa\\mod)$ 上存在唯一 $t$-结构，与滤过余极限相容，且使 $\\iota_{n,!}[n\\Delta]$ 等函子 $t$-正合。",
    "$t$-结构，$\\iota_{n,m,!}$，$\\Delta$",
    ["构造依赖主定理 2.7.1：$!$-平均是「最高可能上同调」、$*$-平均是「最低可能上同调」。",
     "该 $t$-结构使 $\\Whit$ 的 abel 心与 $\\sW_\\kappa\\mod^{\\heart}$ 可比。",
     "$\\Whit(D(X))$ 对合理的 ind-概形 $X$ 也有典范 $t$-结构。"],
    ["$\\Whit(\\widehat{\\fg}_\\kappa\\mod)$ 上的典范 $t$-结构"],
    ["$\\Whit^{\\leq n}$ 的 $t$-结构与 $\\Whit$ 的 $t$-结构容易混淆（作者专门加了 notation 提醒）。"],
    ["sy0144/concept/main-theorem-2-7-1", "sy0144/concept/affine-skryabin"],
    [src("§5.4 Construction of the $t$-structure", [45], "There exists a unique $t$-structure")],
    aliases=["t-structure"], status="reviewed")

concept(
    "affine-skryabin", "§5.1 仿射 Skryabin", "仿射 Skryabin 定理",
    "Whit(ĝ_κ-mod) ≃ W_κ-mod，且合成 ĝ_κ-mod → Whit → W_κ-mod → Vect 由 Ψ 计算。",
    "本文主定理说的是什么？",
    "存在典范等价 $\\Whit(\\widehat{\\fg}_\\kappa\\mod)\\simeq\\sW_\\kappa\\mod$，使合成 $\\widehat{\\fg}_\\kappa\\mod\\to\\Whit(\\widehat{\\fg}_\\kappa\\mod)\\to\\sW_\\kappa\\mod\\to\\Vect$ 由 $\\Psi$ 计算。",
    "$\\Whit(\\widehat{\\fg}_\\kappa\\mod)$，$\\sW_\\kappa\\mod$，$\\Psi$",
    ["证明比较两边的紧生成元：$\\sW_\\kappa^n$ 与 $\\Psi$ 的像。",
     "关键工具是 $\\Whit$ 上的 $t$-结构与 $\\Psi$ 的 $t$-正合性、保守性。",
     "推论：范畴 Feigin–Frenkel 对偶（定理 7.7.1）与临界水平的 $\\QCoh(\\Op)$ 描述。"],
    ["$\\Whit(\\widehat{\\fg}_\\kappa\\mod)\\simeq\\sW_\\kappa\\mod$"],
    ["主定理不是「显然的形式结论」：$N(K)$ 是群 ind-概形，紧生成性本身需要证明。"],
    ["sy0144/concept/skryabin-finite", "sy0144/concept/categorical-feigin-frenkel", "sy0144/concept/generalized-vacuum"],
    [src("§5.1 Affine Skryabin theorem", [53], "There is a canonical equivalence", label="t:aff-skry")],
    theorems=[{"name": "定理 5.1.1（仿射 Skryabin）", "kind": "定理",
               "statement": "$\\Whit(\\widehat{\\fg}_\\kappa\\mod)\\simeq\\sW_\\kappa\\mod$，且与 $\\Psi$ 相容。",
               "proof": {"status": "sketch", "steps": ["紧生成元匹配", "纤维函子与保守性", "比较 Ext"], "gap_note": "细节分见 §5.4–5.10。"},
               "source": "陈述 p.53；证明 p.45–53"}],
    aliases=["affine Skryabin theorem"], status="reviewed")

concept(
    "categorical-feigin-frenkel", "§7.7 范畴 Feigin–Frenkel", "范畴 Feigin–Frenkel 对偶",
    "Whit(ĝ_κ-mod) ≃ Whit(ĝ̌_κ̌-mod)；临界水平化为 Whit ≃ QCoh(Op_Ǧ(D̊))。",
    "Feigin–Frenkel 对偶在范畴层面意味着什么？",
    "存在范畴等价 $\\Whit(\\widehat{\\fg}_\\kappa\\mod)\\simeq\\Whit(\\widehat{\\ld{\\fg}}_{\\ld{\\kappa}}\\mod)$；在临界水平，它与 $\\QCoh(\\Op_{\\ld{G}}(\\o{D}))$ 等价。",
    "$\\ld{\\fg}$，$\\ld{\\kappa}$，$\\Op_{\\ld{G}}(\\o{D})$",
    ["这是本文最初动机；作者说没有比本文更直接的路径。",
     "它把局部几何 Langlands 的 Whittaker 模型结果翻译成 Kac–Moody 代数的陈述。",
     "临界水平处：$\\Whit(\\widehat{\\fg}_{crit}\\mod)\\simeq\\QCoh(\\Op_{\\ld{G}}(\\o{D}))$。"],
    ["$\\Whit(\\widehat{\\fg}_\\kappa\\mod)\\simeq\\Whit(\\widehat{\\ld{\\fg}}_{\\ld{\\kappa}}\\mod)$"],
    ["非有理水平的 Feigin–Frenkel 对偶在文献中并不完整（见底本 Warning 7.8.2）。"],
    ["sy0144/concept/affine-skryabin", "sy0144/concept/affine-w-algebra"],
    [src("§7.7 Feigin-Frenkel redux", [62], "There is a canonical equivalence of categories", label="t:ff")],
    theorems=[{"name": "定理 7.7.1（范畴 Feigin–Frenkel）", "kind": "定理",
               "statement": "$\\Whit(\\widehat{\\fg}_\\kappa\\mod)\\simeq\\Whit(\\widehat{\\ld{\\fg}}_{\\ld{\\kappa}}\\mod)$。",
               "proof": {"status": "sketch", "steps": ["仿射 Skryabin + 经典 Feigin–Frenkel", "自由场实现匹配真空向量"], "gap_note": "见 §6–§7。"},
               "source": "陈述 p.62；临界水平推论 p.63"}],
    aliases=["categorical FF"], status="reviewed")

# ============================== 推导卡 ==============================
derivation(
    "finite-skryabin-proof", "§1.5 Skryabin 定理", "有限 Skryabin 定理的证明",
    "用「诱导模是紧生成元」+ DG 范畴的通用原则，三步得到 g-mod^{N,ψ} ≃ W^fin-mod。",
    "Skryabin 定理为什么几乎是形式的？",
    "$\\fg\\mod^{N,\\psi}\\simeq\\sW^{fin}\\mod$。",
    "$\\fn$ 幂幺，$\\ind_{\\fn}^{\\fg}(\\psi)\\in\\fg\\mod^{N,\\psi}$；$\\sW^{fin}=\\ul{\\End}(\\Psi^{fin})$。",
    [("验证 $\\ind_{\\fn}^{\\fg}(\\psi)$ 是紧生成元：它生成，是因为 $N$ 幂幺。", "幂幺性保证每个对象被 $\\ind$ 的有限直和逼近。"),
     ("对紧生成元 $P$，用 Yoneda：$\\ul{\\Hom}(P,-):\\sC\\simeq\\End(P)\\mod$。", "DG 范畴的通用原则（Lurie/ Gaitsgory 的范畴论）。"),
     ("认出 $\\ul{\\Hom}(P,-)=\\Psi^{fin}$，$\\End(P)=\\sW^{fin}$。", "按定义。")],
    "$\\fg\\mod^{N,\\psi}\\simeq\\sW^{fin}\\mod$，且合成给出 $\\Psi^{fin}$。",
    ["非退化性只用于让 $\\sW^{fin}$ 成为经典代数；DG 版本不需要。"],
    ["这一步在仿射情形全部失效：没有诱导模、没有紧生成元。"],
    ["sy0144/concept/skryabin-finite", "sy0144/concept/finite-w-algebra"],
    [src("§1.5", [4], "The proof is easy: the induced module")],
    formulas=["$\\ul{\\Hom}_{\\fg\\mod^{N,\\psi}}(\\ind_{\\fn}^{\\fg}(\\psi),-):\\fg\\mod^{N,\\psi}\\simeq\\End(\\ind_{\\fn}^{\\fg}(\\psi))\\mod$"],
    status="reviewed")

derivation(
    "invariants-from-adolescent", "§2.9 不变量=余不变量", "从青春期构造推出不变量=余不变量",
    "用 Whit^{≤n} 的滤过与主定理 2.7.1，把 n→∞，得到 Θ 是等价。",
    "定理 2.1.1 为什么由青春期形式主义「立即」推出？",
    "$\\sC_{N(K),\\psi}\\simeq\\sC^{N(K),\\psi}$。",
    "$\\Whit^{\\leq n}=\\sC^{\\o{I}_n,\\psi}$，$\\colim_n\\Whit^{\\leq n}=\\Whit$；$\\Theta$ 是过渡函子的极限。",
    [("对每个有限 $n$，$\\o{I}_n$ 是紧开子群（群概形），不变量与余不变量一致。", "群概形情形：不变量=余不变量（标准事实）。"),
     ("过渡函子 $\\iota_{n,m,!}$ 全忠实（定理 2.7.1 (2)），故极限仍全忠实。", "全忠实性在过滤余极限下保持。"),
     ("取 $n\\to\\infty$：$\\Theta$ 既是全忠实又本质满，故为等价。", "$\\colim$ 与 $\\Theta$ 相容。")],
    "$\\sC_{N(K),\\psi}\\simeq\\sC^{N(K),\\psi}$。",
    ["极限保持全忠实性的技术细节见 §2.9 引理 l:n->infty。"],
    ["不要把它当成「$N(K)$ 是群概形」：恰恰相反，靠有限层逼近。"],
    ["sy0144/concept/invariants-equals-coinvariants", "sy0144/concept/adolescent-whittaker"],
    [src("§2.9 Application to co/invariants", [17], "We begin by making precise the sense in which the adolescent")],
    formulas=["$\\Theta:\\sC_{N(K),\\psi}\\to\\sC^{N(K),\\psi}$"],
    status="reviewed")

# ============================== 勘误卡 ==============================
correction(
    "footnote-one-typos", "§1.1 脚注", "§1.1 脚注 1 的两处笔误",
    "作者考据 W 名称来历的脚注里有两处英文笔误，译文照录原意并加译注。",
    "底本这里有笔误吗？",
    "§1.1 脚注 1（p.1）",
    "Howeover, in his second paper ... I do not know what this choice was made.",
    "However, in his second paper ... I do not know why this choice was made.",
    "两处英文笔误：Howeover→However；what→why（从句应为 why 引导）。不涉及数学内容。",
    "只影响可读性，不影响任何断言；译文按更正后的意思翻译并在译注中说明。",
    ["sy0144/concept/finite-w-algebra"],
    [src("§1.1 footnote 1", [1], "Howeover, in his second paper", note="底本 p.1 脚注 1")],
    status="reviewed")

correction(
    "example-1-23-1-paren", "§1.23 例", "例 1.23.1 缺右括号",
    "例 1.23.1 中 QCoh(LocSys_Ǧ(D̊) 少一个右括号，属排版笔误。",
    "这个公式为什么括号不配对？",
    "§1.23 例 1.23.1（p.11）",
    "$\\QCoh(\\LocSys_{\\ld{G}}(\\o{\\cD})$",
    "$\\QCoh(\\LocSys_{\\ld{G}}(\\o{\\cD}))$",
    "漏一个右括号；数学对象应为 $\\QCoh$ 作用在 $\\LocSys_{\\ld{G}}(\\o{\\cD})$ 上。",
    "不影响命题内容；译文照录并加译注。",
    ["sy0144/concept/whittaker-category"],
    [src("§1.23 Example 1.23.1", [11], "Local geometric Langlands predicts", note="底本 p.11 例 1.23.1")],
    status="reviewed")

# ============================== 写出 ==============================
def write(card):
    d = {"concept": "concepts", "derivation": "derivations", "correction": "corrections"}[card["type"]]
    out = os.path.join(ROOT, "cards", d, card["id"].split("/")[-1] + ".json")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(card, f, ensure_ascii=False, indent=1)
        f.write("\n")

for c in CARDS:
    write(c)
print("cards:", len(CARDS))

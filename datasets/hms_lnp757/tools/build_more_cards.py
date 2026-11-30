# -*- coding: utf-8 -*-
"""补充三张核心卡：A-膜、B-膜、相干层。"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BOOK = ("A. Kapustin, M. Kreuzer, K.-G. Schlesinger (eds.), Homological Mirror Symmetry: "
        "New Developments and Perspectives, Lecture Notes in Physics 757, Springer, 2009, 281 pp.")
DAY = "2026-11-30"


def src(chapter, section, pages, anchor):
    return {"book": BOOK, "chapter": chapter, "section": section,
            "pages": pages, "pdf_pages": pages, "anchor": anchor}


def ver(entry, asserts):
    return {"status": "source-only", "checked_on": DAY, "checks": [{
        "source": "LNP 757 (Springer, 2009)", "entry": entry,
        "url": "https://link.springer.com/book/10.1007/978-3-540-68030-7",
        "asserts": asserts, "verdict": "source-only"}]}


CARDS = [
 dict(id="hms/concept/a-brane", type="concept", track="M",
  title="A-膜", aliases=["A-brane", "A型膜"],
  summary="A-模型的边界条件：带分次与平坦局部系统的 Lagrangian 子流形；对象是 Fukaya 范畴的元素。",
  question="A-膜在几何上是什么，为什么它必须带分次与局部系统？",
  definition={"text": "A-膜是二维 A-模型（辛侧）的边界条件。几何上它是 $X$ 的 Lagrangian 子流形 $L$，配上：分次（使 Maslov 类可定义、Floer 次数为整数）、相对 $\\mathrm{Spin}$ 结构（使圆盘计数有符号），以及平坦 $U(1)$ 局部系统（给边界条件加上 Wilson 线）。态射是 Floer 上同调。",
   "notation": "$L$：Lagrangian；$\\mathrm{Gr}$：分次；$\\mathcal L$：局部系统。",},
  key_points=["A-膜只依赖辛结构，不依赖复结构；复结构只用来数全纯曲线。",
   "分次是 Floer 理论给 $\\mathbb Z$-分次的必要条件；无分次只有 $\\mathbb Z/2$。",
   "局部系统对应边界上的平坦联络，改变对象的自同态。",
   "在 HMS 中 A-膜被送到 B-膜（相干层复形）。"],
  formulas=["\\mathrm{Hom}(L_0,L_1)=CF^*(L_0,L_1),\\qquad m_1^2=0"],
  theorems=[],
  pitfalls=["不是所有 Lagrangian 都能成为 A-膜：需分次与相对 Spin。",
   "A-膜不是“辛子流形”的同义词，brane 数据是对象的一部分。",
   "把 A-膜与 D-膜混称会丢掉模型（A/B）这一层信息。"],
  related=["hms/concept/b-brane", "hms/concept/fukaya-category", "hms/concept/homological-mirror-symmetry"],
  sources=[src("Ch. 1 (Fukaya–Seidel–Smith)", "§1", [13], "LNP 757, p.13, Ch.1 §1"),
           src("Ch. 4 (Kapustin)", "§5", [125], "LNP 757, p.125, Ch.4 §5")],
  rights="rewritten", status="reviewed",
  verification=ver("Ch.1 §1, Ch.4 §5", "两处都把 A-膜描述为带分次/局部系统的 Lagrangian。")),

 dict(id="hms/concept/b-brane", type="concept", track="M",
  title="B-膜", aliases=["B-brane", "B型膜"],
  summary="B-模型的边界条件：复流形上的相干层复形；在 Calabi–Yau 上就是 $D^b\\mathrm{Coh}(X)$ 的对象。",
  question="B-膜为什么是相干层而不是子流形，它的“支撑”与 A-膜的 Lagrangian 有何对应？",
  definition={"text": "B-膜是二维 B-模型（复侧）的边界条件，数学上是 $X$ 上相干层的复形（更一般地，$D^b\\mathrm{Coh}(X)$ 的对象）。其支撑可以是子流形，也可以是更一般的复子簇；带上陈类/曲率的数据对应规范场的通量。态射是 $\\mathrm{Ext}$ 群。",
   "notation": "$\\mathrm{Coh}(X)$：相干层；$\\mathrm{Ext}^*$：导出 Hom；$\\mathrm{ch}$：陈特征。",},
  key_points=["B-膜只依赖复结构（与全纯体积形式），不依赖辛结构。",
   "在 CY 上，B-膜构成 $D^b\\mathrm{Coh}(X)$；这是 HMS 的 B-侧。",
   "支撑维数可不同；一个点上的摩天楼层也是 B-膜。",
   "B-膜的形变由 $\\mathrm{Ext}^1$ 控制，对应规范场的零模。"],
  formulas=["\\mathrm{Hom}(E_0,E_1)=\\mathrm{Ext}^*_{\\mathrm{Coh}(X)}(E_0,E_1)"],
  theorems=[],
  pitfalls=["B-膜不是“复子流形”：层可以非既约、可以有挠。",
   "把 B-膜等同于向量丛会漏掉扭层与复形。",
   "B-膜的等价是导出范畴的等价，不是层的同构。"],
  related=["hms/concept/a-brane", "hms/concept/derived-category", "hms/concept/homological-mirror-symmetry"],
  sources=[src("Ch. 1 (Fukaya–Seidel–Smith)", "§2", [16], "LNP 757, p.16, Ch.1 §2"),
           src("Ch. 2 (Herbst–Hori–Page)", "§2", [39], "LNP 757, p.39, Ch.2 §2")],
  rights="rewritten", status="reviewed",
  verification=ver("Ch.1 §2, Ch.2 §2", "两处都把 B-膜实现为相干层/复形，并在 B-模型中讨论其形变。")),

 dict(id="hms/concept/coherent-sheaf", type="term", track="D",
  title="相干层", aliases=["coherent sheaf", "$\\mathcal O_X$-module"],
  summary="局部有限呈现的 $\\mathcal O_X$-模；B-膜的数学载体，其导出范畴是 HMS 的 B-侧。",
  question="相干层与拟相干层的差别在哪里，为什么 B-膜要用相干层？",
  definition={"text": "$X$ 上的层 $\\mathcal F$ 称为拟相干，若局部是 $\\mathcal O_X$-模的自由呈现；称为相干，若还是有限呈现（等价地，局部由有限个截面生成且关系有限生成）。光滑簇上相干层局部是有限生成 $\\mathcal O_X$-模。",
   "notation": "$\\mathcal O_X$：结构层；$\\mathrm{Coh}(X)\\subset\\mathrm{QCoh}(X)$。",},
  key_points=["相干 = 有限呈现；这保证导出范畴有良好的有限性。",
   "向量丛是局部自由的相干层；扭层是局部自由但整体非平凡。",
   "B-膜取相干层的复形，而非单个层。",
   "在非交换情形，相干层被替换为 dg 模/完美复形。"],
  formulas=["\\mathrm{Coh}(X)\\subset \\mathrm{QCoh}(X)"],
  theorems=[],
  pitfalls=["相干层不一定是向量丛：可以有挠。",
   "拟相干层范畴太大，取导出范畴后与完美复形不是一回事。",
   "“相干”是局部有限性条件，不是整体有限性。"],
  related=["hms/concept/b-brane", "hms/concept/derived-category", "hms/concept/homological-mirror-symmetry"],
  sources=[src("Ch. 7 (Soibelman)", "§5", [245], "LNP 757, p.245, Ch.7 §5"),
           src("Ch. 1 (Fukaya–Seidel–Smith)", "§2", [16], "LNP 757, p.16, Ch.1 §2")],
  rights="rewritten", status="reviewed",
  verification=ver("Ch.7 §5, Ch.1 §2", "Ch.7 在非交换情形类比相干层；Ch.1 的 B-模型以相干层为对象。")),
]

for c in CARDS:
    d = os.path.join(ROOT, "cards", c["track"].lower())
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, c["id"].split("/")[-1] + ".json")
    json.dump(c, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("wrote", os.path.relpath(p, ROOT))

"""生成 SY02-88 的 glossary.tsv / definitions.tsv / 疑点清单.tsv / chunks.json。"""
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(ROOT, "工程文件", "work")
os.makedirs(W, exist_ok=True)

GLOSSARY = [
    ("Hecke category", "Hecke 范畴", "A", "核心对象；几何化身（奇偶层）与图解化身（生成元与关系）"),
    ("parity sheaf", "奇偶层", "A(frozen)", "Juteau–Mautner–Williamson；特征 p 下替代 IC 层"),
    ("perverse sheaf", "反常层", "A(frozen)", "层论概念，勿与 anomaly 混"),
    ("intersection cohomology", "相交上同调", "A(frozen)", "IC 上同调"),
    ("Decomposition Theorem", "分解定理", "A(frozen)", "BBD 分解定理"),
    ("Hecke algebra", "Hecke 代数", "A", ""),
    ("Soergel bimodule", "Soergel 双模", "A", "人名保留；双模不译 bimodule 为「双模」以外的说法"),
    ("Soergel calculus", "Soergel 演算", "B", "图解表述"),
    ("p-canonical basis", "p-典范基", "B", "特征 p 下的新典范基"),
    ("canonical basis", "典范基", "A", ""),
    ("Kazhdan–Lusztig basis", "Kazhdan–Lusztig 基", "A", "简称 KL 基"),
    ("Kazhdan–Lusztig polynomial", "Kazhdan–Lusztig 多项式", "A", ""),
    ("categorification", "范畴化", "A(frozen)", ""),
    ("decategorification", "去范畴化", "B", ""),
    ("monoidal category", "幺半范畴", "A(frozen)", ""),
    ("grading", "分次", "A", ""),
    ("bigrading", "双分次", "B", "Z^2-分次"),
    ("weight filtration", "权滤过", "A", ""),
    ("Koszul duality", "Koszul 对偶", "A(frozen)", ""),
    ("Bott–Samelson resolution", "Bott–Samelson 解消", "A", ""),
    ("flag variety", "旗簇", "A", ""),
    ("Schubert variety", "Schubert 簇", "A", ""),
    ("reductive group", "约化群", "A", ""),
    ("unipotent", "幂幺", "A", ""),
    ("nilpotent", "幂零", "A", ""),
    ("Weyl group", "Weyl 群", "A", ""),
    ("Coxeter system", "Coxeter 系", "A", ""),
    ("spherical module", "球模", "B", "与「球 Hecke 范畴」一致"),
    ("anti-spherical module", "反球模", "B", ""),
    ("tilting", "倾斜", "A", ""),
    ("Karoubi envelope", "Karoubi 包络", "A", ""),
    ("2-category", "2-范畴", "A", ""),
    ("2-representation", "2-表示", "A", ""),
    ("fiat 2-category", "fiat 2-范畴", "B", "finite, injective, abelian, tensor 的缩写，保留 fiat"),
    ("abelianisation", "Abel 化", "B", ""),
    ("injective abelianisation", "单射 Abel 化", "B", ""),
    ("cell 2-representation", "胞腔 2-表示", "B", ""),
    ("H-cell", "H-胞腔", "B", ""),
    ("double centraliser theorem", "双中心化定理", "B", ""),
    ("asymptotic Hecke algebra", "渐近 Hecke 代数", "B", ""),
    ("asymptotic bicategory", "渐近双范畴", "B", ""),
    ("fusion category", "融合范畴", "A(frozen)", ""),
    ("modification", "修正", "B", "2-表示态射之间的态射"),
    ("Rouquier complex", "Rouquier 复形", "B", ""),
    ("singular Hecke category", "奇异 Hecke 范畴", "B", ""),
    ("Zamolodchikov relation", "Zamolodchikov 关系", "B", ""),
    ("Dynkin diagram", "Dynkin 图", "A", ""),
    ("torsion explosion", "挠爆炸", "B", "W §3.7 标题"),
    ("IC data", "IC 数据", "B", "IC 层附带的分次维数等信息"),
    ("stalk", "茎", "A", ""),
]

with open(os.path.join(W, "glossary.tsv"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("en\tzh\tbasis\tnote\n")
    for row in GLOSSARY:
        fh.write("\t".join(row) + "\n")

DEFS = [
    ("parity sheaf", "奇偶层", "$\Z$-分次有界可构造层复形，其各阶上同调层在每一轨道的奇偶性上交替消没（parity vanishing）；特征 p 下替代 IC 层。", "arXiv:1801.00896v1 §2.3", "按 JMW 定义"),
    ("Hecke category", "Hecke 范畴", "Coxeter 系 (W,S) 的 Hecke 代数的范畴化：几何上由旗簇上的奇偶层（或 Bott–Samelson 解消下的等变层）构成，图解上由生成元（红点、合并、分裂、着色顶点）与关系给出。", "arXiv:1801.00896v1 §3", "两化身等价（EW）"),
    ("p-canonical basis", "p-典范基", "把奇偶层构造的分解数按特征 p 取模所得的 Hecke 代数基；与 KL 基的差异度量分解定理在特征 p 的失效。", "arXiv:1801.00896v1 §3.6", ""),
    ("spherical module", "球模", "Hecke 代数由有限抛物子群（球子代数）诱导的模，几何上对应部分旗簇上的层。", "arXiv:1801.00896v1 §3.5", ""),
    ("fiat 2-category", "fiat 2-范畴", "有限（finite）、单射（injective）、Abel（abelian）、张量（tensor）的 2-范畴：Hom 范畴有限、有足够单射、Abel、且张量积双正合。", "arXiv:2608.19830v2 §2.2", "缩写保留 fiat"),
    ("injective abelianisation", "单射 Abel 化", "把 2-表示嵌入到该 2-范畴的单射 Abel 化中，使 2-表示成为余代数 1-态射上的余模范畴，从而可计算。", "arXiv:2608.19830v2 §3.2", ""),
    ("H-cell reduction", "H-胞腔归约", "把单传递 2-表示的研究归约到某个 H-胞腔上的 2-表示，消去大胞腔与其它胞腔的干扰。", "arXiv:2608.19830v2 §4.1", ""),
    ("asymptotic bicategory", "渐近双范畴", "Lusztig 渐近 Hecke 代数的范畴化；其 2-表示与相应 H-胞腔归约等价，从而把分类归约到渐近 Hecke 代数的单模。", "arXiv:2608.19830v2 §5.2", ""),
    ("bigrading", "双分次", "图解 Hecke 范畴的 $\Z^2$-分次：红点 (1,0)、终点 (0,1)、分裂 (0,-1)、合并 (-1,0)，2m 价顶点 (0,0)，V 中元素 (1,1)；原分次为 (m,n)↦m+n。", "arXiv:2305.08278v1 §1", ""),
]

with open(os.path.join(W, "definitions.tsv"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("term\tzh\t定义/接口\t来源\tnote\n")
    for row in DEFS:
        fh.write("\t".join(row) + "\n")

DOUBTS = [
    ("D01", "E 篇的 $\\HC$ 与 W 篇的 Hecke 范畴是否同一对象", "e01 / w05", "已解", "术语裁定", "同一；统一译「Hecke 范畴」，图解化身处加限定语"),
    ("D02", "modification 的译法", "m02", "已解", "术语裁定", "译「修正」，首次出现给英文"),
    ("D03", "torsion explosion 的译法", "w09", "已解", "术语裁定", "译「挠爆炸」"),
    ("D04", "Soergel-ification 的译法", "e02", "已解", "术语裁定", "译「Soergel 化」，不译作「Soergel 化」以外的说法"),
]
with open(os.path.join(W, "疑点清单.tsv"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write("id\t疑点\t位置\t状态\t归因\t下一步\n")
    for row in DOUBTS:
        fh.write("\t".join(row) + "\n")

SEG = [
    ("w01", 579, 781, 1, 3, "篇一引言：从 Maschke/Weyl 到模表示论与 IC 层，全文路线图"),
    ("w02", 782, 933, 4, 5, "§2 开头 + §2.1 Weil 猜想 + §2.2 分解定理"),
    ("w03", 934, 1105, 6, 7, "§2.3 奇偶层定义 + §2.4 相交形式"),
    ("w04", 1106, 1294, 8, 9, "§2.5 奇偶层例子与特征 p 下分解定理的失效"),
    ("w05", 1295, 1536, 10, 12, "§3 开头 + §3.1 Hecke 代数 + §3.2 几何化身"),
    ("w06", 1537, 1965, 13, 16, "§3.3 分解定理的作用 + §3.4 生成元与关系（前半）"),
    ("w07", 1966, 2309, 16, 17, "§3.4 生成元与关系（后半）"),
    ("w08", 2310, 2606, 18, 21, "§3.5 球模与反球模 + §3.6 p-典范基"),
    ("w09", 2607, 2870, 21, 23, "§3.7 挠爆炸 + §3.8 开问题"),
    ("w10", 2871, 3034, 24, 25, "§4 开头 + §4.1 经典 Koszul 对偶"),
    ("w11", 3035, 3184, 26, 30, "§4.2 幺半 Koszul 对偶 + §4.3 模 Koszul 对偶"),
    ("e01", 376, 419, 31, 32, "短札记导语 + §1 双分次与生成元双分次表"),
    ("e02", 420, 450, 32, 33, "§2 分类所有分次"),
    ("e03", 451, 507, 33, 34, "§3 分类幺半自等价"),
    ("e04", 508, 575, 34, 37, "§4 证明"),
    ("m01", 321, 490, 38, 43, "篇三引言 + §2 线性范畴与 2-范畴、Soergel 双模"),
    ("m02", 491, 676, 44, 48, "§3 2-表示论基本定义：2-表示、单射 Abel 化、胞腔、态射与修正"),
    ("m03", 677, 772, 49, 50, "§4 H-胞腔归约与双中心化定理"),
    ("m04", 773, 973, 51, 54, "§5 单传递 2-表示的分类：渐近 Hecke 代数、渐近双范畴、主定理"),
]
PLAN = []
for cid, a, b, p0, p1, desc in SEG:
    PLAN.append({"id": cid, "from": p0, "to": p1, "lines": f"{a}-{b}",
                 "src": {"w": "1801.00896/main.tex", "e": "2305.08278/SoergelRescalings.tex",
                         "m": "2608.19830/article_miemietz_arxiv.tex"}[cid[0]],
                 "desc": desc})
with open(os.path.join(W, "chunks.json"), "w", encoding="utf-8", newline="\n") as fh:
    json.dump(PLAN, fh, ensure_ascii=False, indent=1)
    fh.write("\n")
print("glossary", len(GLOSSARY), "defs", len(DEFS), "chunks", len(PLAN))

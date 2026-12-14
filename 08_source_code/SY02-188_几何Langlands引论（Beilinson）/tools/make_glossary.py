# -*- coding: utf-8 -*-
"""生成 glossary.tsv：按译名在译稿中的首次出现自动定位底本页码（据 \\ysrc 锚点）。
用法: python tools/make_glossary.py
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = os.path.join(ROOT, "源码", "chunks")
OUT = os.path.join(ROOT, "工程文件", "glossary.tsv")

TERMS = [
    ("自守形式", "automorphic forms"),
    ("整体域", "global field"),
    ("数域", "number field"),
    ("adele 环", "adele ring"),
    ("整 adele 环", "integral adeles"),
    ("位", "place"),
    ("约化群", "reductive group"),
    ("局部紧", "locally compact"),
    ("不变测度", "invariant measure"),
    ("半单", "semisimple"),
    ("酉表示", "unitary representation"),
    ("模形式", "modular forms"),
    ("全不连通", "totally disconnected"),
    ("局部常值", "locally constant"),
    ("开子群", "open subgroup"),
    ("同余条件", "congruence conditions"),
    ("有效除子", "effective divisor"),
    ("开邻域基", "basis of open neighbourhoods"),
    ("不可约表示", "irreducible representation"),
    ("不动向量", "fixed vector"),
    ("张量积", "tensor product"),
    ("曲线", "curve"),
    ("Hecke 代数", "Hecke algebra"),
    ("卷积", "convolution"),
    ("双不变", "bi-invariant"),
    ("紧支集", "compact support"),
    ("$\\delta$-测度", "delta measure"),
    ("范畴的等价", "equivalence of categories"),
    ("分裂", "split"),
    ("极大环面", "maximal torus"),
    ("Cartan 环面", "Cartan torus"),
    ("幂幺根", "unipotent radical"),
    ("Borel 子群", "Borel subgroup"),
    ("Weyl 群", "Weyl group"),
    ("余根格", "coroot lattice"),
    ("分圆特征", "cyclotomic character"),
    ("非分歧特征", "unramified character"),
    ("Satake 同构", "Satake isomorphism"),
    ("交换", "commutative"),
    ("正规代数函数", "regular algebraic functions"),
    ("根系", "root system"),
    ("对偶根系", "dual root system"),
    ("Langlands 对偶群", "Langlands dual group"),
    ("扭化版本", "twisted version"),
    ("线丛", "line bundle"),
    ("转移因子", "transition factors"),
    ("扭化层", "twisting sheaf"),
    ("等变", "equivariant"),
    ("形式丛", "bundle of forms"),
    ("模特征", "modulus character"),
    ("预 Hilbert 空间", "pre-Hilbert space"),
    ("旗流形", "flag variety"),
    ("带标记的旗", "marked flags"),
    ("诱导表示", "induced representation"),
    ("酉诱导", "unitary induction"),
    ("交织算子", "intertwining operators"),
    ("积分算子", "integral operator"),
    ("核", "kernel"),
    ("Satake 映射", "Satake morphism"),
    ("相对典范丛", "relative canonical bundle"),
    ("相对切丛", "relative tangent bundle"),
    ("竖直空间", "vertical space"),
    ("不变二次型", "invariant quadratic form"),
    ("附近循环", "nearby cycles"),
    ("纯度", "purity"),
    ("Lefschetz 算子", "Lefschetz operator"),
    ("主幂幺元", "principal nilpotent"),
    ("函子性原理", "functoriality principle"),
    ("对称幂", "symmetric powers"),
    ("类域论", "class field theory"),
    ("极大交换商", "maximal abelian quotient"),
    ("profinit 完备化", "profinite completion"),
    ("Galois 表示", "Galois representation"),
    ("自守谱", "automorphic spectrum"),
    ("Galois 谱", "Galois spectrum"),
    ("Frobenius 元", "Frobenius element"),
    ("Chebotarev 密度定理", "Chebotarev density theorem"),
    ("重数", "multiplicity"),
    ("Jordan--Hölder 因子", "Jordan–Hölder factors"),
    ("逐点共轭", "pointwise conjugate"),
    ("中心扩张", "central extension"),
    ("Heisenberg 扩张", "Heisenberg extension"),
    ("单连通", "simply connected"),
    ("$\\ell$-进表示", "ℓ-adic representation"),
    ("幂零元素", "nilpotent element"),
    ("Tate 模", "Tate module"),
    ("单位根", "roots of unity"),
    ("基本群", "fundamental group"),
    ("纯幂幺", "purely unipotent"),
    ("单值化", "monodromy"),
    ("几何组合学", "geometric combinatorics"),
    ("格", "lattice"),
    ("位似", "homothety"),
    ("剩余域", "residue field"),
    ("Bruhat–Tits 树", "Bruhat–Tits tree / building"),
    ("相邻", "neighbours"),
    ("末端", "ends"),
    ("轨道", "orbit"),
    ("球面", "sphere (of radius)"),
    ("环面", "torus"),
    ("ind-概形", "ind-scheme"),
    ("仿射概形", "affine scheme"),
    ("jet", "jets"),
    ("射影极限", "projective limit"),
    ("闭子概形", "closed subscheme"),
    ("形式光滑", "formally smooth"),
    ("约化", "reduced"),
    ("ind-约化", "ind-reduced"),
    ("Sato Grassmann 流形", "Sato Grassmannian"),
    ("连通分支", "connected component"),
    ("正锥", "positive cone"),
    ("抛物子群", "parabolic subgroup"),
    ("光滑纤维化", "smooth fibration"),
    ("射影簇", "projective variety"),
    ("仿射丛", "affine bundle"),
    ("截面", "section"),
    ("可构造层", "constructible sheaf"),
    ("局部系统", "local system"),
    ("反常层", "perverse sheaf"),
    ("摩天大楼层", "skyscraper sheaf"),
    ("不可约对象", "irreducible object"),
    ("延拓", "extension"),
    ("截断", "truncation"),
    ("全纯", "holonomic"),
    ("Hecke 算子", "Hecke operator"),
    ("Hecke 特征层", "Hecke eigensheaf"),
    ("Hecke 特征值", "Hecke eigenvalue"),
    ("$G$-丛", "G-bundle"),
]

def first_page(term):
    """按 c01..c05 顺序找首次出现，返回其前的最后一个 \\ysrc 页码。"""
    for fn in sorted(f for f in os.listdir(CH) if re.match(r"c\d+\.tex$", f)):
        s = open(os.path.join(CH, fn), encoding="utf-8").read()
        # 跳过宏定义行
        lines = s.split("\n")
        page = 0
        for ln in lines:
            m = re.search(r"\\ysrc\{(\d+)\}", ln)
            if m:
                page = int(m.group(1))
            if page and term in ln and not ln.lstrip().startswith("%"):
                return page, fn
    return None, None

rows = []
missing = []
for zh, en in TERMS:
    pg, fn = first_page(zh)
    if pg is None:
        missing.append(zh)
        continue
    rows.append((zh, en, pg))
rows.sort(key=lambda r: (r[2], len(r[0])))
with open(OUT, "w", encoding="utf-8") as f:
    f.write("术语\t译名\t首见页\n")
    for zh, en, pg in rows:
        f.write("%s\t%s\t%d\n" % (en, zh, pg))
print("rows:", len(rows), "missing:", missing)

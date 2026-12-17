#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 W06 术语对照表 data/w06_glossary.tsv。
主体从仓内 SY02-37（KW06 中译注本）的 GLOSSARY.tsv 取，首现页按 W06 底本核定；
该表未收但底本必需的词，作为本工程冻结稿补入（basis 注明）。
"""
from pathlib import Path
import csv, sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT.parents[1] / "08_source_code" / "SY02-37_电磁对偶与几何Langlands纲领（Kapustin–Witten）" / "工程文件" / "GLOSSARY.tsv"
OUT = ROOT / "data" / "w06_glossary.tsv"

# (SY02-37 GLOSSARY 的英文键, W06 首现页, 备注)
SELECT = [
 ("electric--magnetic duality", 31, ""),
 ("Montonen--Olive duality", 7, ""),
 ("S-duality", 13, ""),
 ("GNO dual group", 6, ""),
 ("Langlands dual group", 5, ""),
 ("complexified coupling", 21, ""),
 ("theta angle", 21, ""),
 ("$N=4$ supersymmetric Yang--Mills", 13, ""),
 ("supercharge", 16, ""),
 ("cohomology of $Q$", 17, ""),
 ("R-symmetry", 16, ""),
 ("twisting", 16, ""),
 ("topological field theory", 17, ""),
 ("Hitchin moduli space", 13, ""),
 ("Higgs bundle", 23, ""),
 ("hyper-Kähler manifold", 23, ""),
 ("sigma model", 13, ""),
 ("A-model", 24, ""),
 ("B-model", 24, ""),
 ("mirror symmetry", 13, ""),
 ("B-field", 45, ""),
 ("coisotropic", 44, ""),
 ("A-brane", 33, ""),
 ("B-brane", 33, ""),
 ("brane", 14, ""),
 ("boundary condition", 33, ""),
 ("zerobrane", 37, ""),
 ("canonical coisotropic A-brane", 45, "幻灯片写 canonical coisotropic brane β；这里按 GLOSSARY 的规范名给全称"),
 ("Wilson operator", 14, ""),
 ("'t Hooft operator", 14, ""),
 ("line operator", 26, ""),
 ("disorder operator", 28, ""),
 ("eigenbrane", 14, ""),
 ("electric eigenbrane", 14, ""),
 ("magnetic eigenbrane", 14, ""),
 ("Hecke eigensheaf", 42, ""),
 ("Hecke operator", 15, ""),
 ("Hecke modification", 42, "Witten 幻灯片写 Hecke transformation（Hecke 变换）；按 GLOSSARY 收 Hecke 修正"),
 ("monopole", 6, ""),
 ("geometric Langlands", 11, ""),
 ("Langlands program", 2, ""),
 ("D-module", 15, ""),
 ("flat connection", 9, ""),
 ("fundamental group", 14, ""),
 ("moduli space", 13, ""),
]

# 本工程冻结的新增词（SY02-37 GLOSSARY 未收）：(en, zh, first_slide, basis/备注)
ADD = [
 ("quadratic reciprocity", "二次互反律", 2, "数论通行译名；W06 冻结"),
 ("Fermat’s Last Theorem", "费马大定理", 2, "数论通行译名；W06 冻结（底本用弯撇号）"),
 ("Riemann surface", "黎曼面", 3, "W06 冻结；与 SY02-37 正文用词一致"),
 ("gauge group", "规范群", 5, "W06 冻结；SY02-37 GLOSSARY 用“规范群”"),
 ("magnetic monopole", "磁单极子", 6, "W06 冻结；GNO 上下文"),
 ("Langlands correspondence", "Langlands 对应", 9, "W06 冻结；SY02-37 正文同"),
 ("automorphic representation", "自守表示", 10, "W06 冻结；termbase confirmed（SY02-09）"),
 ("conformal blocks", "共形块", 10, "W06 冻结；仓内多工程同"),
 ("current algebra", "流代数", 10, "W06 冻结；SY02-37 正文同；格论物理的 current algebra"),
 ("level", "水平（level）", 11, "W06 冻结；仿射代数/critical level 语境，从 SY02-37 正文“水平 $k=-h$”"),
 ("topological twist", "拓扑扭化", 16, "W06 冻结；twisting 的细分"),
 ("Wilson loop", "Wilson 圈", 27, "W06 冻结；与 Wilson operator 区分：圈/一般线算子"),
 ("holonomy", "和乐（holonomy）", 27, "W06 冻结；SY02-37 正文保留 holonomy，本工程译和乐并首现附原文"),
 ("Dirac monopole", "Dirac 单极子", 29, "W06 冻结；与一般 magnetic monopole 区分"),
 ("Dirac monopole singularity", "Dirac 单极奇点", 29, "W06 冻结"),
 ("SYZ torus fibration", "SYZ 环面纤维化", 39, "W06 冻结；SYZ = Strominger–Yau–Zaslow"),
 ("Hecke transformation", "Hecke 变换（Hecke 修正）", 42, "Witten 原词；数学文献规范名为 Hecke modification，见 SY02-37 GLOSSARY"),
 ("noncommutative algebra", "非交换代数", 45, "W06 冻结；底本原文 noncommutative algebras"),
 ("algebra of differential operators", "微分算子代数", 45, "W06 冻结；SY02-37 GLOSSARY 有 sheaf of differential operators"),
 ("sheaf", "层", 45, "W06 冻结；底本原文 “sheaf” of β-α strings"),
]

HEADER = ["term_id","en","zh","first_slide","short_basis","source_row","definition"]


def main():
    rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig"), delimiter="\t"))
    idx = {}
    for i, r in enumerate(rows, 2):
        idx[r["英文"]] = (i, r)
    out = []
    tid = 0
    for en, slide, note in SELECT:
        if en not in idx:
            print("[missing SY02-37 key]", repr(en)); sys.exit(2)
        lineno, r = idx[en]
        tid += 1
        basis = "SY02-37 GLOSSARY L%d" % lineno + ("；" + note if note else "")
        out.append(["W06-T%02d" % tid, r["英文"], r["中文"], str(slide), basis, str(lineno), r.get("一句话定义", "")])
    for en, zh, slide, basis in ADD:
        tid += 1
        out.append(["W06-T%02d" % tid, en, zh, str(slide), basis, "", ""])
    OUT.parent.mkdir(exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(HEADER); w.writerows(out)
    print("[OK] glossary", len(out), "->", OUT)


if __name__ == "__main__":
    main()

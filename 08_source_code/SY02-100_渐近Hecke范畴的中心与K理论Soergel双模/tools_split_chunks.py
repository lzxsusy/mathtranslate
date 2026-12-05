# -*- coding: utf-8 -*-
"""SY02-100: 把两篇底本切成可独立翻译的块。

用法: python tools_split_chunks.py
产物:
  source/slices/<id>.tex     干净原文切片（核对用，只读）
  源码/chunks/<id>.tex        交给译者翻译的副本（初始内容与切片相同）
"""
import io, json, os, sys, shutil, pathlib

ROOT = pathlib.Path(__file__).resolve().parent            # 工程根
SRC  = ROOT / "source"
OUT  = ROOT / "源码" / "chunks"
SL   = SRC / "slices"

# 第一篇: tex_a/lusztig.tex 的行范围（1-based，含端点）
P1 = [
    ("c01", 57, 152,   "§1 Introduction（含 §1.1 猜想与背景、§1.2 本文结果、致谢）"),
    ("c02", 153, 270,  "§2 The asymptotic Hecke category（J-环与范畴构造）"),
    ("c03", 271, 355,  "§3.1 多融合范畴、§3.2 Drinfeld 中心、§3.3 H-胞归约（前半）"),
    ("c04", 356, 456,  "§3.4 有限 Weyl 群的中心、§3.5 例外胞"),
    ("c05", 457, 597,  "§4.1 二面体代数、§4.2 A_n 融合规则范畴、§4.3 偶部"),
    ("c06", 598, 717,  "§4.4 二面体群的渐近 Hecke 范畴、§4.5 A_n 融合规则范畴的中心（前半）"),
    ("c07", 718, 858,  "§4.6 Ad(C_n) 的中心（S-矩阵计算）"),
    ("c08", 859, 965,  "§5 类型 H_3 与 H_4（含 §5.1、§5.2 S-矩阵）"),
    ("c09", 966, 1123, "§6 无限 Coxeter 群中的例子（§6.1 a(1)-有限、§6.2 a(2)-有限）"),
]
# 第二篇: tex_b/Inhalt/*.tex（整文件，或文件内的行范围）
P2 = [
    ("d01", "intro.tex",                  1, 104, "§1 Introduction"),
    ("d02", "equivariantkmotives.tex",    1, 101, "§2 等变 K 理论与 K-母语的预备"),
    ("d03", "stratifiedkmotives.tex",     1, 147, "§3 分层等变 K-母题的预备"),
    ("d04", "flagvariety.tex",            1, 117, "§4 K 理论 Soergel 双模（前半）"),
    ("d05", "flagvariety.tex",          118, 230, "§4 K 理论 Soergel 双模（后半：卷积与 Erweiterungssatz）"),
    ("d06", "kmotivesonflagvarieties.tex", 1, 39, "§5 旗簇上的 K-母题与 K 理论 Soergel 双模"),
]


def read_lines(p):
    return io.open(p, encoding="utf-8").read().split("\n")


def slice_text(lines, a, b):
    seg = lines[a - 1:b]
    while seg and not seg[0].strip():
        seg.pop(0)
    while seg and not seg[-1].strip():
        seg.pop()
    return "\n".join(seg) + "\n"


def stats(txt):
    import re
    return dict(
        begins=len(re.findall(r"\\begin\{", txt)),
        ends=len(re.findall(r"\\end\{", txt)),
        labels=len(re.findall(r"\\label\{", txt)),
        refs=len(re.findall(r"\\ref\{|\\eqref\{|\\Autoref\{", txt)),
        cites=len(re.findall(r"\\cite", txt)),
        lines=txt.count("\n"),
    )


def main():
    SL.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    la = read_lines(SRC / "tex_a" / "lusztig.tex")
    man = {"卷": "SY02-100", "块": []}
    for cid, a, b, topic in P1:
        txt = slice_text(la, a, b)
        if "\\end{document}" in txt:
            txt = txt.split("\\end{document}")[0].rstrip() + "\n"
        (SL / (cid + ".tex")).write_text(txt, encoding="utf-8")
        shutil.copyfile(SL / (cid + ".tex"), OUT / (cid + ".tex"))
        man["块"].append(dict(id=cid, 篇=1, 原文文件="source/tex_a/lusztig.tex",
                              行范围=[a, b], 主题=topic, **stats(txt)))
    for cid, fn, a, b, topic in P2:
        lb = read_lines(SRC / "tex_b" / "Inhalt" / fn)
        txt = slice_text(lb, a, b)
        (SL / (cid + ".tex")).write_text(txt, encoding="utf-8")
        shutil.copyfile(SL / (cid + ".tex"), OUT / (cid + ".tex"))
        man["块"].append(dict(id=cid, 篇=2, 原文文件="source/tex_b/Inhalt/" + fn,
                              行范围=[a, b], 主题=topic, **stats(txt)))
    (ROOT / "工程文件" / "work" / "chunks.json").write_text(
        json.dumps(man, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for blk in man["块"]:
        print("%s %2d行 begin=%d end=%d lab=%d ref=%d cite=%d  %s" % (
            blk["id"], blk["lines"], blk["begins"], blk["ends"],
            blk["labels"], blk["refs"], blk["cites"], blk["主题"][:30]))


if __name__ == "__main__":
    main()

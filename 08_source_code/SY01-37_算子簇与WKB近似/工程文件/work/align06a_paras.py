# -*- coding: utf-8 -*-
import io, re, sys

PROJ = r"C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks"
DISPLAY = ("equation", "align", "gather", "alignat", "multline")


def blocks(lines):
    """return list of (begin_line_idx, end_line_idx_of_env, block_end_idx)"""
    out = []
    i = 0
    while i < len(lines):
        m = re.match(r"^\s*\\begin\{(" + "|".join(DISPLAY) + r")\}", lines[i])
        if m:
            env = m.group(1)
            j = i
            while j < len(lines) and not re.match(r"^\s*\\end\{" + env + r"\}", lines[j]):
                j += 1
            assert j < len(lines), "unclosed " + env
            end = j
            k = j + 1
            # allow \end{subequations} directly after
            while k < len(lines) and lines[k].strip() == "":
                k += 1
            if k < len(lines) and lines[k].strip() == r"\end{subequations}":
                end = k
            out.append((i, end))
            i = end + 1
        else:
            i += 1
    return out


def blank_after(lines, end):
    k = end + 1
    return k < len(lines) and lines[k].strip() == ""


def normalize(lines, truth):
    """force blank-after structure to match truth (list of bool, len == #blocks)"""
    bs = blocks(lines)
    assert len(bs) == len(truth), (len(bs), len(truth))
    out = []
    prev = 0
    for (b, e), want in zip(bs, truth):
        out.extend(lines[prev:e + 1])
        prev = e + 1
        k = prev
        while k < len(lines) and lines[k].strip() == "":
            k += 1
        if want:
            out.append("")
        prev = k
    out.extend(lines[prev:])
    return out


orig = io.open(PROJ + r"\orig_ch06a.tex", encoding="utf-8").read().split("\n")
tran = io.open(PROJ + r"\ch06a.tex", encoding="utf-8").read().split("\n")

ob = blocks(orig)
tb = blocks(tran)
truth = [blank_after(orig, e) for _, e in ob]
cur = [blank_after(tran, e) for _, e in tb]
print("orig blocks:", len(ob), "tran blocks:", len(tb))
for n, (t, c) in enumerate(zip(truth, cur), 1):
    flag = "" if t == c else "  <-- MISMATCH"
    print("block %2d  orig_blank=%-5s tran_blank=%-5s%s" % (n, t, c, flag))
new = normalize(tran, truth)
io.open(PROJ + r"\ch06a.tex", "w", encoding="utf-8").write("\n".join(new))
print("normalized; lines:", len(new))

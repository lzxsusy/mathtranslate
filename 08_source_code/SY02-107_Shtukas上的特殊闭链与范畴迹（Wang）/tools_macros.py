# -*- coding: utf-8 -*-
"""提取两篇论文的全部宏定义（含 \\nc 形式），列出同名冲突。"""
import re
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.abspath(__file__))
SR = os.path.join(ROOT, "源码", "源文")


def strip_comments(t):
    return "\n".join(ln for ln in t.splitlines() if not ln.lstrip().startswith("%"))


def grab(txt, pat):
    """取 \name{body}，body 用花括号配平。"""
    out = {}
    for m in re.finditer(pat, txt):
        name = m.group(1)
        j = m.end()
        while j < len(txt) and txt[j] in " \t\n":
            j += 1
        while j < len(txt) and txt[j] == "[":
            d = 0
            while j < len(txt):
                if txt[j] == "[":
                    d += 1
                elif txt[j] == "]":
                    d -= 1
                    if d == 0:
                        j += 1
                        break
                j += 1
            while j < len(txt) and txt[j] in " \t\n":
                j += 1
        if j >= len(txt) or txt[j] != "{":
            continue
        i = j
        d, j = 0, i
        while j < len(txt):
            if txt[j] == "\\":
                j += 2
                continue
            if txt[j] == "{":
                d += 1
            elif txt[j] == "}":
                d -= 1
                if d == 0:
                    break
            j += 1
        out.setdefault(name, []).append(txt[i + 1:j])
    return out


a = strip_comments(open(os.path.join(SR, "paperA.tex"), encoding="utf-8").read())
b = strip_comments(open(os.path.join(SR, "paperB.tex"), encoding="utf-8").read())
for f in ("mathfyz.sty", "mathzyw.sty", "envi.sty"):
    b += "\n" + strip_comments(open(os.path.join(SR, f), encoding="utf-8").read())

A = {}
A.update(grab(a, r"\\nc\{?\\([A-Za-z@]+)\}?"))
A.update(grab(a, r"\\(?:re)?newcommand\*?\{?\\([A-Za-z@]+)\}?(?:\[[^\]]*\])?(?:\[[^\]]*\])?"))
B = {}
B.update(grab(b, r"\\(?:re)?newcommand\*?\{?\\([A-Za-z@]+)\}?(?:\[[^\]]*\])?(?:\[[^\]]*\])?"))
B.update(grab(b, r"\\(?:re)?newcommand\*?\{?\\([A-Za-z@]+)\}?(?:\[[^\]]*\])?(?:\[[^\]]*\])?"))

print("A 宏:", len(A), " B 宏:", len(B))
common = sorted(set(A) & set(B))
print("同名:", len(common))
same, diff = [], []
for n in common:
    av, bv = A[n][-1], B[n][-1]
    (same if av.strip() == bv.strip() else diff).append(n)
print("同体:", len(same), same)
print("不同体:", len(diff))
for n in diff:
    print("  *", n)
    print("      A:", A[n][-1].strip()[:110].replace("\n", " "))
    print("      B:", B[n][-1].strip()[:110].replace("\n", " "))
with open(os.path.join(SR, "_macro_diff.txt"), "w", encoding="utf-8") as fh:
    for n in diff:
        fh.write(f"{n}\t{A[n][-1].strip()}\t{B[n][-1].strip()}\n")

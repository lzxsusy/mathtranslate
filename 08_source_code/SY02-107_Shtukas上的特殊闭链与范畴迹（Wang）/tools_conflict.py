# -*- coding: utf-8 -*-
"""检查两篇论文宏定义冲突（同名不同体），以及 \part、\numberwithin 等结构信息。"""
import re
import os
import collections

ROOT = os.path.dirname(os.path.abspath(__file__))
SR = os.path.join(ROOT, "源码", "源文")

DEF = re.compile(r"\\(?:re)?newcommand\*?\{?\\([A-Za-z@]+)\}?(?:\[(\d)\])?(?:\[([^\]]*)\])?\{(.*?)\}\s*$", re.M)


def defs_of(paths, label):
    out = collections.defaultdict(list)
    for p in paths:
        txt = open(os.path.join(SR, p), encoding="utf-8", errors="replace").read()
        # 去掉注释行
        lines = []
        for ln in txt.splitlines():
            if ln.lstrip().startswith("%"):
                continue
            lines.append(ln)
        txt = "\n".join(lines)
        for m in DEF.finditer(txt):
            name, nargs, opt, body = m.group(1), m.group(2), m.group(3), m.group(4)
            out[name].append((p, nargs, opt, body.strip()))
        for m in re.finditer(r"\\DeclareMathOperator\*?\{?\\([A-Za-z@]+)\}?\{(.*?)\}", txt, re.S):
            out[m.group(1)].append((p, None, None, "OPERATOR:" + m.group(2).strip()))
        for m in re.finditer(r"\\def\\([A-Za-z@]+)\s*\{", txt):
            out[m.group(1)].append((p, None, None, "DEF"))
    print(f"--- {label}: {len(out)} 个宏名 ---")
    return out


A = defs_of(["paperA.tex"], "A(paperA.tex)")
B = defs_of(["paperB.tex", "mathfyz.sty", "mathzyw.sty", "envi.sty"], "B(paperB+sty)")

common = sorted(set(A) & set(B))
print(f"同名宏 {len(common)} 个")
diff = []
for n in common:
    bodies = {b[3] for b in A[n]} | {b[3] for b in B[n]}
    if len(bodies) > 1:
        diff.append(n)
print("同名但定义不同:", len(diff))
for n in diff[:80]:
    print(" *", n, "| A:", A[n][0][3][:90], "| B:", B[n][0][3][:90])

for name, txt in [("paperA.tex", open(os.path.join(SR, "paperA.tex"), encoding="utf-8").read()),
                  ("paperB.tex", open(os.path.join(SR, "paperB.tex"), encoding="utf-8").read())]:
    print(f"=== {name} 结构 ===")
    print("  \\part{ :", len(re.findall(r"\\part\{", txt)))
    print("  \\numberwithin:", re.findall(r"\\numberwithin\{[^}]*\}\{[^}]*\}", txt))
    print("  \\newtheorem 数:", len(re.findall(r"\\newtheorem", txt)))
    print("  \\begin{theorem..} 类:", len(re.findall(r"\\begin\{(?:theorem|lemma|proposition|corollary|definition|remark|example|conjecture|claim)\}", txt)))
    print("  bibliography 命令:", re.findall(r"\\(?:bibliography\{[^}]*\}|bibliographystyle\{[^}]*\}|PrintBibliography|bib\{)", txt)[:6])
    print("  \\input/\\include:", re.findall(r"\\(?:input|include)\{[^}]*\}", txt)[:10])

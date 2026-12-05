# -*- coding: utf-8 -*-
"""把两篇源文切成 前导区/正文，并抽取宏定义块（去掉 \\usepackage 行）。"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.abspath(__file__))
SR = os.path.join(ROOT, "源码", "源文")


def read(p):
    return open(os.path.join(SR, p), encoding="utf-8", errors="replace").read().replace("\r\n", "\n")


def split_doc(txt):
    i = txt.index("\\begin{document}")
    j = txt.rindex("\\end{document}")
    return txt[:i], txt[i + len("\\begin{document}"):j]


def strip_usepackage(block):
    """删掉 \\usepackage{...}/\\usepackage[...]{...} 行与 \\documentclass 行。"""
    out, i = [], 0
    lines = block.split("\n")
    k = 0
    while k < len(lines):
        ln = lines[k]
        s = ln.strip()
        if s.startswith("\\documentclass") or s.startswith("\\usepackage"):
            # 处理跨行 usepackage
            joined = s
            while joined.count("{") > joined.count("}") and k + 1 < len(lines):
                k += 1
                joined += " " + lines[k].strip()
            out.append("% [已上移导言区] " + joined)
        else:
            out.append(ln)
        k += 1
    return "\n".join(out)


for tag, f in (("A", "paperA.tex"), ("B", "paperB.tex")):
    txt = read(f)
    pre, body = split_doc(txt)
    open(os.path.join(SR, f"_pre_{tag}.tex"), "w", encoding="utf-8", newline="\n").write(strip_usepackage(pre))
    open(os.path.join(SR, f"_body_{tag}.tex"), "w", encoding="utf-8", newline="\n").write(body)
    print(tag, "preamble", len(pre), "body", len(body))
    # 列出用到的包
    pk = re.findall(r"\\usepackage(?:\[([^\]]*)\])?\{([^}]*)\}", pre)
    print("  packages:", ", ".join(f"{b}[{a}]" if a else b for a, b in pk))

# -*- coding: utf-8 -*-
r"""SY22-13 公式保真审计（tools_checkchunks.py 的补充/交叉核对）。

本稿的 \eqn...\eqalign 已由 tools_split.py 规范成 equation+aligned 环境；本脚本独立抽取：
  * equation / gather / align 等编号环境体（含 \label、\\、\nonumber）
  * 其余文本中的行内 $...$，以及 mbox 内字样（保留原样）
只屏蔽 \text/\mbox/\hbox 里的人话、折叠空白，不改任何数学符号。
用法：python 工程文件/work/tools_matheq.py [-v]
"""
import io
import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
SRCDIR = os.path.join(WORK, "src_chunks")
CHUNKS = os.path.join(ROOT, "源码", "chunks")

DISPLAY_ENVS = ("equation", "equation*", "align", "align*", "eqnarray", "eqnarray*",
                "gather", "gather*", "multline", "multline*")


def strip_notes(t):
    out, i = [], 0
    while True:
        m = re.search(r"\\zhnote\s*\{", t[i:])
        if not m:
            out.append(t[i:])
            break
        out.append(t[i:i + m.start()])
        j, depth = i + m.end(), 1
        while j < len(t) and depth > 0:
            c = t[j]
            if c == "\\":
                j += 2
                continue
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            j += 1
        i = j
    return "".join(out)


def norm(s):
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\\(?:text|mbox|hbox)\{(?:[^{}]|\{[^{}]*\})*\}", "", s)
    return re.sub(r"\s+", " ", s).strip()


def extract(t):
    bodies = []
    t2 = t
    for env in DISPLAY_ENVS:
        pat = re.compile(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (re.escape(env), re.escape(env)), re.S)
        while True:
            m = pat.search(t2)
            if not m:
                break
            bodies.append(norm(m.group(1)))
            t2 = t2[:m.start()] + " " + t2[m.end():]
    # 无编号 $$...$$ 与 \[...\] 也是行间数学体；先摘出再扫行内 $...$。
    for pat in (re.compile(r"\$\$(.*?)\$\$", re.S), re.compile(r"\\\[(.*?)\\\]", re.S)):
        while True:
            m = pat.search(t2)
            if not m:
                break
            bodies.append(norm(m.group(1)))
            t2 = t2[:m.start()] + " " + t2[m.end():]
    inline = []
    i = 0
    while i < len(t2):
        if t2[i] == "$" and (i == 0 or t2[i - 1] != "\\"):
            j = i + 1
            while j < len(t2):
                if t2[j] == "$" and t2[j - 1] != "\\":
                    break
                j += 1
            if j < len(t2):
                inline.append(norm(t2[i + 1:j]))
                i = j + 1
                continue
        i += 1
    return bodies, inline


def strip_comments(t):
    return re.sub(r"(?m)(?<!\\)%.*$", "", t)


def canon(s):
    rules = [
        (r"\\beq(?![A-Za-z])", r"\\begin{equation}"),
        (r"\\eeq(?![A-Za-z])", r"\\end{equation}"),
        (r"\\be(?![A-Za-z])", r"\\begin{equation}"),
        (r"\\ee(?![A-Za-z])", r"\\end{equation}"),
        (r"\\ba(?![A-Za-z])", r"\\begin{aligned}"),
        (r"\\ea(?![A-Za-z])", r"\\end{aligned}"),
        (r"\\nn(?![A-Za-z])", r"\\nonumber"),
    ]
    for old, new in rules:
        s = re.sub(old, new, s)
    return s


def main():
    verbose = "-v" in sys.argv
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if args:
        ids = set(a[:-4] if a.endswith(".tex") else a for a in args)
        plan = [c for c in plan if c["id"] in ids]
    total_disp = total_inl = fails = 0
    for c in plan:
        cid = c["id"]
        S = strip_notes(canon(strip_comments(io.open(os.path.join(SRCDIR, cid + "_src.tex"), encoding="utf-8").read())))
        T = strip_notes(canon(strip_comments(io.open(os.path.join(CHUNKS, cid + ".tex"), encoding="utf-8").read())))
        ds, ins = extract(S)
        dt, int_ = extract(T)
        ok = True
        for label, a, b in (("display", ds, dt), ("inline", ins, int_)):
            ca, cb = Counter(a), Counter(b)
            if ca != cb:
                ok = False
                fails += 1
                print("FAIL %s %s: source-only %d, translated-only %d" % (cid, label, sum((ca - cb).values()), sum((cb - ca).values())))
                if verbose:
                    for k in list(ca - cb)[:5]:
                        print("   SRC:", k[:200])
                    for k in list(cb - ca)[:5]:
                        print("   TRN:", k[:200])
        total_disp += len(dt)
        total_inl += len(int_)
        if ok:
            print("PASS %s  display=%d inline=%d" % (cid, len(dt), len(int_)))
    print("\n合计：行间公式体 %d 条，行内数学 %d 条；失败 %d" % (total_disp, total_inl, fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

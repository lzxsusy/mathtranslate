# -*- coding: utf-8 -*-
r"""SY22-04 公式保真审计（tools_checkchunks.py 的补充）。

tools_checkchunks 只比对 $...$ 与 equation/align 等标准环境；本稿沿用了底本的
\be...\ee 自定义宏（式 (2)(3)(4)(5)(6)(8)(10)(16)），正则看不到它们。本脚本把
源块与译块中下列全部数学体抽出并逐条比对（只屏蔽 \text/\mbox/\hbox 里的人话、
折叠空白，不改任何符号）：

  * \be ... \ee 之间的整段（含 \label、\ba/\ea、array、includegraphics）
  * equation / equation* / align / align* 环境体
  * 其余文本中的行内 $...$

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
    # \be ... \ee（注意 \be 是自定义宏，不是 \begin）
    for m in re.finditer(r"\\be(?![A-Za-z])(.*?)\\ee(?![A-Za-z])", t, re.S):
        bodies.append(norm(m.group(1)))
    t2 = re.sub(r"\\be(?![A-Za-z])(.*?)\\ee(?![A-Za-z])", " ", t, flags=re.S)
    for env in ("equation", "equation*", "align", "align*"):
        pat = re.compile(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (re.escape(env), re.escape(env)), re.S)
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


def main():
    verbose = "-v" in sys.argv
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    total_disp = total_inl = fails = 0
    for c in plan:
        cid = c["id"]
        S = strip_notes(strip_comments(io.open(os.path.join(SRCDIR, cid + "_src.tex"), encoding="utf-8").read()))
        T = strip_notes(strip_comments(io.open(os.path.join(CHUNKS, cid + ".tex"), encoding="utf-8").read()))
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
    print("\n合计：行间/宏公式体 %d 条，行内数学 %d 条；失败 %d" % (total_disp, total_inl, fails))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

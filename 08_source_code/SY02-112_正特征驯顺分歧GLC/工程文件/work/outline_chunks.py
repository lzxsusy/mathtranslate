# -*- coding: utf-8 -*-
"""打印每块的节标题与定理类环境首句，供写契约/提示词。"""
import os
import re

WORK = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(WORK, "src_chunks")
ENVS = r"(theorem|lemma|prop|corollary|definition|remark|examples|question|idea|computation)"


def main():
    for cid in ["ch%02d" % i for i in range(1, 11)]:
        p = os.path.join(SRC, cid + ".tex")
        lines = open(p, encoding="utf-8").read().splitlines()
        print("\n" + "=" * 20, cid, "=" * 20)
        for i, ln in enumerate(lines):
            s = ln.strip()
            if s.startswith("\\section") or s.startswith("\\subsection"):
                print("  %s" % s[:150])
            m = re.match(r"\\begin\{%s\}" % ENVS, s)
            if m:
                j = i + 1
                buf = []
                while j < len(lines) and len(" ".join(buf)) < 260:
                    t = lines[j].strip()
                    if t and not t.startswith("\\"):
                        buf.append(t)
                    j += 1
                print("    [%s] %s" % (m.group(1), " ".join(buf)[:240]))


if __name__ == "__main__":
    main()

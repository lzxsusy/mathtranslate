# -*- coding: utf-8 -*-
"""核对带号公式：底本每页行首独占的 (N.M.K) 与译文 \\tag{N.M.K} 逐块比对。

用法：python tools/check_eqnum.py [--verbose]
退出码：0 表示没有缺号/多号，1 表示有差异。
"""
import io
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "chunks")
BLOCKS = os.path.normpath(os.path.join(ROOT, "..", "..", "..", "..", "_底本",
                                       "SY02-25", "ch_blocks"))

NUM = r"(?:\d+\.\d+\.\d+|A\.\d+\.\d+|[A-Z]\.\d+\.\d+)"
SRC_RE = re.compile(r"^\(" + NUM + r"\)\s*$")
TAG_RE = re.compile(r"\\tag\{(" + NUM + r")\}")


def source_numbers(block):
    path = os.path.join(BLOCKS, block + ".txt")
    if not os.path.exists(path):
        return None
    out = []
    for line in io.open(path, encoding="utf-8"):
        m = SRC_RE.match(line.strip())
        if m:
            out.append(line.strip()[1:-1])
    return out


def tex_numbers(block):
    path = os.path.join(SRC, block + ".tex")
    text = io.open(path, encoding="utf-8").read()
    return TAG_RE.findall(text)


def main():
    verbose = "--verbose" in sys.argv
    blocks = sorted(f[:-4] for f in os.listdir(SRC) if f.endswith(".tex"))
    bad = 0
    for b in blocks:
        src = source_numbers(b)
        tex = tex_numbers(b)
        if src is None:
            print("[skip] %s：无原文块" % b)
            continue
        cs, ct = set(src), set(tex)
        missing = sorted(cs - ct)
        extra = sorted(ct - cs)
        if missing:
            bad += 1
            print("[差异] %s  原书 %d 个 / 译文 %d 个" % (b, len(src), len(tex)))
            if missing:
                print("    缺：%s" % " ".join(missing))
            if extra:
                print("    多：%s" % " ".join(extra))
        elif verbose:
            print("[OK] %s  %d" % (b, len(src)))
    print("--------------------------------------------------------------")
    print("带号公式比对：%d 块，有差异 %d 块" % (len(blocks), bad))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

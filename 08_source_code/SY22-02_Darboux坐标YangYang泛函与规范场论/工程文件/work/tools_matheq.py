# -*- coding: utf-8 -*-
r"""公式审计（多重集口径）：源块与译块的公式片段集合必须完全一致。

与 tools_checkchunks.py 的差别：这里只盯公式，并且把"缺失/多出"逐条列出来（带计数），
方便定位到底是哪个 $...$ 被拆、被并、被改宏。用中文改写时行内公式在句中的**位置可以变**
（中文语序不同），所以不比对顺序，只比对多重集——这与 04_playbook 的机器判据一致。

用法：python 工程文件/work/tools_matheq.py [ch01 ...]
"""
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tools_checkchunks as T  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "工程文件", "work", "src_chunks")
DST = os.path.join(ROOT, "源码", "chunks")


def segs(path, is_dst):
    raw, stripped = T.load(path)
    if is_dst:
        stripped = T.strip_macro_calls(stripped, "zhnote")
    return [re.sub(r"\s+", "", s) for s in T.math_segments(stripped)]


def main():
    ids = sys.argv[1:] or ["ch%02d" % i for i in range(1, 9)]
    bad = 0
    tot = 0
    for cid in ids:
        sp = os.path.join(SRC, cid + "_src.tex")
        dp = os.path.join(DST, cid + ".tex")
        a, b = segs(sp, False), segs(dp, True)
        tot += len(a)
        ca, cb = Counter(a), Counter(b)
        extra, missing = cb - ca, ca - cb
        if extra or missing:
            bad += 1
            print(cid, "FAIL  公式片段 原文 %d / 译文 %d" % (len(a), len(b)))
            for k, v in list(missing.items())[:8]:
                print("   缺少 x%d  %r" % (v, k[:110]))
            for k, v in list(extra.items())[:8]:
                print("   多出 x%d  %r" % (v, k[:110]))
        else:
            print(cid, "OK  公式片段 %d 条，与原文一致" % len(a))
    print("块数 %d，不一致 %d，公式片段合计 %d" % (len(ids), bad, tot))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

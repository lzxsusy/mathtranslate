#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""SY02-54 chunk 静态检查：括号/$ 平衡、环境配对、页锚单调、无 markdown 围栏。"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHUNKS = os.path.join(HERE, "..", "源码", "chunks")


def check(path):
    src = open(path, encoding="utf-8").read()
    name = os.path.basename(path)
    errs = []

    if "```" in src:
        errs.append("含 markdown 围栏")
    if "\\documentclass" in src:
        errs.append("含 \\documentclass")
    # $ 计数（忽略转义 \$）
    dollars = len(re.findall(r"(?<!\\)\$", src))
    if dollars % 2:
        errs.append("$ 个数为奇数 (%d)" % dollars)
    # 花括号平衡
    depth = 0
    for ch in re.sub(r"\\[{}]", "", src):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
        if depth < 0:
            errs.append("花括号提前闭合")
            break
    if depth != 0:
        errs.append("花括号不平衡 (depth=%d)" % depth)
    # 环境配对
    begins = re.findall(r"\\begin\{(\w+\*?)\}", src)
    ends = re.findall(r"\\end\{(\w+\*?)\}", src)
    if sorted(begins) != sorted(ends):
        from collections import Counter
        cb, ce = Counter(begins), Counter(ends)
        diff = {k: (cb[k], ce[k]) for k in set(cb) | set(ce) if cb[k] != ce[k]}
        errs.append("环境不配对: %s" % diff)
    # 页锚
    anchors = [int(m) for m in re.findall(r"\\ysrc\{(\d+)\}", src)]
    if anchors != sorted(anchors):
        errs.append("\\ysrc 非单调: %s" % anchors)
    if len(anchors) != len(set(anchors)):
        errs.append("\\ysrc 有重复")
    # 公式编号
    tags = re.findall(r"\\tag\{([\d.]+)\}", src)
    eqs = len(re.findall(r"\\begin\{equation\}", src))
    if len(tags) != eqs:
        errs.append("equation %d 个但 tag %d 个" % (eqs, len(tags)))
    return errs, anchors, len(tags), len(src.splitlines())


def main():
    total_bad = 0
    for p in sorted(glob.glob(os.path.join(CHUNKS, "ch-*.tex"))):
        errs, anchors, ntags, nlines = check(p)
        page = "%d–%d" % (anchors[0], anchors[-1]) if anchors else "?"
        status = "OK  " if not errs else "FAIL"
        print("%s %-14s %3d 行  页 %-7s 公式 %2d %s" % (
            status, os.path.basename(p), nlines, page, ntags, "; ".join(errs)))
        total_bad += bool(errs)
    print("\n%d 个文件有问题" % total_bad)
    sys.exit(1 if total_bad else 0)


if __name__ == "__main__":
    main()

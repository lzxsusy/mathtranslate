#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""扫描 xelatex 日志，按验收口径统计问题数。

用法:
    python scan_log.py [log文件名，默认 main.log]
"""
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = sys.argv[1] if len(sys.argv) > 1 else "main.log"
ROOT = os.path.dirname(os.path.dirname(HERE))          # SY02-115_.../
LOGP = os.path.join(ROOT, "源码", NAME)

PATTERNS = [
    ("error", re.compile(r"^!", re.M)),
    ("file-line 错误", re.compile(r"^\./.*:\d+: ", re.M)),
    ("Overfull \\hbox", re.compile(r"^Overfull \\hbox", re.M)),
    ("Overfull \\vbox", re.compile(r"^Overfull \\vbox", re.M)),
    ("Missing character", re.compile(r"^Missing character", re.M)),
    ("未定义引用", re.compile(r"Reference `[^']*' on page \d+ undefined", re.M)),
    ("未定义文献", re.compile(r"Citation `[^']*' on page \d+ undefined", re.M)),
    ("未定义控制序列", re.compile(r"Undefined control sequence", re.M)),
    ("重复 label", re.compile(r"Label `[^']*' multiply defined", re.M)),
    ("Underfull \\hbox", re.compile(r"^Underfull \\hbox", re.M)),
]


def main():
    with io.open(LOGP, encoding="utf-8", errors="replace") as fh:
        log = fh.read()
    pages = re.findall(r"Output written on \S+ \((\d+) pages", log)
    print("日志: %s" % LOGP)
    print("页数: %s" % (pages[-1] if pages else "?"))
    print("-" * 60)
    bad = 0
    lines = log.split("\n")
    for name, pat in PATTERNS:
        hits = [(i + 1, l) for i, l in enumerate(lines) if pat.search(l)]
        flag = "" if name in ("Underfull \\hbox",) else ("  <== 必须为 0" if hits else "  OK")
        print("%-18s %3d%s" % (name, len(hits), flag))
        if hits and name != "Underfull \\hbox":
            bad += len(hits)
            for ln, txt in hits[:8]:
                print("      L%-6d %s" % (ln, txt[:150]))
    print("-" * 60)
    print("验收结论: %s" % ("全部通过" if bad == 0 else "有 %d 处问题" % bad))


if __name__ == "__main__":
    main()

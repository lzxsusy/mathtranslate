# -*- coding: utf-8 -*-
"""核对每节的编号公式个数与 work/STRUCTURE.md 的计划一致。

用法（工程根）：
    PYTHONUTF8=1 python 工程文件/tools/check_formulas.py
    PYTHONUTF8=1 python 工程文件/tools/check_formulas.py s02

计划：s01 0、s02 2、s03 0、s04 5、s05 1、s06 0。
另外统计 \\[ … \\] 展示公式与 tikzcd/amscd 交换图的个数，仅作报表。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHUNKS = ROOT / "源码" / "chunks"
PLAN = {"s01": 0, "s02": 2, "s03": 0, "s04": 5, "s05": 1, "s06": 0}


def scan(path):
    text = path.read_text(encoding="utf-8")
    return {
        "equation": len(re.findall(r"\\begin\{equation\}", text)),
        "display": len(re.findall(r"\\\[", text)),
        "tikzcd": len(re.findall(r"\\begin\{tikzcd\}", text)),
        "cd": len(re.findall(r"\\begin\{CD\}", text)),
    }


def main():
    names = sys.argv[1:] or list(PLAN)
    bad = 0
    print("| 节 | equation | 计划 | \\[ … \\] | tikzcd | CD |")
    print("| --- | --- | --- | --- | --- | --- |")
    for n in names:
        p = CHUNKS / ("%s.tex" % n)
        if not p.exists():
            print("| %s | 缺失 | - | - | - | - |" % n)
            bad += 1
            continue
        c = scan(p)
        ok = c["equation"] == PLAN[n]
        if not ok:
            bad += 1
        print("| %s | %d | %d%s | %d | %d | %d |" % (
            n, c["equation"], PLAN[n], "" if ok else " ✗", c["display"], c["tikzcd"], c["cd"]))
    print("\n编号公式计划：%s" % ("全部一致" if bad == 0 else "%d 节不一致" % bad))
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检测并修复"整篇双反斜杠"的块文件（写文件时多转义一层）。

判定：`\\\\[A-Za-z]`（两个反斜杠 + 字母）出现次数远多于 `\\[A-Za-z]`（单个）。
修复：全部 `\\\\` -> `\\`（LaTeX 源码中成对出现，整体折半即还原；
原文本里的换行 \\\\、矩阵行分隔、tikzcd 行分隔本来写作 \\\\\\\\，折半后正好）。
"""
import os, re, sys

CH = r"C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\源码\chapters"
PAIR = re.compile(r"(?<!\\)\\\\[A-Za-z@]")      # 恰好两个反斜杠+字母
ONE = re.compile(r"(?<!\\)\\[A-Za-z@]")          # 恰好一个反斜杠+字母（排除上面）


def scan(path):
    t = open(path, encoding="utf-8").read()
    d = len(PAIR.findall(t))
    o = len([m for m in ONE.finditer(t)])
    return t, d, o


def main():
    fix = "--fix" in sys.argv
    for fn in sorted(os.listdir(CH)):
        if not fn.endswith(".tex"):
            continue
        p = os.path.join(CH, fn)
        t, d, o = scan(p)
        doubled = d > 5 and d > o
        print(f"{fn:<18} double={d:<5} single={o:<5} {'DOUBLED' if doubled else 'ok'}")
        if doubled and fix:
            t2 = t.replace("\\\\", "\\")
            open(p, "w", encoding="utf-8", newline="\n").write(t2)
            t3, d2, o2 = scan(p)
            print(f"   fixed -> double={d2} single={o2}")


if __name__ == "__main__":
    main()

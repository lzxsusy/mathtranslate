#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查单个 .tex 文件的结构性错误：花括号、$、\\begin/\\end、\\left/\\right 配对。"""
import sys, re, os

def check(path):
    txt = open(path, encoding="utf-8").read()
    # 去掉注释（保留 \% 转义）
    txt_nc = re.sub(r"(?<!\\)%.*", "", txt)
    problems = []
    # 花括号
    depth = 0
    for i, ch in enumerate(txt_nc):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth < 0:
                problems.append(f"多余的 '}}'，位置 {i}")
                depth = 0
    if depth != 0:
        problems.append(f"花括号不平衡，差 {depth}")
    # $（排除 \$ 和 $$）
    dollars = [m.start() for m in re.finditer(r"(?<!\\)\$", txt_nc)]
    if len(dollars) % 2 != 0:
        problems.append(f"$ 个数为奇数（{len(dollars)}）")
    # begin/end
    begins = re.findall(r"\\begin\{([^}]+)\}", txt_nc)
    ends = re.findall(r"\\end\{([^}]+)\}", txt_nc)
    from collections import Counter
    cb, ce = Counter(begins), Counter(ends)
    for env, n in cb.items():
        if ce.get(env, 0) != n:
            problems.append(f"环境 {env}: begin {n} / end {ce.get(env,0)}")
    for env, n in ce.items():
        if cb.get(env, 0) != n:
            problems.append(f"环境 {env}: begin {cb.get(env,0)} / end {n}")
    # left/right
    if len(re.findall(r"\\left\b", txt_nc)) != len(re.findall(r"\\right\b", txt_nc)):
        problems.append("\\left/\\right 数量不等")
    return problems

if __name__ == "__main__":
    paths = sys.argv[1:]
    bad = 0
    for p in paths:
        probs = check(p)
        if probs:
            bad += 1
            print(f"[FAIL] {os.path.basename(p)}")
            for x in probs:
                print("   ", x)
        else:
            print(f"[ok] {os.path.basename(p)}")
    sys.exit(1 if bad else 0)

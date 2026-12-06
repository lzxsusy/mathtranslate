#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""align_pages.py — 词级贪心对齐，确定每页在 TeX 源中的起始字符位置。

输出 work/page_offsets.json: {"1": 12345, ...}（PDF 页 → TeX 字符偏移）
"""
import argparse
import json
import re
import sys
from pathlib import Path

import fitz

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

BLANK_ARG = ("ref", "eqref", "label", "cite", "thmref", "lemref", "propref",
             "corref", "conjref", "remref", "qthmref", "questref", "secref",
             "propconstrref", "lemconstrref", "nocite", "begin", "end",
             "bibitem", "input", "include", "usepackage", "documentclass")


def clean_tex(src):
    """把 TeX 中与文字无关的部分抹成空格（保持字符偏移不变）。"""
    s = list(src)
    n = len(s)

    def blank(a, b):
        for k in range(a, min(b, n)):
            if s[k] != "\n":
                s[k] = " "

    i = 0
    while i < n:
        if s[i] == "%":
            j = src.find("\n", i)
            j = n if j < 0 else j
            blank(i, j)
            i = j
        elif s[i] == "\\":
            m = re.match(r"\\([A-Za-z]+)\*?", src[i:])
            if m:
                name = m.group(1)
                end = i + m.end()
                blank(i, end)
                if name in BLANK_ARG:
                    k = end
                    while k < n and s[k] in " \t\n":
                        k += 1
                    if k < n and s[k] == "[":
                        d, k = 1, k + 1
                        while k < n and d:
                            d += (s[k] == "[") - (s[k] == "]")
                            k += 1
                        blank(end, k)
                    k2 = k
                    while k2 < n and s[k2] in " \t\n":
                        k2 += 1
                    if k2 < n and s[k2] == "{":
                        d, k2 = 1, k2 + 1
                        while k2 < n and d:
                            d += (s[k2] == "{") - (s[k2] == "}")
                            k2 += 1
                        blank(k, k2)
                    i = k2
                else:
                    i = end
            else:
                i += 1
        else:
            i += 1
    return "".join(s)


def tex_tokens(src):
    c = clean_tex(src)
    toks = [(m.group(0).lower(), m.start()) for m in re.finditer(r"[A-Za-z]{3,}", c)]
    # 大写开头的控制序列 = 排版时会印成文字的算子名（\\QCoh, \\IndCoh, \\Bun …）
    for m in re.finditer(r"\\([A-Z][A-Za-z]{2,})", src):
        toks.append((m.group(1).lower(), m.start()))
    toks.sort(key=lambda t: t[1])
    return toks


def page_words(text):
    text = re.sub(r"-\s*\n\s*", "", text)          # 行末连字符
    text = re.sub(r"[ﬁﬂﬀﬃ]", lambda m: {"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff",
                                        "ﬃ": "ffi"}[m.group(0)], text)
    return [w.lower() for w in re.findall(r"[A-Za-z]{3,}", text)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--src", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    W = Path(args.out) / "工程文件/work"
    W.mkdir(parents=True, exist_ok=True)

    doc = fitz.open(args.pdf)
    src = Path(args.src).read_text(encoding="utf-8", errors="replace")
    T = tex_tokens(src)
    P = []
    for i in range(doc.page_count):
        for w in page_words(doc[i].get_text("text")):
            P.append((w, i + 1))
    n, m = len(P), len(T)
    print(f"PDF 词 {n}，TeX 词 {m}")

    WD = 80
    i = j = 0
    pairs = []
    while i < n and j < m:
        if P[i][0] == T[j][0]:
            pairs.append((i, j))
            i += 1
            j += 1
            continue
        best = None
        for di in range(1, WD + 1):
            if i + di + 2 >= n:
                break
            for dj in range(1, WD + 1):
                if j + dj + 2 >= m:
                    break
                if (P[i + di][0] == T[j + dj][0]
                        and P[i + di + 1][0] == T[j + dj + 1][0]
                        and P[i + di + 2][0] == T[j + dj + 2][0]):
                    cost = di + dj
                    if best is None or cost < best[0]:
                        best = (cost, di, dj)
            if best and best[0] == 2:
                break
        if best:
            i += best[1]
            j += best[2]
        else:
            i += 1
            j += 1
    print(f"对齐 {len(pairs)} 对（PDF 长词覆盖率 {len(pairs)/n:.1%}）")

    first = {}
    for pi, tj in pairs:
        pg = P[pi][1]
        if pg not in first:
            first[pg] = T[tj][1]
    offsets, last = {}, 0
    nohit = []
    for p in range(1, doc.page_count + 1):
        if p in first:
            offsets[p] = first[p]
            last = first[p]
        else:
            offsets[p] = last
            nohit.append(p)
    print(f"无对齐词的页：{nohit}")
    (W / "page_offsets.json").write_text(
        json.dumps({str(k): v for k, v in offsets.items()}, ensure_ascii=False, indent=1),
        encoding="utf-8")
    print("写出 work/page_offsets.json")


if __name__ == "__main__":
    main()

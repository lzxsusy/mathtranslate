#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""收尾统计：成品页数/字节/sha256、日志计数、块数、汉字数、资产条数。"""
import hashlib
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "源码"
OUT = ROOT / "成品" / "SY02-100_渐近Hecke范畴的中心与K理论Soergel双模.pdf"
WORK = ROOT / "工程文件" / "work"


def log_stats(p):
    if not p.exists():
        return None
    t = p.read_text(encoding="utf-8", errors="replace")
    return dict(
        err=len(re.findall(r"(?m)^!", t)),
        ovh=len(re.findall(r"Overfull \\hbox", t)),
        ovv=len(re.findall(r"Overfull \\vbox", t)),
        miss=len(re.findall(r"Missing character", t)),
        undef=len(re.findall(r"LaTeX Warning: (?:Reference|Citation).*undefined", t)),
        pages=int(m.group(1)) if (m := re.search(r"Output written on [\w]+\.pdf \((\d+) pages?", t)) else 0,
    )


def count_rows(p):
    if not p.exists():
        return 0
    lines = [l for l in p.read_text(encoding="utf-8", errors="replace").splitlines() if l.strip()]
    return max(0, len(lines) - 1)


def main():
    data = OUT.read_bytes() if OUT.exists() else b""
    import fitz

    pages = fitz.open(OUT).page_count if OUT.exists() else 0
    cjk = 0
    zhnotes = 0
    chunks = sorted(SRC.glob("chunks/*.tex"))
    for f in chunks:
        t = f.read_text(encoding="utf-8", errors="replace")
        cjk += len(re.findall(r"[\u4e00-\u9fff]", t))
        zhnotes += len(re.findall(r"\\zhnote\{", t))
    print("== 成品 ==")
    print("pages=%d bytes=%d sha256=%s" % (pages, len(data), hashlib.sha256(data).hexdigest()[:16]))
    print("== 编译日志 ==")
    for name in ("main.log", "main2.log"):
        s = log_stats(SRC / name)
        print(name, s)
    print("== 源码 ==")
    print("chunks=%d zhnotes=%d cjk=%d" % (len(chunks), zhnotes, cjk))
    print("== 资产 ==")
    print("glossary=%d definitions=%d doubts=%d " % (
        count_rows(WORK / "glossary.tsv"), count_rows(WORK / "definitions.tsv"),
        count_rows(WORK / "疑点清单.tsv")))
    cards = sorted((ROOT / "资料卡").glob("*"))
    print("cards=%d %s" % (len(cards), [c.name for c in cards]))


if __name__ == "__main__":
    main()

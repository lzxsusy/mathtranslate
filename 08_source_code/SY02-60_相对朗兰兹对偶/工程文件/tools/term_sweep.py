#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""术语扫描：找出 A 级术语的中文译名未用、仍以拉丁原文出现在正文里的地方。

只统计「正文可见」的拉丁词：先去掉注释、\label/\ref/\cite/\index/\term 参数、
数学环境（$...$、\\[...\\]、equation 环境）、以及 \term{}{} 的第二个参数。
用法：python 工程文件/tools/term_sweep.py [--fix] [chNN ...]
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CH = ROOT / "源码" / "chunks"
GLOSS = ROOT / "工程文件" / "work" / "glossary.tsv"

CMD_ARG = re.compile(r"\\(?:label|ref|eqref|cite[a-z]*|index|term|input|begin|end)\*?(?:\[[^\]]*\])?\{[^}]*\}")


def load_terms():
    out = []
    for ln in GLOSS.read_text(encoding="utf-8").splitlines():
        p = ln.split("\t")
        if len(p) >= 3 and p[2] == "A" and p[0] and not p[0].startswith("#"):
            out.append((p[0].strip(), p[1].strip()))
    return out


def prose(text: str) -> str:
    t = "\n".join(re.sub(r"(?<!\\)%.*", "", ln) for ln in text.split("\n"))
    t = re.sub(r"\\begin\{equation\*?\}.*?\\end\{equation\*?\}", " ", t, flags=re.S)
    t = re.sub(r"\\\[.*?\\\]", " ", t, flags=re.S)
    t = re.sub(r"\$[^$]*\$", " ", t)
    t = CMD_ARG.sub(" ", t)
    return t


def main(argv):
    terms = load_terms()
    only = [a for a in argv if re.fullmatch(r"ch\d+", a)]
    files = sorted(CH.glob("ch*.tex"))
    if only:
        files = [f for f in files if f.stem in only]
    total = 0
    for f in files:
        t = prose(f.read_text(encoding="utf-8", errors="replace"))
        hits = []
        for en, zh in terms:
            n = len(re.findall(r"(?<![A-Za-z])" + re.escape(en) + r"(?![A-Za-z])", t, re.I))
            if n:
                hits.append((en, zh, n))
        if hits:
            total += sum(h[2] for h in hits)
            print(f"{f.stem}: " + "; ".join(f"{en}×{n}" for en, zh, n in hits[:12]))
    print(f"-- 正文残留 A 级拉丁术语 {total} 处")


if __name__ == "__main__":
    main(sys.argv[1:])

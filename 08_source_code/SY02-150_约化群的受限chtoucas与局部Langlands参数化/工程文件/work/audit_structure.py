#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""audit_structure.py — 结构与编号机械审计（SY02-147）

比对「原文 source_fr.tex」与「译文 源码/chunks/*.tex」的结构量：
节/小节数、定理类环境数、xymatrix 数、bibitem 数、\cite 数、
\zhnote 数、\ysrc 覆盖、可疑串（bG、Qℓ、TODO、待填、????）。

用法（工程根）：
    python 工程文件/work/audit_structure.py
退出码：0 = 无硬违规；1 = 有硬违规。
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
SRC = os.path.join(ROOT, "源码")
WORK = os.path.join(HERE)

PATTERNS = {
    "section": r"\\section\*?\{",
    "subsection": r"\\subsection\*?\{",
    "thm": r"\\begin\{thm\}",
    "prop": r"\\begin\{prop\}",
    "lem": r"\\begin\{lem\}",
    "defn": r"\\begin\{def[in]\}",
    "rem": r"\\begin\{rem\}",
    "equation": r"\\begin\{(?:gather|equation|align)\}",
    "xymatrix": r"\\xymatrix",
    "cite": r"\\cite\{",
    "bibitem": r"\\bibitem",
    "zhnote": r"\\zhnote\{",
    "ysrc": r"\\ysrc\{",
}


def count(text, key):
    return len(re.findall(PATTERNS[key], text))


def main() -> int:
    src = open(os.path.join(WORK, "source_fr.tex"), encoding="utf-8").read()
    # 原文正文止于 thebibliography；参考文献单列
    body = src[: src.find("\\begin{thebibliography}")]
    chunks = {os.path.basename(p)[:-4]: open(p, encoding="utf-8").read()
              for p in sorted(glob.glob(os.path.join(SRC, "chunks", "ch*.tex")))}
    tr = "\n".join(chunks.values())
    try:
        tr += open(os.path.join(SRC,'front','引言.tex'),encoding='utf-8').read()
    except Exception:
        pass
    refs = open(os.path.join(SRC, "refs.tex"), encoding="utf-8").read()

    rows = []
    hard = 0
    print("== 结构量（原文正文 / 译文 ） ==")
    for key in ("section", "subsection", "thm", "prop", "lem", "defn", "rem", "equation", "xymatrix"):
        a, b = count(body, key), count(tr, key)
        flag = "" if a == b else "  <-- 不一致"
        if key in ("section", "xymatrix", "thm", "prop", "lem", "defn") and a != b:
            hard += 1
        print(f"  {key:10s} {a:4d} / {b:4d}{flag}")
        rows.append((key, a, b))

    print("== 文献 ==")
    print(f"  bibitem   原文 {count(src, 'bibitem')} / refs.tex {count(refs, 'bibitem')}")
    print(f"  cite      原文 {count(src, 'cite')} / 译文 {count(tr, 'cite')}")
    if count(refs, "bibitem") != count(src, "bibitem"):
        hard += 1

    print("== 译注与页锚 ==")
    print(f"  zhnote {count(tr, 'zhnote')} 条；ysrc {count(tr, 'ysrc')} 处（覆盖 {len(chunks)} 块）")
    print(f"  汉字数 {len(re.findall(r'[\u4e00-\u9fff]', tr))}")

    print("== 可疑串（应为 0，除注明） ==")
    checks = {
        "bG/bT/bZ 提取残留": r"\bbG\b|\bbT\b|\bbZ\b",
        "Qℓ 伪记号": r"Qℓ",
        "TODO/待填/TBD": r"TODO|待填|TBD|⟨",
        "问号占位": r"\?\?\?\?",
        "英文整段残留（>=40 连续英文词）": r"(?:\b[A-Za-z]{2,}\b[ ,.;:()]*){40,}",
    }
    for name, pat in checks.items():
        hits = re.findall(pat, tr)
        flag = "" if not hits else f"  <-- {len(hits)} 处"
        if hits:
            hard += 1
        print(f"  {name}: {len(hits)}{flag}")

    print("\n== 逐块 ==")
    for cid, text in chunks.items():
        print(f"  {cid}: {len(text):6d} 字符, {len(re.findall(r'[\u4e00-\u9fff]', text)):5d} 汉字, "
              f"ysrc {count(text,'ysrc'):2d}, zhnote {count(text,'zhnote'):2d}, xymatrix {count(text,'xymatrix')}")
    print("\n结果:", "PASS" if hard == 0 else f"FAIL（{hard} 项硬违规）")
    return 0 if hard == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

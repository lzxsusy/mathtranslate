#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""第二卷单章 / 单组文件编译自检（vol1 版 check_chapter.py 的 vol2 版）。

用法（在 DAG-数译/ 下运行）：
    python tools/check_chapter2.py ch01
    python tools/check_chapter2.py ch01 --tag ch01a --units INTRO,01,02,03,04,05 --offset 0
    python tools/check_chapter2.py ch06 --tag ch06b --units 04,05,06,07,A,B,C --offset 3
    python tools/check_chapter2.py front --files preface,introduction,part1-intro,part2-intro

输出 build/checks2/<tag>/_check_<tag>.pdf 与 .log；0 error 退出码 0。
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XELATEX = Path(r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe")


def unit_file(ch: str, unit: str) -> str:
    num = int(ch[2:])
    if unit == "INTRO":
        return f"src/vol2/{ch}/sec-{num:02d}-intro"
    if unit in ("A", "B", "C"):
        return f"src/vol2/{ch}/sec-{num:02d}-{unit}"
    return f"src/vol2/{ch}/sec-{num:02d}-{int(unit):02d}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("chapter", help="ch01 … ch09 / front")
    ap.add_argument("--tag", default=None)
    ap.add_argument("--units", default=None, help="如 INTRO,01,02")
    ap.add_argument("--files", default=None, help="相对 src/vol2 的 .tex 列表")
    ap.add_argument("--offset", type=int, default=0, help="起始节号之前已有多少节")
    ap.add_argument("--keep", action="store_true")
    args = ap.parse_args()

    ch = args.chapter
    tag = args.tag or ch
    outdir = ROOT / "build" / "checks2" / tag
    outdir.mkdir(parents=True, exist_ok=True)
    tmpname = f"_check2_{tag}.tex"
    tmp = ROOT / tmpname

    body: list[str] = [
        "\\documentclass[UTF8,fontset=none,11pt,a4paper,openany]{ctexbook}",
        "\\input{src/vol2/preamble}",
        "\\begin{document}",
    ]
    if args.files:
        for f in [x.strip() for x in args.files.split(",") if x.strip()]:
            body.append(f"\\input{{src/vol2/{f}}}")
    elif args.units:
        body += [
            f"\\setcounter{{chapter}}{{{int(ch[2:]) - 1}}}",
            "\\chapter{编译检查}",
            f"\\setcounter{{section}}{{{args.offset}}}",
        ]
        for u in [x.strip() for x in args.units.split(",") if x.strip()]:
            body.append(f"\\input{{{unit_file(ch, u)}}}")
    else:
        body.append(f"\\input{{src/vol2/{ch}/{ch}}}")
    body.append("\\end{document}")
    tmp.write_text("\n".join(body) + "\n", encoding="utf-8")

    try:
        for i in range(2):
            r = subprocess.run(
                [str(XELATEX), "-interaction=nonstopmode", "-halt-on-error",
                 f"-output-directory={outdir}", tmpname],
                cwd=ROOT, capture_output=True, text=True, errors="replace",
                timeout=900,
            )
            print(f"[pass {i+1}] exit={r.returncode}", flush=True)
            if r.returncode != 0:
                break
        log = outdir / f"_check2_{tag}.log"
        if not log.exists():
            print("没有生成 log，检查 xelatex 路径")
            sys.exit(1)
        txt = log.read_text(encoding="utf-8", errors="replace")
        errs = re.findall(r"^! .*$", txt, re.M)
        warns = re.findall(r"^LaTeX Warning: .*$", txt, re.M)
        missing = re.findall(r"Missing character:.*", txt)
        pdf = outdir / f"_check_{tag}.pdf"
        pages = "?"
        if pdf.exists():
            try:
                import pymupdf
                pages = pymupdf.open(pdf).page_count
            except Exception:
                pass
        print(f"页数={pages} 错误={len(errs)} 警告={len(warns)} 缺字={len(missing)}")
        for e in errs[:20]:
            print("  ", e)
        for m in missing[:10]:
            print("  ", m)
        if errs:
            sys.exit(1)
    finally:
        if not args.keep and tmp.exists():
            tmp.unlink()


if __name__ == "__main__":
    main()

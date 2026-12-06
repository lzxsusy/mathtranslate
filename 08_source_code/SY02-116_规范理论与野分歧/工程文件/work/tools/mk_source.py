# -*- coding: utf-8 -*-
"""SY02-116 预处理：源码转 UTF-8、按行切成 src_chunks、EPS 转 PDF。

用法：python mk_source.py
"""
import os
import re
import subprocess

WORK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # 工程文件/work
ROOT = os.path.dirname(os.path.dirname(WORK))                        # 工程根
SRC_RAWTEX = os.path.join(WORK, "arXiv源.tex")
SRCDIR = os.path.join(ROOT, "源码")
CHUNKDIR = os.path.join(WORK, "src_chunks")
FIGDIR = os.path.join(SRCDIR, "图")

CHUNKS = [
    ("ch01", 95, 276),    # §1 Introduction
    ("ch02", 277, 523),   # §2.1 Preliminaries
    ("ch03", 524, 752),   # §2.2 Stokes Rays / §2.3 Enlarging The Sector
    ("ch04", 753, 887),   # §2.4 Stokes Matrices / §2.5 Classification
    ("ch05", 888, 1095),  # §2.6 A More Global View / §2.7 Topological Interpretation
    ("ch06", 1096, 1273), # §2.8 Isomonodromic Deformation / §2.9 Strategy
    ("ch07", 1274, 1567), # §3 intro / §3.1 / §3.2 前半
    ("ch08", 1568, 1891), # §3.2 后半 / §3.3 / §3.4
    ("ch09", 1892, 2078), # §4 intro / §4.1 / §4.2
    ("ch10", 2079, 2330), # §4.3 / §4.4
    ("ch11", 2331, 2555), # §4.5 / §4.6
    ("ch12", 2556, 2681), # §5 intro（四个基本事实）
    ("ch13", 2682, 2905), # §5.1
    ("ch14", 2906, 3209), # §5.2 / §5.3
    ("ch15", 3210, 3448), # §5.4 / §5.5
    ("ch16", 3449, 3642), # §6 intro / §6.1
    ("ch17", 3643, 3780), # §6.2（上）
    ("ch18", 3781, 3981), # §6.2（下）
    ("ch19", 3982, 4178), # 附录 A
]


def read_src():
    raw = open(SRC_RAWTEX, "rb").read()
    try:
        txt = raw.decode("utf-8")
    except UnicodeDecodeError:
        txt = raw.decode("latin-1")
    return txt, raw


def main():
    txt, raw = read_src()
    lines = txt.replace("\r\n", "\n").split("\n")
    print(f"源码 {len(lines)} 行，{len(raw)} 字节")

    # 1) UTF-8 全本（图路径改写在第 3 步另做，这里只做编码）
    utf8_path = os.path.join(WORK, "wild_utf8.tex")
    with open(utf8_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))
    print("写出", utf8_path)

    # 2) 切成 src_chunks
    os.makedirs(CHUNKDIR, exist_ok=True)
    for cid, a, b in CHUNKS:
        seg = lines[a - 1:b]
        head = f"% [SY02-116] 原文切片 {cid}：arXiv:0710.0631v1 源码第 {a}–{b} 行（1-based）\n"
        with open(os.path.join(CHUNKDIR, f"{cid}.tex"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(head)
            fh.write("\n".join(seg))
            if not seg or not seg[-1].endswith("\n"):
                fh.write("\n")
        print(f"  {cid}: {a}-{b}  {b - a + 1} 行")

    # 3) EPS -> PDF
    os.makedirs(FIGDIR, exist_ok=True)
    gs = None
    for cand in ("gswin64c", "gswin32c", "gs"):
        try:
            subprocess.run([cand, "--version"], capture_output=True, check=True)
            gs = cand
            break
        except Exception:
            continue
    print("ghostscript:", gs)
    raw_eps = os.path.join(WORK, "src_raw")
    for n in range(1, 8):
        src = os.path.join(raw_eps, f"wild{n}.eps")
        if not os.path.exists(src):
            src2 = os.path.join(FIGDIR, f"wild{n}.eps")
            src = src2 if os.path.exists(src2) else src
        out = os.path.join(FIGDIR, f"wild{n}.pdf")
        if gs:
            subprocess.run([gs, "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER",
                            "-sDEVICE=pdfwrite", "-dEPSCrop", "-dPDFSETTINGS=/prepress",
                            f"-sOutputFile={out}", src], check=False)
        print("  ", os.path.basename(out), os.path.getsize(out) if os.path.exists(out) else "MISSING")


if __name__ == "__main__":
    main()

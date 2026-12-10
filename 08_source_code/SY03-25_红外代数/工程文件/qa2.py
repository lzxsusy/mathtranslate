#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""GMW2 合稿 QA：编译 + 编号对账 + 页数/汉字体检 + 长句审计 + 逐块体检。

用法（任意目录）：
    python 工程文件/qa2.py            # 编译三遍并全项体检
    python 工程文件/qa2.py --no-build # 不重编，只读现有 main.log / main.pdf
"""
import os
import re
import subprocess
import sys
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
SRC = os.path.join(PROJ, "源码")
CHUNKS = os.path.join(SRC, "chunks")
ORIG = os.path.normpath(os.path.join(
    PROJ, "..", "..", "00_原文", "GMW2_1506.04087", "1506.04087v1.pdf"))
MANIFEST = os.path.join(HERE, "chunk_manifest.tsv")
XELATEX = shutil.which("xelatex") or \
    r"C:\Users\admin\AppData\Local\Programs\MiKTeX\miktex\bin\x64\xelatex.exe"

CJK = re.compile(r"[一-鿿]")
TEXCMD = re.compile(r"\\[a-zA-Z@]+\*?(?:\[[^\]]*\])?(?:\{[^{}]*\})?")


BUILDDIR = os.path.join(HERE, "work", "build_full")
PDF = os.path.join(BUILDDIR, "main.pdf")


def build(n=3):
    if n:
        subprocess.run(["bash", os.path.join(HERE, "build.sh")],
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    log = os.path.join(BUILDDIR, "main.log")
    if not os.path.exists(log):
        return {"errors": ["main.log 不存在"], "pages": None, "overfull_total": 0,
                "overfull_gt3": [], "undefined_ref": 0, "undefined_ref_names": [],
                "undefined_cite": 0, "dup_labels": [], "missing_fig": [], "todo": 0}
    txt = open(log, encoding="utf-8", errors="replace").read()
    errors = [l for l in txt.splitlines() if l.startswith("!")]
    over = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", txt)
    over_big = sorted({float(x) for x in over if float(x) > 3}, reverse=True)
    undef = re.findall(r"Reference `([^']+)' on page", txt)
    cite = len(re.findall(r"Citation `[^']+' on page", txt))
    dup = re.findall(r"LaTeX Warning: Label `([^']+)' multiply defined", txt)
    mfig = re.findall(r"File `([^']+)' not found", txt)
    pages = re.search(r"Output written on main\.pdf \((\d+) pages", txt)
    todo = 0
    for f in sorted(os.listdir(CHUNKS)):
        if f.endswith(".tex"):
            t = open(os.path.join(CHUNKS, f), encoding="utf-8", errors="replace").read()
            todo += t.count("TODO")
    return {"errors": errors, "overfull_total": len(over), "overfull_gt3": over_big,
            "undefined_ref": len(undef),
            "undefined_ref_names": sorted(set(undef))[:15],
            "undefined_cite": cite, "dup_labels": sorted(set(dup)),
            "missing_fig": sorted(set(mfig))[:10], "todo": todo,
            "pages": int(pages.group(1)) if pages else None}


def eqnums(pdf_path):
    try:
        import fitz
    except ImportError:
        print("!! 未安装 pymupdf")
        return {}
    from collections import defaultdict
    doc = fitz.open(pdf_path)
    got = defaultdict(set)
    pat = re.compile(r"^\(\s*(\d+|[A-G])\s*\.\s*(\d+)\s*\)$")
    for page in doc:
        lines = defaultdict(list)
        for w in page.get_text("words"):
            lines[round(w[1] / 3.0)].append(w)
        for ws in lines.values():
            ws.sort(key=lambda w: w[0])
            m = pat.match(ws[-1][4])
            if m:
                got[m.group(1)].add(int(m.group(2)))
    return {k: sorted(v) for k, v in got.items()}


def compare():
    ours = eqnums(PDF)
    theirs = eqnums(ORIG) if os.path.exists(ORIG) else {}
    rep = []
    for sec in sorted(set(ours) | set(theirs), key=lambda s: (len(s), s)):
        o, t = set(ours.get(sec, [])), set(theirs.get(sec, []))
        rep.append((sec, len(t), len(o), sorted(t - o), sorted(o - t)))
    return rep


def manifest_rows():
    rows = []
    for line in open(MANIFEST, encoding="utf-8"):
        line = line.rstrip("\n")
        if not line or line.startswith("#"):
            continue
        p = line.split("\t")
        if len(p) < 6:
            continue
        rows.append(dict(name=p[0], pages=p[1], neq_exp=int(p[3]), nfig_exp=int(p[4]),
                         cjk_min=int(p[5])))
    return rows


def chunk_stats():
    out = []
    for r in manifest_rows():
        f = os.path.join(CHUNKS, r["name"] + ".tex")
        rec = dict(r, missing=not os.path.exists(f), neq=0, nfig=0, cjk=0, todo=0)
        if rec["missing"]:
            out.append(rec)
            continue
        t = open(f, encoding="utf-8", errors="replace").read()
        rec["neq"] = len(re.findall(
            r"\\begin\{(?:equation|align|gather|multline)\*?\}", t))
        rec["nfig"] = (t.count("\\insfig") + 2 * t.count("\\instwofigs")
                       + 3 * t.count("\\insthreefigs") + t.count("\\includegraphics"))
        rec["cjk"] = len(CJK.findall(t))
        rec["todo"] = t.count("TODO")
        out.append(rec)
    return out


def long_sentences(limit=60):
    """按 。！？ 切句，剔除 LaTeX 命令与 $…$，统计过长句。"""
    bad = []
    for f in sorted(os.listdir(CHUNKS)):
        if not f.endswith(".tex"):
            continue
        t = open(os.path.join(CHUNKS, f), encoding="utf-8", errors="replace").read()
        t = re.sub(r"%.*", "", t)
        t = re.sub(r"\$[^$]*\$", "X", t)
        t = TEXCMD.sub(" ", t)
        for s in re.split(r"[。！？]", t):
            n = len(CJK.findall(s)) + len(re.findall(r"[A-Za-z]", s))
            if n >= limit:
                bad.append((n, f, s.strip()[:80]))
    bad.sort(reverse=True)
    return bad


def main():
    b = build(0 if "--no-build" in sys.argv else 3)
    print("=" * 66)
    print("编译：%s 页" % (b["pages"] if b["pages"] is not None else "?"))
    print("error：%d 处" % len(b["errors"]))
    for e in b["errors"][:10]:
        print("   ", e)
    print("overfull 总数 %d，其中 >3pt：%d 处 %s"
          % (b["overfull_total"], len(b["overfull_gt3"]), b["overfull_gt3"][:10]))
    print("undefined ref：%d %s" % (b["undefined_ref"], b["undefined_ref_names"]))
    print("undefined cite：%d" % b["undefined_cite"])
    print("重复 label：%d %s" % (len(b["dup_labels"]), b["dup_labels"][:10]))
    print("缺图：%d %s" % (len(b["missing_fig"]), b["missing_fig"]))
    print("chunk 内残留 TODO：%d 处" % b["todo"])
    print("=" * 66)
    rep = compare()
    miss_tot = sum(len(x[3]) for x in rep)
    extra_tot = sum(len(x[4]) for x in rep)
    print("编号对账：原文 %d 式 / 译文 %d 式，缺 %d 多 %d"
          % (sum(x[1] for x in rep), sum(x[2] for x in rep), miss_tot, extra_tot))
    for sec, nt, no, miss, extra in rep:
        if miss or extra:
            print("  %-2s %3d/%3d 缺%s 多%s" % (sec, nt, no, miss[:12], extra[:12]))
    print("=" * 66)
    rows = chunk_stats()
    done = [r for r in rows if not r["missing"]]
    cjk = sum(r["cjk"] for r in done)
    print("逐块体检：%d/%d 块有译文，合计汉字 %d"
          % (len(done), len(rows), cjk))
    for r in rows:
        if r["missing"]:
            print("  %-6s 缺文件" % r["name"])
            continue
        flags = []
        if r["neq"] != r["neq_exp"]:
            flags.append("式%d/%d" % (r["neq"], r["neq_exp"]))
        if r["nfig"] != r["nfig_exp"]:
            flags.append("图%d/%d" % (r["nfig"], r["nfig_exp"]))
        if r["cjk"] < r["cjk_min"]:
            flags.append("汉字%d<%d" % (r["cjk"], r["cjk_min"]))
        if r["todo"]:
            flags.append("TODO%d" % r["todo"])
        if flags:
            print("  %-6s %-8s %s" % (r["name"], r["pages"], " ".join(flags)))
    print("=" * 66)
    bad = long_sentences()
    print("长句审计（≥60 字）：%d 句" % len(bad))
    for n, f, s in bad[:20]:
        print("  %3d 字 %-10s %s" % (n, f, s))
    return 0


if __name__ == "__main__":
    sys.exit(main())

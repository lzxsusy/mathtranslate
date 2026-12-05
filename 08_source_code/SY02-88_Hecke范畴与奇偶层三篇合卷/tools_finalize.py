# -*- coding: utf-8 -*-
"""编译、续页、合并 SY02-88 成品，并统计 error / Overfull / Missing character。

用法: python tools_finalize.py
"""
import hashlib
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码")
WORK = os.path.join(ROOT, "工程文件", "work")
OUTDIR = os.path.join(ROOT, "成品")
PY = sys.executable
XELATEX = "xelatex"
GS = r"C:\Users\admin\AppData\Local\Programs\gs\gs10.08.0\bin\gs.exe"


def run(cmd, cwd=None):
    p = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return p.returncode, p.stdout.decode("utf-8", "replace")


def build(starts):
    rc, out = run([PY, os.path.join(ROOT, "tools_build_main.py"), "--starts", starts], cwd=ROOT)
    if rc:
        print(out)
        raise SystemExit("build failed")


def convert_eps():
    fig = os.path.join(ROOT, "source", "2305.08278", "fig")
    for f in sorted(os.listdir(fig)):
        if f.lower().endswith(".eps"):
            out = os.path.join(fig, f[:-4] + ".pdf")
            if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(os.path.join(fig, f)):
                continue
            rc, o = run([GS, "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=pdfwrite",
                         "-dEPSCrop", "-sOutputFile=" + out, os.path.join(fig, f)])
            print("eps->pdf", f, "rc=", rc)


def compile_all(name):
    for i in range(3):
        rc, out = run([XELATEX, "-interaction=nonstopmode", "-halt-on-error=false", name + ".tex"], cwd=SRC)
    log = os.path.join(SRC, name + ".log")
    txt = open(log, encoding="utf-8", errors="replace").read() if os.path.exists(log) else ""
    errs = re.findall(r"^! .*$", txt, re.M)
    over = len(re.findall(r"^Overfull \\hbox", txt, re.M))
    miss = len(re.findall(r"^Missing character", txt, re.M))
    pdf = os.path.join(SRC, name + ".pdf")
    pages = 0
    try:
        import fitz
        pages = fitz.open(pdf).page_count
    except Exception as e:
        print("pdf read fail", e)
    print(f"{name}: pages={pages} errors={len(errs)} overfull={over} missing={miss}")
    for e in errs[:8]:
        print("  ERR", e[:160])
    return pages, errs, over, miss, txt


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    convert_eps()
    # 第一轮：拿篇一页数
    build("1,31,38")
    nw, we, wo, wm, wlog = compile_all("main_w")
    # 第二轮：篇二从 nw+1 起
    build(f"1,{nw + 1},{nw + 31}")
    ne, ee, eo, em, elog = compile_all("main_e")
    # 第三轮：篇三从 nw+ne+1 起
    build(f"1,{nw + 1},{nw + ne + 1}")
    ne2, ee2, eo2, em2, elog2 = compile_all("main_e")
    nm, me, mo, mm, mlog = compile_all("main_m")
    if ne2 != ne:
        print("WARN: 篇二页数在改页起点后变化", ne, ne2)
        build(f"1,{nw + 1},{nw + ne2 + 1}")
        ne2, ee2, eo2, em2, elog2 = compile_all("main_e")
    json.dump([1, nw + 1, nw + ne2 + 1], open(os.path.join(WORK, "page_starts.json"), "w"))

    import fitz
    out = fitz.open()
    for n in ("main_w", "main_e", "main_m"):
        d = fitz.open(os.path.join(SRC, n + ".pdf"))
        out.insert_pdf(d)
        d.close()
    title = "SY02-88_Hecke范畴与奇偶层三篇译注"
    dest = os.path.join(OUTDIR, title + ".pdf")
    out.set_metadata({"title": "Hecke 范畴与奇偶层：三篇译文与注释",
                      "author": "Geordie Williamson; Ben Elias; Vanessa Miemietz; 译：数译"})
    out.save(dest, garbage=4, deflate=True)
    total = out.page_count
    out.close()
    data = open(dest, "rb").read()
    h = hashlib.sha256(data).hexdigest()
    print(f"成品 {dest}\n  pages={total} bytes={len(data)} sha256={h}")
    rep = os.path.join(WORK, "编译报告.txt")
    with open(rep, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"篇一 pages={nw} errors={len(we)} overfull={wo} missing={wm}\n")
        fh.write(f"篇二 pages={ne2} errors={len(ee2)} overfull={eo2} missing={em2}\n")
        fh.write(f"篇三 pages={nm} errors={len(me)} overfull={mo} missing={mm}\n")
        fh.write(f"合计 pages={total} bytes={len(data)} sha256={h}\n")
        for tag, errs in (("W", we), ("E", ee2), ("M", me)):
            for e in errs:
                fh.write(f"{tag} ERR {e}\n")
    print("report ->", rep)


if __name__ == "__main__":
    main()

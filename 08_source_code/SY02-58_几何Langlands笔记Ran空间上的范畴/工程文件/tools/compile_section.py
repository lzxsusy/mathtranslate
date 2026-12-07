# -*- coding: utf-8 -*-
"""单节试编译：把 preamble/macros/一节的 tex 放进临时目录，用 xelatex 跑两遍。

用法：
    python tools/compile_section.py s03            # 试编译 s03
    python tools/compile_section.py --all          # 逐节试编译
    python tools/compile_section.py s03 --passes 3
退出码 0 表示该节 0 error。
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "源码"
CHUNKS = SRC / "chunks"
XELATEX = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe"


def run_one(chunk, passes=2, keep=True):
    tmp = Path(tempfile.mkdtemp(prefix="trial_%s_" % chunk))
    for f in ("preamble.tex", "macros.tex"):
        shutil.copy2(SRC / f, tmp / f)
    shutil.copy2(CHUNKS / ("%s.tex" % chunk), tmp / "chunk.tex")
    (tmp / "trial.tex").write_text(
        "\\documentclass[11pt,a4paper]{article}\n"
        "\\input{preamble.tex}\n\\begin{document}\n\\input{chunk.tex}\n\\end{document}\n",
        encoding="utf-8")
    env = dict(**__import__("os").environ)
    env["PATH"] = r"C:\Users\admin\AppData\Local\Programs\MiKTeX\miktex\bin\x64;" + env.get("PATH", "")
    last = None
    for _ in range(passes):
        last = subprocess.run([XELATEX, "-interaction=nonstopmode", "-halt-on-error", "trial.tex"],
                              cwd=str(tmp), capture_output=True, text=True, encoding="utf-8",
                              errors="replace", env=env, timeout=600)
        if last.returncode != 0:
            break
    log = (tmp / "trial.log").read_text(encoding="utf-8", errors="replace") if (tmp / "trial.log").exists() else ""
    errs = [l.strip() for l in log.splitlines() if l.startswith("! ")]
    pages = 0
    pdf = tmp / "trial.pdf"
    if pdf.exists():
        try:
            import fitz
            pages = fitz.open(str(pdf)).page_count
        except Exception:
            pages = -1
    overfull = len(re.findall(r"Overfull \\hbox", log))
    warn_ref = len(re.findall(r"LaTeX Warning: Reference", log))
    if not keep:
        shutil.rmtree(tmp, ignore_errors=True)
    return {"chunk": chunk, "dir": str(tmp), "rc": last.returncode if last else -1,
            "errors": errs, "pages": pages, "overfull": overfull, "refwarn": warn_ref}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("only", nargs="?")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--passes", type=int, default=2)
    ap.add_argument("--keep", action="store_true")
    a = ap.parse_args()
    names = sorted(p.stem for p in CHUNKS.glob("s*.tex"))
    if a.only:
        names = [a.only]
    elif not a.all:
        print("给出节名（如 s03）或 --all")
        return 2
    bad = 0
    for n in names:
        r = run_one(n, a.passes, keep=a.keep)
        ok = r["rc"] == 0 and not r["errors"]
        print("[%s] %s  %s 页  overfull %d  %s" % ("OK " if ok else "ERR", n, r["pages"],
                                                  r["overfull"], r["dir"] if not ok else ""))
        if not ok:
            bad += 1
            for e in r["errors"][:10]:
                print("    ", e)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

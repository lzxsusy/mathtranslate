# -*- coding: utf-8 -*-
"""SY02-112 编译 + 质检 + 拷成品。

三遍 xelatex（PATH 前置 MiKTeX），统计：
  error / Overfull \\hbox / Overfull \\vbox / Missing character / 未定义引用
全部为 0 才退出 0，并把 main.pdf 拷成 成品/<工程名>.pdf。
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码")
NAME = "SY02-112_正特征驯顺分歧的几何朗兰兹对应"
OUTDIR = os.path.join(ROOT, "成品")
MIKTEX = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"

env = dict(os.environ)
env["PATH"] = MIKTEX + os.pathsep + env.get("PATH", "")


def run_xelatex(i):
    print("=== xelatex 第 %d 遍 ===" % i, flush=True)
    p = subprocess.run(
        ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"],
        cwd=SRC, env=env, capture_output=True, text=True,
        encoding="utf-8", errors="replace")
    out = p.stdout or ""
    bad = [ln for ln in out.splitlines()
           if ln.startswith("!") or "Overfull" in ln or "Missing character" in ln
           or "Undefined control" in ln]
    if p.returncode:
        print("\n".join(bad[-30:]))
        print("---- 末尾 1500 字 ----")
        print(out[-1500:])
        print(p.stderr[-1000:])
        sys.exit(2)
    print("exit 0" + (", 警告行 %d 条" % len(bad) if bad else ""))


def main():
    for i in (1, 2, 3):
        run_xelatex(i)

    log = open(os.path.join(SRC, "main.log"), encoding="utf-8", errors="replace").read()
    errors = len(re.findall(r"^!", log, re.M))
    overfull = len(re.findall(r"Overfull \\hbox", log))
    vbox = len(re.findall(r"Overfull \\vbox", log))
    missing = len(re.findall(r"Missing character", log))
    undef = len(re.findall(r"Reference .*? undefined", log)) + \
        len(re.findall(r"Citation .*? undefined", log))
    print("errors=%d overfull_hbox=%d overfull_vbox=%d missing_char=%d undefined=%d"
          % (errors, overfull, vbox, missing, undef))

    pdf = os.path.join(SRC, "main.pdf")
    data = open(pdf, "rb").read()
    m = re.search(r"Output written on .*?\((\d+) pages?", log)
    pages = int(m.group(1)) if m else 0
    os.makedirs(OUTDIR, exist_ok=True)
    dst = os.path.join(OUTDIR, NAME + ".pdf")
    shutil.copyfile(pdf, dst)
    print("pages=%d bytes=%d sha256=%s"
          % (pages, os.path.getsize(dst), hashlib.sha256(open(dst, "rb").read()).hexdigest()[:16]))
    print("output=%s" % dst)
    return 1 if (errors or overfull or vbox or missing or undef) else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""三遍编译、统计、产出成品并计算 sha256。"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码")
OUT = os.path.join(ROOT, "成品")
PDF_NAME = "SY02-98_奇异Soergel双模.pdf"
MIKTEX = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"
PY = r"C:/Users/admin/.dsh/dsh-runtimes/dsh-primary-runtime/dependencies/python/python.exe"


def run_xelatex(n=3):
    env = dict(os.environ)
    env["PATH"] = MIKTEX + os.pathsep + env.get("PATH", "")
    for i in range(1, n + 1):
        print(f"[xelatex pass {i}/{n}]")
        r = subprocess.run(["xelatex", "-interaction=nonstopmode", "main.tex"],
                           cwd=SRC, env=env, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT)
        print("  exit", r.returncode)
        if r.returncode != 0:
            tail = r.stdout.decode("utf-8", "replace").splitlines()[-25:]
            print("\n".join(tail))


def parse_log():
    p = os.path.join(SRC, "main.log")
    txt = open(p, encoding="utf-8", errors="replace").read()
    stats = {}
    stats["errors"] = len(re.findall(r"^! ", txt, re.M))
    stats["overfull_hbox"] = len(re.findall(r"Overfull \\hbox", txt))
    stats["overfull_vbox"] = len(re.findall(r"Overfull \\vbox", txt))
    stats["underfull_hbox"] = len(re.findall(r"Underfull \\hbox", txt))
    stats["missing_char"] = len(re.findall(r"Missing character:", txt))
    stats["undefined_refs"] = len(re.findall(r"Reference `[^']+' on page \d+ undefined", txt))
    stats["undefined_cites"] = len(re.findall(r"Citation `[^']+' .*undefined", txt))
    stats["overfull_lines"] = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\) in paragraph at lines (\d+--\d+)", txt)
    # 未定义引用细节
    stats["undefined_detail"] = re.findall(r"(?:Reference|Citation) `([^']+)'[^\n]*undefined", txt)[:80]
    return stats


def count_cn():
    total = 0
    per = {}
    cdir = os.path.join(SRC, "chunks")
    for f in sorted(os.listdir(cdir)):
        if not f.endswith(".tex"):
            continue
        t = open(os.path.join(cdir, f), encoding="utf-8").read()
        n = len(re.findall(r"[\u4e00-\u9fff]", t))
        per[f] = n
        total += n
    return total, per


def main():
    run_xelatex(3)
    st = parse_log()
    pdf = os.path.join(SRC, "main.pdf")
    import fitz
    doc = fitz.open(pdf)
    st["pages"] = doc.page_count
    doc.close()
    data = open(pdf, "rb").read()
    st["bytes"] = len(data)
    st["sha256_16"] = hashlib.sha256(data).hexdigest()[:16]
    st["sha256"] = hashlib.sha256(data).hexdigest()
    st["cn_chars"], st["cn_per_chunk"] = count_cn()
    st["chunks"] = len(st["cn_per_chunk"])
    os.makedirs(OUT, exist_ok=True)
    dst = os.path.join(OUT, PDF_NAME)
    shutil.copy2(pdf, dst)
    st["output"] = dst
    work = os.path.join(ROOT, "工程文件", "work")
    os.makedirs(work, exist_ok=True)
    with open(os.path.join(work, "编译统计.json"), "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in st.items() if k not in ("cn_per_chunk", "overfull_lines", "undefined_detail")},
                     ensure_ascii=False, indent=1))
    print("overfull:", st["overfull_lines"])
    print("undefined:", st["undefined_detail"][:10])
    print("cn per chunk:", st["cn_per_chunk"])


if __name__ == "__main__":
    main()

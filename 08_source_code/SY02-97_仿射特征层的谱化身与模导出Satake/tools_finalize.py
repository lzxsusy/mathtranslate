#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""SY02-97 成品构建：三遍 xelatex 编译两篇 + PyMuPDF 合并 + 统计 + sha256。

用法： python tools_finalize.py [--quick]
    --quick  每篇只编一遍（调试用，不写成品）
"""
import os
import re
import sys
import json
import glob
import shutil
import hashlib
import subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码")
OUT = os.path.join(ROOT, "成品")
WORK = os.path.join(ROOT, "工程文件", "work")
MIKTEX = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"
QPDF = r"C:/Program Files/qpdf 12.4.2/bin/qpdf.exe"

RE_ERR = re.compile(r"^! ", re.M)
RE_OVH = re.compile(r"^Overfull \\hbox", re.M)
RE_OVV = re.compile(r"^Overfull \\vbox", re.M)
RE_MISS = re.compile(r"^Missing character", re.M)
RE_UNDEF = re.compile(r"^LaTeX Warning: (Reference|Citation) `.*' .* undefined", re.M)
RE_WARN = re.compile(r"^LaTeX Warning: (.*)$", re.M)


def run(cmd, cwd, env=None):
    e = dict(os.environ)
    e["PATH"] = MIKTEX + os.pathsep + e.get("PATH", "")
    e["PYTHONIOENCODING"] = "utf-8"
    if env:
        e.update(env)
    p = subprocess.run(cmd, cwd=cwd, env=e, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT)
    return p.returncode, p.stdout.decode("utf-8", "replace")


def compile_tex(name, passes):
    log = []
    for i in range(passes):
        rc, out = run(["xelatex", "-interaction=nonstopmode", "-file-line-error", name], SRC)
        log.append(out)
        if "Fatal error occurred" in out:
            break
    logtxt = "\n".join(log)
    open(os.path.join(SRC, name.replace(".tex", ".full.log")), "w",
         encoding="utf-8", newline="\n").write(logtxt)
    # 统计只看最后一轮：前几轮 aux 未稳定时的 undefined 是正常的
    return log[-1] if log else logtxt


def stats(logtxt, pdf):
    d = {}
    d["errors"] = len(RE_ERR.findall(logtxt))
    d["overfull_hbox"] = len(RE_OVH.findall(logtxt))
    d["overfull_vbox"] = len(RE_OVV.findall(logtxt))
    d["missing_char"] = len(RE_MISS.findall(logtxt))
    d["undefined_ref"] = len(RE_UNDEF.findall(logtxt))
    m = re.search(r"Output written on .*?\((\d+) pages?", logtxt)
    d["pages"] = int(m.group(1)) if m else None
    d["first_errors"] = RE_ERR.findall(logtxt)[:5]
    d["missing_samples"] = sorted(set(re.findall(r"^Missing character: (.*)$", logtxt, re.M)))[:5]
    d["undefined_samples"] = sorted(set(RE_UNDEF.findall(logtxt)))[:5]
    # Overfull 位置（页/行）
    over = []
    for m in re.finditer(r"^Overfull \\[hv]box \(([\d.]+)pt too (?:wide|high)\) detected at line (\d+)", logtxt, re.M):
        over.append((float(m.group(1)), int(m.group(2))))
    d["overfull_detail"] = over[:20]
    d["pdf"] = pdf
    d["pdf_pages"] = pdf_pages(pdf) if pdf and os.path.exists(pdf) else None
    return d


def pdf_pages(path):
    try:
        import fitz  # PyMuPDF
        with fitz.open(path) as d:
            return d.page_count
    except Exception:
        return None


def main():
    quick = "--quick" in sys.argv
    passes = 1 if quick else 3
    res = {}
    for tex in ("main.tex", "mainB.tex"):
        if tex == "mainB.tex":
            # B 篇起始页码 = A 篇页数 + 1（卷内连续编号）
            na = res.get("main.tex", {}).get("pdf_pages") or 0
            open(os.path.join(SRC, "pageoffset.tex"), "w", encoding="utf-8",
                 newline="\n").write("\\setcounter{page}{%d}\n" % (na + 1))
            print("[page] B 篇起始页 = %d" % (na + 1))
        log = compile_tex(tex, passes)
        pdf = os.path.join(SRC, tex.replace(".tex", ".pdf"))
        res[tex] = stats(log, pdf)
        s = res[tex]
        print("[%s] pages=%s err=%d ovh=%d ovv=%d miss=%d undef=%d" % (
            tex, s["pdf_pages"], s["errors"], s["overfull_hbox"], s["overfull_vbox"],
            s["missing_char"], s["undefined_ref"]))

    if not quick:
        os.makedirs(OUT, exist_ok=True)
        final = os.path.join(OUT, "SY02-97_仿射特征层的谱化身与模导出Satake.pdf")
        a = os.path.join(SRC, "main.pdf")
        b = os.path.join(SRC, "mainB.pdf")
        try:
            import fitz  # PyMuPDF
            with fitz.open() as out_pdf:
                for src in (a, b):
                    with fitz.open(src) as sd:
                        out_pdf.insert_pdf(sd)
                out_pdf.save(final, garbage=3, deflate=True)
        except Exception as exc:  # 合并失败就直接中止，避免留下旧成品
            print("合并失败:", exc)
            sys.exit(1)
        data = open(final, "rb").read()
        h = hashlib.sha256(data).hexdigest()
        npages = pdf_pages(final)
        res["final"] = {"path": final, "pages": npages, "bytes": len(data),
                        "sha256": h, "sha256_16": h[:16]}
        print("[成品] %d 页  %d 字节  sha256=%s..." % (npages, len(data), h[:16]))
        # 副产物：单篇 PDF 也留一份，便于核对
        for src_name, out_name in (("main.pdf", "SY02-97A_仿射特征层的谱化身（Ben-Zvi–Nadler–Preygel）.pdf"),
                                ("mainB.pdf", "SY02-97B_Kostant截面与模导出Satake等价（Riche）.pdf")):
            shutil.copy2(os.path.join(SRC, src_name), os.path.join(OUT, out_name))
    json.dump(res, open(os.path.join(WORK, "build_stats.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    tot = {"errors": 0, "overfull_hbox": 0, "overfull_vbox": 0,
           "missing_char": 0, "undefined_ref": 0}
    for k in ("main.tex", "mainB.tex"):
        for f in tot:
            tot[f] += res[k][f]
    print("[合计] err=%d Overfull hbox=%d vbox=%d MissingChar=%d undefRef=%d" % (
        tot["errors"], tot["overfull_hbox"], tot["overfull_vbox"],
        tot["missing_char"], tot["undefined_ref"]))
    bad = tot["errors"] or tot["overfull_hbox"] or tot["overfull_vbox"] or \
        tot["missing_char"] or tot["undefined_ref"]
    if bad:
        print("✗ 未达验收标准（见 工程文件/work/build_stats.json）")
        sys.exit(1)
    print("✓ 验收通过：0 error / 0 Overfull hbox / 0 Overfull vbox / 0 Missing character / 0 未定义引用")


if __name__ == "__main__":
    main()

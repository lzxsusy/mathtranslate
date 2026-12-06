# -*- coding: utf-8 -*-
"""整书统计：汉字数、译注数、块数、术语/定义/命题/疑点计数、成品 PDF 字节数与 sha256。"""
import io, os, re, sys, json, hashlib, glob

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))

def han(s):
    return len(re.findall(r"[\u4e00-\u9fff]", s))

def main():
    chunks = sorted(glob.glob(os.path.join(ROOT, "源码", "chunks", "ch*.tex")))
    total_han = 0
    notes = 0
    rows = []
    for p in chunks:
        s = io.open(p, encoding="utf-8").read()
        h = han(s)
        n = s.count("\\zhnote{")
        total_han += h
        notes += n
        rows.append((os.path.basename(p)[:-4], h, n))
    print("块数 %d" % len(chunks))
    for r in rows:
        print("  %-5s 汉字 %5d  译注 %d" % r)
    print("汉字合计 %d，译注合计 %d" % (total_han, notes))
    def rows_of(p):
        if not os.path.exists(p): return 0
        with io.open(p, encoding="utf-8") as f:
            return max(0, len([l for l in f.read().splitlines() if l.strip()]) - 1)
    print("glossary.tsv %d 条，definitions.tsv %d 条，疑点清单.tsv %d 条" % (
        rows_of(os.path.join(ROOT, "工程文件", "work", "glossary.tsv")),
        rows_of(os.path.join(ROOT, "工程文件", "work", "definitions.tsv")),
        rows_of(os.path.join(ROOT, "工程文件", "work", "疑点清单.tsv"))))
    print("资料卡 01-概念 %d 条，02-命题 %d 条" % (
        rows_of(os.path.join(ROOT, "资料卡", "01-概念.tsv")),
        rows_of(os.path.join(ROOT, "资料卡", "02-命题.tsv"))))
    print("contracts %d 个，已审 %d 个" % (
        len(glob.glob(os.path.join(ROOT, "工程文件", "work", "contracts", "*.md"))),
        sum(1 for p in glob.glob(os.path.join(ROOT, "工程文件", "work", "contracts", "*.md"))
            if "状态: 已审" in io.open(p, encoding="utf-8").read())))
    pdfs = sorted(glob.glob(os.path.join(ROOT, "成品", "*.pdf")))
    if pdfs:
        p = pdfs[0]
        b = open(p, "rb").read()
        print("成品 %s  %d 字节  sha256 %s" % (os.path.basename(p), len(b), hashlib.sha256(b).hexdigest()[:16]))
    log = os.path.join(ROOT, "源码", "main.log")
    if os.path.exists(log):
        s = io.open(log, encoding="utf-8", errors="replace").read()
        print("error %d，Overfull hbox %d，Overfull vbox %d，Missing character %d，Undefined ref %d" % (
            s.count("! "), len(re.findall(r"Overfull \\hbox", s)),
            len(re.findall(r"Overfull \\vbox", s)), s.count("Missing character"),
            len(re.findall(r"There were undefined references", s))))
        m = re.search(r"Output written on .*?\((\d+) pages", s)
        if m: print("PDF 页数 %s" % m.group(1))

if __name__ == "__main__":
    main()

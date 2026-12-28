# -*- coding: utf-8 -*-
"""只读汇总 SY22-13 终稿实测计数（不修改任何文件）。"""
import csv
import hashlib
import os
import re

P = r"D:\数译发布\gitee_shuyi\08_source_code\SY22-13_量子可积系统与李代数表示"
pdf = os.path.join(P, "成品", "SY22-13_量子可积系统与李代数表示.pdf")
d = open(pdf, "rb").read()
print("pdf", len(d), hashlib.sha256(d).hexdigest())
aux = open(os.path.join(P, "源码", "main.aux"), encoding="utf-8").read()
print("newlabel", len(re.findall(r"\\newlabel\{", aux)))
chunks = "".join(open(os.path.join(P, "源码", "chunks", "ch%02d.tex" % i), encoding="utf-8").read()
                 for i in range(1, 12))
print("section", len(re.findall(r"\\section\{", chunks)),
      "section*", len(re.findall(r"\\section\*\{", chunks)))
print("labels", len(re.findall(r"\\label\{", chunks)))
print("cite cmds", len(re.findall(r"\\cite\{", chunks)), "cite key occurrences",
      sum(len(x.split(",")) for x in re.findall(r"\\cite\{([^}]+)\}", chunks)))
print("bibitems", len(re.findall(r"\\bibitem", open(os.path.join(P, "源码", "refs.tex"), encoding="utf-8").read())))
for env in ["theorem", "proposition", "lemma", "corollary", "definition", "remark", "proof"]:
    print(env, len(re.findall(r"\\begin\{%s\}" % env, chunks)))
print("zhnote", chunks.count("\\zhnote"), "footnote", chunks.count("\\footnote"))
print("-- cards")
for fn in ["01-概念.tsv", "02-命题.tsv"]:
    rows = list(csv.reader(open(os.path.join(P, "资料卡", fn), encoding="utf-8"), delimiter="\t"))
    print(fn, len(rows) - 1, sorted(set(map(len, rows))))
for fn in ["glossary.tsv", "definitions.tsv", "疑点清单.tsv"]:
    rows = list(csv.reader(open(os.path.join(P, "工程文件", "work", fn), encoding="utf-8"), delimiter="\t"))
    print(fn, len(rows) - 1, sorted(set(map(len, rows))))
for f in ["结构图.tex", "结构图.pdf", "结构图.png"]:
    q = os.path.join(P, "资料卡", "figs", f)
    print(f, os.path.getsize(q), hashlib.sha256(open(q, "rb").read()).hexdigest()[:16])

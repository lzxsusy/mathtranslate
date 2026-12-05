# -*- coding: utf-8 -*-
"""从 main_orig.tex 计算定理/定义编号与 PDF 页码，输出 TSV 供资料卡使用。"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # 工程根
SRC = os.path.join(ROOT, "source", "main_orig.tex")
PAGES = os.path.join(ROOT, "工程文件", "work", "pages")

ENVS = ("theorem", "examples", "lemma", "question", "idea", "computation",
        "prop", "corollary", "definition", "remark")
CN = {"theorem": "定理", "examples": "例", "lemma": "引理", "question": "问题",
      "idea": "想法", "computation": "计算", "prop": "命题", "corollary": "推论",
      "definition": "定义", "remark": "注"}

# 读页文本
page_text = {}
for fn in sorted(os.listdir(PAGES)):
    m = re.match(r"p(\d+)\.txt$", fn)
    if not m:
        continue
    t = io.open(os.path.join(PAGES, fn), encoding="utf-8").read()
    page_text[int(m.group(1))] = t


EN = {"定理": "Theorem", "例": "Examples", "引理": "Lemma", "问题": "Question",
      "想法": "Idea", "计算": "Computation", "命题": "Proposition", "推论": "Corollary",
      "定义": "Definition", "注": "Remark"}


def find_page(num, kind):
    en = EN.get(kind, kind)
    if en == "Definition":
        en = "(?:Definition|De.ni.tion)"
    for pg in sorted(page_text):
        for line in page_text[pg].split("\n"):
            t = line.strip()
            if re.match(r"(?:%s)\s*%s\." % (en, re.escape(num)), t):
                return pg
    pat = re.compile(r"(?<![\d.])" + re.escape(num) + r"(?![\d])")
    for pg in sorted(page_text):
        if pat.search(page_text[pg]):
            return pg
    return 0


sec = subsec = 0
ctr = 0
rows = []
for ln, line in enumerate(io.open(SRC, encoding="utf-8"), 1):
    s = line.strip()
    m = re.match(r"\\section\{(.*)\}", s)
    if m:
        sec += 1
        subsec = 0
        ctr = 0
        rows.append(("SECTION", "%d" % sec, s[9:60], ln))
        continue
    m = re.match(r"\\subsection\{(.*)\}", s)
    if m:
        subsec += 1
        rows.append(("SUBSECTION", "%d.%d" % (sec, subsec), s[12:60], ln))
        continue
    m = re.match(r"\\begin\{(" + "|".join(ENVS) + r")\}(\[[^\]]*\])?", s)
    if m:
        kind = m.group(1)
        ctr += 1
        num = "%d.%d" % (sec, ctr)
        rows.append((CN[kind], num, s[:70], ln))

for r in rows:
    if r[0] in ("SECTION", "SUBSECTION"):
        print("%s\t%s\tline %d\t%s" % (r[0], r[1], r[3], r[2]))
    else:
        p = find_page(r[1], r[0])
        print("%s\t%s\tpdf p%d\tline %d\t%s" % (r[0], r[1], p, r[3], r[2][:60]))

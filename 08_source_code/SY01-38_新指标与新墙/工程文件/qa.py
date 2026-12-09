# -*- coding: utf-8 -*-
"""STR10 双语对照本自检：页数、页脚对应、语料完整性、编译告警。"""
import json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "源码")
PDF = os.path.join(SRC, "main.pdf")
CORPUS = os.path.join(ROOT, "语料", "STR10_Moore_2010_zh-en.jsonl")

import fitz

d = fitz.open(PDF)
print(f"[PDF] pages = {d.page_count}")
assert d.page_count == 53, d.page_count

bad = []
for n in range(1, 52):
    page = d[n + 1]  # 0 封面，1 译者说明，2..52 对应幻灯片 1..51
    txt = page.get_text()
    tag = f"原幻灯片{n:02d}/51"
    if tag not in txt:
        bad.append((n, "footer"))
    if d[n + 1].get_text().strip() == "":
        bad.append((n, "empty"))
print("[PDF] slide footers:", "OK" if not bad else bad)

rows = [json.loads(l) for l in open(CORPUS, encoding="utf-8")]
ids = [r["id"] for r in rows]
slides = sorted({r["slide"] for r in rows})
print(f"[corpus] pairs = {len(rows)}, slides = {len(slides)}, unique ids = {len(set(ids)) == len(ids)}")
assert slides == list(range(1, 52)), slides
assert all(r["zh"].strip() for r in rows)
assert not any("resizebox" in r["en"] + r["zh"] for r in rows)
per = {}
for r in rows:
    per[r["slide"]] = per.get(r["slide"], 0) + 1
print("[corpus] pairs/slide min/max =", min(per.values()), max(per.values()))

log = open(os.path.join(SRC, "main.log"), encoding="utf-8", errors="ignore").read()
print("[tex] errors =", len(re.findall(r"^! ", log, re.M)),
      "| overfull =", log.count("Overfull \\hbox"),
      "| undefined refs =", log.count("undefined references"))

print("[QA]", "PASS" if not bad else "FAIL")

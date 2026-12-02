#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 .aux 提取每章各节的印刷页码 → PDF 页码（offset 11）。"""
import re, os, json, glob

SRC = r"C:\Users\admin\Downloads\arthur-endo\src"
OFFSET = 11

res = {}
for aux in sorted(glob.glob(os.path.join(SRC, "chapters", "*.aux"))):
    name = os.path.basename(aux)[:-4]
    txt = open(aux, encoding="utf-8", errors="ignore").read()
    secs = []
    for line in txt.splitlines():
        if not line.startswith(r"\@writefile{toc}{\contentsline {section}"):
            continue
        m = re.match(r"\\@writefile\{toc\}\{\\contentsline \{section\}\{(.*)\}\{(\d+)\}\{[^}]*\}\}?.*$", line)
        if not m:
            continue
        head, page = m.group(1), int(m.group(2))
        # head 形如 \numberline {8.3}对结果的反思
        mm = re.match(r"\\numberline \{([0-9.]+)\}(.*)$", head)
        num, title = (mm.group(1), mm.group(2)) if mm else ("?", head)
        title = re.sub(r"\\[a-zA-Z]+\s*", "", title).strip("{} ")
        secs.append({"num": num, "title": title, "printed": page, "pdf": page + OFFSET})
    if not secs:
        continue
    m = re.search(r"\\@setckpt\{[^}]*\}\{\s*\\setcounter\{page\}\{(\d+)\}", txt)
    endcp = int(m.group(1)) if m else None
    res[name] = {"sections": secs, "end_page": endcp,
                 "first_pdf": secs[0]["pdf"], "last_pdf_end": endcp}
    print(f"{name:10s} §{secs[0]['num']} PDF{secs[0]['pdf']:3d} .. §{secs[-1]['num']} PDF{secs[-1]['pdf']:3d} (end {endcp}) n={len(secs)}")

json.dump(res, open(r"C:\Users\admin\Downloads\arthur-endo\docs\page_map.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

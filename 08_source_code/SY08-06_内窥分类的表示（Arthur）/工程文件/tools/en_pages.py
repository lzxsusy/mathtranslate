#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""为每个文件计算英文印刷页码范围（取 ref/en/sec 中首末页标记）。"""
import re, os, json, glob

BASE = r"C:\Users\admin\Downloads\arthur-endo"
SEC = os.path.join(BASE, "ref", "en", "sec")
man = json.load(open(os.path.join(BASE, "docs", "task_manifest.json"), encoding="utf-8"))
for d in man:
    p = os.path.join(SEC, d["file"] + ".txt")
    txt = open(p, encoding="utf-8", errors="ignore").read()
    pages = [int(m) for m in re.findall(r"printed p\.(\d+)", txt)]
    d["en_pages"] = (min(pages), max(pages)) if pages else None
json.dump(man, open(os.path.join(BASE, "docs", "task_manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for d in man:
    print(f"{d['file']:10s} zh p{d['zh_pages'][0]}-{d['zh_pages'][1]:<3d} en p{d['en_pages'][0]}-{d['en_pages'][1]}  words={d['en_words']}")

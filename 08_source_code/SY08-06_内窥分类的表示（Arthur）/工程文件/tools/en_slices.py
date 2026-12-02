#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把英文原书按节切分（只用非全大写标题行作为界），并按中文文件聚合 → ref/en/sec/<file>.txt"""
import re, os, json

BASE = r"C:\Users\admin\Downloads\arthur-endo"
EN = os.path.join(BASE, "ref", "en")
OUT = os.path.join(EN, "sec")
os.makedirs(OUT, exist_ok=True)
pm = json.load(open(os.path.join(BASE, "docs", "page_map.json"), encoding="utf-8"))

def split_sections(path):
    txt = open(path, encoding="utf-8", errors="ignore").read()
    lines = txt.splitlines(keepends=True)
    # 记录每个字符偏移的行首
    offs, pos = [], 0
    for ln in lines:
        offs.append(pos)
        pos += len(ln)
    marks = []
    for i, ln in enumerate(lines):
        m = re.match(r"(\d+\.\d+)\. ([A-Z][^\n]*)$", ln.rstrip("\n"))
        if not m:
            continue
        title = m.group(2)
        if not re.search(r"[a-z]", title):
            continue
        marks.append((offs[i], m.group(1)))
    secs = {}
    for i, (p, num) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(txt)
        if num in secs:
            continue
        secs[num] = txt[p:end]
    return secs

all_secs = {}
for ch in sorted(os.listdir(EN)):
    if not ch.startswith("ch") or not ch.endswith(".txt"):
        continue
    for num, seg in split_sections(os.path.join(EN, ch)).items():
        all_secs[num] = seg

print("EN sections:", len(all_secs))
print(sorted(all_secs, key=lambda s: [int(x) for x in s.split(".")]))

manifest = []
for name, info in pm.items():
    nums = [s["num"] for s in info["sections"]]
    out = [all_secs[n] for n in nums if n in all_secs]
    if not out:
        print("!! no EN for", name, nums)
        continue
    text = "\n\n".join(out)
    open(os.path.join(OUT, name + ".txt"), "w", encoding="utf-8").write(text)
    manifest.append({"file": name, "sections": nums, "en_words": len(text.split()),
                     "zh_pages": [info["sections"][0]["printed"], info["end_page"]]})

for m in manifest:
    print(f"{m['file']:10s} §{'/'.join(m['sections']):12s} en_words={m['en_words']:6d}  zh_pages={m['zh_pages'][0]}-{m['zh_pages'][1]}")
json.dump(manifest, open(os.path.join(BASE, "docs", "task_manifest.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

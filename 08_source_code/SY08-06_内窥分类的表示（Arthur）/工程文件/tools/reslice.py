#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按节边界重新切分英文：每个文件从第一节标题切到全局顺序中其后第一节标题。
页标记统一改写为 `===== PDF PAGE n (printed p.m) =====`（printed = PDF - 19）。"""
import re, os, json, sys
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE = r"C:\Users\admin\Downloads\arthur-endo"
SRC = os.path.join(BASE, "ref", "arthur_en_pages.txt")
OUT = os.path.join(BASE, "ref", "en", "sec")
text = open(SRC, encoding="utf-8", errors="ignore").read()
lines = text.split("\n")

offsets, pos = [], 0
for ln in lines:
    offsets.append(pos)
    pos += len(ln) + 1

page_re = re.compile(r"^=+ PDF PAGE (\d+) =+$")
head_re = re.compile(r"^\s*(\d{1,2})\.(\d{1,2})\.\s+([A-Z].*)$")

heads = []
cur_pdf = None
for i, ln in enumerate(lines):
    m = page_re.match(ln.strip())
    if m:
        cur_pdf = int(m.group(1))
    h = head_re.match(ln)
    if h and cur_pdf and cur_pdf >= 20:   # 只取正文
        heads.append((int(h.group(1)), int(h.group(2)), h.group(3).strip(), offsets[i], cur_pdf))
seen, uniq = set(), []
for h in heads:
    if (h[0], h[1]) in seen:
        continue
    seen.add((h[0], h[1]))
    uniq.append(h)
heads = uniq
print("unique headings:", len(heads))
print("first:", heads[0][:3], heads[0][4], "| last:", heads[-1][:3], heads[-1][4])

order = sorted((h[0], h[1]) for h in heads)
by_key = {(h[0], h[1]): h for h in heads}

man = json.load(open(os.path.join(BASE, "docs", "task_manifest.json"), encoding="utf-8"))
os.makedirs(OUT, exist_ok=True)
for d in man:
    secs = [tuple(int(x) for x in s.split(".")) for s in d["sections"]]
    start = by_key[secs[0]][3]
    last = max(secs)
    idx = order.index(last)
    end = by_key[order[idx + 1]][3] if idx + 1 < len(order) else len(text)
    chunk = text[start:end]

    def rep(m):
        n = int(m.group(1))
        if n >= 20:
            return f"===== PDF PAGE {n} (printed p.{n-19}) ====="
        return f"===== PDF PAGE {n} (front matter) ====="
    chunk = re.sub(r"^=+ PDF PAGE (\d+) =+$", rep, chunk, flags=re.M)

    open(os.path.join(OUT, d["file"] + ".txt"), "w", encoding="utf-8").write(chunk)
    pages = [int(m) for m in re.findall(r"printed p\.(\d+)", chunk)]
    pr = (min(pages), max(pages)) if pages else None
    print(f"{d['file']:8s} secs={d['sections']} chars={len(chunk):7d} en_pages={pr}")

# -*- coding: utf-8 -*-
"""按 tex 中的 % @card 标记重算所有卡片 anchor 行号（anchor = @card 之后首个非空非注释行）。"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
TEXDIR = os.path.join(ROOT, "源码", "chapters")
CARDDIR = os.path.join(ROOT, "工程文件", "work", "cards")

changed = 0
for tsv in sorted(glob.glob(os.path.join(CARDDIR, "*.tsv"))):
    b = os.path.basename(tsv).replace("_cards.tsv", "")
    cands = glob.glob(os.path.join(TEXDIR, b + "_*.tex"))
    if not cands:
        print("跳过（无译文）", b)
        continue
    texp = cands[0]
    name = os.path.basename(texp)
    lines = open(texp, encoding="utf-8").read().split("\n")
    pos = {}
    for i, l in enumerate(lines):
        m = re.match(r"% @card:\s*([^|]+)\|", l.strip())
        if m:
            slug = m.group(1).strip()
            j = i + 1
            while j < len(lines) and (not lines[j].strip() or lines[j].lstrip().startswith("%")):
                j += 1
            pos[slug] = j + 1  # 1-based
    rows = [l.split("\t") for l in open(tsv, encoding="utf-8").read().splitlines()]
    head, body = rows[0], [r for r in rows[1:] if len(r) >= 8]
    n = 0
    for r in body:
        slug = r[0].strip()
        if slug in pos:
            new = "源码/chapters/%s:%d" % (name, pos[slug])
            if r[7].strip() != new:
                r[7] = new
                n += 1
        else:
            print("  警告：tex 无此卡片", b, slug)
    with open(tsv, "w", encoding="utf-8", newline="\n") as f:
        f.write("\t".join(head) + "\n")
        for r in body:
            f.write("\t".join(r) + "\n")
    print("%s: %d 张，更新 %d 个 anchor" % (b, len(body), n))
    changed += n
print("合计更新", changed)

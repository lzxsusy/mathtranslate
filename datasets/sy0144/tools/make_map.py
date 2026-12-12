# -*- coding: utf-8 -*-
"""生成 MAP.md：底本页 → 卡片 → 译稿位置。
用法: python datasets/sy0144/tools/make_map.py [--check]
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "MAP.md")

rows = []
for p in sorted(glob.glob(os.path.join(ROOT, "cards", "*", "*.json"))):
    c = json.load(open(p, encoding="utf-8"))
    pages = []
    for s in c.get("sources") or []:
        for x in s.get("pages") or []:
            if isinstance(x, int):
                pages.append(x)
    rows.append((min(pages) if pages else 999, c["title"], c["type"],
                 c["id"].split("/")[-1], sorted(set(pages)),
                 (c.get("sources") or [{}])[0].get("anchor", "")))

rows.sort(key=lambda r: (r[0], r[1]))
lines = ["# MAP · 底本页 → 卡片 → 译稿位置", "",
         "> 由 `tools/make_map.py` 生成。页码为底本印刷页（= PDF 页）。", "",
         "| 页 | 标题 | 类型 | 卡片 slug | 译稿锚点 |", "|---:|---|---|---|---|"]
for pg, title, typ, slug, pages, anchor in rows:
    lines.append("| %s | %s | %s | `%s` | `%s` |" % (pg, title, typ, slug, anchor.replace("|", "/")))
text = "\n".join(lines) + "\n"

if "--check" in sys.argv:
    cur = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if cur != text:
        print("MAP.md 不一致，请重跑（不带 --check）")
        sys.exit(1)
    print("MAP.md 与 cards/ 一致（%d 张）" % len(rows))
else:
    open(OUT, "w", encoding="utf-8", newline="\n").write(text)
    print("写入 MAP.md（%d 张）" % len(rows))

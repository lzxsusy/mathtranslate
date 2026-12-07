# -*- coding: utf-8 -*-
"""由 cards/ 生成 MAP.md：原文页码 → 卡片，节 → 卡片。"""
import glob
import json
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "MAP.md")


def main():
    cards = []
    for p in sorted(glob.glob(os.path.join(ROOT, "cards", "**", "*.json"), recursive=True)):
        with open(p, encoding="utf-8") as f:
            cards.append(json.load(f))
    bypage = defaultdict(list)
    bytrack = defaultdict(list)
    for c in cards:
        bytrack[c.get("track", "?")].append(c)
        pages = set()
        for s in c.get("sources") or []:
            for k in ("pages", "pdf_pages"):
                v = s.get(k)
                if isinstance(v, list):
                    pages.update(int(x) for x in v if isinstance(x, int))
                elif isinstance(v, int):
                    pages.add(v)
        for pg in sorted(pages):
            bypage[pg].append(c)

    lines = ["# sy02124 论证地图", "",
             "由 `tools/gen_map.py` 从 `cards/` 生成。原文页码取底本 PDF 页序（= 印刷页码）。", "",
             "## 按节", "", "| 节 | 卡片数 | 卡片 |", "|---|---|---|"]
    for tr in sorted(bytrack):
        ids = ["`%s`" % c["id"].rsplit("/", 1)[-1] for c in sorted(bytrack[tr], key=lambda x: x["id"])]
        lines.append("| %s | %d | %s |" % (tr, len(ids), " ".join(ids)))
    lines += ["", "## 按页", "", "| 页 | 卡片 |", "|---|---|"]
    for pg in sorted(bypage):
        ids = ["`%s`" % c["id"].rsplit("/", 1)[-1] for c in sorted(bypage[pg], key=lambda x: x["id"])]
        lines.append("| %d | %s |" % (pg, " ".join(ids)))
    lines.append("")
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print("写入 %s：%d 张卡，%d 页有卡" % (os.path.relpath(OUT, ROOT), len(cards), len(bypage)))


if __name__ == "__main__":
    main()

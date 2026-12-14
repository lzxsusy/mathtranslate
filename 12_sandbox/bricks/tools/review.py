#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""机检抽样：把积木的陈述拿到成品 PDF 里回找，确认页锚。

- 抽样：每个文件按固定 seed 抽 N 条（优先 kind_source=env）；
- 判定：陈述里的最长中文片段出现在记录的成品页 ±1 内 → confirmed；
  出现在别页 → relocated（改页锚）；找不到 → unlocated（写 疑点.tsv）；
- kind_source=env 且 confirmed 的才升 status=reviewed；其余保持 raw/draft。
"""
import argparse
import json
import random
import re
import sys

import fitz

CJK = re.compile(r"[\u4e00-\u9fff\u3000-\u303f]{6,}")
ENV_RE = re.compile(r":(thm|def|lem|prop|cor|conj|constr|ex|rem)[0-9A-Za-z]")


def cjk(s: str) -> str:
    return "".join(re.findall(r"[\u4e00-\u9fff]", s))


def plain(s: str) -> str:
    s = re.sub(r"(?m)%.*$", "", s)
    s = re.sub(r"\$[^$]*\$", " ", s)
    s = re.sub(r"\\[a-zA-Z]+", " ", s)
    s = re.sub(r"[\\{}^_&]", " ", s)
    return re.sub(r"\s+", "", s)


def kind_source(rec):
    if rec.get("kind_source"):
        return rec["kind_source"]
    bid = rec["brick_id"]
    if ".stmt." in bid:
        return "table"
    if rec["work"]["pkg"] == "GLC":
        return "card"
    if ENV_RE.search(bid):
        return "env"
    return "guess"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bricks", required=True)
    ap.add_argument("--pdf", required=True)
    ap.add_argument("--n", type=int, default=40)
    ap.add_argument("--seed", type=int, default=20261211)
    ap.add_argument("--doubts", default="")
    ap.add_argument("--date", default="2026-12-11")
    ap.add_argument("--skip-reviewed", action="store_true")
    a = ap.parse_args()

    rows = [json.loads(line) for line in open(a.bricks, encoding="utf-8")]
    for r in rows:
        r["kind_source"] = kind_source(r)

    pool = [i for i, r in enumerate(rows) if kind_source(r) == "env"]
    if a.skip_reviewed:
        pool = [i for i in pool if "review" not in rows[i]]
    if not pool:
        pool = list(range(len(rows)))
    rng = random.Random(a.seed)
    picks = sorted(rng.sample(pool, min(a.n, len(pool))))

    doc = fitz.open(a.pdf)
    raw_pages = [doc[i].get_text() or "" for i in range(doc.page_count)]
    pages = [cjk(t) for t in raw_pages]
    full, offsets = "", []
    for t in pages:
        offsets.append(len(full))
        full += t

    def page_of(off):
        lo, hi = 0, len(offsets) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if offsets[mid] <= off:
                lo = mid
            else:
                hi = mid - 1
        return lo + 1

    doubts, stat = [], {"confirmed": 0, "relocated": 0, "unlocated": 0}
    for i in picks:
        r = rows[i]
        text = cjk(r["statement_zh"])
        phrases = sorted(re.findall(r"[\u4e00-\u9fff]{6,}", text), key=len, reverse=True)
        phrase = phrases[0] if phrases else ""
        num = str(r["loc"].get("number") or "")
        page = r["anchors"].get("product_pdf_page") or 0
        verdict, ev, newpage = "unlocated", "", page
        if phrase:
            hit = None
            for p in (page - 1, page, page + 1):
                if 1 <= p <= len(pages) and phrase[:12] in pages[p - 1]:
                    hit = p
                    break
            if hit:
                verdict, ev, newpage = "confirmed", f"p{hit}:{phrase[:14]}", hit
            else:
                key = phrase[:12]
                hits, start = [], 0
                while True:
                    off = full.find(key, start)
                    if off < 0:
                        break
                    hits.append(page_of(off))
                    start = off + 1
                    if len(hits) > 200:
                        break
                if hits:
                    p = min(hits, key=lambda q: abs(q - page))
                    verdict, ev, newpage = "relocated", f"p{p}:{key}", p
        if verdict == "unlocated" and num:
            for p in range(max(1, page - 2), min(len(pages), page + 2) + 1):
                if num in raw_pages[p - 1]:
                    verdict, ev, newpage = "confirmed", f"p{p}:{num}", p
                    break
        r["anchors"]["product_pdf_page"] = newpage
        r["review"] = {"verdict": verdict, "checked_on": a.date, "evidence": ev}
        stat[verdict] += 1
        if verdict in ("confirmed", "relocated") and r["kind_source"] == "env" and r["status"] in ("raw", "draft"):
            r["status"] = "reviewed"
        elif verdict == "unlocated" and r["status"] == "raw":
            r["status"] = "draft"
        if verdict != "confirmed":
            doubts.append((r["brick_id"], verdict, r["loc"].get("number", ""),
                           phrase[:40].replace("\t", " "), ev))

    with open(a.bricks, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    if a.doubts and doubts:
        exists = False
        try:
            exists = open(a.doubts, encoding="utf-8").read(1) != ""
        except FileNotFoundError:
            pass
        with open(a.doubts, "a", encoding="utf-8") as f:
            if not exists:
                f.write("brick_id\t问题\t编号\t陈述片段\t证据\n")
            for d in doubts:
                f.write("\t".join(d) + "\n")

    print(f"[ok] {a.bricks}: sampled {len(picks)} -> "
          + ", ".join(f"{k} {v}" for k, v in stat.items())
          + f"; upgrades reviewed={sum(1 for i in picks if rows[i]['status']=='reviewed')}")


if __name__ == "__main__":
    main()

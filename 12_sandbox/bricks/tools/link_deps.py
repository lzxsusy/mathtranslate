#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""给积木连依赖边。

两种来源：
1) `deps` 里的 `ref:label`（SY02-33 用 \\ref{...}），按 label→brick_id 解析；
2) 陈述正文里的中文引用：「定理 4.1.3」「第 7 章定理 4.1.3」「命题 2.5.1」等，
   DAG 两卷主要靠这种（源文件没有 \\label）。
输出就地覆盖，并打印覆盖率。
"""
import argparse
import json
import re

CN = "定理|命题|引理|推论|定义|构造|猜想|注"
REF_CH = re.compile(r"(?:第\s*(\d+)\s*章\s*)?(" + CN + r")\s*([0-9]+(?:\.[0-9]+)+[a-z]?)")
KIND_OF = {"定理": "theorem", "命题": "proposition", "引理": "lemma", "推论": "corollary",
           "定义": "definition", "构造": "construction", "猜想": "conjecture", "注": "remark"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bricks", nargs="+", required=True)
    a = ap.parse_args()

    rows = []
    for p in a.bricks:
        rows += [json.loads(line) for line in open(p, encoding="utf-8")]

    labels = {}
    for r in rows:
        if r["loc"].get("label"):
            labels[r["loc"]["label"]] = r["brick_id"]

    # (pkg, block, number) -> brick_id；也按 (pkg, number) 建唯一索引
    by_block, by_num = {}, {}
    for r in rows:
        by_block[(r["work"]["pkg"], r["loc"]["block"], r["loc"]["number"])] = r["brick_id"]
        by_num.setdefault((r["work"]["pkg"], r["loc"]["number"]), []).append(r["brick_id"])

    linked = 0
    for r in rows:
        deps, seen = [], set()
        for d in r.get("deps", []):
            if d.startswith("ref:"):
                bid = labels.get(d[4:])
                if bid and bid != r["brick_id"] and bid not in seen:
                    deps.append(bid)
                    seen.add(bid)
        pkg, block = r["work"]["pkg"], r["loc"]["block"]
        for m in REF_CH.finditer(r["statement_zh"]):
            chap, cn, num = m.group(1), m.group(2), m.group(3)
            bid = None
            if chap:
                want = KIND_OF[cn]
                cand = by_block.get((pkg, f"ch{int(chap):02d}", num))
                if cand and cand.split(":")[2][:3] in ("the", "pro", "lem", "cor", "def", "con", "rem"):
                    bid = cand
                elif cand:
                    bid = cand
            if not bid:
                cands = by_num.get((pkg, num), [])
                if len(cands) == 1:
                    bid = cands[0]
                elif len(cands) > 1 and r["anchors"].get("product_pdf_page"):
                    here = r["anchors"]["product_pdf_page"]
                    best, bestd = None, 10 ** 9
                    for c in cands:
                        cr = next(x for x in rows if x["brick_id"] == c)
                        cp = cr["anchors"].get("product_pdf_page") or 0
                        if cp and abs(cp - here) < bestd:
                            best, bestd = c, abs(cp - here)
                    bid = best
            if bid and bid != r["brick_id"] and bid not in seen:
                deps.append(bid)
                seen.add(bid)
        r["deps"] = deps
        if deps:
            linked += 1

    # 按文件各自的包重写（一个文件一个包）
    for p in a.bricks:
        pkg_set = {json.loads(line)["work"]["pkg"] for line in open(p, encoding="utf-8")}
        with open(p, "w", encoding="utf-8") as f:
            for r in rows:
                if r["work"]["pkg"] in pkg_set:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"[ok] {len(rows)} bricks, {linked} with deps ({linked/len(rows):.1%})")


if __name__ == "__main__":
    main()

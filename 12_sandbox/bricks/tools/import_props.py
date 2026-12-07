#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把五件套里的 `资料卡/02-命题.tsv` 转成积木 JSONL（bricks v0）。

支持两种表头：
  A) SY02-27 母版：id,编号,块,原书页,PDF页,类型,假设,结论,证明骨架,label,依赖,quote,状态
  B) 通用五件套：原编号,类型,印刷页,中文标题,陈述（中译摘要）,在论证中的作用,译文锚点

用法：
  python import_props.py --tsv <02-命题.tsv> --pkg SY02-27 --title 无穷范畴讲义 \
      --path 08_source_code/SY02-27_无穷范畴讲义 --out data/sy02-27.bricks.jsonl
"""
import argparse
import csv
import json
import os
import re
import sys

KIND = {
    "定义": "definition", "定理": "theorem", "引理": "lemma", "命题": "proposition",
    "推论": "corollary", "构造": "construction", "例": "example", "猜想": "conjecture",
    "注": "remark", "按语": "remark", "记号": "notation", "约定": "notation",
    "练习": "exercise", "口号": "slogan",
}


def kind_of(s):
    s = (s or "").strip()
    if not s:
        return "paragraph"
    for k in ("定义", "定理", "引理", "命题", "推论", "构造", "猜想", "练习", "口号", "记号", "约定", "按语", "注", "例"):
        if s.startswith(k) or k in s[:4]:
            return KIND[k]
    return "paragraph"


def split_deps(s):
    return [x.strip() for x in re.split(r"[,，;；]", s or "") if x.strip()]


def import_tsv(args):
    with open(args.tsv, encoding="utf-8-sig", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t"))
    if not rows:
        sys.exit("empty tsv: " + args.tsv)
    cols = set(rows[0].keys())
    legacy = "结论" in cols
    out = []
    for i, r in enumerate(rows, 1):
        if legacy:
            num = (r.get("编号") or "").strip()
            bid = (r.get("id") or f"{args.pkg}.stmt.{i}").strip()
            stmt = (r.get("结论") or "").strip()
            hyp = (r.get("假设") or "").strip()
            proof = (r.get("证明骨架") or "").strip()
            deps = split_deps(r.get("依赖"))
            quote = (r.get("quote") or "").strip()
            status = (r.get("状态") or "").strip() or "raw"
            block = (r.get("块") or "").strip()
            label = (r.get("label") or "").strip()
            orig = (r.get("原书页") or "").strip()
            pdfp = (r.get("PDF页") or "").strip()
            role = ""
            anchor = label
        else:
            num = (r.get("原编号") or "").strip()
            bid = f"{args.pkg}.stmt.{num or i}"
            stmt = (r.get("陈述（中译摘要）") or r.get("陈述") or "").strip()
            hyp = ""
            proof = ""
            deps = []
            quote = ""
            status = "draft"
            block = ""
            label = ""
            orig = (r.get("印刷页") or "").strip()
            pdfp = ""
            role = (r.get("在论证中的作用") or "").strip()
            anchor = (r.get("译文锚点") or "").strip()
        b = {
            "brick_id": bid,
            "kind": kind_of(r.get("类型")),
            "work": {"pkg": args.pkg, "title": args.title, "path": args.path},
            "loc": {
                "block": block,
                "number": num,
                "label": label,
                "tex_file": "",
                "line": 0,
            },
            "statement_zh": stmt,
            "hypotheses_zh": hyp,
            "proof_skeleton_zh": proof,
            "role_zh": role,
            "deps": deps,
            "quote_original": quote,
            "anchors": {
                "orig_page": int(orig) if orig.isdigit() else 0,
                "product_pdf_page": int(pdfp) if pdfp.isdigit() else 0,
                "translation_anchor": anchor,
            },
            "status": status,
            "provenance": {
                "tool": "import_props.py",
                "date": args.date,
                "source": args.tsv.replace("\\", "/"),
            },
        }
        out.append(b)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
        for b in out:
            fh.write(json.dumps(b, ensure_ascii=False) + "\n")
    print(f"[ok] {len(out)} bricks -> {args.out}")
    for k in ("definition", "theorem", "lemma", "proposition", "corollary", "construction", "example", "conjecture", "remark", "paragraph"):
        n = sum(1 for b in out if b["kind"] == k)
        if n:
            print(f"    {k}: {n}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tsv", required=True)
    ap.add_argument("--pkg", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--path", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="2026-12-07")
    import_tsv(ap.parse_args())


if __name__ == "__main__":
    main()

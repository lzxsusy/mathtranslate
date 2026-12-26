#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""校验积木 JSONL：必填字段、kind 枚举、三锚、id 唯一、依赖类型。

用法：
  python validate.py data/sy02-27.bricks.jsonl            # 成品卡：要求至少两个锚
  python validate.py --raw data/dag01.raw.jsonl           # 原始卡：要求 tex_file+line+number
"""
import argparse
import json
import sys
from collections import Counter

KINDS = {"proof", "proof_step", "definition", "theorem", "lemma", "proposition", "corollary", "construction",
         "example", "conjecture", "notation", "remark", "exercise", "slogan", "paragraph"}
STATUS = {"raw", "draft", "reviewed", "published", "已核"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--raw", action="store_true")
    a = ap.parse_args()

    total, errors, ids = 0, [], set()
    kinds, status = Counter(), Counter()
    for p in a.paths:
        for ln, line in enumerate(open(p, encoding="utf-8"), 1):
            line = line.strip()
            if not line:
                continue
            total += 1
            try:
                b = json.loads(line)
            except Exception as e:
                errors.append(f"{p}:{ln} JSON 解析失败: {e}")
                continue
            where = f"{p}:{ln} {b.get('brick_id', '?')}"
            for k in ("brick_id", "kind", "work", "loc", "statement_zh", "anchors", "status"):
                if k not in b or b[k] in ("", None):
                    errors.append(f"{where} 缺 {k}")
            if b.get("kind") not in KINDS:
                errors.append(f"{where} kind 非法: {b.get('kind')}")
            if b.get("status") not in STATUS:
                errors.append(f"{where} status 非法: {b.get('status')}")
            if len((b.get("statement_zh") or "").strip()) < 5:
                errors.append(f"{where} statement 过短")
            if b["brick_id"] in ids:
                errors.append(f"{where} brick_id 重复")
            ids.add(b["brick_id"])
            if not isinstance(b.get("deps"), list):
                errors.append(f"{where} deps 不是数组")
            loc = b.get("loc") or {}
            an = b.get("anchors") or {}
            if a.raw:
                if not loc.get("tex_file") or not loc.get("line") or not loc.get("number"):
                    errors.append(f"{where} raw 卡缺 tex_file/line/number")
            else:
                good = sum([bool(an.get("orig_page")), bool(an.get("product_pdf_page")),
                            bool(an.get("translation_anchor"))])
                if good < 2:
                    errors.append(f"{where} 三锚不足（{good}/3）")
            kinds[b["kind"]] += 1
            status[b["status"]] += 1

    print(f"cards: {total}")
    print("kinds: " + ", ".join(f"{k}:{v}" for k, v in kinds.most_common()))
    print("status: " + ", ".join(f"{k}:{v}" for k, v in status.most_common()))
    if errors:
        print(f"ERRORS: {len(errors)}")
        for e in errors[:40]:
            print("  -", e)
        sys.exit(1)
    print("OK: 0 errors")


if __name__ == "__main__":
    main()

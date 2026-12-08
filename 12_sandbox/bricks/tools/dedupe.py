#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""去重：同一段陈述被 `\\pnum` 段落和定理环境各抓一次时，保留环境记录（有类型、有编号）。

规则：按 statement_zh 的 md5 分组；组内优先保留 kind != paragraph；其次保留更长的。
就地覆盖，打印删除数。
"""
import argparse
import hashlib
import json


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bricks", nargs="+", required=True)
    a = ap.parse_args()

    for p in a.bricks:
        rows = [json.loads(line) for line in open(p, encoding="utf-8")]
        groups = {}
        for r in rows:
            h = hashlib.md5(r["statement_zh"].encode("utf-8")).hexdigest()
            groups.setdefault(h, []).append(r)
        keep, dropped = [], 0
        for h, g in groups.items():
            if len(g) == 1:
                keep.extend(g)
                continue
            g.sort(key=lambda r: (r["kind"] == "paragraph", -len(r["statement_zh"])))
            keep.append(g[0])
            dropped += len(g) - 1
        keep.sort(key=lambda r: r["brick_id"])
        with open(p, "w", encoding="utf-8") as f:
            for r in keep:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"[ok] {p}: {len(rows)} -> {len(keep)} (dropped {dropped})")


if __name__ == "__main__":
    main()

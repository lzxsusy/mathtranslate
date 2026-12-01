#!/usr/bin/env python3
"""对 GLC 71-75 已落盘 chunk 做结构体检：行数、括号、$、环境、label/cite/ref 数量。"""
import argparse
import glob
import json
import os
import re
import sys

BEGIN = re.compile(r"\\begin\{([^}]+)\}")
END = re.compile(r"\\end\{([^}]+)\}")
LABEL = re.compile(r"\\label\{([^}]+)\}")
CITE = re.compile(r"\\cite[a-zA-Z]*\{")
REF = re.compile(r"\\(?:eq|page|auto)?ref\{")
HAN = re.compile(r"[\u4e00-\u9fff]")


def count_math(s: str) -> int:
    # rough: count unescaped $
    return len(re.findall(r"(?<!\\)\$", s))


def audit_one(src: str, out: str) -> dict:
    t = open(out, encoding="utf-8", errors="ignore").read()
    s = open(src, encoding="utf-8", errors="ignore").read()
    begins = BEGIN.findall(t)
    ends = END.findall(t)
    return {
        "bytes": os.path.getsize(out),
        "lines": t.count("\n") + 1,
        "src_lines": s.count("\n") + 1,
        "braces": t.count("{") - t.count("}"),
        "dollars": count_math(t) % 2,
        "env_mismatch": len(begins) - len(ends),
        "labels": len(LABEL.findall(t)),
        "src_labels": len(LABEL.findall(s)),
        "cites": len(CITE.findall(t)),
        "src_cites": len(CITE.findall(s)),
        "refs": len(REF.findall(t)),
        "src_refs": len(REF.findall(s)),
        "han": len(HAN.findall(t)),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd())
    ap.add_argument("--json", default="analysis/glc_all_args.json")
    ap.add_argument("--pid", action="append", default=[])
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    rows = json.load(open(os.path.join(a.root, a.json), encoding="utf-8"))
    bad = 0
    for r in rows:
        if a.pid and r["pid"] not in a.pid:
            continue
        if a.only and a.only not in r["id"]:
            continue
        if not os.path.exists(r["output"]):
            continue
        x = audit_one(r["source"], r["output"])
        flags = []
        for k in ("braces", "dollars", "env_mismatch"):
            if x[k]:
                flags.append(k)
        if x["labels"] != x["src_labels"]:
            flags.append("labels")
        if x["cites"] != x["src_cites"]:
            flags.append("cites")
        if x["refs"] != x["src_refs"]:
            flags.append("refs")
        if x["lines"] < 10:
            flags.append("thin")
        if flags:
            bad += 1
        print(f"{r['id']:14} {x['lines']:5}/{x['src_lines']:5} "
              f"h={x['han']:5} L={x['labels']}/{x['src_labels']} "
              f"C={x['cites']}/{x['src_cites']} R={x['refs']}/{x['src_refs']} "
              f"{' '.join(flags)}")
    print(f"flagged={bad}")


if __name__ == "__main__":
    main()

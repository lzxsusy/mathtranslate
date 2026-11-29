#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""kp08 资料卡专项校验：逐字 quote ⊂ 所声明印刷页；anchor 行号落在 \\ysrc 页界内。

用法：
  python datasets/kp08/tools/check_quotes.py --pdf-text C:/Users/admin/Downloads/kp0811/full.txt
  python datasets/kp08/tools/check_quotes.py --pdf-text ... --verbose

说明：
- full.txt 由 `pdftotext -layout src.pdf full.txt` 生成，页间以 \\f 分隔；
  第 1 段 = 封面（印刷页 0），第 k+1 段 = 印刷页 k（印刷页 = PDF 页 - 1）。
- quote 与页文本都做空白归一化（连续空白压成一个空格）后做子串匹配。
- anchor 形如 `08_source_code/SY02-57.../源码/chunks/ch-a2-01.tex:L57-L60（说明）`；
  行号必须落在该页 \\ysrc{p} 与下一 \\ysrc 之间（最后一页到文件末）。
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SET = os.path.join(REPO, "datasets", "kp08")
CHUNKS = os.path.join(
    REPO, "08_source_code", "SY02-57_量子几何朗兰兹对偶（Kapustin）", "源码", "chunks"
)

ANCHOR_RE = re.compile(r"^(.*?\.tex):L(\d+)-L(\d+)")


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def load_pages(path: str):
    raw = open(path, encoding="utf-8", errors="replace").read()
    segs = raw.split("\f")
    return {p: norm(segs[p]) for p in range(len(segs) - 1)}


def ysrc_spans():
    """page -> (file, first_line, last_line) 覆盖所有 chunk。"""
    spans = {}
    for f in sorted(glob.glob(os.path.join(CHUNKS, "*.tex"))):
        lines = open(f, encoding="utf-8").read().splitlines()
        marks = [(i + 1, int(m.group(1))) for i, l in enumerate(lines) for m in re.finditer(r"\\ysrc\{(\d+)\}", l)]
        for k, (ln, p) in enumerate(marks):
            end = marks[k + 1][0] - 1 if k + 1 < len(marks) else len(lines)
            spans[p] = (f, ln, end)
    return spans


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf-text", required=True)
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    pages = load_pages(args.pdf_text)
    spans = ysrc_spans()
    bad = 0
    n = 0
    for path in sorted(glob.glob(os.path.join(SET, "cards", "**", "*.json"), recursive=True)):
        d = json.load(open(path, encoding="utf-8"))
        rel = os.path.relpath(path, REPO).replace("\\", "/")
        for i, s in enumerate(d.get("sources", [])):
            n += 1
            pg = s.get("pages") or []
            q = s.get("quote") or ""
            if len(pg) != 1:
                print(f"[warn] {rel} src[{i}] pages={pg}（本检查按单页）")
            p = pg[0] if pg else None
            if p is not None and q:
                if p not in pages:
                    print(f"[FAIL] {rel} src[{i}] 印刷页 {p} 超出范围")
                    bad += 1
                elif norm(q) not in pages[p]:
                    print(f"[FAIL] {rel} src[{i}] p{p}: quote 不在页文本内：{q[:60]!r}")
                    bad += 1
                elif args.verbose:
                    print(f"[ok]   {rel} src[{i}] p{p}")
            a = s.get("anchor") or ""
            m = ANCHOR_RE.match(a)
            if not m:
                print(f"[FAIL] {rel} src[{i}] anchor 无法解析：{a[:60]!r}")
                bad += 1
                continue
            f, l1, l2 = m.group(1), int(m.group(2)), int(m.group(3))
            if p is not None and p in spans:
                sf, s1, s2 = spans[p]
                if not f.endswith(sf.replace("\\", "/")) and os.path.basename(f) != os.path.basename(sf):
                    print(f"[FAIL] {rel} src[{i}] anchor 文件 {os.path.basename(f)} 与页 {p} 所在 {os.path.basename(sf)} 不符")
                    bad += 1
                elif not (s1 <= l1 <= l2 <= s2):
                    print(f"[FAIL] {rel} src[{i}] anchor L{l1}-L{l2} 不在页 {p} 的 L{s1}-L{s2} 内")
                    bad += 1
                elif args.verbose:
                    print(f"[ok]   {rel} src[{i}] anchor {os.path.basename(f)}:L{l1}-L{l2} in p{p} L{s1}-L{s2}")
            elif p is not None:
                print(f"[FAIL] {rel} src[{i}] 没有印刷页 {p} 的 \\ysrc 页界")
                bad += 1
    print(f"\nchecked {n} sources, failures={bad}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

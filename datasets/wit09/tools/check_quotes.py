#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""wit09 资料卡专项校验：逐字 quote ⊂ 所声明印刷页；anchor 行号落在 \\ysrc 页界内。

用法（仓库根）：
  python datasets/wit09/tools/check_quotes.py \
      --pdf-text "08_source_code/SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）/工程文件/work/底本_full.txt"
  python datasets/wit09/tools/check_quotes.py --pdf-text ... --verbose

说明：
- 底本抽文以 `===== PDF PAGE n =====` 分页，n 即印刷页（= PDF 页，1–37）。
- quote 与页文本都做空白归一化（连续空白压成一个空格），并做连字折叠
  （ﬁ→fi, ﬂ→fl, ﬀ→ff, ﬃ→ffi, ﬄ→ffl, ﬅ→ft, ﬆ→st），因为底本抽文保留了 TeX 连字，
  卡片正文用普通字母；折叠后仍要求逐字命中，故 quote 必须在页内真实出现（仅字形归一）。
- anchor 形如 `08_source_code/SY02-93_.../源码/chunks/ch-04.tex:L27-L33（说明）`；
  行号区间必须完整落在该印刷页的 \\ysrc{p} 与下一个 \\ysrc{p+1} 之间。
  SY02-93 的一页可能跨 chunk 文件（页起于上一块末尾、延伸到下一块首个页锚之前），
  因此页界按 chunk 文件顺序建成全局有序标记表，再按文件边界切成若干段；
  anchor 只要完整落在其中一段内即通过。
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SET = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(SET))
CHUNKS = os.path.join(REPO, "08_source_code",
                      "SY02-93_Nahm与Bogomolny方程及几何Langlands（Witten）", "源码", "chunks")

ANCHOR_RE = re.compile(r"^(.*?\.tex):L(\d+)-L(\d+)")
PAGE_RE = re.compile(r"=====\s*PDF PAGE (\d+)\s*=====")
LIGATURES = {"\ufb01": "fi", "\ufb02": "fl", "\ufb00": "ff", "\ufb03": "ffi",
             "\ufb04": "ffl", "\ufb05": "ft", "\ufb06": "st"}


def norm(s: str) -> str:
    for k, v in LIGATURES.items():
        s = s.replace(k, v)
    return re.sub(r"\s+", " ", s).strip()


def load_pages(path: str):
    raw = open(path, encoding="utf-8", errors="replace").read()
    pages = {}
    parts = PAGE_RE.split(raw)
    for i in range(1, len(parts), 2):
        pages[int(parts[i])] = norm(parts[i + 1])
    return pages


def page_segments():
    """page -> [(file, first_line, last_line), ...]，跨文件页切成多段。"""
    marks = []  # (file, lineno, page)
    for f in sorted(glob.glob(os.path.join(CHUNKS, "*.tex"))):
        lines = open(f, encoding="utf-8").read().splitlines()
        for i, l in enumerate(lines):
            for m in re.finditer(r"\\ysrc\{(\d+)\}", l):
                marks.append((f, i + 1, int(m.group(1))))
    segs = {}
    cache = {}

    def nlines(f):
        if f not in cache:
            cache[f] = len(open(f, encoding="utf-8").read().splitlines())
        return cache[f]

    for k, (f, ln, p) in enumerate(marks):
        if k + 1 == len(marks):
            segs.setdefault(p, []).append((f, ln, nlines(f)))
            continue
        nf, nln, _ = marks[k + 1]
        if nf == f:
            segs.setdefault(p, []).append((f, ln, nln - 1))
        else:
            # 本页起于 f 的 ln 行，延伸到 f 末行，再延续到下一块首个页锚之前
            segs.setdefault(p, []).append((f, ln, nlines(f)))
            if nln - 1 >= 1:
                segs.setdefault(p, []).append((nf, 1, nln - 1))
    return segs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf-text", required=True)
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    pages = load_pages(args.pdf_text)
    segs = page_segments()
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
                print("[warn] %s src[%d] pages=%s（本检查按单页）" % (rel, i, pg))
            p = pg[0] if pg else None
            if p is not None and q:
                if p not in pages:
                    print("[FAIL] %s src[%d] 印刷页 %s 超出范围" % (rel, i, p))
                    bad += 1
                elif norm(q) not in pages[p]:
                    print("[FAIL] %s src[%d] p%s: quote 不在页文本内：%r" % (rel, i, p, q[:60]))
                    bad += 1
                elif args.verbose:
                    print("[ok]   %s src[%d] p%s quote" % (rel, i, p))
            a = s.get("anchor") or ""
            m = ANCHOR_RE.match(a)
            if not m:
                print("[FAIL] %s src[%d] anchor 无法解析：%r" % (rel, i, a[:60]))
                bad += 1
                continue
            f, l1, l2 = m.group(1), int(m.group(2)), int(m.group(3))
            if p not in segs:
                print("[FAIL] %s src[%d] 没有印刷页 %s 的 \\ysrc 页界" % (rel, i, p))
                bad += 1
                continue
            hit = False
            for sf, s1, s2 in segs[p]:
                if os.path.basename(f) != os.path.basename(sf):
                    continue
                if s1 <= l1 <= l2 <= s2:
                    hit = True
                    break
            if hit:
                if args.verbose:
                    print("[ok]   %s src[%d] anchor %s:L%d-L%d in p%s" % (rel, i, os.path.basename(f), l1, l2, p))
            else:
                spans = "; ".join("%s:L%d-L%d" % (os.path.basename(x[0]), x[1], x[2]) for x in segs[p])
                print("[FAIL] %s src[%d] anchor L%d-L%d 不在页 %s 的 %s 内"
                      % (rel, i, l1, l2, p, spans))
                bad += 1
    print("\nchecked %d sources, failures=%d" % (n, bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hit06 资料卡专项校验：逐字 quote ⊂ 所声明印刷页；anchor 行号落在 \\ysrc 页界内。

用法（仓库根）：
  python datasets/hit06/tools/check_quotes.py \
      --pdf-text "08_source_code/SY02-92_G2谱曲线与Langlands对偶（Hitchin）/工程文件/work/底本_full.txt"
  加 --verbose 打印每条通过项。

说明：
- 底本全文 `底本_full.txt` 以 `===== PDF PAGE n =====` 分页，n = 页脚号 = 印刷页（偏移 0）。
- quote 与页文本都做空白归一化（连续空白压成一个空格）后做子串匹配。
- anchor 形如 `08_source_code/SY02-92_.../源码/chunks/ch-5b.tex:L34-L40（说明）`；
  行号必须落在该印刷页的 \\ysrc{p} 与下一个 \\ysrc 之间。页界允许跨文件
  （正文按 main.tex 的 \\input 顺序拼接，如第 2 页起于 ch-1、续到 ch-2）。
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SET = os.path.join(REPO, "datasets", "hit06")
PROJ = os.path.join(REPO, "08_source_code", "SY02-92_G2谱曲线与Langlands对偶（Hitchin）")
SRC = os.path.join(PROJ, "源码")
CHUNKS = os.path.join(SRC, "chunks")

ANCHOR_RE = re.compile(r"^(.*?\.tex):L(\d+)-L(\d+)")
YS_RE = re.compile(r"\\ysrc\{(\d+)\}")


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


def load_pages(path: str):
    raw = open(path, encoding="utf-8", errors="replace").read()
    parts = re.split(r"===== PDF PAGE (\d+) =====", raw)
    pages = {}
    for i in range(1, len(parts), 2):
        pages[int(parts[i])] = norm(parts[i + 1])
    return pages


def input_order():
    main = open(os.path.join(SRC, "main.tex"), encoding="utf-8").read()
    out = []
    for m in re.finditer(r"\\input\{([^}]+)\}", main):
        name = m.group(1)
        p = os.path.join(SRC, name if name.endswith(".tex") else name + ".tex")
        if os.path.exists(p):
            out.append(os.path.normpath(p))
    return out


def page_spans():
    """page -> [(file, lo, hi), ...]，按 \\input 顺序跨文件拼接。"""
    order = input_order()
    marks = []  # (page, file, line)
    for f in order:
        lines = open(f, encoding="utf-8").read().split("\n")
        for i, l in enumerate(lines, 1):
            for m in YS_RE.finditer(l):
                marks.append((int(m.group(1)), f, i))
    nlines = {f: len(open(f, encoding="utf-8").read().split("\n")) for f in order}
    spans = {}
    for k, (p, f, ln) in enumerate(marks):
        if k + 1 < len(marks):
            p2, f2, ln2 = marks[k + 1]
            if f2 == f:
                iv = [(f, ln, ln2 - 1)]
            else:
                i1 = order.index(f)
                i2 = order.index(f2)
                iv = [(f, ln, nlines[f])]
                for mid in order[i1 + 1:i2]:
                    iv.append((mid, 1, nlines[mid]))
                iv.append((f2, 1, ln2 - 1))
        else:
            iv = [(f, ln, nlines[f])]
        spans.setdefault(p, []).extend(iv)
    return spans


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf-text", required=True)
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    pages = load_pages(args.pdf_text)
    spans = page_spans()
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
                    print(f"[ok]   {rel} src[{i}] p{p} quote")
            a = s.get("anchor") or ""
            m = ANCHOR_RE.match(a)
            if not m:
                print(f"[FAIL] {rel} src[{i}] anchor 无法解析：{a[:60]!r}")
                bad += 1
                continue
            af, l1, l2 = os.path.normpath(m.group(1)), int(m.group(2)), int(m.group(3))
            if p is None:
                continue
            if p not in spans:
                print(f"[FAIL] {rel} src[{i}] 没有印刷页 {p} 的 \\ysrc 页界")
                bad += 1
                continue
            ok = False
            for f, lo, hi in spans[p]:
                if af == os.path.normpath(f) and lo <= l1 <= l2 <= hi:
                    ok = True
                    break
            # 也允许 anchor 路径只写相对工程路径（靠文件名匹配）
            if not ok:
                for f, lo, hi in spans[p]:
                    if os.path.basename(af) == os.path.basename(f) and lo <= l1 <= l2 <= hi:
                        ok = True
                        break
            if not ok:
                where = "; ".join("%s:L%d-L%d" % (os.path.basename(f), lo, hi) for f, lo, hi in spans[p])
                print(f"[FAIL] {rel} src[{i}] anchor {os.path.basename(af)}:L{l1}-L{l2} 不在页 {p} 的 {where}")
                bad += 1
            elif args.verbose:
                print(f"[ok]   {rel} src[{i}] anchor {os.path.basename(af)}:L{l1}-L{l2} @p{p}")
    print(f"\nchecked {n} sources, failures={bad}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

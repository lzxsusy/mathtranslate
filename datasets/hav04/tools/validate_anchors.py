# -*- coding: utf-8 -*-
"""校验 hav04 卡片的 anchor 与 quote（对中文 PDF 文本层）。

  python datasets/hav04/tools/validate_anchors.py
  python datasets/hav04/tools/validate_anchors.py --card cards/concepts/xxx.json

检查：
  1. sources[].anchor 指向 08_source_code/SY02-82_.../源码/chapters/pXX.tex 的真实行；
  2. 行区间非空、≤120 行；
  3. sources[].quote 在中文 PDF 文本层命中（去空白、去 $ 后逐字）；
  4. pdf_pages 与 pages 满足 印刷页 = PDF 页 − 13。
退出码 0 = 无 error。
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(os.path.dirname(ROOT))
IDX = os.path.join(ROOT, "工程文件", "page_index.json")
ANCHOR_RE = re.compile(r"(?:源码en|源码)/chapters/([A-Za-z0-9_-]+)\.tex:L(\d+)(?:-L(\d+))?")

errs, warns, oks = [], [], 0


def norm(s: str) -> str:
    s = s.replace("$", "")
    return re.sub(r"\s+", "", s)


def main():
    global oks
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--card")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    with open(IDX, encoding="utf-8") as f:
        idx = json.load(f)
    page_text = {p["pdf_page"]: p["text"] for p in idx["pages"]}

    files = [a.card] if a.card else sorted(glob.glob(os.path.join(ROOT, "cards", "**", "*.json"), recursive=True))
    for fp in files:
        try:
            d = json.load(open(fp, encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            errs.append(f"{os.path.basename(fp)}: JSON 解析失败 {e}")
            continue
        name = os.path.basename(fp)
        for si, s in enumerate(d.get("sources") or []):
            anchor = s.get("anchor") or ""
            m = ANCHOR_RE.search(anchor)
            if not m:
                errs.append(f"{name}: sources[{si}].anchor 无法解析 {anchor!r}")
                continue
            chap, l1, l2 = m.group(1), int(m.group(2)), int(m.group(3)) if m.group(3) else int(m.group(2))
            base = "源码en" if "源码en" in anchor else "源码"
            p = os.path.join(REPO, "08_source_code", "SY02-82_调和分析迹公式与志村簇（Clay 4）", base, "chapters", chap + ".tex")
            if not os.path.isfile(p):
                errs.append(f"{name}: anchor 章文件不存在 {p}")
                continue
            lines = open(p, encoding="utf-8").read().splitlines()
            if not (1 <= l1 <= l2 <= len(lines)):
                errs.append(f"{name}: anchor 行区间 {l1}-{l2} 越界（{chap}.tex 共 {len(lines)} 行）")
                continue
            if l2 - l1 + 1 > 120:
                errs.append(f"{name}: anchor 区间 {l1}-{l2} 超过 120 行")
            if not lines[l1 - 1].strip() or not lines[l2 - 1].strip():
                warns.append(f"{name}: anchor {chap}:{l1}-{l2} 首/末行为空行")
            q = s.get("quote") or ""
            if not q:
                warns.append(f"{name}: sources[{si}] 缺 quote")
                continue
            qn = norm(q)
            pgs = s.get("pdf_pages") or ([x + 13 for x in s.get("pages", [])] if s.get("pages") else [])
            if pgs:
                hit = [pg for pg in pgs if qn and qn in page_text.get(pg, "")]
                if not hit:
                    # try whole book, report actual page
                    anyhit = [pg for pg, t in page_text.items() if qn and qn in t]
                    if anyhit:
                        errs.append(f"{name}: quote 不在声明页 {pgs}，实际命中 PDF p.{anyhit[:3]}")
                    else:
                        errs.append(f"{name}: quote 在中文 PDF 文本层未命中（前 30 字：{q[:30]}）")
                else:
                    oks += 1
            else:
                warns.append(f"{name}: sources[{si}] 无 pages/pdf_pages")
            # page consistency
            if s.get("pages") and s.get("pdf_pages"):
                for pg, pp in zip(s["pages"], s["pdf_pages"]):
                    if pp - pg != 13:
                        errs.append(f"{name}: pages/pdf_pages 偏移不是 13（{pg}→{pp}）")
    print(f"cards={len(files)} quote_hits={oks} errors={len(errs)} warns={len(warns)}")
    for e in errs[:80]:
        print("ERROR", e)
    if not a.quiet:
        for w in warns[:40]:
            print("WARN", w)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())

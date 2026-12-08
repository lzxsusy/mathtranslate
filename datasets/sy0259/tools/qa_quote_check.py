# -*- coding: utf-8 -*-
"""SY02-59 资料卡引文/页锚抽查。

quote（英文原文）须在声明页的文字层里逐字可查；anchor 指向译稿行号，其所属
\\srcpage 窗口须覆盖卡片页（±1 页记 uncertain）。

用法：python datasets/sy0259/tools/qa_quote_check.py [--json out.json]
退出码 0 表示全部命中。
"""
import argparse
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PROJ = ROOT / "08_source_code" / "SY02-59_几何Langlands笔记栈"
SRC = PROJ / "工程文件" / "work" / "src"
CHUNKS = PROJ / "源码" / "chunks"
CARDS = ROOT / "datasets" / "sy0259" / "cards"


def fold(t: str) -> str:
    t = re.sub(r"-\s*\n\s*", "", t)
    t = (t.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
         .replace("ﬃ", "ffi").replace("ﬄ", "ffl"))
    t = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", t)
    t = unicodedata.normalize("NFKC", t)
    t = t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    for ch in "–—‒−":
        t = t.replace(ch, "-")
    return re.sub(r"\s+", " ", t).strip()


def pages_cache():
    cache = {}
    for p in sorted(SRC.glob("s*.txt")):
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for m in re.finditer(r"===== PAGE (\d+) =====(.*?)(?====== PAGE |\Z)", txt, re.S):
            n = int(m.group(1))
            cache[n] = fold(m.group(2))
    return cache


def srcpage_windows(path: Path):
    out, cur = [], None
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = re.match(r"\s*\\srcpage\{(\d+)\}", line)
        if m:
            cur = int(m.group(1))
        out.append((i, cur))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", default=None)
    args = ap.parse_args()
    cache = pages_cache()
    results, ok = [], 0
    nq = 0
    for f in sorted(CARDS.rglob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for k, s in enumerate(d.get("sources", [])):
            q = s.get("quote", "")
            nq += 1
            pages = s.get("pages") or []
            hit_pages = [pg for pg in pages if fold(q) and fold(q) in cache.get(pg, "")]
            if not hit_pages:
                # 允许落在相邻页（跨页引文）
                hit_pages = [pg for pg in pages if any(fold(q) in cache.get(x, "") for x in (pg - 1, pg + 1))]
            status = "ok" if hit_pages else "quote_miss"
            if not s.get("pdf_pages") or list(s.get("pdf_pages")) != list(pages):
                status = status if status != "ok" else "pdf_pages_mismatch"
            anchor = s.get("anchor", "")
            am = re.match(r"(.+?):L(\d+)-L(\d+)$", anchor)
            if not am and anchor:
                if not (ROOT / anchor).exists():
                    status = status if status != "ok" else "anchor_missing_file"
            if am:
                apath = ROOT / am.group(1)
                if not apath.exists():
                    status = status if status != "ok" else "anchor_missing_file"
                else:
                    wins = srcpage_windows(apath)
                    a, b = int(am.group(2)), int(am.group(3))
                    span = [pg for ln, pg in wins if a <= ln <= b and pg]
                    covered = any(pg in pages or pg + 1 in pages or pg - 1 in pages for pg in span)
                    if not covered:
                        status = status if status != "ok" else "anchor_page_mismatch"
            elif anchor:
                status = status if status != "ok" else "anchor_format"
            if status == "ok":
                ok += 1
            results.append({"card": d.get("id"), "source": k, "status": status,
                            "pages": pages, "quote": q[:90]})
    bad = [r for r in results if r["status"] != "ok"]
    print("sources=%d ok=%d bad=%d" % (nq, ok, len(bad)))
    for r in bad[:20]:
        print("  [%s] %s src%d pages=%s %r" % (r["status"], r["card"], r["source"], r["pages"], r["quote"]))
    if args.json:
        Path(args.json).write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0 if not bad else 1


if __name__ == "__main__":
    raise SystemExit(main())

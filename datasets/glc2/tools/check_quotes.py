# -*- coding: utf-8 -*-
"""glc2 引文回查：每张卡的 quote 必须逐字出现在 sources[0].pages[0] 对应的底本页文本层里。

用法（在 datasets/glc2 下）：
  python tools/check_quotes.py
  python tools/check_quotes.py --pdftext "…/工程文件/work/pdftext"
"""
import argparse, glob, json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_TEXT = os.path.join(
    ROOT, "..", "..", "08_source_code",
    "SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE", "工程文件", "work", "pdftext")


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("—", "-").replace("–", "-").replace("’", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdftext", default=DEFAULT_TEXT)
    a = ap.parse_args()
    paths = sorted(glob.glob(os.path.join(ROOT, "cards", "**", "*.json"), recursive=True))
    bad = 0
    for p in paths:
        c = json.load(open(p, encoding="utf-8"))
        q = c.get("quote", "")
        src = (c.get("sources") or [{}])[0]
        pages = src.get("pages") or []
        if not pages:
            print(f"✗ {os.path.basename(p)}: sources[0].pages 为空")
            bad += 1
            continue
        pg = pages[0]
        fp = os.path.join(a.pdftext, "p%03d.txt" % pg)
        if not os.path.exists(fp):
            print(f"✗ {os.path.basename(p)}: 缺页文本 {fp}")
            bad += 1
            continue
        text = norm(open(fp, encoding="utf-8").read())
        if norm(q) not in text:
            print(f"✗ {os.path.basename(p)}: quote 不在 p.{pg} 文本层里")
            print(f"    quote={q!r}")
            bad += 1
        else:
            print(f"✓ {os.path.basename(p)} p.{pg}")
    print(f"\n{len(paths)} 张，{bad} 张引文回查失败")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

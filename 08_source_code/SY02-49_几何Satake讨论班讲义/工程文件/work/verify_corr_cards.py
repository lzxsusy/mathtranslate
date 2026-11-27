# -*- coding: utf-8 -*-
"""Verify the five correction cards: JSON parse, quote fidelity, field shape."""
import json
import re
from pathlib import Path

CARDS = Path(r"C:\Users\admin\Desktop\数译发布\gitee_shuyi\datasets\satake17\cards\corrections")
SRC = Path(r"C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-49_几何Satake讨论班讲义\工程文件\work\原文")

pairs = {
    "su-n-complexification.json": "s01_p01-02.txt",
    "uniformizer-p.json": "s02_p02-05.txt",
    "x2-should-be-xalpha.json": "s04_p08-13.txt",
    "gr-mu-closure-typo.json": "s04_p08-13.txt",
    "intersection-homology-indices.json": "s05_p13-16.txt",
}

def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()

ok = True
for name, srcname in pairs.items():
    p = CARDS / name
    try:
        d = json.loads(p.read_text(encoding="utf-8"))
    except Exception as ex:  # noqa: BLE001
        ok = False
        print(f"[JSON FAIL] {name}: {ex}")
        continue
    raw_src = (SRC / srcname).read_text(encoding="utf-8")
    nt = norm(raw_src)
    q = norm(d["sources"][0]["quote"])
    in_src = q in nt
    # original should differ from quote only where the print differs (gr-mu)
    o = norm(d["original"])
    print(f"{name}: id={d['id']} track={d['track']} len={len(p.read_text(encoding='utf-8').encode('utf-8'))}B "
          f"quote_in_source={in_src} quote_eq_original={q == o} ligatures={[hex(ord(c)) for c in q if ord(c) in (0xFB00, 0xFB01, 0xFB02)]}")
    if not in_src:
        ok = False
        # show first divergence
        for i in range(min(len(q), len(nt))):
            if q[i] != nt[nt.find(q[:20]) + i] if nt.find(q[:20]) >= 0 else True:
                print("  divergence at", i, repr(q[max(0, i - 30):i + 30]), "||", repr(nt[max(0, nt.find(q[:20]) + i - 30):nt.find(q[:20]) + i + 30]))
                break

print("ALL_QUOTES_OK" if ok else "QUOTE_PROBLEMS")

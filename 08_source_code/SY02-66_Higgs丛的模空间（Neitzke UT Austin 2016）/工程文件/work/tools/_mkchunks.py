# -*- coding: utf-8 -*-
"""按页范围重写 chunks.json + _chunkmap.tsv。

块 → 陈述的归属**显式写死**（不按页面正则重算）：原文里陈述、小节、习题三套编号
都打印成 "X.Y"，且存在前向引用与 "[35] Proposition 7.1.14" 这类多级引用，
按页面正则自动切分会在块界上错一两条。实际边界以本文件的 RANGES 为准。
"""
import io, os, sys, json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _inventory as inv

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PLAN = [
    ("ch01", 9, 16), ("ch02", 17, 25), ("ch03", 26, 37), ("ch04", 38, 47),
    ("ch05", 48, 55), ("ch06", 56, 62), ("ch07", 63, 70), ("ch08", 71, 79),
    ("ch09", 80, 91), ("ch10", 92, 99), ("ch11", 100, 107), ("ch12", 108, 116),
    ("ch13", 117, 125),
]

# 每块覆盖的陈述（首、末，含端点）；顺序即全书顺序，块之间不重不漏
RANGES = {
    "ch01": ("2.1", "2.20"), "ch02": ("2.21", "2.54"), "ch03": ("2.55", "3.17"),
    "ch04": ("3.18", "3.37"), "ch05": ("3.38", "3.41"), "ch06": ("3.42", "3.51"),
    "ch07": ("3.52", "4.25"), "ch08": ("4.26", "5.16"), "ch09": ("5.17", "5.37"),
    "ch10": ("6.1", "6.13"), "ch11": ("6.14", "6.33"), "ch12": ("6.34", "7.7"),
    "ch13": ("7.8", "7.27"),
}

st = inv.statements()
order = [s["key"] for s in st]
idx = {k: i for i, k in enumerate(order)}

rows, out = [], []
total = 0
for cid, a, b in PLAN:
    k0, k1 = RANGES[cid]
    keys = order[idx[k0]: idx[k1] + 1]
    txt = "".join(inv.PAGES[n] for n in range(a, b + 1))
    out.append({"id": cid, "from": a, "to": b,
                "chars": len(txt), "tokens": round(len(txt) / 3.6)})
    rows.append((cid, a, b, len(txt), len(keys), keys[0], keys[-1], " ".join(keys)))
    total += len(keys)

json.dump(out, io.open(os.path.join(ROOT, "chunks.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
with io.open(os.path.join(ROOT, "_chunkmap.tsv"), "w", encoding="utf-8") as fh:
    fh.write("块\t起页\t止页\t字符\t陈述数\t首\t末\t编号\n")
    for r in rows:
        fh.write("\t".join(str(x) for x in r) + "\n")

print(f"13 块，{total} 条陈述（应为 239）")
for r in rows:
    print(f"{r[0]} p{r[1]:>3}-{r[2]:>3} {r[3]:>6}ch {r[4]:>3}条 {r[5]:>6}..{r[6]}")

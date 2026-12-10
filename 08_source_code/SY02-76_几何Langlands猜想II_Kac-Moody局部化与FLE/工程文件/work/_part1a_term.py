# -*- coding: utf-8 -*-
"""Apply lead-approved terminology unification: 因子化 -> 分解 (factorization contexts only).

Only the token 因子化 is replaced (it never denotes decomposition).
Also fixes ch03 unital wording (幺正 -> 有单位) which conflicts with ch01/definitions.tsv.
"""
import io, re, sys

ROOT = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE\源码\chunks"

def load(p):
    with io.open(p, "r", encoding="utf-8", newline="") as f:
        return f.read()

def save(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)

report = []
for ch in ("ch03", "ch04", "ch05"):
    p = ROOT + "\\" + ch + ".tex"
    s = load(p)
    n = s.count("因子化")
    s2 = s.replace("因子化", "分解")
    if ch == "ch03":
        reps = [
            ("严格幺正", "严格有单位"),
            ("lax 幺正", "松弛有单位"),
            ("（幺正的）", "（有单位的）"),
            ("自然幺正", "自然有单位"),
            ("lax 分解范畴", "松弛分解范畴"),
            ("为相应的球对象范畴", "为相应的球面对象范畴"),
        ]
        for a, b in reps:
            c = s2.count(a)
            s2 = s2.replace(a, b)
            report.append("  %s: %r -> %r  x%d" % (ch, a, b, c))
    save(p, s2)
    report.append("%s: 因子化 x%d -> 分解" % (ch, n))
print("\n".join(report))

# verify
for ch in ("ch02", "ch03", "ch04", "ch05"):
    s = load(ROOT + "\\" + ch + ".tex")
    print(ch, "剩余因子化 =", s.count("因子化"), " 分解 =", s.count("分解"), " 幺正 =", s.count("幺正"))

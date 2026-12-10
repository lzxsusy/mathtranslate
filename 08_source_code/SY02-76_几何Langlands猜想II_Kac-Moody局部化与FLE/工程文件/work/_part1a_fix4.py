# -*- coding: utf-8 -*-
import io
P = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE\源码\chunks\ch04.tex"
with io.open(P, "r", encoding="utf-8", newline="") as f:
    s = f.read()
print("pref{ count:", s.count(r"\pref{"))
s = s.replace(r"（\pref{p:Op duality mon-free Opers} 即此）", r"（\propref{p:Op duality mon-free Opers} 即此）")
print("after:", s.count(r"\pref{"))
with io.open(P, "w", encoding="utf-8", newline="") as f:
    f.write(s)

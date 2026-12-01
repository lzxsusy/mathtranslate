# -*- coding: utf-8 -*-
"""SY02-70 交付前自检：编号陈述清点 + 术语违例扫描 + 编译告警清点。"""
import re, sys, os, glob
import fitz

BASE = r"C:\Users\admin\Desktop\数译发布\shuyi\translations\SY02-70"
PDF = os.path.join(BASE, "源码", "main.pdf")
OUT = os.path.join(BASE, "资料卡", "_review")
os.makedirs(OUT, exist_ok=True)

doc = fitz.open(PDF)
print("页数:", doc.page_count)

# 1) 编号陈述清点
pat = re.compile(r"(定理|命题|引理|推论|定义|猜想|性质)\s*(\d+\.\d+|[A]\.\d+)")
items = set()
per_page = {}
for i, page in enumerate(doc):
    t = page.get_text("text")
    for m in pat.finditer(t):
        key = (m.group(1), m.group(2))
        items.add(key)
        per_page.setdefault(key, i + 1)
print("编号陈述条目数:", len(items))

def num_key(k):
    s = k[1]
    if s.startswith("A"):
        return (9, 0, int(s[2:]))
    a, b = s.split(".")
    return (int(a), int(b), 0)

for k in sorted(items, key=num_key):
    print("  %s %s  (PDF p%d)" % (k[0], k[1], per_page[k]))

# 2) 术语违例扫描
banned = ["常项函子", "畸变层", "幂零群胚", "旗标丛", "本原层", "商化范畴"]
alltext = "".join(p.get_text("text") for p in doc)
viol = []
for w in banned:
    if w in alltext:
        viol.append(w)
print("术语违例:", viol if viol else "无")

# 3) 关键编号锚点检查
anchors = [("定理", "2.2"), ("定理", "2.14"), ("定理", "5.1"),
           ("定理", "6.3"), ("定理", "6.9"), ("定理", "7.9"),
           ("命题", "A.3"), ("定理", "A.4"), ("引理", "A.6"), ("猜想", "1.3")]
missing = [a for a in anchors if a not in items]
print("锚点缺失:", missing if missing else "无")

# 4) 译注计数
print("译注条数:", alltext.count("［译注］"))

with open(os.path.join(OUT, "check_report.txt"), "w", encoding="utf-8") as f:
    f.write("页数 %d\n编号陈述 %d 条\n术语违例 %s\n锚点缺失 %s\n"
            % (doc.page_count, len(items), viol, missing))

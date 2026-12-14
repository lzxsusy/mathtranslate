# -*- coding: utf-8 -*-
"""从底本 PDF 文本层抽取 节/定理 编号 + 印刷页，生成 结构图.tsv。
用法: python tools/build_struct.py
输出列: id  type  label  page  deps  sum  sec
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = os.path.join(ROOT, "工程文件/work/pages")
OUT = os.path.join(ROOT, "工程文件/work/结构图.tsv")

TYPE_MAP = {
    "Theorem": "定理", "Proposition": "命题", "Lemma": "引理", "Corollary": "推论",
    "Definition": "定义", "Remark": "注", "Example": "例", "Conjecture": "猜想",
    "Construction": "构造", "Notation": "记号", "Claim": "断言", "Question": "问题",
    "Warning": "警告", "Variant": "变体", "Terminology": "术语", "Convention": "约定",
    "Principle": "原则", "Exercise": "练习", "Counterexample": "反例",
}
ENV_RE = re.compile(r"(?m)^\s*(%s)\s+(\d+(?:\.\d+)+)\.?\s*(.*)$" % "|".join(TYPE_MAP))
SEC_RE = re.compile(r"(?m)^\s*(\d+(?:\.\d+){0,2})\.\s+([A-Z][^.\n]{2,90})\.")

rows = []
seen = set()
cur_sec = ""
for i in range(1, 97):
    p = os.path.join(PAGES, "p%03d.txt" % i)
    if not os.path.exists(p):
        continue
    txt = open(p, encoding="utf-8", errors="replace").read()
    for line in txt.split("\n"):
        line = line.strip()
        m = SEC_RE.match(line)
        if m and line.count(".") >= 1:
            num, title = m.group(1), m.group(2).strip()
            if num.count(".") <= 1 and num not in seen and len(title.split()) <= 9:
                seen.add(num)
                rows.append([num, "节", num, str(i), "", title, title])
                cur_sec = num
        m = ENV_RE.match(line)
        if m:
            kind, num, rest = m.group(1), m.group(2), m.group(3).strip()
            key = kind + num
            if key in seen:
                continue
            seen.add(key)
            rows.append([num, TYPE_MAP[kind], num, str(i), "", rest[:110], cur_sec])

rows.sort(key=lambda r: [int(x) if x.isdigit() else 0 for x in r[0].split(".")])
with open(OUT, "w", encoding="utf-8") as f:
    f.write("id\ttype\tlabel\tpage\tdeps\tsum\tsec\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
print("rows:", len(rows))
from collections import Counter
print(Counter(r[1] for r in rows))

# -*- coding: utf-8 -*-
"""把契约里旧式的 节.小节.序号 编号改成论文实际显示的 节.序号 编号。"""
import io
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "source", "main_orig.tex")
CONTRACTS = os.path.join(ROOT, "工程文件", "work", "contracts")

ENVS = ("theorem", "examples", "lemma", "question", "idea", "computation",
        "prop", "corollary", "definition", "remark")

sec = 0
subsec = 0
ctr = 0      # 本节内定理类环境累计（不随小节重置）
idx = 0      # 本小节内第几个
counter = {}

for line in io.open(SRC, encoding="utf-8"):
    s = line.strip()
    if re.match(r"\\section\{", s):
        sec += 1
        subsec = 0
        ctr = 0
        idx = 0
        continue
    if re.match(r"\\subsection\{", s):
        subsec += 1
        idx = 0
        continue
    m = re.match(r"\\begin\{(" + "|".join(ENVS) + r")\}", s)
    if m:
        ctr += 1
        idx += 1
        counter[(sec, subsec, idx)] = "%d.%d" % (sec, ctr)

pat = re.compile(r"(?<![\d.])(\d{1,2})\.(\d{1,2})\.(\d{1,2})(?![\d.])")
changed = 0
for fn in sorted(os.listdir(CONTRACTS)):
    if not fn.endswith(".md"):
        continue
    p = os.path.join(CONTRACTS, fn)
    s = io.open(p, encoding="utf-8").read()

    def rep(m):
        global changed
        key = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
        if key in counter:
            changed += 1
            return counter[key]
        return m.group(0)

    new = pat.sub(rep, s)
    if new != s:
        io.open(p, "w", encoding="utf-8", newline="\n").write(new)

print("替换 %d 处编号" % changed)
for k in sorted(counter)[:6]:
    print(k, counter[k])

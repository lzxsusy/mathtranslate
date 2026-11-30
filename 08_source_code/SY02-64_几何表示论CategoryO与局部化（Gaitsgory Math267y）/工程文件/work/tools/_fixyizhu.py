# -*- coding: utf-8 -*-
"""给每条译注补「[来源：原文 pNNN]」标记：以译注前最近出现的编号条目（\\pnum 或环境编号）为准，
用 03-条款索引 的编号→页映射定位。已带来源标记的不动。"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = os.path.join(ROOT, "工程文件", "work")
CH = os.path.join(ROOT, "源码", "chunks")

# 编号 → 页
num2page = {}
for line in io.open(os.path.join(W, "_index_body.md"), encoding="utf-8"):
    m = re.match(r"^\|\s*(\d+\.\d+)\s*\|\s*[^|]+\|\s*(p\d{3})\s*\|", line)
    if m:
        num2page[m.group(1)] = m.group(2)

NUM = re.compile(r"\\(?:pnum\{|begin\{(?:thm|lem|prop|pc|cor|defn|rem|exmp|claim)\}\[)(\d+\.\d+)")

total = 0
for f in sorted(os.listdir(CH)):
    if not f.endswith(".tex"):
        continue
    path = os.path.join(CH, f)
    s = io.open(path, encoding="utf-8").read()
    if "\\begin{yizhu}" not in s:
        continue
    # 逐行扫描，记录当前编号
    lines = s.split("\n")
    out = []
    cur = None
    i = 0
    while i < len(lines):
        line = lines[i]
        m = NUM.search(line)
        if m:
            cur = m.group(1)
        if line.strip() == "\\begin{yizhu}":
            # 收集整块
            j = i + 1
            block = []
            while j < len(lines) and lines[j].strip() != "\\end{yizhu}":
                block.append(lines[j])
                j += 1
            body = "\n".join(block)
            if "[来源" not in body and "[译者按" not in body:
                page = num2page.get(cur or "", None)
                tag = "[来源：原文 %s]" % page if page else "[译者按（无外部依据）]"
                # 贴在最后一行正文末尾
                if block:
                    block[-1] = block[-1].rstrip() + " " + tag
                else:
                    block = [tag]
                total += 1
            out.append("\\begin{yizhu}")
            out.extend(block)
            out.append("\\end{yizhu}")
            i = j + 1
            continue
        out.append(line)
        i += 1
    io.open(path, "w", encoding="utf-8").write("\n".join(out))

print("补充来源标记", total, "条")

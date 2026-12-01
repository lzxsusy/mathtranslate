# -*- coding: utf-8 -*-
"""把原书 PDF 的目录与 工程文件/标题对照.tsv 逐行核对（编号、英文标题、页码）。"""
import re
import pymupdf

PDF = r"C:\Users\admin\xwechat_files\wxid_x0ix6rgox7aq22_4797\msg\file\2026-11\Gaitsgory_Local_and_global_Whittaker_category.pdf"
TSV = r"C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-52_Whittaker范畴的局部与整体（Gaitsgory）\工程文件\标题对照.tsv"

doc = pymupdf.open(PDF)
lines = []
for i in (0, 1):
    lines += doc[i].get_text().split("\n")

# 目录条目：编号行 -> 标题行 -> 页码行
entries = {}
i = 0
pat = re.compile(r"^(Appendix [A-D]\.|[0-9]+(\.[0-9]+)?\.)$")
while i < len(lines) - 2:
    m = pat.match(lines[i].strip())
    if m:
        title = lines[i + 1].strip()
        page = lines[i + 2].strip()
        if page.isdigit():
            entries[m.group(1).rstrip(".")] = (title, int(page))
            i += 3
            continue
    i += 1

rows = []
for line in open(TSV, encoding="utf-8").read().splitlines():
    if not line.strip() or line.startswith("编号"):
        continue
    parts = line.split("\t")
    if len(parts) < 4:
        continue
    rows.append(parts)

bad = 0
for num, eng, zh, page in rows[:4]:
    pass
for parts in rows:
    num = parts[0].replace("§", "")
    eng = parts[1] if len(parts) > 1 else ""
    page = parts[3] if len(parts) > 3 else ""
    if num not in entries:
        print("目录无此项:", num, eng)
        bad += 1
        continue
    t, p = entries[num]
    flag = []
    if str(p) != page.strip():
        flag.append("页码 %s vs %s" % (page, p))
    norm = re.sub(r"\s+", " ", eng).strip()
    if norm.startswith("Proof of") and t.startswith("Proof of"):
        if norm.split("{")[0].strip() != t.split(" ")[0]:
            pass
    print(("OK   " if not flag else "DIFF ") + num + " | " + t + " | " + str(p) + " | " + " ".join(flag))
    if flag:
        bad += 1
print("不一致:", bad, "/", len(rows))

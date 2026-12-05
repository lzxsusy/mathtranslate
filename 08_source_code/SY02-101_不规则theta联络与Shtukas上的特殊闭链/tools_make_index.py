#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""生成 资料卡/03-条款索引.md。

读 工程文件/work/chunks.json、源码/main.aux、源码/chunks/<id>.src.txt，产出
「块 / 内容 / 成品页 / 编号公式 / 标签数」表，以及「标签 → 编号 → 成品页」总表。
用法：python tools_make_index.py
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码")
CH = os.path.join(SRC, "chunks")
OUT = os.path.join(ROOT, "资料卡", "03-条款索引.md")


def labels_pages():
    """标签 → (编号, 页)，取 main.aux 里第一次出现的记录。"""
    res = {}
    path = os.path.join(SRC, "main.aux")
    if not os.path.exists(path):
        return res
    for line in open(path, encoding="utf-8", errors="ignore"):
        m = re.match(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{([^}]*)\}", line)
        if m and m.group(1) not in res:
            res[m.group(1)] = (m.group(2), m.group(3))
    return res


def main():
    chunks = json.load(open(os.path.join(ROOT, "工程文件", "work", "chunks.json"), encoding="utf-8"))
    labs = labels_pages()
    rows = []
    for c in chunks:
        cid = c["id"]
        body = open(os.path.join(CH, cid + ".src.txt"), encoding="utf-8", errors="ignore").read()
        own = re.findall(r"\\label\{([^}]*)\}", body)
        pages = [labs[k][1] for k in own if k in labs]
        neq = len(re.findall(r"\\begin\{(equation|align|gather|multline|eqnarray)\*?\}", body))
        title = c.get("title", "").strip() or "—"
        rows.append((cid, title, min(pages) if pages else "—", neq, len(own)))
    lab_rows = [(k, v[0], v[1]) for k, v in sorted(labs.items(), key=lambda kv: (kv[1][1], kv[1][0]))]
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("# 条款索引\n\n")
        f.write("本表把译本的每一块（`工程文件/work/chunks.json` 里的一个 chunk）与它在成品 PDF 中的页码、"
                "编号公式数、标签数对应起来；第二张表给出每个 `\\label` 的编号与成品页，"
                "便于按原文页码、节号或编号回查。\n\n")
        f.write("> 页码是**成品 PDF 的物理页**（题名页 = 1），不是底本页码。底本页码见 `01-概念.tsv` 与 `02-命题.tsv` 的「原文位置」列。\n\n")
        f.write("## 一、分块索引\n\n")
        f.write("| 块 | 内容 | 起始成品页 | 编号公式 | 标签数 |\n| --- | --- | --- | --- | --- |\n")
        for cid, title, page, neq, nl in rows:
            f.write("| %s | %s | %s | %d | %d |\n" % (cid, title.replace("|", "/"), page, neq, nl))
        f.write("\n## 二、标签 → 编号 → 成品页\n\n")
        f.write("| 标签 | 编号 | 成品页 |\n| --- | --- | --- |\n")
        for lab, num, page in lab_rows:
            f.write("| `%s` | %s | %s |\n" % (lab, num, page))
        f.write("\n共 %d 个标签。\n\n" % len(lab_rows))
        f.write("## 三、怎么用\n\n")
        f.write("1. 想找某条定理：先在第二张表按编号（如 `4.3`）或标签名（如 `thm:geo=cat`）查到成品页。\n")
        f.write("2. 想找原文页码：用 `01-概念.tsv` / `02-命题.tsv` 的「原文位置」列（形如 `B §4, p.31`）。\n")
        f.write("3. 想找某一段落：用第一张表按块号定位，再在该块 `源码/chunks/<id>.tex` 里检索关键词。\n")
    print("已生成", os.path.basename(OUT), len(rows), "块", len(lab_rows), "标签")


if __name__ == "__main__":
    main()

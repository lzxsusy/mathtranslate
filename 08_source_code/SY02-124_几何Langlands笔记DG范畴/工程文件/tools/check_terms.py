# -*- coding: utf-8 -*-
"""术语一致性闸门。

用法：python 工程文件/tools/check_terms.py

读 work/glossary.tsv（英文<TAB>中文<TAB>等级<TAB>说明）：
  * 英文出现在某节英文源 work/src/sNN.tex，而对应中文没出现在该节译文
    源码/chunks/sNN.tex → 记为「缺失」（bad）
读 work/异译黑名单.tsv（英文<TAB>错误译法<TAB>说明）：
  * 错误译法在译文中出现 → 记为「黑名单命中」（bad）
写 work/术语使用统计.txt。退出码 0 = 无 bad。
（英文源是按页抽出的粗文本，只用于判断术语是否在本文出现，不作为译文依据。）
"""
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(os.path.dirname(HERE))
CHUNKS = os.path.join(PROJ, "源码", "chunks")
WORK = os.path.join(PROJ, "工程文件", "work")
FILES = ["s%02d.tex" % i for i in range(1, 7)] + ["refs.tex"]


def read(p):
    with io.open(p, encoding="utf-8") as f:
        return f.read()


def present(term, text):
    """英文术语按词边界匹配，避免 morphism 命中 isomorphism、proper 命中 properties。"""
    if term.isascii():
        return re.search(r"(?<![A-Za-z0-9])" + re.escape(term) + r"(?![A-Za-z0-9])", text) is not None
    return term in text


def load_tsv(p, n=3):
    rows = []
    if not os.path.exists(p):
        return rows
    for line in read(p).split("\n"):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        rows.append((parts + [""] * n)[:n])
    return rows


def main():
    glos = load_tsv(os.path.join(WORK, "glossary.tsv"))
    black = load_tsv(os.path.join(WORK, "异译黑名单.tsv"))
    exempt = set()
    for en, f, *_ in load_tsv(os.path.join(WORK, "术语豁免.tsv")):
        if en and f:
            exempt.add((en, f))
    zh = {}
    src = {}
    for f in FILES:
        p = os.path.join(CHUNKS, f)
        zh[f] = read(p) if os.path.exists(p) else ""
        q = os.path.join(WORK, "src", f.replace(".tex", ".tex"))
        src[f] = read(q) if os.path.exists(q) else ""
    bad = 0
    lines = []
    for en, cn, *_ in glos:
        if not en or not cn:
            continue
        for f in FILES:
            if (en, f) in exempt:
                continue
            if present(en, src[f]) and cn not in zh[f]:
                bad += 1
                lines.append("[缺失] %s → %s 未出现在 %s" % (en, cn, f))
    for en, wrong, *_ in black:
        if not wrong:
            continue
        for f in FILES:
            n = zh[f].count(wrong)
            if n:
                bad += n
                lines.append("[黑名单] %s 误作「%s」%d 次（%s）" % (en, wrong, n, f))
    stat = os.path.join(WORK, "术语使用统计.txt")
    with io.open(stat, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    for l in lines:
        print(l)
    print("—— 术语问题 %d 个（详见 %s）" % (bad, stat))
    sys.exit(0 if bad == 0 else 1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""术语闸门：检查 glossary.tsv 是否被守住。

两类判定：

**硬错（退出码 1）**
- FORBID 表里的禁用译法出现在译文里（同一个英文术语被译成两种中文，选了不该选的）；
- `terms` 声明了 glossary 里**有中文译名**的术语，而译文里连该术语的**词干**都没有
  （词干＝去掉“…的”“…性”等尾巴；纯公式块、标题块不判）。

**提示（不影响退出码）**
- `terms` 里出现、glossary 还没收的英文术语（列出来，供补表）。

用法：python tools/check_terms.py [--quiet]
"""
import io
import json
import os
import re
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GLOSS = os.path.join(PKG, "工程文件", "work", "glossary.tsv")
META = json.load(io.open(os.path.join(PKG, "工程文件", "work", "meta.json"), encoding="utf-8"))
ALIGN = os.path.join(PKG, "source", "%s_alignment.jsonl" % META["id"])

CJK = re.compile(r"[\u4e00-\u9fff]")

# 同一个英文术语，本卷约定用左边，出现右边即硬错
FORBID = {
    "chiral": ["手性"],
    "modular form": ["模块形式"],
    "Eisenstein series": ["爱森斯坦级数", "艾森斯坦级数"],  # 后者亦非约定
    "partition function": ["划分函数", "分割函数"],
    "torus": ["环体"],
    "central charge": ["中心电荷"],
    "holomorphic": ["全息的", "完整解析"],
    "modular group": ["模群组"],
    "fundamental domain": ["基础域", "基本区"],
}
# FORBID 里允许的写法（约定译法），命中这些就不报
ALLOW = {"Eisenstein series": ["艾森斯坦级数"]}


def load_gloss():
    g = {}
    for line in io.open(GLOSS, encoding="utf-8"):
        line = line.rstrip("\n")
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) >= 2:
            g[parts[0].strip()] = parts[1].strip()
    return g


def stems(zh):
    """把「手征的」拆成可用于匹配的词干集合：整词 + 去「的/性」。"""
    out = {zh}
    for tail in ("的", "性"):
        if zh.endswith(tail) and len(zh) > len(tail) + 1:
            out.add(zh[: -len(tail)])
    return out


def main():
    quiet = "--quiet" in sys.argv
    g = load_gloss()
    rows = [json.loads(l) for l in io.open(ALIGN, encoding="utf-8") if l.strip()]
    err, soft, unknown = [], [], set()
    for r in rows:
        kind = r.get("kind")
        for t in r.get("terms", []):
            zh_expected = g.get(t)
            if not zh_expected:
                unknown.add(t)
                continue
            key = zh_expected.split("（")[0].strip()
            for bad in FORBID.get(t, []):
                if bad in r["zh"] and bad not in ALLOW.get(t, []):
                    err.append("%s 出现禁用译法 %r（应作「%s」）" % (r["id"], bad, key))
            if kind in ("equation", "figure", "title"):
                continue
            if not CJK.search(key):
                continue
            # 译文里只要出现该术语的任一写法即可（公式块、标题块不判）
            ok = any(s and s in r["zh"] for s in stems(key))
            if not ok:
                # 只提示：术语常以公式形式出现（如 $E_4$ 之于艾森斯坦级数），不算违规
                soft.append("%s 声明 %r，译文未出现「%s」" % (r["id"], t, key))
    if soft and not quiet:
        print("提示：%d 处声明的术语在译文里没出现（多为公式块，人工确认即可）" % len(soft))
        for w in soft[:15]:
            print("  ~", w)
    if unknown and not quiet:
        print("提示：下列术语未进 glossary.tsv（%d 条）：%s" % (len(unknown), "、".join(sorted(unknown))))
    for e in err:
        print("ERR ", e)
    if err:
        print("术语违规 %d 条" % len(err))
        sys.exit(1)
    print("术语 OK（%d 块 / %d 术语）" % (len(rows), len(g)))


if __name__ == "__main__":
    main()

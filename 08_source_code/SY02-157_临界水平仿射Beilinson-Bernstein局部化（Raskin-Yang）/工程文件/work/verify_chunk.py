#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""verify_chunk.py <chunk_id> — 施工手自检：对照 excerpts/<chunk>.tex 检查结构守恒、残留、译注来源。"""
import os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
root = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
work = os.path.join(root, "工程文件", "work")
cid = sys.argv[1]
src = open(os.path.join(work, "excerpts", cid + ".tex"), encoding="utf-8").read()
dstp = os.path.join(root, "源码", "chunks", cid + ".tex")
if not os.path.exists(dstp):
    print("MISSING", dstp); sys.exit(1)
dst = open(dstp, encoding="utf-8").read()
def _strip_comments(t):
    return "\n".join(re.sub(r"(?<!\\)%.*", "", ln) for ln in t.splitlines())
def keys(t, pat):
    t = _strip_comments(t)
    return set(re.findall(pat, t))
errs = []
for pat, name in [
    (r"\\label\{([^}]+)\}", "label"),
    (r"\\(?:ref|eqref|pageref)\{([^}]+)\}", "ref"),
    (r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}", "cite"),
    (r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", "bibitem"),
]:
    a, b = keys(src, pat), keys(dst, pat)
    if a != b:
        errs.append(f"{name} 不一致: 缺={sorted(a-b)[:8]} 多={sorted(b-a)[:8]}")
from collections import Counter
for env in (r"equation", r"equation\*", r"multline\*?", r"align\*?", r"gather\*?", r"itemize", r"enumerate", r"proof", r"tikzcd", r"thebibliography", r"lemma", r"theorem", r"proposition", r"corollary", r"definition", r"remark", r"example"):
    ca = Counter(re.findall(r"\\begin\{" + env + r"\}", src))
    cb = Counter(re.findall(r"\\begin\{" + env + r"\}", dst))
    if ca != cb:
        errs.append(f"环境 {env} 数量不一致: 原 {sum(ca.values())} 译 {sum(cb.values())}")
for m in ("TODO", "FIXME", "待补", "待核", "XXX", "???"):
    if m in dst:
        errs.append(f"残留标记 {m}")
for kw in ("知乎", "百度百科", "CSDN", "简书", "博客园"):
    if kw in dst:
        errs.append(f"黑名单词 {kw}")
# note balance + source marker
for mm in re.finditer(r"\\zhnote\{", dst):
    i = mm.end(); depth = 1; j = i
    while j < len(dst) and depth:
        if dst[j] == "\\":
            j += 2; continue
        if dst[j] == "{": depth += 1
        elif dst[j] == "}": depth -= 1
        j += 1
    if depth:
        errs.append("zhnote 花括号不配对 at line %d" % (dst[:mm.start()].count("\n") + 1))
        continue
    block = dst[i:j-1]
    if not any(k in block for k in ("[来源：", "[译者按", "[依据：")):
        errs.append("译注缺来源标记: " + block[:60])
bare = re.sub(r"\$[^$]*\$", "", dst)
for m in re.finditer(r"[\u4e00-\u9fff][,;:!?][\u4e00-\u9fff]", bare):
    errs.append("中文间半角标点: " + bare[max(0,m.start()-20):m.end()+20].replace("\n", " "))
if dst.count("$") % 2:
    errs.append("$ 个数为奇数")
if errs:
    print(f"FAIL {cid}: {len(errs)} 项")
    for e in errs[:20]: print("  -", e)
    sys.exit(1)
notes = len(re.findall(r"\\zhnote\{", dst))
print(f"OK {cid}: label/ref/cite 守恒，环境守恒，译注 {notes} 条，无残留/黑名单/半角标点问题")

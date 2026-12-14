# -*- coding: utf-8 -*-
"""打印每个源文块的节标题与定理类环境摘要（供 Lead 写契约卡/译手须知）。"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "工程文件/work/源文")
ENVS = "thm|thm\\*|mainthm|prop|prop-const|lem|sublem|cor|defin|rem|example|conjecture|construction|notation|claim|question|warning|variant|terminology|convention|princ\\*|mainconjecture|exer|counterexample"

for fn in sorted(os.listdir(SRC)):
    if not fn.endswith(".tex"):
        continue
    print("\n" + "=" * 100)
    print("### " + fn)
    lines = open(os.path.join(SRC, fn), encoding="utf-8", errors="replace").read().split("\n")
    i, n = 0, len(lines)
    while i < n:
        ln = lines[i]
        m = re.match(r"\s*\\(section|subsection)\*?\{(.*?)\}", ln)
        if m:
            title = re.sub(r"\\[a-zA-Z]+\*?", "", m.group(2))
            print(f"  [{'SEC' if m.group(1)=='section' else 'sub'}] {title}")
        e = re.match(r"\s*\\begin\{(%s)\}" % ENVS, ln)
        if e:
            env = e.group(1)
            buf, j = [], i
            while j < n and j < i + 40:
                buf.append(lines[j])
                if re.search(r"\\end\{%s\}" % re.escape(env), lines[j]):
                    break
                j += 1
            block = " ".join(buf)
            lab = re.search(r"\\label\{([^}]*)\}", block)
            txt = re.sub(r"\$[^$]*\$", " ⟨math⟩ ", block)
            txt = re.sub(r"\\begin\{[^}]*\}|\\end\{[^}]*\}", " ", txt)
            txt = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", txt)
            txt = re.sub(r"[{}]", "", txt)
            txt = re.sub(r"\s+", " ", txt).strip()
            print(f"      <{env}> {('#'+lab.group(1)) if lab else ''} {txt[:150]}")
            i = j
        i += 1

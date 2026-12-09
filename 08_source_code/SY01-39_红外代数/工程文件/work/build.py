# -*- coding: utf-8 -*-
"""生成 slides.tex（双语页）与 corpus.jsonl（逐块对齐语料）。"""
import json, os, re, sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))  # 工程根
SRC = os.path.join(ROOT, "源码")
DATA = os.path.join(HERE, "data")

D = {}
for name in sorted(os.listdir(DATA)):
    if name.startswith("d") and name.endswith(".py"):
        ns = {}
        code = open(os.path.join(DATA, name), encoding="utf-8").read()
        exec(compile(code, name, "exec"), ns)
        D.update(ns["D"])

assert len(D) == 86, len(D)
CJK = re.compile(r"[\u4e00-\u9fff]")

def is_display(s):
    t = s.strip()
    return (t.startswith("$") and t.endswith("$") and not CJK.search(t) and t.count("$") == 2) or t.startswith("\\resizebox")

def body_tex(blocks):
    out = []
    for b in blocks:
        b = b.strip()
        if is_display(b):
            if b.startswith("\\resizebox"):
                out.append("\\begin{center}" + b + "\\end{center}")
            else:
                out.append("\\[" + b[1:-1] + "\\]")
        else:
            out.append(b)
    return "\n\n".join(out)

tpl = []
corpus = []
for n in range(1, 87):
    en, zh = D[n]
    title_en, title_zh = en[0], zh[0]
    tpl.append("\\bislide{%02d}{%s}{%s}\n" % (n, title_zh, body_tex(zh[1:])))
    if n == 1: part = "封面"
    elif n == 2: part = "三动机"
    elif n <= 4: part = "引言"
    elif n == 5: part = "提纲"
    elif n <= 32: part = "I 网与同伦代数"
    elif n <= 46: part = "II 网表示"
    elif n == 47: part = "提纲"
    elif n <= 52: part = "III 带膜的网构造"
    elif n == 53: part = "提纲"
    elif n <= 79: part = "IV LG 与莫尔斯理论"
    elif n <= 83: part = "V 超对称界面"
    elif n == 84: part = "提纲"
    else: part = "总结"
    for i, (e, z) in enumerate(zip(en, zh), 1):
        def clean(x):
            x = x.strip()
            for pre in (r"\resizebox{\linewidth}{!}{",):
                if x.startswith(pre) and x.endswith("}"):
                    x = x[len(pre):-1]
            return x
        corpus.append({
            "id": "ait-%03d-%02d" % (n, i),
            "slide": n,
            "part": part,
            "en": clean(e),
            "zh": clean(z),
        })
    assert len(en) == len(zh), (n, len(en), len(zh))

open(os.path.join(SRC, "chunks", "slides.tex"), "w", encoding="utf-8").write("\n".join(tpl))
with open(os.path.join(HERE, "corpus.jsonl"), "w", encoding="utf-8") as f:
    for r in corpus:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("slides.tex", len(tpl), "pages; corpus", len(corpus), "pairs")

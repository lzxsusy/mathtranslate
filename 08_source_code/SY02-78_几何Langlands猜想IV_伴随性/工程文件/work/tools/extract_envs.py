# -*- coding: utf-8 -*-
"""Extract theorem-like environments from translated chunks and resolve numbers via main.aux."""
import re, os, json, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

ENVS = {
    "thm": "定理", "mainthm": "主定理", "prop": "命题", "cor": "推论",
    "maincor": "主推论", "lem": "引理", "conj": "猜想", "mainconj": "主猜想",
    "defn": "定义", "defin": "定义", "rem": "注", "example": "例",
    "quest": "问题", "claim": "断言", "obs": "观察", "hypoth": "假设",
    "propconstr": "命题-构造", "thmconstr": "定理-构造", "lemconstr": "引理-构造",
}

# labels from aux
aux = open(os.path.join(ROOT, "源码", "main.aux"), encoding="utf-8", errors="ignore").read()
labels = {}
for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{([^}]*)\}", aux):
    labels[m.group(1)] = (m.group(2), m.group(3))

rows = []
for i in range(10):
    fn = os.path.join(ROOT, "源码", "chunks", "ch%02d.tex" % i)
    if not os.path.exists(fn):
        continue
    text = open(fn, encoding="utf-8").read()
    lines = text.split("\n")
    # maintain char offset -> line
    off = 0
    offsets = []
    for ln in lines:
        offsets.append(off)
        off += len(ln) + 1
    for m in re.finditer(r"\\begin\{(" + "|".join(ENVS) + r")\}(?:\[[^\]]*\])?\s*(?:\\label\{([^}]+)\})?", text):
        env = m.group(1)
        lab = m.group(2) or ""
        # find line number
        import bisect
        li = bisect.bisect_right(offsets, m.start()) - 1
        body_start = m.end()
        body = text[body_start:body_start+400]
        body = re.sub(r"\s+", " ", body).strip()
        num, page = labels.get(lab, ("?", "?"))
        rows.append({
            "chunk": "ch%02d" % i, "line": li + 1, "env": ENVS[env], "label": lab,
            "num": num, "page": page, "body": body,
        })

print(json.dumps(rows, ensure_ascii=False, indent=1))
print("TOTAL", len(rows), file=sys.stderr)

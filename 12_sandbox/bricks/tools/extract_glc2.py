# -*- coding: utf-8 -*-
"""SY02-76（GLC II 精读加注本）statement extractor.

Anchors:
  orig_page          <- English source phrase (work/source_sections) matched in work/pdftext/pNNN.txt
  product_pdf_page   <- Chinese phrase matched in 源码/main.pdf
  translation_anchor <- chunks/chNN.tex::line
"""
import json, re, glob, os, sys
sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"C:\Users\admin\Desktop\02_数译出版\数译发布\gitee_shuyi"
PKG = os.path.join(ROOT, "08_source_code", "SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE")
WORK = os.path.join(PKG, "工程文件", "work")
CH = os.path.join(PKG, "源码", "chunks")
SRC = os.path.join(WORK, "source_sections")
PDFTEXT = os.path.join(WORK, "pdftext")
PDF = os.path.join(PKG, "源码", "main.pdf")
OUT = os.path.join(ROOT, "12_sandbox", "bricks", "data", "sy02-76.bricks.jsonl")
ENVS = {"thm": "theorem", "lem": "lemma", "prop": "proposition", "cor": "corollary",
        "defn": "definition", "quest": "exercise", "thmconstr": "construction", "lemconstr": "construction"}
SHORT = {"theorem": "thm", "lemma": "lem", "proposition": "prop", "corollary": "cor",
         "definition": "def", "exercise": "ex", "construction": "constr"}
CHAPS = ["ch01", "ch02", "ch03", "ch04", "ch05", "ch06"]


def strip_zhnotes(s):
    out, i = [], 0
    while True:
        j = s.find("\\zhnote{", i)
        if j < 0:
            out.append(s[i:])
            break
        out.append(s[i:j])
        k = j + len("\\zhnote{")
        depth = 1
        while k < len(s) and depth:
            if s[k] == "{" and s[k - 1] != "\\":
                depth += 1
            elif s[k] == "}" and s[k - 1] != "\\":
                depth -= 1
            k += 1
        i = k
    return "".join(out)


def clean(s):
    s = strip_zhnotes(s)
    s = re.sub(r"\\label\{[^}]*\}", "", s)
    return re.sub(r"\s+", " ", s).strip()


def cjk(s):
    return "".join(re.findall(r"[\u4e00-\u9fff]", s))


def plain_en(s):
    s = re.sub(r"(?m)%.*$", "", s)
    s = re.sub(r"\\label\{[^}]*\}", " ", s)
    s = re.sub(r"\\[a-zA-Z]+", " ", s)
    s = re.sub(r"[^A-Za-z ]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def parse(path):
    t = open(path, encoding="utf-8", errors="replace").read()
    res = {}
    for env, kind in ENVS.items():
        for m in re.finditer(r"\\begin\{" + env + r"\}(.*?)\\end\{" + env + r"\}", t, re.S):
            body = m.group(1)
            lm = re.search(r"\\label\{([^}]*)\}", body)
            if not lm:
                continue
            label = lm.group(1)
            res[label] = {"kind": kind, "body": clean(body), "raw": body,
                          "line": t[:m.start()].count("\n") + 1}
    return res


import fitz
pdf = fitz.open(PDF)
pdf_cjk = [cjk(pdf[i].get_text() or "") for i in range(pdf.page_count)]
src_pages = [(os.path.basename(f), re.sub(r"\s+", " ", open(f, encoding="utf-8", errors="replace").read()))
             for f in sorted(glob.glob(os.path.join(PDFTEXT, "*.txt")))]
lower_pages = [(n, t.lower()) for n, t in src_pages]

rows = []
stat = {"labels_chunk": 0, "no_src": 0, "orig0": 0, "prod0": 0}
for ch in CHAPS:
    cp = os.path.join(CH, ch + ".tex")
    sp = os.path.join(SRC, ch + ".tex")
    if not os.path.exists(cp):
        continue
    cenv = parse(cp)
    senv = parse(sp) if os.path.exists(sp) else {}
    for label, c in cenv.items():
        stat["labels_chunk"] += 1
        kind, body = c["kind"], c["body"]
        if len(body) < 8:
            continue
        orig_page = 0
        if label in senv:
            ws = plain_en(senv[label]["raw"]).lower().split()
            cands = []
            for start in (0, max(0, len(ws) // 3), max(0, 2 * len(ws) // 3)):
                for n in (5, 4):
                    phrase = " ".join(ws[start:start + n])
                    if len(phrase) >= 18 and phrase not in cands:
                        cands.append(phrase)
            votes = {}
            for phrase in cands:
                for nm, txt in lower_pages:
                    if phrase in txt:
                        pg = int(re.search(r"(\d+)", nm).group(1))
                        votes[pg] = votes.get(pg, 0) + 1
            if not votes and len(ws) >= 4:
                for st in range(0, len(ws) - 3, 2):
                    phrase = " ".join(ws[st:st + 4])
                    if len(phrase) < 16:
                        continue
                    for nm, txt in lower_pages:
                        if phrase in txt:
                            pg = int(re.search(r"(\d+)", nm).group(1))
                            votes[pg] = votes.get(pg, 0) + 1
            if not votes and len(ws) >= 3:
                for st in range(0, len(ws) - 2):
                    phrase = " ".join(ws[st:st + 3])
                    if len(phrase) < 14:
                        continue
                    for nm, txt in lower_pages:
                        if phrase in txt:
                            pg = int(re.search(r"(\d+)", nm).group(1))
                            votes[pg] = votes.get(pg, 0) + 1
            if votes:
                top = sorted(votes.items(), key=lambda kv: (-kv[1], kv[0]))
                orig_page = top[0][0]
        else:
            stat["no_src"] += 1
        prod_page = 0
        key = cjk(body)[:12]
        if len(key) >= 6:
            for i, x in enumerate(pdf_cjk):
                if key in x:
                    prod_page = i + 1
                    break
        if not prod_page:
            stat["prod0"] += 1
        prod_page = 0
        runs = sorted(re.findall(r"[\u4e00-\u9fff]{4,}", body), key=len, reverse=True)
        keys = [r[:10] for r in runs[:3]]
        keys.append(cjk(body)[:12])
        for key in keys:
            if len(key) < 4:
                continue
            for i, x in enumerate(pdf_cjk):
                if key in x:
                    prod_page = i + 1
                    break
            if prod_page:
                break
        slug = re.sub(r"[^0-9A-Za-z]+", "-", label).strip("-")[:40]
        rows.append({
            "brick_id": "SY02-76:%s:%s-%s" % (ch, SHORT[kind], slug),
            "kind": kind,
            "work": {"pkg": "SY02-76", "title": "几何 Langlands 猜想 II：Kac–Moody 局部化与 FLE",
                     "path": "08_source_code/SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE"},
            "loc": {"block": ch, "number": label, "label": label, "tex_file": "chunks/%s.tex" % ch,
                    "line": c["line"], "source_page_range": ("原书 p.%d" % orig_page) if orig_page else ""},
            "statement_zh": body,
            "hypotheses_zh": "", "proof_skeleton_zh": "", "role_zh": "",
            "deps": [], "quote_original": plain_en(senv[label]["raw"])[:300] if label in senv else "",
            "anchors": {"orig_page": orig_page, "product_pdf_page": prod_page,
                        "translation_anchor": "chunks/%s.tex::%d" % (ch, c["line"])},
            "status": "raw", "kind_source": "env",
            "provenance": {"tool": "extract_glc2.py", "date": "2026-12-17", "source": "chunks/%s.tex" % ch},
        })

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("rows", len(rows), stat, "orig_hit", sum(1 for r in rows if r["anchors"]["orig_page"]),
      "prod_hit", sum(1 for r in rows if r["anchors"]["product_pdf_page"]))
from collections import Counter
print(Counter(r["kind"] for r in rows))

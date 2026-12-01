# -*- coding: utf-8 -*-
"""从 07_refs_nlab 抽取几何 Langlands 相关英文术语。"""
import csv, os, re
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NLAB = os.path.join(ROOT, "07_refs_nlab")
OUT = os.path.join(ROOT, "analysis")
os.makedirs(OUT, exist_ok=True)

CLUSTER = [
    "geometric_Langlands_correspondence", "geometric_Satake_equivalence",
    "Hecke_eigensheaf", "Hecke_algebra", "Hecke_correspondence",
    "Langlands_dual_group", "Langlands_functoriality", "Langlands_program",
    "quantum_geometric_Langlands", "relative_Langlands_program",
    "D-module", "coherent_D-module", "holonomic_D-module",
    "Hitchin_fibration", "geometric_class_field_theory", "geometric_point",
    "local_Langlands_conjecture",
]

# 读 INDEX
index = []
with open(os.path.join(NLAB, "INDEX.tsv"), encoding="utf-8-sig") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        index.append(row)

def clean_target(t):
    t = t.strip()
    t = t.split("|")[0].strip()
    t = t.split("#")[0].strip()
    t = re.sub(r"^!", "", t)
    t = t.replace("+", " ").replace("_", " ")
    t = re.sub(r"\s+", " ", t).strip()
    return t

def good(t):
    if not t or len(t) < 2 or len(t) > 70:
        return False
    low = t.lower()
    if low.startswith(("category:", "file:", "image:", "media", "template:", "nlab", "schreiber", "contents", "include")):
        return False
    if re.fullmatch(r"[\d\W_]+", t):
        return False
    return True

pages = {}
for row in index:
    path = os.path.join(NLAB, "pages", row["file"])
    if not os.path.exists(path):
        continue
    with open(path, encoding="utf-8-sig") as f:
        text = f.read()
    m = re.search(r"^# (.+)$", text, re.M)
    title = m.group(1).strip() if m else row.get("title", "")
    pages[row["file"]] = (title, text)

term_pages = defaultdict(set)
for fname, (title, text) in pages.items():
    base = os.path.splitext(os.path.basename(fname))[0]
    for m in re.finditer(r"\[\[([^\]]+)\]\]", text):
        t = clean_target(m.group(1))
        if good(t):
            term_pages[t.lower()].add(base)
    if base in CLUSTER and good(title):
        term_pages[title.lower()].add(base)

rows = []
for term, ps in term_pages.items():
    rows.append((len(ps), term, ", ".join(sorted(ps))))
rows.sort(key=lambda x: (-x[0], x[1]))

with open(os.path.join(OUT, "nlab_terms.tsv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["n_pages", "term", "pages"])
    for n, term, ps in rows:
        w.writerow([n, term, ps])

# 仅 GL 核心 7 页的链接
core = ["geometric_Langlands_correspondence", "geometric_Satake_equivalence", "Hecke_eigensheaf",
        "Langlands_dual_group", "D-module", "Hitchin_fibration", "quantum_geometric_Langlands"]
core_counter = Counter()
for base in core:
    text = pages.get(base + ".md", ("", ""))[1]
    for m in re.finditer(r"\[\[([^\]]+)\]\]", text):
        t = clean_target(m.group(1))
        if good(t):
            core_counter[t] += 1

with open(os.path.join(OUT, "nlab_core_terms.tsv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["hits_in_core_pages", "term"])
    for t, n in core_counter.most_common():
        w.writerow([n, t])

print("pages", len(pages), "terms", len(rows), "core terms", len(core_counter))
print("top", rows[:15])

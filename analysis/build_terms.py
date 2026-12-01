# -*- coding: utf-8 -*-
"""汇总工程术语表与术语裁定表。"""
import csv, os, re, sys
from collections import defaultdict, Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "08_source_code")
NORM = os.path.join(ROOT, "01_corpus_zh", "数语规范")
OUT = os.path.join(ROOT, "analysis")
os.makedirs(OUT, exist_ok=True)

FOREIGN = {"英文", "english", "en", "原文", "法文", "foreign", "外文", "原词", "term", "术语"}
ZH = {"中文", "中译", "chinese", "zh", "译名", "中文译名", "本译", "译文", "中文定译", "中译名"}
LEVEL = {"等级", "level", "级别", "标记", "状态"}
NOTE = {"依据", "备注", "说明", "来源", "note", "source", "首现", "首次", "出处", "节", "页码", "首现页", "理由"}


def cells(line):
    s = line.strip().strip("\ufeff")
    if "|" in s and s.count("|") >= 2:
        return [c.strip() for c in s.strip("|").split("|")]
    if "\t" in s:
        return [c.strip() for c in s.split("\t")]
    return None


def classify(cs):
    fi = zi = li = ni = None
    for j, c in enumerate(cs):
        cl = c.lower().strip().strip("*` ")
        if fi is None and (cl in FOREIGN or "英文" in cl or cl.startswith("english")):
            fi = j
        if zi is None and (cl in ZH or "中文" in cl or "中译" in cl or cl in ("本译", "译文")):
            zi = j
        if li is None and any(t in cl for t in LEVEL):
            li = j
        if ni is None and any(t in cl for t in NOTE):
            ni = j
    return fi, zi, li, ni


def clean(s):
    if s is None:
        return ""
    s = s.strip().strip('"').strip("'").strip()
    s = s.replace("**", "").replace("`", "")
    return s


def norm_foreign(s):
    s = clean(s)
    s = s.replace("\u2013", "-").replace("\u2014", "-").replace("\u2212", "-")
    s = s.replace("$", "").replace("\\mathrm", "").replace("\\text", "")
    s = re.sub(r"\\[a-zA-Z]+", "", s)
    s = s.replace("{", "").replace("}", "")
    s = s.replace("’", "'").replace("‘", "'")
    s = re.sub(r"\s+", " ", s).strip().lower()
    s = re.sub(r"\s*-\s*", "-", s)
    s = re.sub(r"\s*'\s*", "'", s)
    return s


def norm_zh(s):
    return re.sub(r"\s+", "", clean(s))


def emit(rows, proj, rel, kind, foreign, zh, level, note):
    foreign, zh = clean(foreign), clean(zh)
    if not foreign or not zh:
        return
    if foreign.lower() in ("英文", "english", "原文", "外文", "en", "foreign", "术语", "term"):
        return
    if zh.lower() in ("中文", "中译", "译文", "译名"):
        return
    rows.append({"project": proj, "file": rel, "kind": kind,
                 "foreign": foreign, "fkey": norm_foreign(foreign),
                 "zh": zh, "zkey": norm_zh(zh),
                 "level": clean(level), "note": clean(note)})


def parse_tsv(path, proj, rel, rows):
    with open(path, encoding="utf-8-sig") as f:
        lines = f.readlines()
    h = None
    for i, line in enumerate(lines[:10]):
        cs = cells(line)
        if not cs:
            continue
        fi, zi, li, ni = classify(cs)
        if fi is not None and zi is not None:
            h = (i, fi, zi, li, ni)
            break
    if h:
        start, fi, zi, li, ni = h
        start += 1
    else:
        start = 0
        fi, zi, li, ni = 0, 1, 2, 3
    for line in lines[start:]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        cs = cells(line)
        if not cs or len(cs) <= max(fi, zi):
            continue
        emit(rows, proj, rel, "glossary", cs[fi], cs[zi],
             cs[li] if li is not None and li < len(cs) else "",
             cs[ni] if ni is not None and ni < len(cs) else "")


def parse_md(path, proj, rel, rows):
    with open(path, encoding="utf-8-sig") as f:
        lines = f.readlines()
    block = []
    for line in lines + ["\n"]:
        if line.strip().startswith("|"):
            block.append(line)
            continue
        if block:
            if len(block) >= 2:
                hdr = cells(block[0])
                if hdr:
                    fi, zi, li, ni = classify(hdr)
                    if fi is not None and zi is not None:
                        for b in block[1:]:
                            if re.fullmatch(r"[\s|:\-]+", b.strip()):
                                continue
                            cs = cells(b)
                            if not cs or len(cs) <= max(fi, zi):
                                continue
                            emit(rows, proj, rel, "decision", cs[fi], cs[zi],
                                 cs[li] if li is not None and li < len(cs) else "",
                                 cs[ni] if ni is not None and ni < len(cs) else "")
            block = []


rows = []
seen_files = set()
for dirpath, dirnames, filenames in os.walk(SRC):
    if any(x in dirpath for x in ("node_modules", ".git")):
        continue
    for fn in filenames:
        low = fn.lower()
        if low not in ("glossary.tsv", "术语表.tsv", "glossary.md", "术语表.md"):
            continue
        path = os.path.join(dirpath, fn)
        real = os.path.realpath(path)
        if real in seen_files:
            continue
        seen_files.add(real)
        rel = os.path.relpath(path, ROOT).replace("\\", "/")
        proj = rel.split("/")[1].split("_")[0]
        if fn.lower().endswith(".tsv"):
            parse_tsv(path, proj, rel, rows)
        else:
            parse_md(path, proj, rel, rows)

# 术语裁定表（资料卡）作为补充证据
for dirpath, dirnames, filenames in os.walk(SRC):
    if any(x in dirpath for x in ("node_modules", ".git")):
        continue
    for fn in filenames:
        if fn != "04-术语文献勘误.md":
            continue
        path = os.path.join(dirpath, fn)
        rel = os.path.relpath(path, ROOT).replace("\\", "/")
        proj = rel.split("/")[1].split("_")[0]
        parse_md(path, proj, rel, rows)

# TERMS.tsv
terms_path = os.path.join(NORM, "TERMS.tsv")
if os.path.exists(terms_path):
    with open(terms_path, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            emit(rows, "TERMS", "01_corpus_zh/数语规范/TERMS.tsv", "termbase",
                 r.get("外文", ""), r.get("中文", ""), r.get("等级", ""), r.get("状态", ""))

# 去重：同一工程 + 外文 + 中文只留一条（glossary 优先于 decision）
best = {}
rank = {"glossary": 0, "termbase": 1, "decision": 2}
for r in rows:
    key = (r["project"], r["fkey"], r["zkey"])
    if key not in best or rank[r["kind"]] < rank[best[key]["kind"]]:
        best[key] = r
rows = list(best.values())

with open(os.path.join(OUT, "terms_all.tsv"), "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["project", "file", "kind", "foreign", "fkey", "zh", "zkey", "level", "note"], delimiter="\t")
    w.writeheader()
    w.writerows(rows)
print("total rows", len(rows), "distinct fkey", len({r["fkey"] for r in rows}),
      "glossary", sum(r["kind"] == "glossary" for r in rows),
      "decision", sum(r["kind"] == "decision" for r in rows),
      "termbase", sum(r["kind"] == "termbase" for r in rows))

by_f = defaultdict(list)
by_z = defaultdict(list)
for r in rows:
    by_f[r["fkey"]].append(r)
    by_z[r["zkey"]].append(r)

multi_f = {k: v for k, v in by_f.items() if len({r["zkey"] for r in v}) > 1}
multi_z = {k: v for k, v in by_z.items() if len({r["fkey"] for r in v}) > 1}
print("一外多中", len(multi_f), "一中多外", len(multi_z))


def proj_list(v, n=10):
    c = Counter(r["project"] for r in v)
    return ", ".join(f"{p}({k})" for p, k in c.most_common(n))


with open(os.path.join(OUT, "conflicts_by_foreign.tsv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["foreign_key", "n_zh", "zh_variants", "projects", "levels", "kinds", "example_foreign"])
    for k, v in sorted(multi_f.items(), key=lambda kv: -len({r["zkey"] for r in kv[1]})):
        variants = Counter(r["zh"] for r in v)
        w.writerow([k, len({r["zkey"] for r in v}),
                    " | ".join(f"{zh}×{n}" for zh, n in variants.most_common(15)),
                    proj_list(v), "/".join(sorted({r["level"] for r in v if r["level"]})),
                    "/".join(sorted({r["kind"] for r in v})), v[0]["foreign"]])

with open(os.path.join(OUT, "conflicts_by_zh.tsv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["zh_key", "n_foreign", "foreign_variants", "projects"])
    for k, v in sorted(multi_z.items(), key=lambda kv: -len({r["fkey"] for r in kv[1]})):
        variants = Counter(r["foreign"] for r in v)
        w.writerow([k, len({r["fkey"] for r in v}),
                    " | ".join(f"{fo}×{n}" for fo, n in variants.most_common(10)),
                    proj_list(v)])

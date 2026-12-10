#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""B2 recheck for C-GEO-CLASS-FIELD: verbatim quotes, pages, tasks, tables, direction statements."""
import json, re, os, sys, difflib

BASE = r"C:\Users\admin\Downloads\_audit\mathtranslate"
TH = os.path.join(BASE, "concept_threads", "C-GEO-CLASS-FIELD")
TEX = os.path.join(BASE, "08_source_code", "SY02-33_几何Langlands理论导论（陈麟）_中文译注校订版", "源码", "chapters", "ch01.tex")

def read_text(p):
    with open(p, "rb") as f:
        b = f.read()
    return b.decode("utf-8-sig")

tex = read_text(TEX)
tex_lines = tex.splitlines()

tj = json.loads(read_text(os.path.join(TH, "thread.json")))
md = read_text(os.path.join(TH, "THREAD.md"))
md_lines = md.splitlines()

print("=== 0. counts ===")
print("evidence:", len(tj["evidence"]), "tasks:", len(tj["tasks"]), "relations:", len(tj["relations"]))
with open(os.path.join(TH, "tasks.jsonl"), encoding="utf-8-sig") as f:
    jl = [json.loads(l) for l in f if l.strip()]
print("tasks.jsonl:", len(jl))

print("\n=== 1. srcpage markers in ch01.tex ===")
srcpages = []
for i, l in enumerate(tex_lines, 1):
    m = re.match(r"\\srcpage\{(\d+)\}", l.strip())
    if m:
        srcpages.append((i, int(m.group(1))))
print(srcpages)

def page_for(line_no):
    pg = None
    for i, n in srcpages:
        if i <= line_no:
            pg = n
        else:
            break
    # if evidence starts exactly at a srcpage line, page of that marker
    return pg

print("\n=== 2. evidence quote verbatim + page ===")
all_ok = True
for e in tj["evidence"]:
    eid = e["evidence_id"]
    m = re.fullmatch(r"(\d+)-(\d+)", e["source_lines"])
    a, b = int(m.group(1)), int(m.group(2))
    expected = "\n".join(tex_lines[a-1:b])
    got = e["quote"]
    pg = page_for(a)
    ok = expected == got
    pok = (e.get("page_pdf") == [pg])
    if not ok:
        all_ok = False
    print(f"{eid}: lines {a}-{b} page_calc={pg} page_json={e.get('page_pdf')} page_ok={pok} quote_ok={ok} quote_len={len(got)} src_len={len(expected)}")
    if not ok:
        # show first diff
        sm = difflib.SequenceMatcher(None, expected, got)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != "equal":
                print(f"   {tag}: src[{i1}:{i2}]={expected[i1:i2]!r} json[{j1}:{j2}]={got[j1:j2]!r}")
                break
    if not pok:
        all_ok = False
print("ALL_QUOTES_AND_PAGES_OK =", all_ok)

print("\n=== 3. task refs / types consistency (thread.json vs tasks.jsonl) ===")
jm = {t["task_id"]: t for t in tj["tasks"]}
for t in jl:
    tid = t["task_id"]
    jt = jm.get(tid)
    if not jt:
        print(f"{tid}: MISSING in thread.json"); continue
    diffs = []
    for k in ("type", "source_refs", "prompt", "expected_points", "difficulty", "status", "verification"):
        if t.get(k) != jt.get(k):
            diffs.append(k)
    print(f"{tid}: type={t['type']} refs={t['source_refs']} diffs={diffs if diffs else 'none'}")

print("\n=== 4. E2 conflict status / E2 used by tasks ===")
for e in tj["evidence"]:
    if e["evidence_id"] == "E2":
        print("E2 relation:", e["relation"], "| claim_type:", e["claim_type"], "| role:", e["role"][:120])
print("relations from E2:", [r for r in tj["relations"] if r["from_evidence"] == "E2" or r["to_evidence"] == "E2"])
bad = [(t["task_id"], t["source_refs"]) for t in tj["tasks"] if "E2" in t["source_refs"]]
print("tasks referencing E2:", bad)

print("\n=== 5. T04/T09 specifics ===")
for tid in ("T04", "T09"):
    t = jm[tid]
    print(tid, "| type:", t["type"], "| refs:", t["source_refs"])

print("\n=== 6. direction / kernel statements across files ===")
pat = re.compile(r"单射|满射|稠密|连通核|单位分支|单位连通|同构")
def scan(name, lines):
    for i, l in enumerate(lines, 1):
        if pat.search(l):
            print(f"{name}:{i}: {l.strip()[:400]}")
scan("THREAD.md", md_lines)
scan("ch01.tex", tex_lines)

# thread.json structural strings
def walk(obj, path="thread.json"):
    if isinstance(obj, str):
        if pat.search(obj):
            print(f"{path}: {obj.strip()[:400]}")
    elif isinstance(obj, dict):
        for k, v in obj.items():
            walk(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for idx, v in enumerate(obj):
            walk(v, f"{path}[{idx}]")
# only concepts/tasks/caveats/quality zones to keep output bounded
walk(tj.get("concept", {}), "thread.json.concept")
for i, e in enumerate(tj["evidence"]):
    walk(e, f"thread.json.evidence[{i}]")
for i, t in enumerate(tj["tasks"]):
    walk(t, f"thread.json.tasks[{i}]")
walk(tj.get("caveats", []), "thread.json.caveats")

print("\n=== 7. markdown table integrity ===")
for section, start in [("§6 evidence", None), ("§7 tasks", None)]:
    pass
# general: find delimiter rows, check next non-? line
for i, l in enumerate(md_lines):
    if re.fullmatch(r"\s*\|(\s*:?-{2,}:?\s*\|)+\s*", l):
        nxt = md_lines[i+1] if i+1 < len(md_lines) else "<EOF>"
        print(f"delimiter at line {i+1}: {l.strip()!r} -> next line {i+2}: {nxt[:80]!r} blank={nxt.strip()==''}")

print("\n=== 8. Pic / F_q occurrences ===")
for name, lines in (("THREAD.md", md_lines),):
    for i, l in enumerate(lines, 1):
        if "Pic" in l:
            print(f"{name}:{i}: {l.strip()[:300]}")
for i, t in enumerate(tj["tasks"]):
    blob = json.dumps(t, ensure_ascii=False)
    if "Pic" in blob:
        print(f"thread.json.tasks[{i}]: {blob[:600]}")
for i, d in enumerate(tj.get("caveats", [])):
    if "Pic" in d:
        print(f"caveat[{i}]: {d}")

print("\n=== 9. blank-line table row counts / raw line dump around tables ===")
for lo, hi, tag in [(40, 62, "§6/§7 area")]:
    for i in range(lo-1, min(hi, len(md_lines))):
        print(f"MD {i+1:3d}: {md_lines[i]!r}")

print("\n=== 10. quality/metadata ===")
print(json.dumps(tj.get("quality"), ensure_ascii=False, indent=1))
print("qa.json:", read_text(os.path.join(TH, "qa.json")).replace("\n", " ")[:500])

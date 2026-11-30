# -*- coding: utf-8 -*-
"""hms_lnp757 卡片 lint。退出码 0 才入库。
用法: python tools/lint_hms.py
"""
import json, os, re, sys, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.path.join(ROOT, "cards")
TRACKS = {"M", "F", "D", "P", "X"}
REQ = ["id", "type", "track", "title", "aliases", "summary", "question",
       "definition", "key_points", "formulas", "theorems", "pitfalls",
       "related", "sources", "rights", "status", "verification"]

errors, warns, ids = [], [], {}

files = sorted(glob.glob(os.path.join(CARDS, "**", "*.json"), recursive=True))
for f in files:
    rel = os.path.relpath(f, ROOT)
    try:
        c = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        errors.append(f"{rel}: JSON 解析失败 {e}")
        continue
    for k in REQ:
        if k not in c:
            errors.append(f"{rel}: 缺字段 {k}")
    cid = c.get("id", "")
    if not cid.startswith("hms/"):
        errors.append(f"{rel}: id 必须以 hms/ 开头")
    if cid in ids:
        errors.append(f"{rel}: id 重复 {cid}")
    ids[cid] = f
    if c.get("track") not in TRACKS:
        errors.append(f"{rel}: track 非法 {c.get('track')}")
    if c.get("type") not in {"concept", "theorem", "example", "term"}:
        errors.append(f"{rel}: type 非法")
    s = c.get("summary", "")
    if len(s) > 120:
        warns.append(f"{rel}: summary {len(s)} 字 > 120")
    q = c.get("question", "")
    if not q.endswith("？"):
        warns.append(f"{rel}: question 未用全角问号结尾")
    if len(c.get("key_points", [])) < 3:
        errors.append(f"{rel}: key_points < 3")
    if len(c.get("formulas", [])) < 1:
        errors.append(f"{rel}: formulas 为空")
    if len(c.get("pitfalls", [])) < 1:
        errors.append(f"{rel}: pitfalls 为空")
    if len(c.get("aliases", [])) < 1:
        errors.append(f"{rel}: aliases 为空")
    src = c.get("sources", [])
    if not src:
        errors.append(f"{rel}: sources 为空")
    for sitem in src:
        for k in ("book", "chapter", "section", "pages", "pdf_pages", "anchor"):
            if k not in sitem:
                errors.append(f"{rel}: source 缺 {k}")
        if len(sitem.get("pages", [])) != len(sitem.get("pdf_pages", [])):
            errors.append(f"{rel}: pages 与 pdf_pages 不等长")
        if not all(isinstance(x, int) for x in sitem.get("pages", [])):
            errors.append(f"{rel}: pages 必须是整数")
    if c.get("rights") != "rewritten":
        errors.append(f"{rel}: rights 必须为 rewritten")

# related 解析
for cid, f in ids.items():
    c = json.load(open(f, encoding="utf-8"))
    rel = os.path.relpath(f, ROOT)
    for r in c.get("related", []):
        if r == cid:
            errors.append(f"{rel}: related 指向自身")
        elif r not in ids:
            errors.append(f"{rel}: related 未解析 {r}")
    if len(c.get("related", [])) < 2:
        errors.append(f"{rel}: related < 2")

print(f"checked {len(files)} cards, {len(ids)} ids")
for w in warns:
    print("WARN", w)
for e in errors:
    print("ERROR", e)
print(f"{len(errors)} errors, {len(warns)} warnings")
sys.exit(1 if errors else 0)

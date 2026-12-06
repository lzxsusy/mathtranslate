#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
rate_works.py — 对 Langlands 相关作品做**粗略**可信度预筛（元数据级）。

输出：
  _meta/works_rating_2026-12.tsv
  _meta/asset_links_2026-12.tsv

维度（满分 100）：
  S1 底本权威性 30
  S2 翻译与校订 30
  S3 公式完整性 20
  S4 覆盖完整度 10
  S5 术语一致性 10

注意：这是预筛，不是学术鉴定。rating_confidence 表示“评级所依据的元数据完整度”，
不等于内容可信度；低置信度条目必须人工复核后才能进训练集。
"""
import csv
import glob
import json
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
META = os.path.join(ROOT, "_meta")
SRC = os.path.join(ROOT, "08_source_code")
DATASETS = os.path.join(ROOT, "datasets")
CORPUS = os.path.join(DATASETS, "langlands_corpus")
OUT = os.path.join(ROOT, "datasets", "langlands_release")

PEER = ("BOURBAKI", "Séminaire", "Seminaire", "IHES", "Annals", "LNM", "PSPM",
        "Birkhäuser", "Birkhauser", "AMS", "Springer", "Cambridge", "Proc. ICM",
        "Astérisque", "Asterisque", "Publications mathématiques")
NOTES = ("讲义", "Notes", "笔记", "讨论班", "课程", " lecture")

EDGES = [
    ("M2", "M6", "prereq"), ("M6", "M3", "prereq"), ("M3", "M1", "feeds"),
    ("M4", "M1", "feeds"), ("M5", "M3", "companion"), ("M7", "M6", "prereq"),
    ("P3", "P1", "prereq"), ("P1", "X1", "feeds"), ("P2", "M5", "companion"),
    ("P4", "P1", "companion"), ("X1", "M3", "feeds"), ("GMN", "P2", "feeds"),
    ("GMN", "M5", "companion"),
]


def read_inventory():
    path = os.path.join(META, "Langlands语料盘点_2026-12.tsv")
    rows = {}
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            if (r.get("id") or "").strip():
                rows[r["id"].strip()] = r
    return rows


def read_plan():
    p = os.path.join(META, "每日翻译计划.tsv")
    out = {}
    if not os.path.exists(p):
        return out
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            code = (r.get("code") or "").strip()
            if code:
                out[code] = (r.get("status") or "").strip()
    return out


def read_ledger():
    p = os.path.join(META, "译文审校台账.tsv")
    out = defaultdict(Counter)
    if not os.path.exists(p):
        return out
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            proj = (r.get("project") or "").strip()
            st = (r.get("status") or "").strip().lower()
            if proj:
                out[proj][st] += 1
    return out


def project_dir(wid):
    hits = sorted(glob.glob(os.path.join(SRC, wid + "_*")))
    return hits[0] if hits else None


def read_brief(pdir):
    if not pdir:
        return {}
    p = os.path.join(pdir, "工程文件", "BRIEF.md")
    if not os.path.exists(p):
        return {}
    t = open(p, encoding="utf-8", errors="ignore").read()
    out = {"_text": t}
    for line in t.splitlines():
        m = re.match(r"\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|", line)
        if m:
            k, v = m.group(1).strip(), m.group(2).strip()
            if k in ("底本", "性质", "术语", "状态", "规模", "译本"):
                out.setdefault(k, v)
    return out


def formula_stats(pdir):
    if not pdir:
        return dict(tex=0, dollars=0, display=0, chars=0, balanced=True)
    files = glob.glob(os.path.join(pdir, "源码", "**", "*.tex"), recursive=True)
    files = files[:6]
    dollars = display = chars = 0
    for p in files:
        try:
            t = open(p, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        chars += len(t)
        dollars += t.count("$")
        display += len(re.findall(r"\\\[", t))
    return dict(tex=len(files), dollars=dollars, display=display, chars=chars,
                balanced=(dollars % 2 == 0))


def authority(brief):
    blob = " ".join(brief.get(k, "") for k in ("底本", "性质"))
    if not blob.strip():
        blob = brief.get("_text", "")[:2000]
    if any(k in blob for k in PEER):
        return 30, "peer"
    if "arXiv" in blob:
        return 24, "arxiv"
    if any(k in blob for k in NOTES):
        return 18, "notes"
    if blob.strip():
        return 20, "other"
    return 16, "unknown"


def translation(pdir, plan_status, ledger, wid):
    score, bits = 0, []
    pdfs = glob.glob(os.path.join(pdir or "", "成品", "**", "*.pdf"), recursive=True) if pdir else []
    if pdfs:
        score += 20
        bits.append("pdf")
    review = os.path.join(pdir or "", "工程文件", "reports", "审校.md")
    if pdir and os.path.exists(review):
        score += 6
        bits.append("review")
    c = ledger.get(wid, Counter())
    fixed = sum(v for k, v in c.items() if "fix" in k or "已" in k)
    open_ = sum(v for k, v in c.items() if k in ("open", "todo", "待修", "unfixed"))
    if fixed:
        score += 2
        bits.append(f"ledger_fixed{fixed}")
    if open_:
        score -= 4
        bits.append(f"ledger_open{open_}")
    if "已完成" in plan_status or "完成" in plan_status:
        score += 2
        bits.append("plan_done")
    if not pdfs and pdir:
        score += 10 if os.path.isdir(os.path.join(pdir, "源码")) else 4
        bits.append("no_pdf")
    if not pdir:
        score += 4
        bits.append("no_project")
    return max(0, min(30, score)), ";".join(bits)


def formula_score(fs, tex_ok):
    if not tex_ok:
        return 4, "no_tex"
    if not fs["balanced"]:
        return 6, "unbalanced"
    if fs["chars"] and (fs["dollars"] / 2 + fs["display"]) * 1000 / fs["chars"] < 0.5:
        return 10, "low_density"
    if fs["chars"] == 0:
        return 8, "empty"
    return 20, "ok"


def coverage(row, brief):
    action = (row.get("action") or "").strip()
    base = {"ready": 10, "upgrade": 8, "extract": 7, "translate": 6, "skip": 2}.get(action, 5)
    try:
        pages = int(row.get("pages") or 0)
    except ValueError:
        pages = 0
    if pages == 0:
        base = max(0, base - 2)
    return base


def terminology(brief):
    blob = brief.get("_text", "") + " " + brief.get("术语", "")
    m = re.search(r"术语[^\n|]{0,80}?(\d+)\s*条", blob)
    if not m:
        m = re.search(r"(\d+)\s*条[^\n|]{0,20}?(?:冻结|术语)", blob)
    n = int(m.group(1)) if m else 0
    if n >= 100:
        return 10, n
    if n >= 50:
        return 8, n
    if n >= 20:
        return 6, n
    if n > 0:
        return 4, n
    return 3, 0


def grade(score):
    if score >= 88:
        return "S", 1.00
    if score >= 78:
        return "A", 0.85
    if score >= 65:
        return "B", 0.70
    if score >= 50:
        return "C", 0.45
    return "D", 0.15


def rating_confidence(bits, brief):
    n = 0
    if "pdf" in bits:
        n += 1
    if "review" in bits:
        n += 1
    if brief:
        n += 1
    if "plan_done" in bits:
        n += 1
    return "high" if n >= 3 else ("medium" if n == 2 else "low")


def main():
    inv = read_inventory()
    plan = read_plan()
    ledger = read_ledger()
    work2split = {}
    tax = json.load(open(os.path.join(META, "gl_taxonomy.json"), encoding="utf-8"))
    for side in tax["sides"]:
        for g in side["groups"]:
            for it in g["items"]:
                work2split[it["id"]] = g["id"]

    # split 补丁（与 build_release.py 保持一致）
    patch = {"SY02-43": "M4", "SY02-24": "M2", "SY01-25": "P2", "SY02-50": "M6",
             "SY02-51": "X1", "SY02-71": "P4", "SY05-29": "P2", "SY02-57": "P4",
             "SY02-13": "M2", "SY02-45": "M3", "SY02-46": "M1", "SY02-52": "M1",
             "SY02-53": "M1", "SY02-35": "M1", "SY02-33": "M2", "SY02-09": "M2",
             "SY02-08": "M2", "SY02-15": "M4", "SY02-26": "M4", "SY02-28": "M4",
             "SY02-30": "M4", "SY02-32": "M4", "SY02-39": "M4", "SY02-72": "M4",
             "SY02-18": "M4", "SY02-19": "M4"}
    gmn = {"SY01-27", "SY01-28", "SY01-29", "SY01-30", "SY05-11"}

    rows = []
    for wid, r in inv.items():
        pdir = project_dir(wid)
        brief = read_brief(pdir)
        fs = formula_stats(pdir)
        s1, a_basis = authority(brief)
        s2, t_basis = translation(pdir, plan.get(wid, ""), ledger, wid)
        s3, f_basis = formula_score(fs, (r.get("tex_ok") or "") == "yes")
        s4 = coverage(r, brief)
        s5, nterm = terminology(brief)
        score = s1 + s2 + s3 + s4 + s5
        g, w = grade(score)
        a_grade = "S" if s1 >= 28 else ("A" if s1 >= 24 else ("B" if s1 >= 18 else "C"))
        r_score = s2 + s3 + s5
        r_grade = ("S" if r_score >= 48 else "A" if r_score >= 38 else
                   "B" if r_score >= 28 else "C" if r_score >= 18 else "D")
        order = {"S": 4, "A": 3, "B": 2, "C": 1, "D": 0}
        c_grade = "S" if min(order[a_grade], order[r_grade]) >= 4 else \
                  "A" if min(order[a_grade], order[r_grade]) == 3 else \
                  "B" if min(order[a_grade], order[r_grade]) == 2 else \
                  "C" if min(order[a_grade], order[r_grade]) == 1 else "D"
        if r_grade in ("C", "D") and a_grade in ("S", "A"):
            status = "translate_first"
        elif r_grade in ("C", "D"):
            status = "exclude"
        elif a_grade in ("S", "A", "B"):
            status = "trainable"
        else:
            status = "review_first"
        rec_weight = {"S": 1.0, "A": 0.85, "B": 0.7, "C": 0.45, "D": 0.15}[c_grade]
        if status in ("exclude", "translate_first"):
            rec_weight = 0.0
        split = "GMN" if wid in gmn else patch.get(wid, work2split.get(wid, "M2"))
        flags = []
        if not pdir:
            flags.append("no_project")
        if not brief:
            flags.append("no_brief")
        if not fs["balanced"]:
            flags.append("unbalanced_math")
        if s3 <= 6:
            flags.append("math_risk")
        if s2 < 18:
            flags.append("draft")
        if ledger.get(wid) and sum(v for k, v in ledger[wid].items()
                                   if k in ("open", "todo", "待修")) > 0:
            flags.append("ledger_open")
        rows.append(dict(work_id=wid, title=r.get("title", ""), split=split,
                         score=score, grade=c_grade,
                         authority_grade=a_grade, readiness_grade=r_grade,
                         readiness_score=r_score, status=status,
                         weight=f"{rec_weight:.2f}",
                         s1_authority=s1, s2_translation=s2, s3_formula=s3,
                         s4_coverage=s4, s5_terms=s5, terms=nterm,
                         basis=f"{a_basis}|{t_basis}|{f_basis}",
                         rating_confidence=rating_confidence(t_basis, brief),
                         flags=";".join(flags), action=r.get("action", ""),
                         pages=r.get("pages", ""), statements=r.get("statements", ""),
                         zh_paras=r.get("zh_paras", ""), tex_ok=r.get("tex_ok", "")))

    rows.sort(key=lambda x: (-float(x["weight"]), -x["score"], x["work_id"]))
    p = os.path.join(META, "works_rating_2026-12.tsv")
    cols = ["work_id", "title", "split", "score", "grade", "authority_grade",
            "readiness_grade", "readiness_score", "status", "weight",
            "s1_authority", "s2_translation", "s3_formula", "s4_coverage", "s5_terms",
            "terms", "rating_confidence", "basis", "flags", "action", "pages",
            "statements", "zh_paras", "tex_ok"]
    with open(p, "w", encoding="utf-8") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            f.write("\t".join(str(r.get(c, "")) for c in cols) + "\n")

    # 资产关联表
    by_split = defaultdict(list)
    for r in rows:
        by_split[r["split"]].append(r)
    edge_notes = {(a, b): rel for a, b, rel in EDGES}
    links = []
    for r in rows:
        rel = []
        for a, b, kind in EDGES:
            if a == r["split"]:
                rel.append(f"{b}:{kind}")
            if b == r["split"]:
                rel.append(f"{a}:{kind}")
        sibs = [x["work_id"] for x in by_split[r["split"]]
                if x["work_id"] != r["work_id"]][:3]
        rel.extend([f"{s}:same_split" for s in sibs])
        links.append(dict(asset_id=r["work_id"], asset_type="work",
                          split=r["split"], work_id=r["work_id"],
                          grade=r["grade"], weight=r["weight"],
                          related=";".join(dict.fromkeys(rel))[:400]))
    with open(os.path.join(META, "asset_links_2026-12.tsv"), "w", encoding="utf-8") as f:
        f.write("asset_id\tasset_type\tsplit\twork_id\tgrade\tweight\trelated\n")
        for x in links:
            f.write("\t".join(str(x[k]) for k in
                              ("asset_id", "asset_type", "split", "work_id",
                               "grade", "weight", "related")) + "\n")

    dist = Counter(r["grade"] for r in rows)
    conf = Counter(r["rating_confidence"] for r in rows)
    print("works", len(rows), "grade", dict(dist), "confidence", dict(conf))
    print("top:")
    for r in rows[:8]:
        print(f"  {r['work_id']} {r['grade']} {r['score']:3d} {r['rating_confidence']:6s} {r['title'][:40]}")
    print("low:")
    for r in rows[-5:]:
        print(f"  {r['work_id']} {r['grade']} {r['score']:3d} {r['rating_confidence']:6s} {r['title'][:40]}")


if __name__ == "__main__":
    main()

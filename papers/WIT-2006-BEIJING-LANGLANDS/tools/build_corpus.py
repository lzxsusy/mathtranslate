#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""W06 语料构建与闸门：读 work/blocks/*.tsv + work/annotations/*.tsv，输出 data/。
用法: python tools/build_corpus.py [--check-only]
"""
from __future__ import annotations
import csv, json, re, sys, hashlib, os
from pathlib import Path
from collections import OrderedDict, defaultdict

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / "工程文件" / "work"
DATA = ROOT / "data"
WORK_ID = "WIT-2006-BEIJING-LANGLANDS"
BLOCK_HEADER = ["slide","block","kind","color","italic","bold","size_pt","align","flags","en","zh"]
ANNOT_HEADER = ["id","slide","block","kind","title","text","basis","confidence"]
KINDS = {"title","byline","body","item","display_math","reference","caption","diagram"}
AKINDS = ["排版","原文","术语","物理","数学","史实","关联"]
CONF = {"high","medium","low"}


def read_tsv(path, header):
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f, delimiter="\t", quotechar='"'))
    if not rows:
        raise ValueError(f"空文件: {path}")
    hdr = [c.strip() for c in rows[0]]
    if hdr != header:
        raise ValueError(f"表头不符 {path}: {hdr!r} != {header!r}")
    out = []
    for i, r in enumerate(rows[1:], 2):
        if not any(c.strip() for c in r):
            continue
        if len(r) != len(header):
            raise ValueError(f"{path.name}:{i}: 列数 {len(r)} != {len(header)}: {r[:3]!r}")
        out.append({k: c.strip() for k, c in zip(header, r)})
    return out


def read_blocks():
    files = sorted((WORK / "blocks").glob("s*-s*.tsv"))
    if len(files) != 3:
        print(f"[warn] blocks 文件数 {len(files)}（期望 3）: {[f.name for f in files]}")
    rows = []
    errs = []
    for fp in files:
        for r in read_tsv(fp, BLOCK_HEADER):
            r["_file"] = fp.name
            rows.append(r)
    return rows, errs


def validate_blocks(rows):
    errs = []
    if not rows:
        return ["没有任何 block"]
    byslide = defaultdict(list)
    for r in rows:
        try:
            s = int(r["slide"])
        except Exception:
            errs.append(f"bad slide {r['slide']!r}")
            continue
        byslide[s].append(r)
    missing = [s for s in range(1, 49) if s not in byslide]
    extra = [s for s in byslide if s < 1 or s > 48]
    if missing: errs.append(f"缺页: {missing}")
    if extra: errs.append(f"越界页: {extra}")
    for s in sorted(byslide):
        rs = byslide[s]
        nums = [r["block"] for r in rs]
        want = [f"{i:02d}" for i in range(1, len(rs) + 1)]
        if sorted(nums, key=lambda x: (len(x), x)) != sorted(want):
            errs.append(f"p{s}: block 号非 01..{len(rs):02d} 连续: {nums}")
        # make sure reading order in file/global is increasing block number
        seen = set()
        for r in rs:
            b = r["block"]
            if not re.fullmatch(r"\d{2}", b): errs.append(f"p{s}: block 格式 {b!r}")
            if b in seen: errs.append(f"p{s}: block 重复 {b}")
            seen.add(b)
            if r["kind"] not in KINDS: errs.append(f"p{s}-{b}: kind 非法 {r['kind']!r}")
            if not re.fullmatch(r"[0-9a-f]{6}|mixed", r["color"]): errs.append(f"p{s}-{b}: color 非法 {r['color']!r}")
            if r["italic"] not in ("y", "n"): errs.append(f"p{s}-{b}: italic != y/n")
            if r["bold"] not in ("y", "n"): errs.append(f"p{s}-{b}: bold != y/n")
            try:
                float(r["size_pt"])
            except Exception:
                errs.append(f"p{s}-{b}: size_pt 非数 {r['size_pt']!r}")
            if r["align"] not in ("left", "center", "right"): errs.append(f"p{s}-{b}: align 非法 {r['align']!r}")
            if not r["en"].strip(): errs.append(f"p{s}-{b}: en 空")
            if not r["zh"].strip(): errs.append(f"p{s}-{b}: zh 空")
            for fld in ("en", "zh", "flags"):
                if any(ch in r[fld] for ch in ("\n", "\r", "\t")):
                    errs.append(f"p{s}-{b}: {fld} 含换行/TAB")
            for fld in ("en", "zh"):
                if r[fld].count("$") % 2 != 0:
                    errs.append(f"p{s}-{b}: {fld} 的 $ 数为奇数")
                if not brace_balanced(r[fld]):
                    errs.append(f"p{s}-{b}: {fld} 花括号不平衡")
    return errs


def brace_balanced(s):
    depth = 0
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            i += 2
            continue
        if c == "{": depth += 1
        elif c == "}":
            depth -= 1
            if depth < 0: return False
        i += 1
    return depth == 0


def read_annotations():
    files = sorted((WORK / "annotations").glob("*.tsv"))
    rows = []
    for fp in files:
        if fp.name.startswith("~") or fp.name.startswith("_"):
            continue
        try:
            rr = read_tsv(fp, ANNOT_HEADER)
        except ValueError as e:
            print(f"[err] {fp.name}: {e}")
            raise
        for r in rr:
            r["_file"] = fp.name
            rows.append(r)
    return rows


def validate_annotations(rows, blocks):
    errs = []
    ids = set()
    valid_anchor = {(str(b["slide"]), b["block"]) for b in blocks}
    for r in rows:
        i = r["id"]
        if not re.fullmatch(r"W06-N\d{3}", i):
            errs.append(f"批注 id 格式: {i!r} ({r['_file']})")
        if i in ids: errs.append(f"批注 id 重复: {i}")
        ids.add(i)
        try:
            s = int(r["slide"])
            if not (1 <= s <= 48): errs.append(f"{i}: slide 越界 {s}")
        except Exception:
            errs.append(f"{i}: slide 非整数 {r['slide']!r}"); continue
        b = r["block"]
        if b in ("00", "", "-", "—"):
            pass
        elif (str(s), b) not in valid_anchor:
            errs.append(f"{i}: 锚点 p{s}-{b} 不存在（可能 block 号未对齐）")
        if r["kind"] not in AKINDS: errs.append(f"{i}: kind 非法 {r['kind']!r}")
        if r["confidence"] not in CONF: errs.append(f"{i}: confidence 非法 {r['confidence']!r}")
        for fld in ("title", "text", "basis"):
            if not r[fld].strip(): errs.append(f"{i}: {fld} 空")
            if "\t" in r[fld] or "\n" in r[fld]: errs.append(f"{i}: {fld} 含 TAB/换行")
        if r["text"].count("$") % 2 != 0: errs.append(f"{i}: text $ 奇数")
        if not brace_balanced(r["text"]): errs.append(f"{i}: text 花括号不平衡")
    return errs


def esc(s):
    return s.replace("#", "\\#").replace("%", "\\%").replace("&", "\\&").replace("_", "\\_")


def main():
    check_only = "--check-only" in sys.argv
    blocks_raw, _ = read_blocks()
    blocks_raw.sort(key=lambda r: (int(r["slide"]), r["block"]))
    berr = validate_blocks(blocks_raw)
    annotations_raw = read_annotations()
    annotations_raw.sort(key=lambda r: int(r["slide"]) if r["slide"].isdigit() else 0)
    aerr = validate_annotations(annotations_raw, blocks_raw)
    errs = berr + aerr
    if errs:
        print(f"[FAIL] {len(errs)} 个问题")
        for e in errs[:80]:
            print(" -", e)
        if len(errs) > 80: print(f" ... 余 {len(errs)-80}")
        return 1
    print(f"[OK] blocks={len(blocks_raw)} slides={len(set(int(r['slide']) for r in blocks_raw))} annotations={len(annotations_raw)}")

    # enrich
    blocks = []
    note_by_anchor = defaultdict(list)
    for a in annotations_raw:
        if a["block"] not in ("00", "", "-", "—"):
            note_by_anchor[(a["slide"], a["block"])].append(a["id"])
    for r in blocks_raw:
        rec = OrderedDict()
        rec["block_id"] = f"W06-S{int(r['slide']):02d}-B{r['block']}"
        rec["work_id"] = WORK_ID
        rec["slide"] = int(r["slide"])
        rec["block"] = r["block"]
        rec["kind"] = r["kind"]
        rec["style"] = {
            "color": r["color"], "italic": r["italic"] == "y", "bold": r["bold"] == "y",
            "size_pt": float(r["size_pt"]), "align": r["align"],
            "flags": [x.strip() for x in r["flags"].split(";") if x.strip()],
        }
        rec["en"] = r["en"]
        rec["zh"] = r["zh"]
        rec["annotation_ids"] = note_by_anchor.get((r["slide"], r["block"]), [])
        blocks.append(rec)

    annotations = []
    for a in annotations_raw:
        rec = OrderedDict()
        rec["id"] = a["id"]; rec["work_id"] = WORK_ID
        rec["slide"] = int(a["slide"]); rec["block"] = None if a["block"] in ("00", "", "-", "—") else a["block"]
        rec["anchor"] = f"W06-S{int(a['slide']):02d}" + ("" if rec["block"] is None else f"-B{rec['block']}")
        rec["kind"] = a["kind"]; rec["title"] = a["title"]; rec["text"] = a["text"]
        rec["basis"] = a["basis"]; rec["confidence"] = a["confidence"]
        annotations.append(rec)

    # optional glossary-derived terms
    gl_path = ROOT / "data" / "w06_glossary.tsv"
    if gl_path.exists():
        with open(gl_path, encoding="utf-8-sig", newline="") as f:
            gl = list(csv.DictReader(f, delimiter="\t"))
        for b in blocks:
            hay = b["en"] + " " + b["zh"]
            hits = []
            for g in gl:
                pat = g.get("match", "").strip()
                if pat and re.search(pat, hay):
                    hits.append(g["term_id"])
            b["term_ids"] = hits

    if check_only:
        return 0
    DATA.mkdir(exist_ok=True)
    # blocks jsonl
    with open(DATA / "w06_blocks.jsonl", "w", encoding="utf-8") as f:
        for b in blocks: f.write(json.dumps(b, ensure_ascii=False) + "\n")
    with open(DATA / "w06_annotations.jsonl", "w", encoding="utf-8") as f:
        for a in annotations: f.write(json.dumps(a, ensure_ascii=False) + "\n")
    # merged TSV mirrors (human-friendly)
    with open(DATA / "w06_blocks.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(BLOCK_HEADER)
        for r in blocks_raw: w.writerow([r[c] for c in BLOCK_HEADER])
    with open(DATA / "w06_annotations.tsv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(ANNOT_HEADER)
        for r in annotations_raw: w.writerow([r[c] for c in ANNOT_HEADER])

    # slides aggregate, merge layout metrics
    layout = {}
    lf = WORK / "layout" / "layout_slides.jsonl"
    if lf.exists():
        for line in open(lf, encoding="utf-8"):
            s = json.loads(line); layout[s["slide"]] = s
    slides = []
    for s in range(1, 49):
        bs = [b for b in blocks if b["slide"] == s]
        ans = [a for a in annotations if a["slide"] == s]
        rec = OrderedDict()
        rec["work_id"] = WORK_ID; rec["slide"] = s
        rec["block_ids"] = [b["block_id"] for b in bs]
        rec["en"] = "\n".join(b["en"] for b in bs)
        rec["zh"] = "\n".join(b["zh"] for b in bs)
        rec["annotation_ids"] = [a["id"] for a in ans]
        rec["kinds"] = [b["kind"] for b in bs]
        rec["style_colors"] = sorted(set(b["style"]["color"] for b in bs))
        rec["font_sizes"] = sorted(set(b["style"]["size_pt"] for b in bs))
        if s in layout:
            rec["layout_metrics"] = {
                "text_runs": layout[s]["text_runs"], "images": len(layout[s]["images"]),
                "vector_drawings": len(layout[s]["drawings"]), "text_chars": layout[s]["text_chars"],
            }
        slides.append(rec)
    with open(DATA / "w06_slides.jsonl", "w", encoding="utf-8") as f:
        for s in slides: f.write(json.dumps(s, ensure_ascii=False) + "\n")

    # stats
    bykind = defaultdict(int); byak = defaultdict(int); byconf = defaultdict(int)
    for b in blocks: bykind[b["kind"]] += 1
    for a in annotations: byak[a["kind"]] += 1; byconf[a["confidence"]] += 1
    stats = {
        "work_id": WORK_ID, "slides": 48, "blocks": len(blocks), "annotations": len(annotations),
        "blocks_by_kind": dict(sorted(bykind.items())), "annotations_by_kind": dict(sorted(byak.items())),
        "annotations_by_confidence": dict(sorted(byconf.items())),
        "en_chars": sum(len(b["en"]) for b in blocks), "zh_chars": sum(len(b["zh"]) for b in blocks),
        "zh_han_chars": len(re.findall(r"[\u4e00-\u9fff]", "".join(b["zh"] for b in blocks))),
        "annotated_blocks": sum(1 for b in blocks if b["annotation_ids"]),
        "slides_with_annotations": sum(1 for s in slides if s["annotation_ids"]),
        "slides_with_layout_notes": sum(1 for s in slides if any(a["slide"] == s["slide"] and a["kind"] == "排版" for a in annotations)),
    }
    with open(DATA / "stats.json", "w", encoding="utf-8") as f:
        json.dump(stats, f, ensure_ascii=False, indent=2); f.write("\n")

    # manifest for data（最后算：把 stats.json 也列入）
    files = sorted(p for p in DATA.iterdir() if p.is_file() and p.name != "MANIFEST.json")
    man = {"work_id": WORK_ID, "generated_by": "tools/build_corpus.py", "files": []}
    for p in files:
        b = p.read_bytes()
        man["files"].append({"path": p.name, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()})
    with open(DATA / "MANIFEST.json", "w", encoding="utf-8") as f:
        json.dump(man, f, ensure_ascii=False, indent=2); f.write("\n")
    print(json.dumps(stats, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())

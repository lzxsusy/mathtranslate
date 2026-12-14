# -*- coding: utf-8 -*-
"""Validate datasets/sy02-158 cards (schema + quote + page + related + lint-like checks).

Usage:
    python datasets/sy02-158/tools/validate.py            # all cards
    python datasets/sy02-158/tools/validate.py --article a1
    python datasets/sy02-158/tools/validate.py --quote     # quote/page only (fast)
"""
import argparse, glob, json, os, re, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(SET_DIR))
PROJ = os.path.join(REPO, "08_source_code", "SY02-158_朗兰兹纲领III_周期L函数与相对迹公式")
WORK = os.path.join(PROJ, "工程文件", "work")
PAGES = os.environ.get("SY02_158_PAGES_DIR") or os.path.join(WORK, "pages")
OFFSET = 13
TRACKS = {"§1": "a1", "§2": "a2", "§3": "a3", "§4": "a4",
          "§5": "a5", "§6": "a6", "§7": "a7", "§8": "a8"}
ARTICLE_RANGES = {
    "a1": (3, 137), "a2": (139, 200), "a3": (201, 233), "a4": (235, 311),
    "a5": (313, 336), "a6": (337, 379), "a7": (381, 412), "a8": (413, 441),
}

def norm(s):
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("\u00ad", "")
    s = s.replace("’", "'").replace("‘", "'")
    s = s.replace("“", '"').replace("”", '"')
    s = re.sub(r"\s+", " ", s)
    return s.strip()

_page_cache = {}
def pages_available():
    return os.path.isdir(PAGES) and os.path.exists(os.path.join(PAGES, "p016.txt"))

def page_norm(pdf_page):
    if pdf_page not in _page_cache:
        with open(os.path.join(PAGES, f"p{pdf_page:03d}.txt"), encoding="utf-8") as f:
            _page_cache[pdf_page] = norm(f.read())
    return _page_cache[pdf_page]

def get_cards():
    out = []
    for sub in ("concepts", "derivations"):
        for p in sorted(glob.glob(os.path.join(SET_DIR, "cards", sub, "*.json"))):
            out.append((sub, p))
    return out

def check_card(path, ids, article=None, quote_only=False):
    errs = []
    slug = os.path.splitext(os.path.basename(path))[0]
    raw = open(path, encoding="utf-8").read()
    try:
        d = json.loads(raw)
    except Exception as e:
        return [f"json_parse: {e}"]
    if not isinstance(d, dict):
        return ["top-level not object"]
    if not quote_only:
        if len(raw.encode("utf-8")) > 12 * 1024:
            errs.append(f"card too large: {len(raw.encode('utf-8'))} bytes > 12288")
        for k in ("id", "type", "track", "title", "summary", "question", "sources", "related",
                  "rights", "status", "provenance_note", "aliases"):
            if not d.get(k):
                errs.append(f"missing field: {k}")
        if d.get("rights") != "rewritten":
            errs.append("rights must be rewritten")
        if d.get("status") != "dev":
            errs.append("status must be dev")
        if d.get("id") != f"sy02-158/{'deriv' if d.get('type')=='derivation' else 'concept'}/{slug}":
            errs.append(f"id/path mismatch: {d.get('id')} vs {slug}")
        if d.get("type") not in ("concept", "derivation"):
            errs.append("type must be concept/derivation")
        track = d.get("track")
        if track not in TRACKS:
            errs.append(f"bad track: {track}")
        elif not slug.startswith(TRACKS[track] + "-"):
            errs.append(f"slug must start with {TRACKS[track]}- for track {track}")
        if article and not slug.startswith(article + "-"):
            errs.append(f"slug not in article {article}")
        if not isinstance(d.get("aliases"), list) or len(d["aliases"]) == 0:
            errs.append("aliases must be non-empty list")
        if not isinstance(d.get("key_points"), list) and d.get("type") == "concept":
            errs.append("key_points missing")
        if d.get("type") == "concept":
            for k in ("definition", "key_points", "pitfalls", "theorems"):
                if not d.get(k):
                    errs.append(f"concept missing {k}")
            if isinstance(d.get("key_points"), list) and len(d["key_points"]) < 3:
                errs.append("key_points < 3")
            if isinstance(d.get("pitfalls"), list) and len(d["pitfalls"]) < 1:
                errs.append("pitfalls empty")
            if isinstance(d.get("definition"), dict):
                if not d["definition"].get("text"):
                    errs.append("definition.text missing")
                if "notation" not in d["definition"]:
                    errs.append("definition.notation missing")
            if isinstance(d.get("theorems"), list):
                if len(d["theorems"]) < 1:
                    errs.append("concept needs >=1 theorem/definition entry")
                for i, th in enumerate(d["theorems"]):
                    if not isinstance(th, dict):
                        errs.append(f"theorem[{i}] not object"); continue
                    for k in ("name", "statement", "proof", "source"):
                        if not th.get(k):
                            errs.append(f"theorem[{i}] missing {k}")
                    pr = th.get("proof")
                    if isinstance(pr, dict):
                        ps = pr.get("status")
                        if ps not in ("complete", "sketch", "cited", "none"):
                            errs.append(f"theorem[{i}] bad proof.status {ps!r}")
                        if ps == "sketch" and not pr.get("gap_note"):
                            errs.append(f"theorem[{i}] sketch without gap_note")
                        if pr.get("steps") is not None and not isinstance(pr.get("steps"), list):
                            errs.append(f"theorem[{i}] proof.steps not list")
        elif d.get("type") == "derivation":
            for k in ("goal", "setup", "steps", "result", "gaps"):
                if k not in d or d.get(k) in (None, ""):
                    errs.append(f"derivation missing {k}")
            if isinstance(d.get("steps"), list):
                if len(d["steps"]) < 2:
                    errs.append("derivation steps < 2")
                for i, st in enumerate(d["steps"]):
                    if not isinstance(st, dict) or not st.get("text"):
                        errs.append(f"step[{i}] missing text")
            elif "steps" in d:
                errs.append("steps not list")
        if not isinstance(d.get("related"), list):
            errs.append("related not list")
        else:
            if len(d["related"]) < 2:
                errs.append("related needs >=2 cards")
            for r in d["related"]:
                if r not in ids:
                    errs.append(f"related broken: {r}")
        for f in d.get("formulas", []) or []:
            if isinstance(f, str) and f.count("{") != f.count("}"):
                errs.append("formula brace mismatch")
        # forbidden absolute windows paths
        if re.search(r"[A-Za-z]:\\\\Users|[A-Za-z]:/Users", raw):
            errs.append("absolute windows path found")
    # sources / quotes
    src = d.get("sources")
    if not isinstance(src, list) or not src:
        errs.append("sources missing/empty")
        return errs
    for i, s in enumerate(src):
        if not isinstance(s, dict):
            errs.append(f"source[{i}] not object"); continue
        for k in ("book", "section", "pages", "pdf_pages", "page_note", "quote", "anchor"):
            if not s.get(k):
                errs.append(f"source[{i}] missing {k}")
        pages = s.get("pages")
        pdf_pages = s.get("pdf_pages")
        if not isinstance(pages, list) or not pages or not all(isinstance(x, int) for x in pages):
            errs.append(f"source[{i}] pages not int list"); continue
        if not isinstance(pdf_pages, list) or pdf_pages != [p + OFFSET for p in pages]:
            errs.append(f"source[{i}] pdf_pages != pages+13")
            continue
        for p in pages:
            if p < 1 or p > 441:
                errs.append(f"source[{i}] printed page out of range: {p}")
        q = s.get("quote") or ""
        if not quote_only:
            if not isinstance(q, str) or len(q) < 15 or len(q) > 180:
                errs.append(f"source[{i}] quote length {len(q)} not in 15..180")
            if re.search(r"[\u4e00-\u9fff]", q):
                errs.append(f"source[{i}] quote contains Chinese")
            if "\n" in q:
                errs.append(f"source[{i}] quote has newline")
            anchor = s.get("anchor") or ""
            m = re.match(r"^A p\.(\d+) \(PDF p\.(\d+)\)$", anchor)
            if not m:
                errs.append(f"source[{i}] anchor must be 'A p.N (PDF p.M)'")
            else:
                if int(m.group(1)) != pages[0] or int(m.group(2)) != pdf_pages[0]:
                    errs.append(f"source[{i}] anchor pages do not match source[0] pages")
        # verify quote substring on one of the declared pages (if page texts are available)
        nq = norm(q)
        if nq and pages_available() and not any(nq in page_norm(pp) for pp in pdf_pages):
            errs.append(f"source[{i}] quote not found on PDF page(s) {pdf_pages}")
    return errs

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--article", default=None, choices=list(ARTICLE_RANGES))
    ap.add_argument("--quote", action="store_true")
    ap.add_argument("--json", default=None)
    args = ap.parse_args()
    cards = get_cards()
    ids = set()
    for _, p in cards:
        try:
            d = json.load(open(p, encoding="utf-8"))
            if isinstance(d, dict) and d.get("id"):
                ids.add(d["id"])
        except Exception:
            pass
    total_errs = 0
    bad = 0
    rows = []
    for sub, p in cards:
        if args.article:
            if not os.path.basename(p).startswith(args.article + "-"):
                continue
        errs = check_card(p, ids, article=args.article, quote_only=args.quote)
        rows.append({"path": os.path.relpath(p, REPO).replace("\\", "/"), "errors": errs})
        if errs:
            bad += 1
            total_errs += len(errs)
            print(f"[FAIL] {os.path.basename(p)}")
            for e in errs[:12]:
                print("   -", e)
    print(f"=== validate: cards={len(rows)} bad_cards={bad} errors={total_errs} "
          f"quote_check={'on' if pages_available() else 'off(no page texts)'} ===")
    if args.json:
        json.dump({"cards": len(rows), "bad_cards": bad, "errors": total_errs, "results": rows},
                  open(args.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()

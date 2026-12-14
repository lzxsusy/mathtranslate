# -*- coding: utf-8 -*-
"""Generate / check datasets/sy02-158/index.jsonl."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
CARDS = os.path.join(SET_DIR, "cards")
OUT = os.path.join(SET_DIR, "index.jsonl")
TYPE_DIRS = {"concept": "concepts", "derivation": "derivations"}

def collect():
    rows = []
    for typ, sub in TYPE_DIRS.items():
        d = os.path.join(CARDS, sub)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith(".json"):
                continue
            with open(os.path.join(d, fn), encoding="utf-8") as f:
                card = json.load(f)
            pages = sorted({p for s in card.get("sources", []) for p in s.get("pages", [])
                            if isinstance(p, int)})
            rows.append({
                "id": card["id"], "type": card["type"], "track": card["track"],
                "title": card["title"], "summary": card.get("summary", ""),
                "pages": pages, "aliases": card.get("aliases", []),
            })
    rows.sort(key=lambda r: (r["track"], r["type"], r["id"]))
    return rows

def main():
    rows = collect()
    lines = [json.dumps(r, ensure_ascii=False) for r in rows]
    if "--check" in sys.argv:
        old = []
        if os.path.exists(OUT):
            with open(OUT, encoding="utf-8") as f:
                old = [ln.rstrip("\n") for ln in f if ln.strip()]
        if old != lines:
            print(f"index.jsonl mismatch: {len(old)} lines vs {len(lines)} cards")
            sys.exit(1)
        print(f"index.jsonl OK: {len(lines)} cards")
        return
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print("wrote", OUT, len(lines), "cards")

if __name__ == "__main__":
    main()

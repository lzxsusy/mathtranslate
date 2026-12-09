#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate a gl_concepts export before publishing to ModelScope.

Checks:
  - cards.jsonl / concepts.jsonl are valid UTF-8 JSONL
  - every card has id, title, question, sources, status in {reviewed,published}
  - ids are unique; concept source_id points to a card source_id
  - no U+FFFD replacement characters
  - required top-level files exist
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REQUIRED = ["README.md", "LICENSE", "CITATION.cff", "dataset_infos.json"]
KEEP = {"reviewed", "published"}


def load_jsonl(path: Path) -> list[dict]:
    rows: list[dict] = []
    text = path.read_text(encoding="utf-8")
    if "\ufffd" in text:
        raise ValueError(f"{path}: contains U+FFFD replacement characters")
    for i, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{i}: {exc}") from exc
        if not isinstance(row, dict):
            raise ValueError(f"{path}:{i}: not an object")
        rows.append(row)
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="datasets/gl_concepts/exports/modelscope-v0.1")
    args = ap.parse_args()
    root = Path(args.dir)
    errors: list[str] = []

    for name in REQUIRED:
        if not (root / name).exists():
            errors.append(f"missing {name}")

    cards = load_jsonl(root / "data" / "cards.jsonl")
    concepts = load_jsonl(root / "data" / "concepts.jsonl")

    card_ids = [str(c.get("id", "")) for c in cards]
    if len(card_ids) != len(set(card_ids)):
        errors.append("duplicate card ids")
    if any(not cid for cid in card_ids):
        errors.append("empty card id")

    for c in cards:
        cid = c.get("id", "?")
        if c.get("status") not in KEEP:
            errors.append(f"{cid}: status={c.get('status')!r} not in {sorted(KEEP)}")
        for field in ("title", "question"):
            if not str(c.get(field) or "").strip():
                errors.append(f"{cid}: empty {field}")
        if not c.get("sources"):
            errors.append(f"{cid}: no sources")
        for s in c.get("sources") or []:
            # A source is citable if it has a verbatim quote or an exact
            # source anchor (file:line range). v0.0 seed uses both:
            # 14 cards carry quotes; the rest carry exact TeX anchors.
            if not str(s.get("quote") or "").strip() and not str(s.get("anchor") or "").strip():
                errors.append(f"{cid}: source without quote or anchor")
            if not s.get("pages") and not s.get("pdf_pages"):
                errors.append(f"{cid}: source without pages")

    source_ids = {str(c.get("source_id", "")) for c in cards}
    concept_ids = [str(c.get("id", "")) for c in concepts]
    if len(concept_ids) != len(set(concept_ids)):
        errors.append("duplicate concept ids")
    for c in concepts:
        sid = str(c.get("source_id", ""))
        if sid and sid not in source_ids:
            errors.append(f"{c.get('id', '?')}: source_id {sid!r} not in cards")

    print(json.dumps({
        "dir": str(root),
        "cards": len(cards),
        "concepts": len(concepts),
        "errors": errors[:30],
        "error_count": len(errors),
    }, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

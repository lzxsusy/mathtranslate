#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the ModelScope export.

Only reviewed/published cards from the high-quality sets:
  glc, bdh, gaits04, raskin_lcft, sy0246, glc1

Outputs to exports/modelscope-<VERSION>/.  v0.1 adds the 20 GLC I cards
(SY02-35) to the v0.0 seed of 261.
"""

from __future__ import annotations

import json
import re
import shutil
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
DATASETS = ROOT / "datasets"
VERSION = "v0.1"
OUT = DATASETS / "gl_concepts" / "exports" / ("modelscope-" + VERSION)
OUT_DATA = OUT / "data"
OUT_DATA.mkdir(parents=True, exist_ok=True)

SETS = ["glc", "bdh", "gaits04", "raskin_lcft", "sy0246", "glc1"]
KEEP = {"reviewed", "published"}


def slug_of(card_id: str) -> str:
    s = card_id.strip()
    if "/" in s:
        s = s.rsplit("/", 1)[-1]
    elif "." in s:
        s = s.rsplit(".", 1)[-1]
    s = re.sub(r"[^A-Za-z0-9\u4e00-\u9fff]+", "-", s).strip("-").lower()
    return s or "unnamed"


def norm_sources(srcs: Any) -> list[dict[str, Any]]:
    if isinstance(srcs, dict):
        srcs = [srcs]
    out: list[dict[str, Any]] = []
    for s in srcs or []:
        if not isinstance(s, dict):
            continue
        out.append(
            {
                "book": s.get("book") or s.get("source") or "",
                "section": s.get("section") or "",
                "pages": s.get("pages"),
                "pdf_pages": s.get("pdf_pages"),
                "quote": s.get("quote") or "",
                "anchor": s.get("anchor") or "",
            }
        )
    return out


def norm_theorems(ts: Any) -> list[dict[str, Any]]:
    out: list[dict[str, Any]] = []
    for t in ts or []:
        if not isinstance(t, dict):
            continue
        proof = t.get("proof") if isinstance(t.get("proof"), dict) else {}
        out.append(
            {
                "name": t.get("name") or "",
                "statement": t.get("statement") or "",
                "proof": {
                    "status": proof.get("status") or "none",
                    "gap_note": proof.get("gap_note") or "",
                },
                "source": t.get("source") or "",
            }
        )
    return out


def main() -> int:
    cards: list[dict[str, Any]] = []
    concepts: list[dict[str, Any]] = []
    by_set = Counter()
    by_status = Counter()
    by_type = Counter()
    seen: set[str] = set()

    for set_name in SETS:
        root = DATASETS / set_name / "cards"
        if not root.exists():
            print(f"WARN: missing {root}")
            continue
        for path in sorted(root.glob("**/*.json")):
            try:
                raw = json.loads(path.read_text(encoding="utf-8"))
            except Exception as e:  # noqa: BLE001
                print(f"WARN: {path}: {e}")
                continue
            if not isinstance(raw, dict) or not raw.get("id"):
                continue
            status = str(raw.get("status") or "draft")
            if status not in KEEP:
                continue
            sid = str(raw["id"]).strip()
            slug = slug_of(sid)
            cid = f"GL.C.{set_name}.{slug}"
            n = 2
            while cid in seen:
                cid = f"GL.C.{set_name}.{slug}-{n}"
                n += 1
            seen.add(cid)

            srcs = norm_sources(raw.get("sources"))
            concept = {
                "id": cid,
                "source_id": sid,
                "source_set": set_name,
                "title_zh": raw.get("title") or sid,
                "title_en": raw.get("title_en") or raw.get("title") or sid,
                "aliases": list(raw.get("aliases") or []),
                "definition": raw.get("definition") or {},
                "prereqs": [],
                "sources": srcs,
                "status": status,
                "source_card": path.relative_to(ROOT).as_posix(),
            }
            concepts.append(concept)

            card = {
                "id": cid,
                "source_id": sid,
                "source_set": set_name,
                "type": raw.get("type") or "concept",
                "title": raw.get("title") or sid,
                "question": raw.get("question") or "",
                "answer": raw.get("answer") or raw.get("summary") or "",
                "definition": raw.get("definition") or {},
                "key_points": list(raw.get("key_points") or []),
                "formulas": list(raw.get("formulas") or []),
                "theorems": norm_theorems(raw.get("theorems")),
                "pitfalls": list(raw.get("pitfalls") or []),
                "sources": srcs,
                "related": [],
                "status": status,
                "rights": raw.get("rights") or "rewritten",
                "verification": raw.get("verification") or {},
                "license": "cc0-1.0",
            }
            cards.append(card)
            by_set[set_name] += 1
            by_status[status] += 1
            by_type[card["type"]] += 1

    with (OUT_DATA / "cards.jsonl").open("w", encoding="utf-8") as f:
        for c in cards:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    with (OUT_DATA / "concepts.jsonl").open("w", encoding="utf-8") as f:
        for c in concepts:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    # survey (draft, clearly labeled)
    survey_src = DATASETS / "encyclopedia" / "pages" / "geometric-langlands.md"
    if survey_src.exists():
        text = survey_src.read_text(encoding="utf-8")
        header = (
            "<!-- 数译综述 v1.0.1；status: draft；本文件随数据集以 CC0 提供，"
            "引用/转述请标注来源。 -->\n\n"
        )
        (OUT_DATA / "survey.md").write_text(header + text, encoding="utf-8")

    info = {
        "default": {
            "description": "数译·几何 Langlands 概念资料卡与推理评测集（%s）" % VERSION,
            "license": "cc0-1.0",
            "homepage": "https://github.com/lzxsusy/mathtranslate",
            "citation": "数译项目组 (2026). 数译·几何 Langlands 概念资料卡与推理评测集, %s." % VERSION,
            "features": {
                "cards": {
                    "id": "string",
                    "source_id": "string",
                    "title": "string",
                    "question": "string",
                    "answer": "string",
                    "definition": "object",
                    "key_points": ["string"],
                    "theorems": ["object"],
                    "sources": ["object"],
                    "status": "string",
                },
                "concepts": {
                    "id": "string",
                    "title_zh": "string",
                    "title_en": "string",
                    "definition": "object",
                    "sources": ["object"],
                },
            },
            "splits": {
                "train": {
                    "num_examples": len(cards),
                    "num_concepts": len(concepts),
                }
            },
        }
    }
    (OUT / "dataset_infos.json").write_text(
        json.dumps(info, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(
        json.dumps(
            {
                "cards": len(cards),
                "concepts": len(concepts),
                "by_set": dict(by_set),
                "by_status": dict(by_status),
                "by_type": dict(by_type),
                "out": str(OUT.relative_to(ROOT)),
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

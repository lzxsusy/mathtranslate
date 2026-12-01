#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从现有 datasets/<set>/cards/**/*.json 抽候选概念。

只读，不改原卡。输出：
  registry/candidates.jsonl
  registry/aliases.tsv
  registry/candidate_stats.json
"""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
DATASETS = ROOT / "datasets"
OUT = ROOT / "datasets" / "gl_concepts" / "registry"
OUT.mkdir(parents=True, exist_ok=True)


def is_cjk(s: str) -> bool:
    return bool(re.search(r"[\u4e00-\u9fff]", s))


def slug_of(card_id: str) -> str:
    s = card_id.strip()
    if "/" in s:
        s = s.rsplit("/", 1)[-1]
    elif "." in s:
        s = s.rsplit(".", 1)[-1]
    s = re.sub(r"[^A-Za-z0-9\u4e00-\u9fff]+", "-", s).strip("-").lower()
    return s or "unnamed"


def source_ref(src: dict[str, Any]) -> dict[str, Any]:
    pages = src.get("pages")
    if pages is None:
        pages = src.get("pdf_pages")
    return {"book": str(src.get("book", ""))[:200], "pages": pages}


def main() -> int:
    files = sorted(
        p
        for p in DATASETS.glob("*/cards/**/*.json")
        if p.is_file() and "gl_concepts" not in p.parts
    )
    rows: list[dict[str, Any]] = []
    aliases: list[tuple[str, str, str, str, str]] = []
    skipped: list[dict[str, str]] = []
    status = Counter()
    types = Counter()
    by_set = Counter()
    slug_to_ids: dict[str, list[str]] = defaultdict(list)

    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except Exception as e:  # noqa: BLE001
            skipped.append({"path": rel, "error": f"{type(e).__name__}: {e}"})
            continue
        if not isinstance(data, dict) or not data.get("id"):
            skipped.append({"path": rel, "error": "not a card object / missing id"})
            continue

        cid = str(data["id"]).strip()
        s = slug_of(cid)
        st = str(data.get("status", "draft"))
        typ = str(data.get("type", "concept"))
        title = str(data.get("title", cid))
        srcs = data.get("sources") or []
        if isinstance(srcs, dict):
            srcs = [srcs]
        srcs = [x for x in srcs if isinstance(x, dict)]
        set_name = path.relative_to(DATASETS).parts[0]
        proposed = f"GL.C.{s}"

        status[st] += 1
        types[typ] += 1
        by_set[set_name] += 1
        slug_to_ids[s].append(cid)

        row = {
            "source_id": cid,
            "source_set": set_name,
            "source_card": rel,
            "type": typ,
            "title": title,
            "slug": s,
            "proposed_id": proposed,
            "status": st,
            "aliases": list(data.get("aliases") or []),
            "related": list(data.get("related") or []),
            "source_count": len(srcs),
            "source_refs": [source_ref(x) for x in srcs[:5]],
        }
        rows.append(row)

        for a in row["aliases"]:
            a = str(a).strip()
            if not a:
                continue
            aliases.append((a, proposed, "zh" if is_cjk(a) else "en", "synonym", cid))

    rows.sort(key=lambda r: (r["source_set"], r["source_id"]))
    with (OUT / "candidates.jsonl").open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    with (OUT / "aliases.tsv").open("w", encoding="utf-8") as f:
        f.write("alias\tconcept_id\tlang\ttype\tsource\n")
        for a, cid, lang, typ, src in sorted(set(aliases), key=lambda x: (x[0].lower(), x[1])):
            f.write(f"{a}\t{cid}\t{lang}\t{typ}\t{src}\n")

    dup_slugs = {k: v for k, v in slug_to_ids.items() if len(set(v)) > 1}
    stats = {
        "files": len(files),
        "cards": len(rows),
        "skipped": skipped,
        "by_status": dict(status),
        "by_type": dict(types),
        "by_set": dict(by_set.most_common()),
        "unique_slugs": len(slug_to_ids),
        "duplicate_slugs": len(dup_slugs),
        "duplicate_slug_examples": dict(sorted(dup_slugs.items(), key=lambda kv: -len(kv[1]))[:20]),
        "aliases": len(set(aliases)),
        "outputs": [
            str((OUT / "candidates.jsonl").relative_to(ROOT)),
            str((OUT / "aliases.tsv").relative_to(ROOT)),
        ],
    }
    (OUT / "candidate_stats.json").write_text(
        json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    print(json.dumps({k: v for k, v in stats.items() if k != "skipped"}, ensure_ascii=False, indent=2))
    if skipped:
        print(f"\nskipped: {len(skipped)}", file=sys.stderr)
        for s in skipped[:10]:
            print(f"  {s['path']}: {s['error']}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_export.py —— 把 ngo08 卡片导出为 ModelScope 子集。"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = ROOT.parents[1]
OUT = ROOT / "exports" / "modelscope-v0.1"
DATA = OUT / "data"
PROJ = REPO / "08_source_code" / "SY02-85_Ngo_李代数基本引理"


def main():
    DATA.mkdir(parents=True, exist_ok=True)
    cards = []
    for p in sorted((ROOT / "cards" / "concepts").glob("*.json")):
        cards.append(json.loads(p.read_text(encoding="utf-8")))

    with (DATA / "cards.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for c in cards:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")

    shutil.copyfile(ROOT / "index.jsonl", DATA / "index.jsonl")
    shutil.copyfile(ROOT / "verification.jsonl", DATA / "verification.jsonl")
    shutil.copyfile(PROJ / "工程文件" / "work" / "glossary.tsv", DATA / "glossary.tsv")
    shutil.copyfile(
        REPO / "03_translations_meta" / "SY02-85" / "投稿信息.md",
        DATA / "source_info.md",
    )
    print(f"wrote {len(cards)} cards -> {DATA}")


if __name__ == "__main__":
    main()

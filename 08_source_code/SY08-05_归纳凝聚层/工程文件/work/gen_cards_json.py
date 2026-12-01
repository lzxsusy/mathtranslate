#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 资料卡/概念卡/*.md 的 YAML front-matter 抽成 cards.json（供 kb 索引）。

用法：python work/gen_cards_json.py
输出：资料卡/概念卡/cards.json
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent      # 工程文件/
PROJ = ROOT.parent                                          # 工程根
CARD_DIR = PROJ / "资料卡" / "概念卡"
OUT = CARD_DIR / "cards.json"

FM = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.S)
LIST_KEYS = {"aliases", "prereqs", "glossary_refs", "symbols_refs"}


def parse_scalar(v: str):
    v = v.strip()
    if not v:
        return ""
    if v.startswith("[") and v.endswith("]"):
        inner = v[1:-1].strip()
        if not inner:
            return []
        return [x.strip().strip('"').strip("'") for x in inner.split(",") if x.strip()]
    return v.strip('"').strip("'")


def parse_fm(text: str):
    m = FM.match(text)
    if not m:
        return None
    data, key, buf = {}, None, []

    def flush():
        nonlocal buf, key
        if key is None:
            return
        val = "\n".join(buf).strip()
        if key in LIST_KEYS and not val.startswith("["):
            data[key] = [x.strip().strip("-").strip().strip('"').strip("'")
                         for x in val.split("\n") if x.strip()]
        elif val.startswith("["):
            data[key] = parse_scalar(val)
        else:
            data[key] = parse_scalar(val)
        buf = []

    for line in m.group(1).split("\n"):
        if not line.strip():
            continue
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*:\s*", line):
            flush()
            key, rest = line.split(":", 1)
            if rest.strip():
                buf = [rest.strip()]
                flush()
                key = None
        elif line.strip().startswith("- "):
            buf.append(line.strip()[2:])
        else:
            buf.append(line.strip())
    flush()
    return data


def main():
    cards, missing = [], []
    for p in sorted(CARD_DIR.glob("*.md")):
        text = p.read_text(encoding="utf-8")
        fm = parse_fm(text)
        if not fm:
            missing.append(p.name)
            continue
        fm["file"] = p.name
        fm["sections"] = re.findall(r"^## (\d+ \S.*)$", text, re.M)
        cards.append(fm)
    OUT.write_text(json.dumps({"project": "SY08-05", "count": len(cards),
                               "cards": cards}, ensure_ascii=False, indent=2),
                   encoding="utf-8")
    print(f"[ok] {len(cards)} cards -> {OUT}")
    for c in cards:
        print(f"  {c.get('id')}  [{c.get('layer')}]  {c.get('zh')}  "
              f"sections={len(c.get('sections', []))}  status={c.get('status')}")
    if missing:
        print(f"[warn] 缺 front-matter: {missing}", file=sys.stderr)


if __name__ == "__main__":
    main()

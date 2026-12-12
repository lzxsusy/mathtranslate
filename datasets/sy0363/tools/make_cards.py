# -*- coding: utf-8 -*-
"""生成 sy0363 资料卡：cards/、md/、index.jsonl、verification.jsonl、taxonomy.md、MAP.md。

用法：
    python make_cards.py            # 生成并自检
    python make_cards.py --check    # 只自检，不写盘
生成后建议再跑仓库 lint：
    python <repo>/tools/card_spec_check.py --set sy0363 --strict
"""
from __future__ import annotations

import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SET = os.path.dirname(HERE)                 # datasets/sy0363
DATASETS = os.path.dirname(SET)
REPO = os.path.dirname(DATASETS)
sys.path.insert(0, HERE)

import cards_concepts        # noqa: E402
import cards_concepts2       # noqa: E402
import cards_concepts3       # noqa: E402

CARDS = cards_concepts.CARDS + cards_concepts2.CARDS + cards_concepts3.CARDS

TYPE_DIR = {"concept": "concepts", "derivation": "derivations",
            "conjecture": "conjectures"}
TRACK_ORDER = ["§1–§2", "§2", "§3", "§3–§4", "§4", "§5", "§6", "§8"]
CHECKED_ON = "2026-12-12"


def check():
    ids = [c["id"] for c in CARDS]
    assert len(ids) == len(set(ids)), "id 重复"
    for c in CARDS:
        assert c["id"].split("/")[1] == TYPE_DIR[c["type"]].rstrip("s") or (
            c["type"] == "derivation" and c["id"].split("/")[1] == "deriv"), c["id"]
        assert c["id"].startswith("sy0363/"), c["id"]
        assert c["question"].rstrip().endswith("？"), c["id"]
        assert len(c.get("key_points") or c.get("steps") or []) >= 2, c["id"]
    known = set(ids)
    for c in CARDS:
        for r in c["related"]:
            assert r in known, (c["id"], r)
        for s in c["sources"]:
            assert isinstance(s["pages"], list) and all(isinstance(x, int) for x in s["pages"]), c["id"]
            assert s.get("quote") and s.get("anchor") and s.get("section"), c["id"]
    return len(CARDS)


def esc_md(t: str) -> str:
    return t.replace("|", "\\|")


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write("\n")


def render_md(c):
    out = [f"# {c['title']}", "",
           f"- **id**：`{c['id']}`",
           f"- **类型**：{c['type']}",
           f"- **节**：{c['track']}",
           f"- **问题**：{c['question']}", ""]
    if c["type"] == "concept":
        out += ["> " + c["summary"], "", "## 定义", "", c["definition"]["text"], "",
                "**记号**：" + (c["definition"].get("notation") or "（无）"), ""]
    elif c["type"] == "conjecture":
        out += ["> " + c["summary"], "", "## 猜想", "", c["definition"]["text"], ""]
    else:  # derivation
        out += ["> " + c["summary"], "", "## 目标", "", c["goal"], "",
                "## 出发点", "", c["setup"], ""]
    if c.get("key_points"):
        out += ["## 关键点", ""] + [f"- {k}" for k in c["key_points"]] + [""]
    if c.get("steps"):
        out += ["## 步骤", ""]
        for s in c["steps"]:
            why = f"（{s['why']}）" if s.get("why") else ""
            out.append(f"{s['no']}. {s['text']}{why}")
        out.append("")
    if c.get("result"):
        out += ["## 结论", "", c["result"], ""]
    if c.get("formulas"):
        out += ["## 公式", "", "```latex"] + c["formulas"] + ["```", ""]
    if c.get("theorems"):
        out += ["## 定理/猜想陈述", ""]
        for t in c["theorems"]:
            out += [f"- **{t['name']}**：{t['statement']}（证明状态：`{t['proof']['status']}`；{t['source']}）"]
        out.append("")
    if c.get("pitfalls"):
        out += ["## 常见错误", ""] + [f"- {p}" for p in c["pitfalls"]] + [""]
    if c.get("gaps"):
        out += ["## 缺口", ""] + [f"- {g}" for g in c["gaps"]] + [""]
    out += ["## 出处", ""]
    for s in c["sources"]:
        pages = "、".join(str(p) for p in s["pages"])
        out += [f"- {s['book']} {s['section']}（印刷页 {pages}；PDF 页 "
                f"{'、'.join(str(p) for p in s['pdf_pages'])}）", f"  - 锚点：`{s['anchor']}`",
                f"  - 引文：{s['quote']}"]
    out += ["", f"加工说明：{c['provenance_note']}", "",
            f"---", f"权利：`{c['rights']}`；状态：`{c['status']}`；核验：`{c['verification']['status']}`。", ""]
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    n = check()
    print(f"自检通过：{n} 张卡")

    if args.check:
        return

    # 清掉旧卡，避免重命名后残留
    for sub in TYPE_DIR.values():
        d = os.path.join(SET, "cards", sub)
        if os.path.isdir(d):
            for f in os.listdir(d):
                if f.endswith(".json"):
                    os.remove(os.path.join(d, f))

    index, ver, mds = [], [], []
    for c in CARDS:
        slug = c["id"].rsplit("/", 1)[1]
        path = os.path.join(SET, "cards", TYPE_DIR[c["type"]], slug + ".json")
        write_json(path, c)
        s0 = c["sources"][0]
        index.append({"id": c["id"], "type": c["type"], "track": c["track"],
                      "title": c["title"], "summary": c["summary"],
                      "section": s0["section"], "pages": s0["pages"], "anchor": s0["anchor"]})
        checks = []
        for ch in c["verification"].get("checks", []):
            line = ch.get("entry", "")
            if ch.get("asserts"):
                line += "：" + ch["asserts"]
            if ch.get("verdict"):
                line += f"（{ch['verdict']}）"
            checks.append(line)
        ver.append({"id": c["id"], "status": c["verification"]["status"],
                    "checked_on": c["verification"].get("checked_on", CHECKED_ON),
                    "checks": checks})
        mds.append((slug, render_md(c)))

    def dump_jsonl(name, rows):
        p = os.path.join(SET, name)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print("wrote", os.path.relpath(p, REPO), len(rows))

    dump_jsonl("index.jsonl", index)
    dump_jsonl("verification.jsonl", ver)

    md_dir = os.path.join(SET, "md")
    os.makedirs(md_dir, exist_ok=True)
    for slug, text in mds:
        with open(os.path.join(md_dir, slug + ".md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    print(f"wrote md/ {len(mds)} 篇")

    # taxonomy
    lines = ["# sy0363 分类", "",
             "> 按底本节号分组；每张卡带原文页码、逐字引文与 caveat。12 张卡：概念 10、猜想 1、推导 1。", ""]
    for tr in TRACK_ORDER:
        group = [c for c in CARDS if c["track"] == tr]
        if not group:
            continue
        lines.append(f"## {tr}")
        lines.append("")
        for c in group:
            lines.append(f"- `{c['id']}` {c['title']}（{c['type']}）")
        lines.append("")
    with open(os.path.join(SET, "taxonomy.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print("wrote taxonomy.md")

    # MAP
    lines = ["# sy0363 卡片地图", "",
             "| 节 | 类型 | 标题 | 印刷页 | 锚点 |", "|---|---|---|---|---|"]
    for c in CARDS:
        s0 = c["sources"][0]
        pages = "、".join(str(p) for p in s0["pages"])
        lines.append(f"| {esc_md(c['track'])} | {c['type']} | {esc_md(c['title'])} | {pages} | `{s0['anchor']}` |")
    lines += ["", f"共 {len(CARDS)} 张：概念 {sum(1 for c in CARDS if c['type']=='concept')}、"
                  f"猜想 {sum(1 for c in CARDS if c['type']=='conjecture')}、"
                  f"推导 {sum(1 for c in CARDS if c['type']=='derivation')}。", ""]
    with open(os.path.join(SET, "MAP.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))
    print("wrote MAP.md")


if __name__ == "__main__":
    main()

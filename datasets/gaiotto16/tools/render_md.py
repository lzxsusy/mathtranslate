#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""render_md.py —— 把 gaiotto16 资料卡 JSON 渲染成可读 Markdown。

用法：python tools/render_md.py
输出：md/concepts/<slug>.md、md/examples/<slug>.md、md/index.md
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"
MD = ROOT / "md"
KINDS = ("concepts", "examples", "derivations")


def load_all():
    cards = {}
    for kind in KINDS:
        for p in sorted((CARDS / kind).glob("*.json")):
            c = json.loads(p.read_text(encoding="utf-8"))
            c["_kind"] = kind
            c["_slug"] = p.stem
            cards[c["id"]] = c
    return cards


def link(cards, cid, prefix=""):
    c = cards.get(cid)
    if not c:
        return f"`{cid}`"
    return f"[{c.get('title', cid)}]({prefix}{c['_kind']}/{c['_slug']}.md)"


def page_str(s):
    pages = s.get("pages") or []
    if not pages:
        return ""
    if pages[0] == pages[-1]:
        return f"p.{pages[0]}"
    return f"p.{pages[0]}–{pages[-1]}"


def source_lines(c):
    out = []
    for s in c.get("sources", []):
        head = " / ".join(x for x in [s.get("section", ""), page_str(s)] if x)
        if s.get("anchor"):
            head += f"（`{s['anchor']}`）"
        out.append(f"- {head}")
        if s.get("quote"):
            out.append(f"  > {s['quote']}")
    return out


def render_concept(c, cards):
    L = [f"# {c.get('title', c['id'])}", "",
         f"> `{c['id']}` · 轨道 {c.get('track', '')} · 状态 {c.get('status', 'dev')}", ""]
    if c.get("question"):
        L += [f"> **先自测**：{c['question']}", ""]
    L += ["## 一句话", "", c.get("summary", ""), ""]

    d = c.get("definition") or {}
    if d.get("text"):
        L += ["## 定义", "", d["text"], ""]
        if d.get("notation"):
            L += [f"**记号**：{d['notation']}", ""]

    if c.get("key_points"):
        L += ["## 要点", ""]
        L += [f"{i}. {x}" for i, x in enumerate(c["key_points"], 1)]
        L.append("")

    if c.get("formulas"):
        L += ["## 核心公式", ""]
        for f in c["formulas"]:
            fs = f.strip()
            if fs.startswith("$") and fs.endswith("$") and fs.count("$") == 2:
                L += ["$$", fs[1:-1], "$$", ""]
            else:
                L += [fs, ""]

    if c.get("theorems"):
        L += ["## 定理与证明（或缺口）", ""]
        for t in c["theorems"]:
            L += [f"### {t.get('name', '命题')}", "", t.get("statement", ""), ""]
            pr = t.get("proof") or {}
            st = pr.get("status", "none")
            if st == "complete":
                for s in pr.get("steps", []):
                    L.append(f"{s.get('no')}. {s.get('text', '')}")
                    if s.get("why"):
                        L.append(f"   - *为什么*：{s.get('why', '')}")
                L.append("")
            else:
                note = pr.get("gap_note") or ""
                L += [f"> 证明状态：**{st}**。{note}", ""]
            if t.get("source"):
                L += [f"出处：`{t['source']}`", ""]

    if c.get("pitfalls"):
        L += ["## 常见误解", ""]
        L += [f"- {x}" for x in c["pitfalls"]]
        L.append("")

    if c.get("related"):
        L += ["## 相关卡", ""]
        L += [f"- {link(cards, r, '../')}" for r in c["related"]]
        L.append("")

    src = source_lines(c)
    if src:
        L += ["## 出处（印刷页）", ""] + src + [""]
    if c.get("provenance_note"):
        L += [f"> 说明：{c['provenance_note']}", ""]
    return "\n".join(L)


def render_example(c, cards):
    L = [f"# {c.get('title', c['id'])}", "",
         f"> `{c['id']}` · 轨道 {c.get('track', '')} · 状态 {c.get('status', 'dev')}", ""]
    if c.get("question"):
        L += [f"> **要回答的问题**：{c['question']}", ""]
    L += ["## 一句话", "", c.get("summary", ""), ""]
    if c.get("setup"):
        L += ["## 设定", ""]
        L += [f"- {x}" for x in c["setup"]]
        L.append("")
    for key, title in (("computation", "计算"), ("result", "结果"), ("check", "核对")):
        if c.get(key):
            L += [f"## {title}", "", str(c[key]), ""]
    if c.get("concept_refs"):
        L += ["## 关联概念", ""]
        L += [f"- {link(cards, r, '../')}" for r in c["concept_refs"]]
        L.append("")
    if c.get("pitfalls"):
        L += ["## 常见误解", ""] + [f"- {x}" for x in c["pitfalls"]] + [""]
    if c.get("related"):
        L += ["## 相关卡", ""] + [f"- {link(cards, r, '../')}" for r in c["related"]] + [""]
    src = source_lines(c)
    if src:
        L += ["## 出处（印刷页）", ""] + src + [""]
    if c.get("provenance_note"):
        L += [f"> 说明：{c['provenance_note']}", ""]
    return "\n".join(L)


def render_deriv(c, cards):
    L = [f"# {c.get('title', c['id'])}", "",
         f"> `{c['id']}` · 轨道 {c.get('track', '')} · 状态 {c.get('status', 'dev')}", ""]
    if c.get("question"):
        L += [f"> **要回答的问题**：{c['question']}", ""]
    L += ["## 一句话", "", c.get("summary", ""), ""]
    if c.get("goal"):
        L += ["## 目标", "", c["goal"], ""]
    if c.get("setup"):
        L += ["## 前提", ""] + [f"- {x}" for x in c["setup"]] + [""]
    if c.get("steps"):
        L += ["## 推导链", "", "| # | 步骤 | 为什么 | 出处 |", "|---|---|---|---|"]
        for s in c["steps"]:
            L.append(f"| {s.get('no')} | {s.get('text', '')} | {s.get('why', '')} | `{s.get('locator', '')}` |")
        L.append("")
    if c.get("result"):
        L += ["## 结论", "", c["result"], ""]
    if c.get("gaps"):
        L += ["## 缺口", ""] + [f"- {x}" for x in c["gaps"]] + [""]
    if c.get("related"):
        L += ["## 相关卡", ""] + [f"- {link(cards, r, '../')}" for r in c["related"]] + [""]
    src = source_lines(c)
    if src:
        L += ["## 出处（印刷页）", ""] + src + [""]
    if c.get("provenance_note"):
        L += [f"> 说明：{c['provenance_note']}", ""]
    return "\n".join(L)


def track_key(track):
    m = re.search(r"(\d+(?:\.\d+)?)", track or "")
    return (float(m.group(1)) if m else 99.0, track or "")


def main():
    cards = load_all()
    for kind in KINDS:
        (MD / kind).mkdir(parents=True, exist_ok=True)
    for cid, c in cards.items():
        if c["_kind"] == "concepts":
            text = render_concept(c, cards)
        elif c["_kind"] == "examples":
            text = render_example(c, cards)
        else:
            text = render_deriv(c, cards)
        (MD / c["_kind"] / f"{c['_slug']}.md").write_text(text, encoding="utf-8", newline="\n")

    L = ["# gaiotto16 资料卡索引", "",
         f"共 {len(cards)} 张：概念卡 {sum(1 for x in cards.values() if x['_kind']=='concepts')} 张、"
         f"例子卡 {sum(1 for x in cards.values() if x['_kind']=='examples')} 张、"
         f"推导卡 {sum(1 for x in cards.values() if x['_kind']=='derivations')} 张。", ""]
    for track in sorted({c.get("track", "") for c in cards.values()}, key=track_key):
        sub = [c for c in cards.values() if c.get("track", "") == track]
        L += [f"## 轨道 {track}", ""]
        for kind, label in (("concepts", "概念卡"), ("examples", "例子卡"), ("derivations", "推导卡")):
            got = sorted([c for c in sub if c["_kind"] == kind], key=lambda x: x["id"])
            if not got:
                continue
            L.append(f"**{label}**")
            L.append("")
            for c in got:
                L.append(f"- [{c.get('title', c['id'])}]({kind}/{c['_slug']}.md) —— {c.get('summary', '')}")
            L.append("")
    (MD / "index.md").write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
    print(f"rendered {len(cards)} cards -> {MD}")


if __name__ == "__main__":
    main()

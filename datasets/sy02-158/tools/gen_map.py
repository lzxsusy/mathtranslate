# -*- coding: utf-8 -*-
"""Generate / check datasets/sy02-158/MAP.md (printed page -> cards)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
CARDS = os.path.join(SET_DIR, "cards")
OUT = os.path.join(SET_DIR, "MAP.md")
TRACK_TITLES = {
    "§1": "§1 Beuzart-Plessis：相对 Langlands 纲领导论（pp.3–137）",
    "§2": "§2 Gan：自守形式的显式构造——theta 对应与自守下降（pp.139–200）",
    "§3": "§3 Prasad：分支律的同调面向（pp.201–233）",
    "§4": "§4 Chaudouard：（相对）迹公式导论（pp.235–311）",
    "§5": "§5 Ngô：广义 Hitchin 纤维化与轨道积分（pp.313–336）",
    "§6": "§6 Sakellaridis：内窥之后的地方与整体问题（pp.337–379）",
    "§7": "§7 Wei Zhang：高维 Gross–Zagier 公式综述（pp.381–412）",
    "§8": "§8 Chao Li：几何与算术 theta 对应（pp.413–441）",
}

def collect():
    rows = []
    for sub in ("concepts", "derivations"):
        d = os.path.join(CARDS, sub)
        if not os.path.isdir(d):
            continue
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".json"):
                with open(os.path.join(d, fn), encoding="utf-8") as f:
                    rows.append(json.load(f))
    return rows

def build(rows):
    out = ["# sy02-158 · 页码地图（印刷页 → 卡片）", "",
           "由 `tools/gen_map.py` 从卡片 `sources[].pages` 生成；印刷页为底本页眉，",
           "`pdf_pages = pages + 13`。同一张卡可覆盖多页，表中取最小页。", ""]
    for track in sorted(TRACK_TITLES):
        sub = [r for r in rows if r["track"] == track]
        if not sub:
            continue
        sub.sort(key=lambda r: (min(p for s in r["sources"] for p in s["pages"]), r["type"]))
        out.append("## " + TRACK_TITLES[track])
        out.append("")
        out.append("| 印刷页 | 卡片 | 类型 |")
        out.append("|---|---|---|")
        for r in sub:
            lo = min(p for s in r["sources"] for p in s["pages"])
            out.append(f"| p.{lo} | `{r['id']}` {r['title']} | {r['type']} |")
        out.append("")
    return "\n".join(out)

def main():
    rows = collect()
    text = build(rows)
    if "--check" in sys.argv:
        old = ""
        if os.path.exists(OUT):
            old = open(OUT, encoding="utf-8").read()
        if old.strip() != text.strip():
            print("MAP.md mismatch"); sys.exit(1)
        print(f"MAP.md OK: {len(rows)} cards")
        return
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", OUT, len(rows), "cards")

if __name__ == "__main__":
    main()

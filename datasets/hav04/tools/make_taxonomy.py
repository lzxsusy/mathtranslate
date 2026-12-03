# -*- coding: utf-8 -*-
"""从 index.jsonl 生成 taxonomy.md（全量清单，按轨道分组）。"""
import json
import os
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)

TRACKS = {
    "A": "轨道 A｜跨篇基础：阿代尔、约化群、抛物子群、Hodge 结构",
    "1": "轨道 1｜第 1 章 迹公式导论",
    "2": "轨道 2｜第 2 章 志村簇导论",
    "8": "轨道 8｜第 8 章 基本引理的陈述",
}
TYPE_CN = {
    "concept": "概念",
    "derivation": "推导",
    "correction": "校订",
    "example": "例子",
}


def main():
    cards = []
    with open(os.path.join(BASE, "index.jsonl"), encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                cards.append(json.loads(line))
    by_track = defaultdict(list)
    for c in cards:
        by_track[str(c.get("track", "?"))].append(c)
    out = []
    out.append("# hav04 资料卡全量清单\n")
    out.append("> 本文件由 `tools/make_taxonomy.py` 从 `index.jsonl` 生成，勿手改；"
               "改卡后先跑 `tools/build_index.py` 再跑本脚本。\n")
    out.append(f"共 **{len(cards)} 张**，`status` 全部为 `dev`，`rights` 全部为 `rewritten`。\n")
    # 总表
    out.append("## 轨道 × 类型\n")
    out.append("| 轨道 | 概念 | 推导 | 校订 | 例子 | 小计 |")
    out.append("|---|---:|---:|---:|---:|---:|")
    order = ["A", "1", "2", "8"] + [t for t in sorted(by_track, key=str) if str(t) not in ("A", "1", "2", "8")]
    for t in order:
        if t not in by_track:
            continue
        cnt = Counter(c["type"] for c in by_track[t])
        out.append(
            f"| {t} | {cnt.get('concept',0)} | {cnt.get('derivation',0)} | "
            f"{cnt.get('correction',0)} | {cnt.get('example',0)} | {len(by_track[t])} |"
        )
    out.append("")
    for t in order:
        if t not in by_track:
            continue
        out.append(f"## {TRACKS.get(t, '轨道 ' + t)}\n")
        rows = sorted(by_track[t], key=lambda c: (c["type"], c["id"]))
        out.append("| id | 类型 | 标题 | 印刷页 |")
        out.append("|---|---|---|---|")
        for c in rows:
            pages = c.get("pages") or []
            pg = f"{pages[0]}–{pages[-1]}" if len(pages) > 1 else (str(pages[0]) if pages else "")
            title = c.get("title", "").replace("|", "\\|")
            out.append(f"| `{c['id']}` | {TYPE_CN.get(c['type'], c['type'])} | {title} | {pg} |")
        out.append("")
    with open(os.path.join(BASE, "taxonomy.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out))
    print(f"taxonomy.md: {len(cards)} cards")


if __name__ == "__main__":
    main()

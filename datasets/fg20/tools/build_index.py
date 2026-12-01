# -*- coding: utf-8 -*-
"""从 cards/**/*.json 重建 index.jsonl 与 README 的卡片统计。

用法（仓库根目录）：
    python datasets/fg20/tools/build_index.py
"""
import glob
import io
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SET_DIR = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(SET_DIR))

TYPE_SHORT = {
    "concept": "concept",
    "conjecture": "conjecture",
    "derivation": "deriv",
    "example": "example",
    "correction": "correction",
    "remark": "remark",
}
TRACK_NAME = {
    "A": "框架与接合顶点代数",
    "B": "量子对偶与函数",
    "C": "核与构造",
    "D": "具体理论：U(1)/SU(2)/一般群",
    "E": "其他对偶核与展望",
}


def main() -> int:
    rows = []
    for path in glob.glob(os.path.join(SET_DIR, "cards", "**", "*.json"), recursive=True):
        rel = os.path.relpath(path, SET_DIR).replace("\\", "/")
        with io.open(path, encoding="utf-8") as f:
            d = json.load(f)
        pages = []
        for s in d.get("sources", []):
            for p in s.get("pages", []) or []:
                if isinstance(p, int) and p not in pages:
                    pages.append(p)
        rows.append({
            "id": d["id"],
            "type": d["type"],
            "title": d["title"],
            "track": d["track"],
            "track_name": TRACK_NAME.get(d["track"], d.get("track_name", "")),
            "summary": d["summary"],
            "question": d["question"],
            "related": d.get("related", []),
            "pages": sorted(pages),
            "status": d["status"],
            "path": rel,
        })
    rows.sort(key=lambda r: (TYPE_SHORT.get(r["type"], r["type"]), r["id"]))
    out = os.path.join(SET_DIR, "index.jsonl")
    with io.open(out, "w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    by_type = {}
    by_track = {}
    for r in rows:
        by_type[r["type"]] = by_type.get(r["type"], 0) + 1
        by_track[r["track"]] = by_track.get(r["track"], 0) + 1
    print("index.jsonl: %d 张" % len(rows))
    print("按类型: " + "、".join("%s %d" % (k, v) for k, v in sorted(by_type.items())))
    print("按轨道: " + "、".join("%s %d" % (k, v) for k, v in sorted(by_track.items())))
    status = {}
    for r in rows:
        status[r["status"]] = status.get(r["status"], 0) + 1
    print("按状态: " + "、".join("%s %d" % (k, v) for k, v in sorted(status.items())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

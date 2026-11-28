# -*- coding: utf-8 -*-
"""把 reports/progress-*.tsv 片段合并进 PROGRESS.md（第一卷 + 第二卷通用版）。

用法： python tools/merge_progress2.py [--dry]
TSV 每行： 单元id <TAB> 状态 <TAB> 备注
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROG = ROOT / "PROGRESS.md"
REPORTS = ROOT / "reports"
VALID = {"todo", "running", "done", "partial", "blocked", "skip"}
UNIT = re.compile(r"^\|\s*((?:V1|V2)-[A-Z0-9-]+)\s*\|")
ROW = re.compile(r"^\|\s*((?:V1|V2)-[A-Z0-9-]+)\s*\|")


def read_updates():
    updates = {}
    for f in sorted(REPORTS.glob("progress-*.tsv")):
        for ln, raw in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            raw = raw.strip()
            if not raw or raw.startswith("#"):
                continue
            parts = [p.strip() for p in raw.split("\t")]
            if len(parts) < 2 or not UNIT.match("| " + parts[0] + " |"):
                print(f"[skip] {f.name}:{ln} 不是单元行：{raw[:60]}")
                continue
            status = parts[1]
            if status not in VALID:
                print(f"[skip] {f.name}:{ln} 非法状态 {status!r}")
                continue
            note = parts[2] if len(parts) > 2 else ""
            if parts[0] in updates and updates[parts[0]][0] == "done":
                continue
            updates[parts[0]] = (status, note)
    return updates


def main(dry=False):
    text = PROG.read_text(encoding="utf-8")
    updates = read_updates()
    if not updates:
        print("没有找到任何 progress-*.tsv 更新。")
        return 0

    seen = set()
    out = []
    for line in text.splitlines():
        m = ROW.match(line)
        if m and m.group(1) in updates:
            uid = m.group(1)
            cells = line.split("|")
            if len(cells) >= 9:
                status, note = updates[uid]
                cells[7] = f" {status} "
                if note:
                    cells[8] = f" {note} "
                line = "|".join(cells)
                seen.add(uid)
        out.append(line)

    missing = sorted(u for u in set(updates) - seen if not u.startswith("V1-FRONT-"))
    if missing:
        print("以下单元在 PROGRESS.md 中没找到：", ", ".join(missing))

    text2 = "\n".join(out) + ("\n" if text.endswith("\n") else "")

    def count(pref):
        return len(re.findall(rf"\|\s*{pref}-[A-Z0-9-]+\s*\|[^\n]*\|\s*done\s*\|", text2))

    d1, d2 = count("V1"), count("V2")
    text2 = re.sub(r"(## 第一卷（\d+ 页，\d+ 个单元，已完成 )\d+(）)", rf"\g<1>{d1}\g<2>", text2)
    text2 = re.sub(r"(## 第二卷（\d+ 页，\d+ 个单元，已完成 )\d+(）)", rf"\g<1>{d2}\g<2>", text2)

    if dry:
        print(f"[dry] 将更新 {len(seen)} 个单元；done vol1={d1} vol2={d2}")
        return 0

    PROG.write_text(text2, encoding="utf-8")
    print(f"已更新 {len(seen)} 个单元；done vol1={d1} vol2={d2}。")
    return 0


if __name__ == "__main__":
    sys.exit(main("--dry" in sys.argv))

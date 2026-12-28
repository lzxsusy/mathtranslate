# -*- coding: utf-8 -*-
"""Lead 专用：安全更新参考目录施工表的 SY22-13 行（不排序，不改他行）。"""
import csv
import os
import shutil
import sys

P = r"D:\数译发布\全景物理数学2022_参考文献\施工表.tsv"


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "prep"
    if mode == "prep":
        bak = P.replace(".tsv", ".bak_before_SY22-13_resume_20261228.tsv")
        if not os.path.exists(bak):
            shutil.copy2(P, bak)
    with open(P, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
        fields = list(rows[0].keys())
    hit = [r for r in rows if r["工程号"] == "SY22-13"]
    assert len(hit) == 1
    r = hit[0]
    if mode == "prep":
        assert r["状态"] == "进行中"
        r["备注"] = ("S1 开工；2026-12-28 20:00 夜班接手续做：G0 工件（通读/术语107/定义18/"
                    "疑点18 未解0/11 契约已审）齐备并通过 gate，11 块待译（ch01–ch11），"
                    "Lead 已核对源块，下一步并行翻译")
    elif mode == "progress":
        assert r["状态"] == "进行中"
        r["备注"] = sys.argv[2]
    elif mode == "done":
        assert r["状态"] == "进行中"
        r["状态"] = "已完成"
        r["完成时间"] = sys.argv[2]
        r["备注"] = sys.argv[3]
    else:
        raise SystemExit("unknown mode")
    tmp = P + ".tmp"
    with open(tmp, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\r\n")
        w.writeheader()
        w.writerows(rows)
    os.replace(tmp, P)
    from collections import Counter
    print(Counter(x["状态"] for x in rows))
    print(r["工程号"], r["状态"], r["备注"])


if __name__ == "__main__":
    main()

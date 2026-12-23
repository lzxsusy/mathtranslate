# -*- coding: utf-8 -*-
"""D13：给 12 个装配任务做「宽可用集」版本 T-0023..T-0034（type=assembly_wide）。
可用集 = 原 usable + 同节（编号前两段相同）的已审卡 + 同章定义卡（最多 20 张）。并生成 worksheet。"""
import glob, json, os

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data, tasks = os.path.join(base, "data"), os.path.join(base, "tasks")
rows = []
for f in sorted(glob.glob(os.path.join(data, "*.jsonl"))):
    rows += [json.loads(l) for l in open(f, encoding="utf-8")]
byid = {r["brick_id"]: r for r in rows}
OK = {"reviewed", "已核", "published"}
wdir = os.path.join(tasks, "wide")
os.makedirs(wdir, exist_ok=True)
orig = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(os.path.join(tasks, "T-*.json")))]
orig = [t for t in orig if t.get("type") != "recall" and t["task_id"] <= "T-0012"]
for i, t in enumerate(orig, 1):
    g = byid[t["goal"][0]]
    num = str(g["loc"].get("number", ""))
    parts = num.split(".")
    pref = ".".join(parts[:2]) if len(parts) >= 2 else num
    extra = [r["brick_id"] for r in rows
             if r["brick_id"] not in t["usable"] and r["brick_id"] not in t["goal"]
             and r["work"]["pkg"] == g["work"]["pkg"] and r["loc"]["block"] == g["loc"]["block"]
             and r["status"] in OK and r["kind"] != "paragraph"
             and str(r["loc"].get("number", "")).startswith(pref + ".")]
    if len(extra) < 4:
        extra += [r["brick_id"] for r in rows
                  if r["brick_id"] not in t["usable"] and r["brick_id"] not in t["goal"] and r["brick_id"] not in extra
                  and r["work"]["pkg"] == g["work"]["pkg"] and r["loc"]["block"] == g["loc"]["block"]
                  and r["status"] in OK and r["kind"] == "definition"][:4]
    usable = list(dict.fromkeys(t["usable"] + extra))[:20]
    tid = "T-%04d" % (22 + i)
    nt = {"task_id": tid, "level": t["level"], "type": "assembly_wide", "goal": t["goal"],
          "usable": usable, "budget": {"steps": 30}, "hidden": t["goal"], "manual": t["manual"]}
    json.dump(nt, open(os.path.join(tasks, tid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    lines = ["# 任务 " + tid + "（宽可用集）", "", "## 目标", "", "```text", g["statement_zh"][:1500], "```", "", "## 可用卡片"]
    for u in usable:
        r = byid[u]
        lines += ["", "### " + u + "  (" + r["kind"] + ", " + str(r["loc"].get("number", "")) + ")", "", "```text", r["statement_zh"][:900], "```"]
    open(os.path.join(wdir, tid + ".worksheet.md"), "w", encoding="utf-8").write("\n".join(lines))
    print(tid, t["level"], t["goal"][0], "usable", len(usable))

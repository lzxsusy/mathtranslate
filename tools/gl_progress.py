#!/usr/bin/env python3
"""GLC 71-75 分块翻译进度检查（按工程目录解析，不依赖 args 里的绝对路径）。"""
import argparse
import glob
import json
import os
from pathlib import Path


def find_project(root: str, pid: str) -> Path:
    hits = sorted(glob.glob(os.path.join(root, "08_source_code", pid + "_*")))
    if not hits:
        raise SystemExit(f"missing project {pid}")
    return Path(hits[0])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.getcwd())
    ap.add_argument("--json", default="analysis/glc_all_args.json")
    ap.add_argument("--pid", action="append", default=[])
    args = ap.parse_args()

    data = json.load(open(os.path.join(args.root, args.json), encoding="utf-8"))
    rows = [r for r in data if not args.pid or r["pid"] in args.pid]
    total = done = 0
    missing = []
    thin = []
    for r in rows:
        total += 1
        ch = r["id"].split(":")[1]
        proj = find_project(args.root, r["pid"])
        out = proj / "源码" / "chunks" / f"{ch}.tex"
        src = proj / "工程文件" / "work" / "source_sections" / f"{ch}.tex"
        if not out.exists():
            missing.append(r["id"])
            continue
        done += 1
        n = sum(1 for _ in open(out, encoding="utf-8", errors="ignore"))
        b = out.stat().st_size
        sl = sum(1 for _ in open(src, encoding="utf-8", errors="ignore")) if src.exists() else r.get("lines", 0)
        flag = "OK" if n >= 20 else "THIN"
        if flag == "THIN":
            thin.append(r["id"])
        print(f"{flag:4} {r['id']:14} src={sl:5} out={n:5} bytes={b:8}")
    print(f"\n{done}/{total} chunks present; missing={len(missing)}; thin={len(thin)}")
    if missing:
        print("missing:", " ".join(missing))
    if thin:
        print("thin:", " ".join(thin))


if __name__ == "__main__":
    main()

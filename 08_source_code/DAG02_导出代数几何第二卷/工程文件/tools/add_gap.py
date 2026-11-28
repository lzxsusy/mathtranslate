#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""安全追加一行缺口到 无穷范畴参考资料/gaps.tsv（带文件锁、自动编号）。

用法：
    python tools/add_gap.py --term-en "foo" --problem "..." \
        --where "vol1 ch1 §2" --ref "..." --nlab "https://..." --status todo

列：id term_en 问题 出现位置 建议补的文献 nLab 状态 登记时间
id 自动取 G-xxx / L-xxx 中下一个空号。
"""
from __future__ import annotations

import argparse
import datetime as _dt
import time
from pathlib import Path

GAPS = Path("C:/Users/admin/Downloads/无穷范畴参考资料/gaps.tsv")
LOCK = GAPS.with_suffix(".lock")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--term-en", required=True)
    ap.add_argument("--problem", required=True)
    ap.add_argument("--where", required=True)
    ap.add_argument("--ref", default="—")
    ap.add_argument("--nlab", default="—")
    ap.add_argument("--status", default="todo",
                    choices=["todo", "补译中", "已补", "不补（保持英文）"])
    ap.add_argument("--prefix", default="G", choices=["G", "L"])
    args = ap.parse_args()

    deadline = time.time() + 30
    while True:
        try:
            fd = LOCK.open("x")
            break
        except FileExistsError:
            if time.time() > deadline:
                raise SystemExit("gaps.lock 等待超时")
            time.sleep(0.2)
    try:
        lines = GAPS.read_text(encoding="utf-8").splitlines()
        nums = []
        for ln in lines:
            first = ln.split("\t", 1)[0]
            if first.startswith(args.prefix + "-"):
                try:
                    nums.append(int(first.split("-", 1)[1]))
                except ValueError:
                    pass
        nxt = max(nums, default=0) + 1
        gid = f"{args.prefix}-{nxt:03d}"
        row = "\t".join([gid, args.term_en, args.problem, args.where,
                         args.ref, args.nlab, args.status,
                         _dt.date.today().isoformat()])
        with GAPS.open("a", encoding="utf-8", newline="") as f:
            f.write(row + "\n")
        print(f"已登记 {gid}: {args.term_en}")
    finally:
        fd.close()
        try:
            LOCK.unlink()
        except OSError:
            pass


if __name__ == "__main__":
    main()

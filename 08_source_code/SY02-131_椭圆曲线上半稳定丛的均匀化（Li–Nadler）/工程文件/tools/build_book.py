# -*- coding: utf-8 -*-
r"""编译成书：xelatex 三遍 → 统计 error / Overfull / Underfull → 拷到 deliverable。

用法：
    python 工程文件/tools/build_book.py --out 工程文件/deliverable/SY02-131_..._v1.0.pdf
    python 工程文件/tools/build_book.py --check      # 只检查现有 main.pdf 与 main.log

判据（交付单 §5）：error 0、Overfull 0；Underfull 只报告不拦截。
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys

sys.stdout.reconfigure(encoding="utf-8")
PROJ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(PROJ, "源码")


def parse_log(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    errors = [l for l in txt.splitlines() if l.startswith("!")]
    over = re.findall(r"^Overfull \\[hv]box \(([\d.]+)pt too (?:wide|high)\).*?(lines? [\d-]+)", txt, re.M)
    under = re.findall(r"^Underfull \\[hv]box", txt, re.M)
    pages = re.search(r"Output written on .*?\((\d+) pages", txt)
    return {
        "errors": errors,
        "overfull": over,
        "n_overfull": len(over),
        "n_underfull": len(under),
        "pages": int(pages.group(1)) if pages else 0,
    }


def compile_book(passes=3, timeout=600):
    log = os.path.join(SRC, "main.log")
    if os.path.exists(log):
        os.remove(log)
    env = dict(os.environ, max_print_line="10000")
    for i in range(1, passes + 1):
        r = subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "-file-line-error", "main.tex"],
            cwd=SRC, capture_output=True, env=env, timeout=timeout,
        )
        print(f"pass {i}: exit {r.returncode}")
        if r.returncode != 0:
            tail = r.stdout.decode("utf-8", "replace").splitlines()[-25:]
            print("\n".join(tail))
    return parse_log(log)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--passes", type=int, default=3)
    ap.add_argument("--allow-overfull", action="store_true")
    args = ap.parse_args()

    info = parse_log(os.path.join(SRC, "main.log")) if args.check else compile_book(args.passes)
    print(f"pages={info['pages']} errors={len(info['errors'])} overfull={info['n_overfull']} underfull={info['n_underfull']}")
    for e in info["errors"][:10]:
        print("  ERR", e)
    for o in info["overfull"][:10]:
        print(f"  OVER {o[0]}pt at {o[1]}")

    ok = not info["errors"] and (args.allow_overfull or info["n_overfull"] == 0)
    if args.out and ok:
        pdf = os.path.join(SRC, "main.pdf")
        out = args.out if os.path.isabs(args.out) else os.path.join(PROJ, args.out)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        shutil.copyfile(pdf, out)
        size = os.path.getsize(out) / 1024 / 1024
        print(f"wrote {out} ({size:.2f} MB)")
    elif args.out:
        print("FAIL: 未达 0 error / 0 Overfull，不拷贝成品", file=sys.stderr)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()

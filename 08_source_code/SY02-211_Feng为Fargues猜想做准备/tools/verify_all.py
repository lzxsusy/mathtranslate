#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""装配自检：编译日志 + 章节/环境统计 + 页锚统计 + BUILD.md。"""
import os, re, subprocess, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "源码")
CH = os.path.join(SRC, "chunks")
WRK = os.path.join(ROOT, "工程文件", "work")
REP = os.path.join(WRK, "reports")
LOG = os.path.join(SRC, "main.log")
ENVS = ["theorem","proposition","lemma","corollary","definition","example","remark","warning","conjecture","fact"]

def main():
    log = open(LOG, encoding="utf-8", errors="replace").read() if os.path.exists(LOG) else ""
    errors = re.findall(r"(?m)^! .*", log)
    overfull = re.findall(r"(?m)^Overfull \\[hv]box", log)
    missing = re.findall(r"(?m)^Missing character", log)
    undef = re.findall(r"(?m)^LaTeX Warning: (?:Reference|Citation) .* undefined", log)
    pdf = os.path.join(SRC, "main.pdf")
    pages = "?"
    if os.path.exists(pdf):
        info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True,
                              encoding="utf-8", errors="replace").stdout
        m = re.search(r"Pages:\s+(\d+)", info)
        if m: pages = m.group(1)
    rows, total_env, total_anchor = [], 0, 0
    for fn in sorted(os.listdir(CH)):
        if not re.match(r"ch\d+\.tex$", fn):
            continue
        txt = open(os.path.join(CH, fn), encoding="utf-8").read()
        cnt = {e: len(re.findall(r"\\begin\{" + e + r"\}", txt)) for e in ENVS}
        n = sum(cnt.values())
        a = len(re.findall(r"\\ysrc\{\d+\}", txt))
        total_env += n
        total_anchor += a
        rows.append((fn[:-4], n, a, " ".join(f"{k}:{v}" for k, v in cnt.items() if v)))
    lines = ["# 装配报告（tools/verify_all.py 自动生成）", "",
             f"- 编译日志: `{os.path.relpath(LOG, ROOT)}`",
             f"- PDF 页数: {pages}",
             f"- error: {len(errors)} | Overfull: {len(overfull)} | Missing character: {len(missing)}",
             f"- 未定义引用: {len(undef)}",
             f"- 编号条目总数: {total_env} | 页锚总数: {total_anchor}",
             "", "## 各章统计", "", "| 块 | 编号条目 | 页锚 | 环境分布 |", "|---|---:|---:|---|"]
    for r in rows:
        lines.append(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} |")
    if errors:
        lines += ["", "## error", "", "```", *errors[:20], "```"]
    if missing:
        lines += ["", "## Missing character", "", "```", *missing[:20], "```"]
    os.makedirs(REP, exist_ok=True)
    open(os.path.join(REP, "BUILD.md"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    ok = not errors and not missing and not undef
    print(f"errors={len(errors)} overfull={len(overfull)} missing={len(missing)} "
          f"undef={len(undef)} items={total_env} anchors={total_anchor} pages={pages} -> {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())

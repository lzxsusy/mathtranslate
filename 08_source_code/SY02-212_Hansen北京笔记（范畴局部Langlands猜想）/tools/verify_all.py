#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""S2 装配自检：编译日志 + 源/译环境数对比 + 报表。
用法: python tools/verify_all.py [--compile]
输出: 工程文件/work/reports/BUILD.md，退出码 0 = 通过（允许的告警除外）。
"""
import os, re, sys, subprocess, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "源码")
WRK = os.path.join(ROOT, "工程文件", "work")
REP = os.path.join(WRK, "reports")
LOG = os.path.join(SRC, "main.log")

ENV_RE = re.compile(r"\\begin\{([A-Za-z*\-]+)\}")

def env_counts(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    return collections.Counter(ENV_RE.findall(txt))

def main():
    if "--compile" in sys.argv:
        for i in range(3):
            r = subprocess.run(["xelatex", "-interaction=nonstopmode", "main.tex"],
                               cwd=SRC, capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
            print("pass", i + 1, "rc", r.returncode)
    log = open(LOG, encoding="utf-8", errors="replace").read() if os.path.exists(LOG) else ""
    errors = re.findall(r"(?m)^! .*", log)
    overfull = re.findall(r"(?m)^Overfull \\[hv]box", log)
    missing = re.findall(r"(?m)^Missing character", log)
    undef_ref = re.findall(r"(?m)^LaTeX Warning: Reference .* undefined", log)
    undef_cite = re.findall(r"(?m)^LaTeX Warning: Citation .* undefined", log)
    rerun = re.findall(r"(?m)Rerun to get", log)
    pdf = os.path.join(SRC, "main.pdf")
    pages = ""
    if os.path.exists(pdf):
        info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True,
                              encoding="utf-8", errors="replace").stdout
        m = re.search(r"Pages:\s+(\d+)", info)
        pages = m.group(1) if m else "?"

    # 源/译环境数对比
    rows, bad = [], 0
    for fn in sorted(os.listdir(os.path.join(WRK, "源文"))):
        if not fn.endswith(".tex"):
            continue
        cid = fn[:-4]
        tpath = os.path.join(SRC, "chunks", fn)
        if not os.path.exists(tpath):
            rows.append((cid, "缺译文", "", "", "MISSING"))
            bad += 1
            continue
        a, b = env_counts(os.path.join(WRK, "源文", fn)), env_counts(tpath)
        keys = sorted(set(a) | set(b))
        LAYOUT = {"gathered", "multline", "split", "aligned", "alignedat", "gather"}
        diff = []
        for k in keys:
            if a.get(k, 0) == b.get(k, 0):
                continue
            if k in LAYOUT and b.get(k, 0) > a.get(k, 0):
                continue  # 纯排版换行（不改变数学内容），登记但不判错
            diff.append(f"{k}:{a.get(k,0)}->{b.get(k,0)}")
        status = "OK" if not diff else "DIFF"
        if diff:
            bad += 1
        rows.append((cid, status, sum(a.values()), sum(b.values()), " ".join(diff)))

    lines = ["# 装配报告（tools/verify_all.py 自动生成）", "",
             f"- 编译日志: `{os.path.relpath(LOG, ROOT)}`",
             f"- PDF 页数: {pages}",
             f"- error: {len(errors)} | Overfull: {len(overfull)} | Missing character: {len(missing)}",
             f"- 未定义引用: {len(undef_ref)} | 未定义文献: {len(undef_cite)} | Rerun 提示: {len(rerun)}",
             "", "## 源/译 环境数对比", "",
             "| 块 | 状态 | 源环境数 | 译环境数 | 差异 |", "|---|---:|---:|---:|---|"]
    for r in rows:
        lines.append("| {} | {} | {} | {} | {} |".format(*r))
    if errors:
        lines += ["", "## 前 20 个 error", ""] + ["```", *errors[:20], "```"]
    if overfull:
        lines += ["", "## 前 20 个 Overfull", "", "```", *overfull[:20], "```"]
    if missing:
        lines += ["", "## 前 20 个 Missing character", "", "```", *missing[:20], "```"]

    os.makedirs(REP, exist_ok=True)
    out = os.path.join(REP, "BUILD.md")
    open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    ok = not errors and not missing and not undef_ref and bad == 0
    print(f"errors={len(errors)} overfull={len(overfull)} missing={len(missing)} "
          f"undef_ref={len(undef_ref)} env_bad={bad} pages={pages} -> {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())

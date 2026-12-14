#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""装配自检（本项目底本为手写扫描件，无源 LaTeX 可对比）：
编译日志 error / Missing character / 未定义引用 + 译稿结构统计 + 报表。
用法: python tools/verify_all.py [--compile]
输出: 工程文件/work/reports/BUILD.md，退出码 0 = 通过。
"""
import os, re, sys, subprocess, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "源码")
WRK = os.path.join(ROOT, "工程文件", "work")
REP = os.path.join(WRK, "reports")
LOG = os.path.join(SRC, "main.log")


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
    undef_cs = re.findall(r"(?m)^LaTeX Warning: (Reference|Citation)", log)
    pdf = os.path.join(SRC, "main.pdf")
    pages = "?"
    if os.path.exists(pdf):
        info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True,
                              encoding="utf-8", errors="replace").stdout
        m = re.search(r"Pages:\s+(\d+)", info)
        pages = m.group(1) if m else "?"

    # 译稿结构统计
    chdir = os.path.join(SRC, "chunks")
    chunks = sorted(f for f in os.listdir(chdir) if re.match(r"c\d+\.tex$", f))
    env_re = re.compile(r"\\begin\{([A-Za-z*\-]+)\}")
    rows, tok = [], collections.Counter()
    for fn in chunks:
        s = open(os.path.join(chdir, fn), encoding="utf-8").read()
        envs = collections.Counter(env_re.findall(s))
        for k, v in envs.items():
            tok[k] += v
        rows.append((fn, len(s), s.count("\\ysrc"), s.count("\\tn{"),
                     s.count("\\[") + s.count("\\begin{equation}"),
                     s.count("\\begin{itemize}") + s.count("\\begin{enumerate}"),
                     sum(envs.values())))
    # 全稿统计
    alltxt = ""
    for sub in ("chunks", "front"):
        d = os.path.join(SRC, sub)
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".tex"):
                alltxt += open(os.path.join(d, fn), encoding="utf-8").read()
    n_ysrc = len(re.findall(r"\\ysrc\{", alltxt))
    ysrc_pages = sorted(set(int(x) for x in re.findall(r"\\ysrc\{(\d+)\}", alltxt)))
    n_tn = alltxt.count("\\tn{")
    n_sec = alltxt.count("\\mysection{")
    n_disp = alltxt.count("\\[") + alltxt.count("\\begin{equation}")

    lines = ["# 装配报告（tools/verify_all.py 自动生成）", "",
             f"- 编译日志: `{os.path.relpath(LOG, ROOT)}`",
             f"- PDF 页数: {pages}",
             f"- error: {len(errors)} | Overfull: {len(overfull)} | Missing character: {len(missing)}",
             f"- 未定义引用: {len(undef_ref)} | 未定义文献: {len(undef_cite)} | Rerun 提示: {len(rerun)}",
             f"- 译稿：块数 {len(chunks)} | 节数（\\mysection）{n_sec} | \\ysrc 锚 {n_ysrc}（覆盖底本页 {min(ysrc_pages) if ysrc_pages else '?'}--{max(ysrc_pages) if ysrc_pages else '?'}） | 译注 \\tn {n_tn} | 行间公式 {n_disp}",
             "", "## 各块结构统计", "",
             "| 块 | 字符数 | 页锚 | 译注 | 行间公式 | 列表环境 | 环境总数 |", "|---|---:|---:|---:|---:|---:|---:|"]
    for r in rows:
        lines.append("| {} | {} | {} | {} | {} | {} | {} |".format(*r))
    lines += ["", "## 环境计数汇总", "", "| 环境 | 次数 |", "|---|---:|"]
    for k, v in sorted(tok.items()):
        lines.append(f"| {k} | {v} |")
    if errors:
        lines += ["", "## error", ""] + ["```", *errors[:20], "```"]
    if missing:
        lines += ["", "## Missing character", ""] + ["```", *missing[:20], "```"]
    if overfull:
        lines += ["", "## 前 20 个 Overfull", "", "```", *overfull[:20], "```"]

    os.makedirs(REP, exist_ok=True)
    out = os.path.join(REP, "BUILD.md")
    open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    ok = not errors and not missing and not undef_ref
    print(f"errors={len(errors)} overfull={len(overfull)} missing={len(missing)} "
          f"undef_ref={len(undef_ref)} pages={pages} -> {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""GMW1 合稿 QA：编译 + 编号对账 + 页数体检 + 结构核对。

用法（任意目录）：
    python 工程文件/qa.py            # 编译并全项体检
    python 工程文件/qa.py --no-build # 不重编，只读现有 main.log / main.pdf

做五件事：
1) 在 源码/ 里跑 xelatex 三遍；
2) 统计 main.log 的 error / overfull / undefined / 重复 label / 缺图 / TODO 残留；
3) 把译文 PDF 与原文 PDF 的「编号公式」集合逐节对账（合稿后应全节 0 缺 0 多）；
4) 输出总页数，供与原文 51 页对照；
5) 逐块体检（式数/图数/节数/汉字数/残留 TODO），对照 chunk_manifest.tsv。
"""
import os
import re
import subprocess
import sys
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
SRC = os.path.join(PROJ, "源码")
CHUNKS = os.path.join(SRC, "chunks")
ORIG = os.path.normpath(os.path.join(
    PROJ, "..", "..", "00_原文", "GMW1_1506.04086", "1506.04086v2.pdf"
))
MANIFEST = os.path.join(HERE, "chunk_manifest.tsv")
XELATEX = shutil.which("xelatex") or \
    r"C:\Users\admin\AppData\Local\Programs\MiKTeX\miktex\bin\x64\xelatex.exe"


def build(n=3):
    for _ in range(n):
        subprocess.run(
            [XELATEX, "-interaction=nonstopmode", "main.tex"],
            cwd=SRC, capture_output=True, text=True,
            encoding="utf-8", errors="replace",
        )
    log = os.path.join(SRC, "main.log")
    if not os.path.exists(log):
        return {"errors": ["main.log 不存在：编译失败"], "pages": None,
                "overfull_total": 0, "overfull_gt3": [], "undefined_ref": 0,
                "undefined_cite": 0, "dup_labels": [], "missing_fig": [], "todo": 0}
    txt = open(log, encoding="utf-8", errors="replace").read()
    errors = [l for l in txt.splitlines() if l.startswith("!")]
    over = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", txt)
    over_big = sorted({float(x) for x in over if float(x) > 3}, reverse=True)
    undef = re.findall(r"Reference `([^']+)' on page", txt)
    cite = len(re.findall(r"Citation `[^']+' on page", txt))
    dup = re.findall(r"LaTeX Warning: Label `([^']+)' multiply defined", txt)
    mfig = re.findall(r"File `([^']+)' not found", txt)
    pages = re.search(r"Output written on main\.pdf \((\d+) pages", txt)
    todo = 0
    for f in sorted(os.listdir(CHUNKS)):
        if f.endswith(".tex"):
            t = open(os.path.join(CHUNKS, f), encoding="utf-8", errors="replace").read()
            todo += t.count("TODO")
    return {
        "errors": errors, "overfull_total": len(over), "overfull_gt3": over_big,
        "undefined_ref": len(undef), "undefined_ref_names": sorted(set(undef))[:10],
        "undefined_cite": cite, "dup_labels": sorted(set(dup)),
        "missing_fig": sorted(set(mfig))[:10], "todo": todo,
        "pages": int(pages.group(1)) if pages else None,
    }


def eqnums(pdf_path):
    """返回 {'1': [1, 2, ...], 'A': [...]} 形式的编号集合（只认行末编号）。"""
    try:
        import fitz
    except ImportError:
        print("!! 未安装 pymupdf，跳过编号对账")
        return {}
    from collections import defaultdict
    doc = fitz.open(pdf_path)
    got = defaultdict(set)
    pat = re.compile(r"^\(\s*(\d+|[A-G])\s*\.\s*(\d+)\s*\)$")
    for page in doc:
        lines = defaultdict(list)
        for word in page.get_text("words"):
            key = round(word[1] / 3.0)
            lines[key].append(word)
        for ws in lines.values():
            ws.sort(key=lambda w: w[0])
            m = pat.match(ws[-1][4])
            if m:
                got[m.group(1)].add(int(m.group(2)))
    return {k: sorted(v) for k, v in got.items()}


def compare():
    ours = eqnums(os.path.join(SRC, "main.pdf"))
    theirs = eqnums(ORIG) if os.path.exists(ORIG) else {}
    report = []
    for sec in sorted(set(ours) | set(theirs), key=lambda s: (len(s), s)):
        o, t = set(ours.get(sec, [])), set(theirs.get(sec, []))
        report.append((sec, len(t), len(o), sorted(t - o), sorted(o - t)))
    return report


CJK = re.compile(r"[\u4e00-\u9fff]")


def chunk_stats():
    """逐块体检，读 chunk_manifest.tsv（块 页区间 行区间 式数 图数 节数）。"""
    if not os.path.exists(MANIFEST):
        return []
    rows = []
    for line in open(MANIFEST, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) < 6:
            continue
        name, pages_s, lines_s, neq_s, nfig_s, nsec_s = parts[:6]
        f = os.path.join(CHUNKS, name + ".tex")
        rec = dict(name=name, pages=pages_s, neq_exp=int(neq_s), nfig_exp=int(nfig_s),
                   nsec_exp=int(nsec_s), missing=False,
                   neq=0, nfig=0, nsec=0, cjk=0, todo=0)
        if not os.path.exists(f):
            rec["missing"] = True
            rows.append(rec)
            continue
        t = open(f, encoding="utf-8", errors="replace").read()
        rec["neq"] = len(re.findall(
            r"\\begin\{(?:equation|align|gather|multline)\*?\}", t))
        rec["nfig"] = (t.count("\\includegraphics") + t.count("\\insfig")
                       + t.count("\\instwofigs") + t.count("\\insthreefigs"))
        rec["nsec"] = len(re.findall(r"\\section\{", t))
        rec["cjk"] = len(CJK.findall(t))
        rec["todo"] = t.count("TODO")
        rows.append(rec)
    return rows


def main():
    if "--no-build" not in sys.argv:
        b = build()
    else:
        b = build(0)
    print("=" * 66)
    print("编译：%s 页（原文 51 页）" % (b["pages"] if b["pages"] is not None else "?"))
    print("error：%d 处" % len(b["errors"]))
    for e in b["errors"][:10]:
        print("   ", e)
    print("overfull 总数 %d，其中 >3pt：%d 处 %s"
          % (b["overfull_total"], len(b["overfull_gt3"]), b["overfull_gt3"][:10]))
    print("undefined ref：%d %s" % (b["undefined_ref"], b.get("undefined_ref_names", [])))
    print("undefined cite：%d" % b["undefined_cite"])
    print("重复 label：%d 个 %s" % (len(b["dup_labels"]), b["dup_labels"][:10]))
    print("缺图：%d 个 %s" % (len(b["missing_fig"]), b["missing_fig"]))
    print("chunk 内残留 TODO：%d 处" % b["todo"])
    print("=" * 66)
    print("编号对账（节号：原文/译文 → 缺 / 多；块未齐时整节报缺属预期）")
    for sec, nt, no, miss, extra in compare():
        flag = "  <<<" if (miss or extra) else ""
        print("  %-2s %3d / %3d  缺%s 多%s%s"
              % (sec, nt, no, miss[:12], extra[:12], flag))
    print("=" * 66)
    rows = chunk_stats()
    if rows:
        print("逐块体检（块 | 页区间 | 式数 现/应 | 图数 现/应 | 节数 | 汉字 | TODO）")
        for r in rows:
            if r["missing"]:
                print("  %-6s %-8s 缺文件  <<<" % (r["name"], r["pages"]))
                continue
            flag = ""
            if (r["neq"] != r["neq_exp"] or r["nfig"] != r["nfig_exp"]
                    or r["nsec"] != r["nsec_exp"]):
                flag = "  <<<"
            print("  %-6s %-8s 式 %3d/%3d 图 %3d/%3d 节 %2d/%2d 汉字 %6d 待办 %d%s"
                  % (r["name"], r["pages"], r["neq"], r["neq_exp"],
                     r["nfig"], r["nfig_exp"], r["nsec"], r["nsec_exp"],
                     r["cjk"], r["todo"], flag))
    print("=" * 66)
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从原始 LaTeX 源码生成「带原书页锚的翻译骨架」，按原书 12 页一块切分。

输入：
  SRC  原始源码目录（BZSVpaper.tex + 各章 .tex + BZSVpaper.toc）
输出：
  源码/chunks/chNN.tex   每块英文骨架，节标题前已插入 \srcpage{原书页}
  工程文件/work/chunk_manifest.tsv
"""
import os, re, sys, json

SRC = r"C:/Users/admin/Desktop/数译发布/_bsv_src/src"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CH = os.path.join(ROOT, "源码", "chunks")
WORK = os.path.join(ROOT, "工程文件", "work")

FILES = ["setup", "spherical", "rationality", "shearingPart2", "local-geometric",
         "local-geometric-Plancherel", "local-numerical", "global-geometric",
         "global-geometric-2", "global-geometric-P1", "global-numerical",
         "automorphic-factorization", "spectral-factorization", "shearing",
         "sheaf-theory", "geometric-Langlands", "fieldtheory",
         "MiscellaneousComputations"]

PARTS = [(47, "结构理论"), (124, "局部理论"), (202, "整体理论"),
         (322, "局部—整体"), (375, "附录")]


def norm(t):
    t = re.sub(r"\\label\{[^}]*\}", "", t)
    t = re.sub(r"\\[a-zA-Z]+\*?", "", t)
    t = re.sub(r"[{}$\\'`\"~^_]", "", t)
    t = re.sub(r"[\d.]+", "", t)
    t = re.sub(r"\s+", "", t)
    return t.lower()


def parse_toc():
    ents = []
    for ln in open(os.path.join(SRC, "BZSVpaper.toc"), encoding="utf-8", errors="replace"):
        m = re.search(r"contentsline \{(\w+)\}\{(.*)\}\{(\d+)\}", ln)
        if not m:
            continue
        lvl = {"section": 1, "subsection": 2, "subsubsection": 3}.get(m.group(1))
        if lvl is None:
            continue
        ents.append((lvl, norm(m.group(2)), int(m.group(3))))
    return ents


def main():
    os.makedirs(CH, exist_ok=True)
    os.makedirs(WORK, exist_ok=True)
    toc = parse_toc()
    toc_by = {1: [e for e in toc if e[0] == 1], 2: [e for e in toc if e[0] == 2],
              3: [e for e in toc if e[0] == 3]}
    ti = {1: 0, 2: 0, 3: 0}
    # 逐文件收集行，同时给标题行配对页码
    units = []   # (file, lineno, level, title, page)
    doc = []     # (file, lineno, text)
    for f in FILES:
        path = os.path.join(SRC, f + ".tex")
        lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
        for i, ln in enumerate(lines):
            if f == "setup" and i < 8:
                continue
            doc.append([f, i + 1, ln])
            m = re.match(r"\s*\\(section|subsection|subsubsection)\*?\s*(\{)?(.*)", ln)
            if not m:
                continue
            lvl = {"section": 1, "subsection": 2, "subsubsection": 3}[m.group(1)]
            title = m.group(3)
            # 同层级顺序配对
            arr = toc_by[lvl]
            if ti[lvl] < len(arr):
                page = arr[ti[lvl]][2]
                ti[lvl] += 1
            else:
                page = None
            units.append({"file": f, "line": i + 1, "level": lvl, "title": title, "page": page})

    miss = [u for u in units if u["page"] is None]
    if miss:
        print("WARN: %d headings without page" % len(miss))

    # 分块：以 12 页为界，切在最接近界线的 section/subsection 标题上
    cuts = []  # units 索引
    for k in range(12, 470, 12):
        cand = [j for j, u in enumerate(units)
                if u["level"] <= 2 and u["page"] is not None and u["page"] <= k]
        if not cand:
            continue
        j = cand[-1]
        if not cuts or j > cuts[-1]:
            cuts.append(j)
    cuts = sorted(set(cuts))

    # 建立 (file,line) -> 全局 doc 索引
    pos = {(f, l): i for i, (f, l, _) in enumerate(doc)}
    PART_PAGES = [5, 47, 202, 323, 375]
    for pg in PART_PAGES:
        hit = [j for j, u in enumerate(units) if u["level"] == 1 and u["page"] == pg]
        if hit and hit[0] not in cuts:
            cuts.append(hit[0])
    cuts = sorted(set(cuts))
    cut_positions = []
    for j in cuts:
        u = units[j]
        p0 = pos[(u["file"], u["line"])]
        if p0 > 0 and (not cut_positions or p0 > cut_positions[-1]):
            cut_positions.append(p0)
    bounds = [(0, 0)] + [("__POS__", p0) for p0 in cut_positions]

    def srcpage_map():
        m = {}
        for u in units:
            if u["page"] is not None and u["level"] <= 2:
                m.setdefault((u["file"], u["line"]), u["page"])
        return m

    sp = srcpage_map()
    manifest = []
    starts = [0] + cut_positions + [len(doc)]
    for ci in range(len(starts) - 1):
        s, e = starts[ci], starts[ci + 1]
        body = doc[s:e]
        # 去掉纯空行首尾
        while body and not body[0][2].strip():
            body.pop(0)
        while body and not body[-1][2].strip():
            body.pop()
        cid = "ch%02d" % (ci + 1)
        out = []
        f0, l0 = body[0][0], body[0][1]
        out.append("%% ===== %s  原书 p%d ===== " % (cid, sp.get((f0, l0), 0)))
        out.append("%% 本块英文原文：仅供翻译，翻译完成后正文改为中文；数学、\\label/\\ref/\\cite 一律保持原样。")
        for f, ln, text in body:
            if (f, ln) in sp and text.strip().startswith("\\"):
                out.append("\\srcpage{%d}" % sp[(f, ln)])
            out.append(text)
        open(os.path.join(CH, cid + ".tex"), "w", encoding="utf-8").write("\n".join(out) + "\n")
        pages = [sp[(f, ln)] for f, ln, _ in body if (f, ln) in sp]
        manifest.append({
            "id": cid, "from": min(pages) if pages else 0, "to": 0,
            "first": body[0][2][:80], "file": f0, "lines": len(body)})

    # to = 下一块 from - 1；最后一块到 474
    for i, m in enumerate(manifest):
        m["to"] = (manifest[i + 1]["from"] - 1) if i + 1 < len(manifest) else 474
    with open(os.path.join(WORK, "chunk_manifest.tsv"), "w", encoding="utf-8") as fh:
        fh.write("id\tfrom\tto\tlines\tfirst\n")
        for m in manifest:
            fh.write("%s\t%d\t%d\t%d\t%s\n" % (m["id"], m["from"], m["to"], m["lines"], m["first"]))
    print("chunks:", len(manifest))
    for m in manifest:
        print(m["id"], m["from"], m["to"], m["lines"], m["first"][:50])


if __name__ == "__main__":
    main()

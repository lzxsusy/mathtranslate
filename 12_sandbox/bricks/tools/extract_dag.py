#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""从 DAG 两卷的译文 LaTeX 抽「编号段落」与「定理环境」，产出积木原始记录（status=raw）。

DAG 译本的编号方式是 `\\pnum{1.1.1}`（原书编号），定理/引理环境是
`\\begin{theorem}[2.5.4]`；每个文件头有 `% source: vol1 p.53-63` 给原书页范围。

用法：
  python extract_dag.py --src ../../08_source_code/DAG01_导出代数几何第一卷/源码/src \
      --pkg DAG01 --title "导出代数几何 第一卷" --out data/dag01.raw.jsonl
"""
import argparse
import json
import os
import re
import sys

ENVS = {
    "theorem": "theorem", "definition": "definition", "lemma": "lemma",
    "proposition": "proposition", "corollary": "corollary", "conjecture": "conjecture",
    "construction": "construction", "example": "example", "remark": "remark",
}
SHORT = {"theorem": "thm", "definition": "def", "lemma": "lem", "proposition": "prop",
         "corollary": "cor", "conjecture": "conj", "construction": "constr",
         "example": "ex", "remark": "rem"}

STOP = re.compile(
    r"(\\pnum\{[^}]+\}|\\section\{|\\subsection\{|\\subrun\{|\\chapter\{|"
    r"\\begin\{(?:theorem|definition|lemma|proposition|corollary|conjecture|construction|example|remark)\})"
)

KEYWORDS = [
    ("定义", "definition"), ("定理", "theorem"), ("引理", "lemma"), ("命题", "proposition"),
    ("推论", "corollary"), ("构造", "construction"), ("猜想", "conjecture"),
    ("练习", "exercise"), ("约定", "notation"), ("记号", "notation"), ("注", "remark"),
]


def kind_guess(text):
    head = text[:120]
    for kw, k in KEYWORDS:
        if kw in head:
            return k
    return "paragraph"


def clean(s):
    s = re.sub(r"\s+", " ", s).strip()
    return s


def source_range(text):
    m = re.search(r"%\s*source:\s*(vol[12])\s*p\.?\s*([\d\-–]+)", text)
    if not m:
        return ""
    return f"{m.group(1)} p.{m.group(2).replace('–', '-')}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--pkg", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--path", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="2026-12-07")
    a = ap.parse_args()

    files = []
    for root, _, fs in os.walk(a.src):
        for f in fs:
            if not f.endswith(".tex"):
                continue
            if f in ("preamble.tex", "main.tex"):
                continue
            files.append(os.path.join(root, f))
    files.sort()

    out = []
    for fp in files:
        text = open(fp, encoding="utf-8", errors="replace").read()
        rng = source_range(text)
        rel = os.path.relpath(fp, a.src).replace("\\", "/")
        block = os.path.basename(os.path.dirname(rel)) or "root"
        mm = re.search(r"(ch\d+|appendix[^/.]*|front|back)", rel)
        if mm:
            block = mm.group(1)
        else:
            block = rel[:-4].replace("/", "-")

        # 1) 定理环境
        for env, kind in ENVS.items():
            for m in re.finditer(r"\\begin\{" + env + r"\}(?:\[([^\]]*)\])?", text):
                start = m.end()
                end = text.find("\\end{" + env + "}", start)
                if end < 0:
                    continue
                body = clean(text[start:end])
                if len(body) < 5:
                    continue
                num = (m.group(1) or "").strip()
                if not num:
                    pre = [p for p in re.finditer(r"\\pnum\{([^}]+)\}", text[:m.start()])]
                    num = pre[-1].group(1) if pre else ""
                if not num:
                    continue
                out.append({
                    "brick_id": f"{a.pkg}:{block}:{SHORT[kind]}{num}",
                    "kind": kind,
                    "work": {"pkg": a.pkg, "title": a.title, "path": a.path},
                    "loc": {"block": block, "number": num, "label": "", "tex_file": rel,
                            "line": text[:m.start()].count("\n") + 1, "source_page_range": rng},
                    "statement_zh": body,
                    "hypotheses_zh": "", "proof_skeleton_zh": "", "role_zh": "",
                    "deps": [], "quote_original": "",
                    "anchors": {"orig_page": int(re.search(r"p\.(\d+)", rng).group(1)) if re.search(r"p\.(\d+)", rng) else 0,
                                "product_pdf_page": 0,
                                "translation_anchor": f"{rel}::{num}"},
                    "status": "raw",
                    "provenance": {"tool": "extract_dag.py", "date": a.date,
                                   "source": os.path.relpath(fp, a.src).replace("\\", "/")},
                })

        # 2) 编号段落
        marks = list(re.finditer(r"\\pnum\{([^}]+)\}", text))
        for i, m in enumerate(marks):
            start = m.end()
            nxt = len(text)
            if i + 1 < len(marks):
                nxt = marks[i + 1].start()
            cut = STOP.search(text, start, nxt)
            if cut:
                nxt = cut.start()
            body = clean(text[start:nxt])
            if len(body) < 5:
                continue
            num = m.group(1).strip()
            kind = kind_guess(body)
            out.append({
                "brick_id": f"{a.pkg}:{block}:n{num}",
                "kind": kind,
                "work": {"pkg": a.pkg, "title": a.title, "path": a.path},
                "loc": {"block": block, "number": num, "label": "", "tex_file": rel,
                        "line": text[:m.start()].count("\n") + 1, "source_page_range": rng},
                "statement_zh": body,
                "hypotheses_zh": "", "proof_skeleton_zh": "", "role_zh": "",
                "deps": [], "quote_original": "",
                "anchors": {"orig_page": int(re.search(r"p\.(\d+)", rng).group(1)) if re.search(r"p\.(\d+)", rng) else 0,
                            "product_pdf_page": 0,
                            "translation_anchor": f"{rel}::{num}"},
                "status": "raw",
                "provenance": {"tool": "extract_dag.py", "date": a.date,
                               "source": os.path.relpath(fp, a.src).replace("\\", "/")},
            })

    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="\n") as fh:
        for b in out:
            fh.write(json.dumps(b, ensure_ascii=False) + "\n")
    from collections import Counter
    c = Counter(b["kind"] for b in out)
    print(f"[ok] {len(out)} raw bricks -> {a.out}")
    print("    " + ", ".join(f"{k}:{v}" for k, v in c.most_common()))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从「每章一个 .tex」的中译本里抽积木。

适配 SY02-33《几何 Langlands 理论导论（陈麟）》：
  \\begin{theorem}{标题}{1.1.1} … \\end{theorem}
  \\begin{theorem}{}{2.2.1} …        （标题可空）
  \\begin{note}\\numberednote{2.1.3}\\textbf{（分类叠）} … （note 用 \\numberednote 给号）
  \\srcpage{5}  给出本段所在原书页（向前生效）
"""
import argparse
import json
import os
import re

ENVS = {
    "theorem": "theorem",
    "definition": "definition",
    "lemma": "lemma",
    "proposition": "proposition",
    "corollary": "corollary",
    "conjecture": "conjecture",
    "claim": "proposition",
    "example": "example",
    "note": "remark",
    "remark": "remark",
}


def read_group(text, i):
    """从 i（必须是 '{'）读一个配平花括号组，返回 (内容, 结束位置)。"""
    assert text[i] == "{"
    depth, j = 0, i
    while j < len(text):
        c = text[j]
        if c == "{" and (j == 0 or text[j - 1] != "\\"):
            depth += 1
        elif c == "}" and text[j - 1] != "\\":
            depth -= 1
            if depth == 0:
                return text[i + 1:j], j + 1
        j += 1
    return text[i + 1:], len(text)


def clean(s: str) -> str:
    s = re.sub(r"\\label\{[^}]*\}", "", s)
    s = re.sub(r"[ \t]+", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--pkg", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--path", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--date", default="2026-12-08")
    a = ap.parse_args()

    files = sorted(f for f in os.listdir(a.src) if f.endswith(".tex") and ".bak" not in f)
    out = []
    for f in files:
        if f in ("main.tex", "preamble.tex", "notes-index.tex"):
            continue
        fp = os.path.join(a.src, f)
        text = open(fp, encoding="utf-8", errors="replace").read()
        cm = re.search(r"\\chapter\{[^}]*\}", text)
        chap = ""
        if cm:
            lm = re.search(r"\\label\{ch:(\d+)\}", text[cm.end():cm.end() + 200])
            if lm:
                chap = lm.group(1)
        block = f"ch{int(chap):02d}" if chap else os.path.splitext(f)[0]
        pages = [(m.start(), int(m.group(1))) for m in re.finditer(r"\\srcpage\{(\d+)\}", text)]

        for env, kind in ENVS.items():
            for m in re.finditer(r"\\begin\{" + env + r"\}", text):
                i = m.end()
                args = []
                while len(args) < 2:
                    j = i
                    while j < len(text) and text[j] in " \t\n":
                        j += 1
                    if j < len(text) and text[j] == "[":
                        k = text.find("]", j)
                        j = k + 1
                        continue
                    if j < len(text) and text[j] == "{":
                        g, i = read_group(text, j)
                        args.append(g.strip())
                    else:
                        break
                end = text.find("\\end{" + env + "}", i)
                if end < 0:
                    continue
                body = clean(text[i:end])
                if len(body) < 5:
                    continue
                title_zh, num = "", ""
                if len(args) == 2:
                    title_zh, num = args
                elif len(args) == 1:
                    if re.fullmatch(r"[0-9A-Z]+(?:\.[0-9]+)+[a-z]?", args[0]):
                        num = args[0]
                    else:
                        title_zh = args[0]
                if not num:
                    nm = re.search(r"\\numberednote\{([^}]*)\}", body) or re.search(
                        r"\\numberednote\{([^}]*)\}", text[i:i + 240])
                    if nm:
                        num = nm.group(1)
                if not num:
                    continue
                page = 0
                for pos, p in pages:
                    if pos < m.start():
                        page = p
                    else:
                        break
                label = ""
                lm = re.search(r"\\label\{([^}]*)\}", body)
                if lm:
                    label = lm.group(1)
                refs = sorted(set(re.findall(r"\\(?:ref|eqref)\{([^}]*)\}", body)))
                out.append({
                    "brick_id": f"{a.pkg}:{block}:{kind[:3]}{num}",
                    "kind": kind,
                    "work": {"pkg": a.pkg, "title": a.title, "path": a.path},
                    "loc": {"block": block, "number": num, "label": label,
                            "tex_file": f, "line": text[:m.start()].count("\n") + 1,
                            "source_page_range": f"原书 p.{page}" if page else ""},
                    "statement_zh": body,
                    "title_zh": title_zh,
                    "hypotheses_zh": "", "proof_skeleton_zh": "", "role_zh": "",
                    "deps": [f"ref:{r}" for r in refs], "quote_original": "",
                    "anchors": {"orig_page": page, "product_pdf_page": 0,
                                "translation_anchor": f"{f}::{num}"},
                    "status": "raw",
                    "provenance": {"tool": "extract_tex.py", "date": a.date, "source": f},
                })
    with open(a.out, "w", encoding="utf-8") as fh:
        for r in out:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"[ok] {len(out)} bricks -> {a.out}")


if __name__ == "__main__":
    main()

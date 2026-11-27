# -*- coding: utf-8 -*-
"""build_corpus.py —— 把 SY02-49 译本切段写入 01_corpus_zh/zh_paragraphs.jsonl。

与 `_append_pkg_generic.py` 的差别：本工程的页锚是 `\\srcpage{n}` / `\\srcpageinl{n}`
（不是 `\\SourceParagraph`），所以页码在这一层解析。

用法：
    python 工程文件/tools/build_corpus.py            # 只统计
    python 工程文件/tools/build_corpus.py --write    # 追加（按 para_id 去重）
"""
import argparse
import hashlib
import io
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]          # 08_source_code/SY02-49_…/
REPO = ROOT.parents[1]                              # gitee_shuyi/
CORPUS = REPO / "01_corpus_zh/zh_paragraphs.jsonl"
PKG = "SY02-49"

ZH = re.compile(r"[\u4e00-\u9fff]")
PAGE = re.compile(r"\\srcpage(?:inl)?\{(\d+)\}")
ENV = re.compile(r"\\begin\{(theorem|proposition|lemma|corollary|definition|example|construction|question|remark|conjecture|notation|fact|exercise|warning|hope)\}")
HEAD_SKIP = re.compile(r"^\\(section|subsection|subsubsection|chapter|paragraph|item|begin\{itemize\}|end\{itemize\}|begin\{enumerate\}|end\{enumerate\}|maketitle|tableofcontents|input|clearpage|newpage|renewcommand|setcounter|label|index)")
CITE = re.compile(r"\\(srcpage|srcpageinl|ofn|yizhuw|label|ref|eqref|cite|index)\b")
MATH_KEEP = re.compile(r"\$[^$]*\$|\\\[.*?\\\]|\\\(.*?\\\)", re.S)


def strip_tex(t: str) -> str:
    """粗清洗：保留公式环境，去掉纯排版命令。"""
    t = re.sub(r"(?m)^\s*%.*$", "", t)
    t = re.sub(r"\\srcpage(?:inl)?\{\d+\}", "", t)
    t = re.sub(r"\\begin\{(equation\*?|align\*?|gather\*?|array|cases|pmatrix|bmatrix|tikzpicture|center|quote|itemize|enumerate)\}(\[[^\]]*\])?", r"", t)
    t = re.sub(r"\\end\{(equation\*?|align\*?|gather\*?|array|cases|pmatrix|bmatrix|tikzpicture|center|quote|itemize|enumerate)\}", r"", t)
    t = re.sub(r"\\(ofn|yizhuw)\{", r"〔原文注/译注：", t)
    t = re.sub(r"\\yizhu\{(.*?)\}\{.*?\}", r"〔译注：\1〕", t, flags=re.S)
    t = re.sub(r"\\(label|ref|eqref|cite|index|phantomsection)\{[^}]*\}", "", t)
    t = t.replace("\\\\", " ").replace("\\,", " ").replace("\\;", " ")
    t = re.sub(r"\\(textbf|textit|emph|text|mathrm|operatorname|underline)\{([^{}]*)\}", r"\2", t)
    t = re.sub(r"[ \t]+", " ", t)
    return t.strip()


def paragraphs(fp: Path):
    src = fp.read_text(encoding="utf-8")
    # 以页锚驱动切分：先把 \srcpage{n} 换成哨兵
    parts = PAGE.split(src)
    # parts = [pre, n1, seg1, n2, seg2, ...]
    segs = []
    if parts[0].strip():
        segs.append((None, parts[0]))
    for i in range(1, len(parts), 2):
        segs.append((int(parts[i]), parts[i + 1]))

    out = []
    for page, seg in segs:
        for chunk in re.split(r"\n\s*\n", seg):
            chunk = chunk.strip()
            if not chunk:
                continue
            if page is None:      # 节标题等页锚之前的段落，不计入语料
                continue
            if HEAD_SKIP.match(chunk) and "\\begin{" not in chunk:
                continue
            env = ENV.search(chunk)
            t = strip_tex(chunk)
            if len(ZH.findall(t)) < 8:
                continue
            out.append((page, t, env.group(1) if env else "text"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()

    have = set()
    total = 0
    if CORPUS.exists():
        with io.open(CORPUS, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                total += 1
                d = json.loads(line)
                have.add(d["para_id"])
    print(f"existing corpus: {total} rows")

    rows = []
    files = sorted((ROOT / "源码/sections").glob("*.tex"))
    for fp in files:
        if fp.name.startswith(("s00", "s99")):
            continue
        rel = PKG + "/源码/sections/" + fp.name
        idx = 0
        for page, text, env in paragraphs(fp):
            idx += 1
            pid = hashlib.sha1(text.encode("utf-8")).hexdigest()[:16]
            if pid in have:
                continue
            rows.append({
                "pkg": PKG,
                "file": rel,
                "para": idx,
                "para_id": pid,
                "page_orig": page,
                "env": env,
                "tier": "B",
                "text": text,
                "zh_chars": len(ZH.findall(text)),
                "seg": "srcpage",
            })

    by_file = {}
    for r in rows:
        by_file[r["file"]] = by_file.get(r["file"], 0) + 1
    for k in sorted(by_file):
        print(f"  {k}: {by_file[k]}")
    print(f"new rows: {len(rows)} | zh_chars={sum(r['zh_chars'] for r in rows)} | 无页码={sum(1 for r in rows if r['page_orig'] is None)}")

    if args.write and rows:
        with io.open(CORPUS, "a", encoding="utf-8", newline="\n") as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
        print(f"appended {len(rows)} rows -> {CORPUS}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

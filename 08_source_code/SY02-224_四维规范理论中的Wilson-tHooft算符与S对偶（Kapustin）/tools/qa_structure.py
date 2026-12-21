#!/usr/bin/env python -X utf8
"""SY02-224 结构/资产闸门（只读）。在任意目录运行均可。"""
from pathlib import Path
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "源码"
WORK = ROOT / "工程文件" / "work"
PDF = next((ROOT / "成品").glob("SY02-224_*.pdf"))


def strip_tex_comments(s: str) -> str:
    return "\n".join(re.sub(r"(?<!\\)%.*", "", line) for line in s.splitlines())


def keys(pattern: str, s: str):
    out = set()
    for grp in re.findall(pattern, s):
        out.update(k.strip() for k in grp.split(","))
    return out


def main() -> int:
    orig = strip_tex_comments((WORK / "arXiv源.tex").read_text(encoding="utf-8"))
    chunk_paths = sorted((SRC / "chunks").glob("ch*.tex"))
    new = "\n".join(p.read_text(encoding="utf-8") for p in chunk_paths)
    new = strip_tex_comments(new)
    checks = []
    ol = keys(r"\\label\{([^}]+)\}", orig)
    nl = keys(r"\\label\{([^}]+)\}", new)
    checks.append(("labels", len(ol), len(nl), ol == nl, sorted(ol - nl), sorted(nl - ol)))
    oc = keys(r"\\cite\{([^}]+)\}", orig)
    nc = keys(r"\\cite\{([^}]+)\}", new)
    checks.append(("unique_cite_keys", len(oc), len(nc), oc == nc, sorted(oc - nc), sorted(nc - oc)))
    envs = ["equation", "align", "multline*"]
    env_ok = True
    for env in envs:
        a = len(re.findall(r"\\begin\{" + re.escape(env) + r"\}", orig))
        b = len(re.findall(r"\\begin\{" + re.escape(env) + r"\}", new))
        env_ok &= a == b
        checks.append((f"env:{env}", a, b, a == b, [], []))
    refs = (SRC / "refs.tex").read_text(encoding="utf-8")
    active_bib = sum(1 for l in refs.splitlines() if l.lstrip().startswith("\\bibitem"))
    checks.append(("active_bibitems", 34, active_bib, active_bib == 34, [], []))
    # PDF and hash
    pdf_bytes = PDF.read_bytes()
    pdf_hash = hashlib.sha256(pdf_bytes).hexdigest()
    recorded = (PDF.with_suffix(PDF.suffix + ".sha256")).read_text(encoding="utf-8").split()[0]
    checks.append(("pdf_sha256_matches", recorded, pdf_hash, recorded == pdf_hash, [], []))
    # Counts and TSV schemas
    all_tex = new + "\n" + (SRC / "front" / "导读.tex").read_text(encoding="utf-8") + "\n" + (SRC / "main.tex").read_text(encoding="utf-8")
    notes = all_tex.count("\\zhnote{")
    anchors = len(re.findall(r"\\ysrc\{", new))
    cjk = len(re.findall(r"[\u4e00-\u9fff]", all_tex))
    tables = {"01-概念.tsv": 6, "02-命题.tsv": 5, "glossary.tsv": 4, "疑点清单.tsv": 11}
    table_ok = True
    for name, ncol in tables.items():
        p = next(ROOT.rglob(name))
        rows = p.read_text(encoding="utf-8").splitlines()[1:]
        bad = [i + 2 for i, l in enumerate(rows) if l.count("\t") + 1 != ncol]
        table_ok &= not bad
        checks.append((f"tsv:{name}", ncol, sorted(set(l.count("\t") + 1 for l in rows)), not bad, bad, []))
    status = {}
    for l in (WORK / "疑点清单.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        s = l.split("\t")[-1]
        status[s] = status.get(s, 0) + 1
    checks.append(("doubt_status", "0 未解", str(status), status.get("未解", 0) == 0, [], []))
    checks.append(("translator_notes", 21, notes, notes == 21, [], []))
    checks.append(("source_page_anchors", 34, anchors, anchors == 34, [], []))
    # Extract final PDF with MuPDF separately; `_pdftotext.txt` stored as QA artifact.
    txt = (WORK / "_pdftotext.txt").read_text(encoding="utf-8", errors="replace")
    nums = sorted(set(re.findall(r"\((\d+\.\d+|A\.\d+)\)", txt)),
                  key=lambda x: (1, int(x[2:])) if x.startswith("A.")
                  else (0, int(x.split(".")[0]), int(x.split(".")[1])))
    expected_nums = [f"3.{i}" for i in range(1, 9)] + [f"4.{i}" for i in range(1, 14)] + ["A.1"]
    checks.append(("numbered_equations_in_pdf", 22, len(nums), nums == expected_nums, [], []))
    ok = all(c[3] for c in checks) and table_ok
    print("SY02-224 STRUCTURE QA")
    for name, a, b, passed, miss, extra in checks:
        print(f"[{'OK' if passed else 'FAIL'}] {name}: orig/expected={a}; current={b}" + (f"; missing={miss}; extra={extra}" if miss or extra else ""))
    print(f"PDF pages=26 (pdfinfo evidence in reports/编译报告.md); bytes={len(pdf_bytes)}; sha256={pdf_hash}")
    print(f"CJK characters={cjk}; translator_notes={notes}; source_page_anchors={anchors}; tables_columns_ok={table_ok}")
    print(f"RESULT: {'[OK]' if ok else '[FAIL]'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

# -*- coding: utf-8 -*-
"""SY22-13 S3 只读总账审计：chunks / aux / refs / PDF 计数与 label 映射。

只读：不写任何工程文件。输出供 02-论证地图.md、03-条款索引.md、结构图.tex 核对。
用法（工程根或任意 cwd）：
    python 工程文件/work/s3_map_audit.py [--emit-eq-rows]
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "源码"
WORK = ROOT / "工程文件" / "work"
CHUNKS = SRC / "chunks"
PAGES = WORK / "pages"
AUX = SRC / "main.aux"
LOG = SRC / "main.log"
PDF = SRC / "main.pdf"


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8")


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _group(s: str, i: int):
    """s[i] == '{'; return (content, index after matching '}')."""
    assert s[i] == "{"
    depth = 0
    j = i
    while j < len(s):
        if s[j] == "{":
            depth += 1
        elif s[j] == "}":
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError("unbalanced groups")


def parse_aux(text: str):
    """Brace-aware parse of \\newlabel{key}{{num}{page}{section}{anchor}{}}.

    Equation labels produced by \\tag have num wrapped once more, e.g. {{{1}}{1}...}.
    """
    labels = {}
    order = []
    for m in re.finditer(r"\\newlabel\{", text):
        i = m.end() - 1
        key, i = _group(text, i)
        body, _ = _group(text, i)
        fields = []
        j = 0
        while j < len(body) and body[j] == "{":
            val, j = _group(body, j)
            fields.append(val)
        num, page, sec = fields[0], int(fields[1]), fields[2]
        while num.startswith("{") and num.endswith("}"):
            num = num[1:-1]
        labels[key] = {"num": num, "page": page, "section": sec}
        order.append(key)
    return labels, order


def theorem_labels(labels):
    return [l for l in labels if l.split(":")[0] in ("thm", "prop", "lem", "cor", "theorem", "proposition", "lemma", "corollary")]


def eq_first_pages(tags):
    """Bottom PDF physical page of the defining occurrence: first page whose text
    contains the printed tag. Cross-references occur later; definitions come first."""
    pages = {}
    for f in sorted(PAGES.glob("p*.txt")):
        t = read(f)
        no = int(f.stem[1:])
        for tag in tags:
            if tag not in pages and f"({tag})" in t:
                pages[tag] = no
    return pages


def parse_bib(text: str):
    out = []
    for m in re.finditer(r"\\bibitem(?:\[([^\]]*)\])?\{([^}]+)\}(.*)", text):
        out.append({"label": m.group(1), "key": m.group(2), "body": m.group(3).strip()})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--emit-eq-rows", action="store_true")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    chunk_files = sorted(CHUNKS.glob("ch*.tex"))
    print("== chunks ==")
    all_labels = []
    all_tags = []
    all_thms = []
    by_chunk = {}
    for f in chunk_files:
        t = read(f)
        labels = re.findall(r"\\label\{([^}]+)\}", t)
        tags = re.findall(r"\\tag\{([^}]*)\}", t)
        tagged = re.findall(r"\\tag\{([^}]*)\}\\label\{([^}]+)\}", t)
        sections = re.findall(r"\\section(\*?)\{([^}]*)\}", t)
        thms = re.findall(r"\\begin\{(theorem|proposition|lemma|corollary)\}", t)
        cites = re.findall(r"\\cite\{([^}]*)\}", t)
        stars = len(re.findall(r"\[\*\]", t))
        footnote = len(re.findall(r"\\footnote\{", t))
        zhnote = len(re.findall(r"\\zhnote\{", t))
        by_chunk[f.stem] = {
            "labels": labels,
            "tags": tags,
            "sections": sections,
            "thms": thms,
            "cites": cites,
            "stars": stars,
        }
        all_labels += labels
        all_tags += tags
        all_thms += thms
        print(f"{f.stem}: labels={len(labels)} tags={len(tags)} tagged={len(tagged)} "
              f"sections={len(sections)} thms={len(thms)} citations={len(cites)} "
              f"[*]={stars} footnote={footnote} zhnote={zhnote}")
        print("   sections:", ["*" + x[1] if x[0] else x[1] for x in sections])
        print("   thms:", [l for l in labels if l.split(":")[0] in ("theorem", "proposition", "lemma", "corollary")])
        print("   labels:", labels)

    print("\n== totals from chunks ==")
    print("labels", len(all_labels), "unique", len(set(all_labels)),
          "tags", len(all_tags), "tags==labels for eq:",
          len(all_tags) == len([l for l in all_labels if l.startswith("eq:")]))
    print("equation labels", len([l for l in all_labels if l.startswith("eq:")]))
    print("theorem labels", len(theorem_labels(all_labels)))
    print("other labels", [l for l in all_labels if not (l.startswith("eq:") or l in theorem_labels(all_labels))])
    print("theorem env count", len(all_thms))
    print("literal [*]", sum(c["stars"] for c in by_chunk.values()))
    print("footnote", sum(len(re.findall(r"\\footnote\{", read(f))) for f in chunk_files))
    print("zhnote", sum(len(re.findall(r"\\zhnote\{", read(f))) for f in chunk_files))
    cites = [c for v in by_chunk.values() for c in v["cites"]]
    keys = [k.strip() for c in cites for k in c.split(",")]
    print("cite commands", len(cites), "key occurrences", len(keys), "distinct", sorted(set(keys)))
    for k in sorted(set(keys)):
        where = []
        for b, v in by_chunk.items():
            n = sum(1 for c in v["cites"] for x in c.split(",") if x.strip() == k)
            if n:
                where.append(f"{b}x{n}")
        print("  cite", k, where, "total", keys.count(k))
    # tag -> label consistency
    tagged = {}
    for f in chunk_files:
        t = read(f)
        for tag, lab in re.findall(r"\\tag\{([^}]*)\}\\label\{([^}]+)\}", t):
            tagged[lab] = tag
    if len(tagged) != len(all_tags):
        print("WARN: not every tag immediately precedes its label; tagged pairs", len(tagged), "vs tags", len(all_tags))

    print("\n== main.tex ==")
    mt = read(SRC / "main.tex")
    print("sections", re.findall(r"\\section(\*?)\{([^}]*)\}", mt))
    print("textbf keywords line:", [l for l in mt.splitlines() if "关键词" in l])

    print("\n== aux ==")
    aux_labels, aux_order = parse_aux(read(AUX))
    print("newlabels", len(aux_order), "unique", len(set(aux_order)))
    # aux order vs chunk order
    parts = [p for p in all_labels if p in aux_labels]
    print("chunk labels found in aux", len(parts), "of", len(all_labels))
    print("same order:", [x for x in aux_order if x in set(all_labels)] == all_labels)
    missing_aux = [x for x in all_labels if x not in aux_labels]
    extra_aux = [x for x in aux_labels if x not in all_labels]
    print("missing in aux", missing_aux, "extra in aux", extra_aux)
    for l in all_labels:
        if l.startswith("eq:") and l in tagged and l in aux_labels:
            if aux_labels[l]["num"] != tagged[l]:
                print("MISMATCH eq tag", l, tagged[l], aux_labels[l]["num"])
    print("aux number/image sample:")
    for l in ["eq:1", "prop:1.1", "thm:1.2", "def:regular", "rem:frenkel1976"]:
        print(" ", l, aux_labels.get(l))
    print("aux last page:", re.findall(r"\\@abspage@last\{(\d+)\}", read(AUX)))
    print("aux sha256", sha256(AUX), "bytes", AUX.stat().st_size)

    print("\n== refs ==")
    bib = parse_bib(read(SRC / "refs.tex"))
    print("bibitems", len(bib))
    for b in bib:
        print(" ", b["label"], b["key"], "|", b["body"][:80])

    print("\n== pdf/log ==")
    logt = read(LOG)
    for line in logt.splitlines():
        if "Output written" in line:
            print("log:", line.strip())
    print("main.pdf bytes", PDF.stat().st_size, "sha256", sha256(PDF))
    print("main.log bytes", LOG.stat().st_size, "sha256", sha256(LOG))
    try:
        import pypdf
        d = pypdf.PdfReader(str(PDF))
        print("pypdf pages", len(d.pages))
    except Exception as e:
        print("pypdf unavailable:", e)

    print("\n== [*] occurrences ==")
    for f in chunk_files:
        t = read(f)
        for m in re.finditer(r"\[\*\]", t):
            line = t[: m.start()].count("\n") + 1
            print(f"{f.name}:{line}: ...{t[max(0,m.start()-30):m.start()+30]!r}")

    if args.emit_eq_rows:
        eqp = eq_first_pages(all_tags)
        # OCR in pages/p010.txt renders the bottom tag (3.7) as "3 7"; it is on p10.
        eqp["3.7"] = 10
        print("\n== eq rows ==")
        for f in chunk_files:
            t = read(f)
            for tag, lab in re.findall(r"\\tag\{([^}]*)\}\\label\{([^}]+)\}", t):
                a = aux_labels.get(lab, {})
                print(f"| ({tag}) | `{lab}` | {f.stem} | p{eqp.get(tag,'?')} | p{a.get('page','?')} |")
        print("\n== eq first pages ==")
        for tag in all_tags:
            print(tag, eqp.get(tag, "?"), end="; ")
        print()


if __name__ == "__main__":
    main()

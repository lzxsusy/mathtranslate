#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Structural checks shared by qa.py (Markdown source) and assemble.py (PDF TOC).

The v1.0 structure contract verified here:
  * appendix headings are continuous A-F in order (06 carries A-C, 07 carries D-F);
  * appendix D subsections are D.1-D.10 in order, with D.7.1/D.7.2 as H4 headings
    under D.7 (so the source labels agree with LaTeX auto-numbering);
  * chapter-end headings are H2 in the source: chapters 01-06 use
    "本章小结与易错点" / "本章关键断言核对表"; 07 (the appendix chapter) may use
    either the legacy "本章…" form or "附录 D–F 小结与易错点" /
    "附录 D–F 关键断言核对表" (so it does not call itself a chapter); in 06 the
    checklist sits after the summary and before appendix A (so the PDF numbers
    it 11.9, not C.5);
  * F.3 contains no unfilled placeholder (待回填 / 待 lead / 待第二轮复验 ...);
  * the PDF TOC (main.toc) carries sections 0-11 + A-F, D.1-D.10, numbers the 06
    checklist 11.9 and 07's end headings F.6/F.7, and contains no C.5; source
    and TOC labels/titles agree.

The module only reports; it never rewrites chapters or cross references.
"""
from __future__ import annotations

import re
from typing import Dict, Iterator, List, Optional, Tuple

ORDER = [
    "00_front.md",
    "01_start_duality.md",
    "02_hitchin_mirror.md",
    "03_branes.md",
    "04_physics_to_glc.md",
    "05_quantum_6d_status.md",
    "06_ramification_appendices.md",
    "07_appendix_lit_figs.md",
]

APPENDIX_LETTERS = list("ABCDEF")
D_EXPECTED = list(range(1, 11))
D_SUB_EXPECTED = [(7, 1), (7, 2)]
TARGET_CHECKLIST_06 = "11.9"
CH06 = "06_ramification_appendices.md"
CH07 = "07_appendix_lit_figs.md"

# Placeholder / unfilled-review markers that must not survive in F.3.
# (Broader than qa.py's inline TODO regex on purpose: it also catches
# "待第二轮复验" / "留待发布编辑更新" style pendings.)
F3_PLACEHOLDER_RE = re.compile(
    r"待\s*回填"
    r"|待\s*lead"
    r"|待\s*补"
    r"|待\s*核"
    r"|待\s*提供"
    r"|待\s*更新"
    r"|待\s*复验"
    r"|待[^\n|；。]{0,12}(?:复验|回填|更新|提供|确认)"
    r"|留待[^\n|；。]{0,12}(?:复验|回填|更新|发布编辑)"
    r"|TODO|TBD"
)

# \contentsline {subsection}{\numberline {11.9}本章关键断言核对表}{169}{subsection.11.9}%
TOC_LINE_RE = re.compile(
    r"^\\contentsline \{(section|subsection|subsubsection)\}"
    r"\{\\numberline \{([^{}]+)\}(.*)\}\{(\d+)\}\{([^{}]+)\}%?\s*$"
)


# ---------------------------------------------------------------------------
# Markdown source helpers
# ---------------------------------------------------------------------------

def iter_headings(text: str) -> Iterator[Tuple[int, int, str]]:
    """Yield (lineno, level, title) for ATX headings outside fenced code blocks."""
    in_fence = False
    for lineno, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*$", line)
        if m:
            yield lineno, len(m.group(1)), m.group(2)


# End-of-chapter headings.  01-06 use "本章…"; 07 (the appendix chapter) may
# also use "附录 D–F 小结与易错点" / "附录 D–F 关键断言核对表" so that it does
# not call itself a chapter.  Accept the common range separators (en/em dash,
# hyphen, tilde, 至, full-width variants).
_APPENDIX_RANGE = r"附录\s*[A-F](?:\s*(?:--|[-–—~～－〜]|至)\s*[A-F])?"
_END_SUFFIX = (("summary", "小结与易错点"), ("checklist", "关键断言核对表"))


def end_heading_kind(title: str, allow_appendix_range: bool = False) -> Optional[str]:
    """Classify a chapter/appendix end heading.

    Returns ``"summary"`` for 小结与易错点, ``"checklist"`` for 关键断言核对表,
    else ``None``.  ``本章…`` is always accepted; ``附录 D–F …`` is accepted only
    when ``allow_appendix_range=True`` (used for 07).
    """
    for kind, suffix in _END_SUFFIX:
        if re.match(r"^本章\s*(?:的)?" + suffix, title):
            return kind
        if allow_appendix_range and re.match(
            r"^" + _APPENDIX_RANGE + r"\s*(?:的)?" + suffix, title
        ):
            return kind
    return None


def _is_chapter_end(title: str) -> bool:
    """True for the strict 01-06 form (``本章…`` only)."""
    return end_heading_kind(title, allow_appendix_range=False) is not None


def _appendix_heading(title: str) -> Optional[str]:
    """Return the letter of a top-level appendix heading title, else None."""
    m = re.match(r"^附录\s*([A-F])(?=\s|$)", title)
    return m.group(1) if m else None


def _line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def simulate_06_checklist(text06: str) -> Optional[str]:
    """Simulate the LaTeX/PDF number of the 06 checklist from the source headings.

    assemble.py demotes ``## 本章小结与易错点`` / ``## 本章关键断言核对表`` to H3
    before pandoc (so they become subsections), and each appendix ``## 附录 X``
    resets the subsection counter.  Every H3 in 06 likewise becomes a subsection.
    The simulation therefore tells us the number the source *should* produce:
    ``C.5`` while the checklist sits after appendix C, ``11.9`` once it is moved
    between 11.7 and appendix A.
    """
    section: Optional[str] = None
    sub = 0
    label: Optional[str] = None
    for _lineno, level, title in iter_headings(text06):
        m = re.match(r"^§\s*(\d+)(?=\s|$)", title)
        if level == 2 and m:
            section, sub = m.group(1), 0
            continue
        letter = _appendix_heading(title)
        if (
            level == 2
            and letter
            and end_heading_kind(title, allow_appendix_range=True) is None
        ):
            section, sub = letter, 0
            continue
        kind = end_heading_kind(title, allow_appendix_range=False)
        if kind and level in (2, 3):
            if section is not None:
                sub += 1
                if kind == "checklist":
                    label = f"{section}.{sub}"
            continue
        if level == 3:
            if section is not None:
                sub += 1
                if "关键断言核对表" in title:
                    label = f"{section}.{sub}"
            continue
    return label


# ---------------------------------------------------------------------------
# Source structure check
# ---------------------------------------------------------------------------

def source_structure(chapters: Dict[str, str]) -> dict:
    """Check the Markdown source structure.  ``chapters`` maps filename -> text."""
    issues: List[str] = []
    warnings: List[str] = []
    info: dict = {}

    # --- appendix headings A-F -------------------------------------------------
    appendix: List[Tuple[str, str, int, str]] = []
    for fn, text in chapters.items():
        for lineno, level, title in iter_headings(text):
            letter = _appendix_heading(title)
            if (
                level == 2
                and letter
                and end_heading_kind(title, allow_appendix_range=True) is None
            ):
                appendix.append((letter, fn, lineno, title))
                if "\u3000" in title:
                    warnings.append(
                        f"APPENDIX HEADING fullwidth space: {fn}:{lineno} '{title[:40]}'"
                    )
    letters = [a[0] for a in appendix]
    info["appendices"] = appendix
    if letters != APPENDIX_LETTERS:
        missing = [c for c in APPENDIX_LETTERS if c not in letters]
        dup = sorted({c for c in letters if letters.count(c) > 1})
        extra = [c for c in letters if c not in APPENDIX_LETTERS]
        detail = []
        if missing:
            detail.append("missing " + ",".join(missing))
        if dup:
            detail.append("duplicate " + ",".join(dup))
        if extra:
            detail.append("unexpected " + ",".join(extra))
        issues.append(
            "APPENDIX HEADINGS: expected A,B,C,D,E,F in order; got "
            + ",".join(letters)
            + (" (" + "; ".join(detail) + ")" if detail else "")
        )

    # --- appendix D subsections ------------------------------------------------
    d_main: List[Tuple[int, str, int, str]] = []
    d_sub: List[Tuple[int, int, str, int]] = []
    d_bad: List[str] = []
    for fn, text in chapters.items():
        for lineno, level, title in iter_headings(text):
            m = re.match(r"^D\.(\d+)(?:\.(\d+))?(?=\s|$)", title)
            if not m:
                continue
            major = int(m.group(1))
            minor = m.group(2)
            if minor is None:
                if level == 3:
                    d_main.append((major, fn, lineno, title))
                else:
                    d_bad.append(
                        f"{fn}:{lineno} H{level} '{title[:36]}' (need '### D.{major} ...')"
                    )
            else:
                if level == 4:
                    d_sub.append((major, int(minor), fn, lineno))
                else:
                    d_bad.append(
                        f"{fn}:{lineno} H{level} '{title[:36]}' "
                        f"(need '#### D.{major}.{minor} ...')"
                    )
    d_numbers = [n for n, _fn, _ln, _t in d_main]
    info["d_numbers"] = d_numbers
    info["d_sub"] = [(a, b) for a, b, _fn, _ln in d_sub]
    info["d_titles"] = {
        n: re.sub(r"^D\.\d+\s*", "", t).strip() for n, _fn, _ln, t in d_main
    }
    if d_numbers != D_EXPECTED:
        issues.append(
            "D SUBSECTIONS: expected D.1-D.10 in order; got "
            + ",".join(f"D.{n}" for n in d_numbers)
        )
    sub_pairs = [(a, b) for a, b, _fn, _ln in d_sub]
    if sub_pairs != D_SUB_EXPECTED:
        issues.append(
            "D.7 SUBHEADINGS: expected #### D.7.1 and #### D.7.2 under D.7; got "
            + (",".join(f"D.{a}.{b}" for a, b in sub_pairs) or "(none)")
        )
    d7_ln = next((ln for n, fn, ln, _t in d_main if n == 7 and fn == CH07), None)
    d8_ln = next((ln for n, fn, ln, _t in d_main if n == 8 and fn == CH07), None)
    if d7_ln is not None and d8_ln is not None:
        for a, b, fn, ln in d_sub:
            if not (fn == CH07 and d7_ln < ln < d8_ln):
                issues.append(
                    f"D.7.{b} POSITION: {fn}:{ln} is not between D.7 and D.8 of 07"
                )
    for bad in d_bad:
        issues.append("D HEADING LEVEL: " + bad)

    # --- chapter-end headings -------------------------------------------------
    # 01-06 must use the "本章…" form; 07 (the appendix chapter) may use either
    # "本章…" (legacy) or "附录 D–F 小结与易错点" / "附录 D–F 关键断言核对表".
    chk06_pos = None
    end_headings = {}
    for fn in ORDER[1:]:
        if fn not in chapters:
            continue
        heads = list(iter_headings(chapters[fn]))
        allow_app = fn == CH07
        end_headings[fn] = [
            (kind, lv, t, ln)
            for ln, lv, t in heads
            for kind in (end_heading_kind(t, allow_app),)
            if kind
        ]
        for kind, label in (
            ("summary", "本章小结与易错点"),
            ("checklist", "本章关键断言核对表"),
        ):
            h2 = [
                (ln, t)
                for ln, lv, t in heads
                if lv == 2 and end_heading_kind(t, allow_app) == kind
            ]
            h3 = [
                (ln, t)
                for ln, lv, t in heads
                if lv == 3 and end_heading_kind(t, allow_app) == kind
            ]
            if not h2:
                if h3:
                    issues.append(
                        f"CHAPTER-END LEVEL: {fn}:{h3[0][0]} '{label}' is ###; must be ##"
                    )
                else:
                    alt = ""
                    if allow_app:
                        alt = f" (or '## 附录 D–F {label[2:]}')"
                    issues.append(f"CHAPTER-END MISSING: {fn} lacks '## {label}'{alt}")
    info["end_headings"] = end_headings

    # --- 06 checklist position + simulated number ------------------------------
    if CH06 in chapters:
        text06 = chapters[CH06]
        m_sum = re.search(r"^##\s+本章小结与易错点\s*$", text06, re.M)
        m_chk = re.search(r"^##\s+本章关键断言核对表\s*$", text06, re.M)
        m_a = re.search(r"^##\s+附录\s*A(?=\s|$)", text06, re.M)
        if m_chk and m_a and m_chk.start() > m_a.start():
            chk06_pos = "after_appendix_A"
            issues.append(
                "06 CHECKLIST POSITION: '## 本章关键断言核对表' (line "
                f"{_line_of(text06, m_chk.start())}) comes after '## 附录 A' "
                f"(line {_line_of(text06, m_a.start())}); PDF would number it C.x, not 11.9"
            )
        elif m_chk:
            chk06_pos = "before_appendix_A"
        if m_sum and m_chk and m_chk.start() < m_sum.start():
            issues.append("06 CHECKLIST POSITION: checklist precedes 本章小结与易错点")
        # any checklist heading after appendix A (regardless of heading level)
        for ln, lv, title in iter_headings(text06):
            if "本章关键断言核对表" in title and m_a and ln > _line_of(text06, m_a.start()):
                # already covered by position/level checks; avoid duplicate noise
                pass
        sim = simulate_06_checklist(text06)
        info["checklist_06_label"] = sim
        info["checklist_06_position"] = chk06_pos
        if sim != TARGET_CHECKLIST_06:
            issues.append(
                f"06 CHECKLIST NUMBER: source heading simulation gives {sim or '(none)'}; "
                f"expected {TARGET_CHECKLIST_06}"
            )
    else:
        issues.append("MISSING SOURCE: " + CH06)

    # --- F.3 placeholder detection ---------------------------------------------
    if CH07 in chapters:
        text07 = chapters[CH07]
        m_f3 = re.search(r"^###\s+F\.3(?=\s|$).*?$", text07, re.M)
        if not m_f3:
            issues.append("F.3 MISSING: no '### F.3 ...' heading in 07")
            info["f3_placeholders"] = []
        else:
            rest = text07[m_f3.end():]
            nxt = re.search(r"^#{2,3}\s+", rest, re.M)
            sec = rest[: nxt.start()] if nxt else rest
            placeholders: List[str] = []
            for line in sec.splitlines():
                if F3_PLACEHOLDER_RE.search(line):
                    placeholders.append(line.strip()[:180])
            info["f3_placeholders"] = placeholders
            for p in placeholders:
                issues.append("F.3 PLACEHOLDER: " + p)
    else:
        issues.append("MISSING SOURCE: " + CH07)

    return {"issues": issues, "warnings": warnings, "info": info}


# ---------------------------------------------------------------------------
# PDF TOC helpers
# ---------------------------------------------------------------------------

def parse_toc(toc_text: str) -> List[dict]:
    """Parse \\contentsline rows from a LaTeX .toc file."""
    rows: List[dict] = []
    for line in toc_text.splitlines():
        m = TOC_LINE_RE.match(line)
        if not m:
            continue
        rows.append(
            {
                "kind": m.group(1),
                "label": m.group(2),
                "title": m.group(3),
                "page": int(m.group(4)),
                "anchor": m.group(5),
            }
        )
    return rows


def toc_structure(toc_text: str, source_res: Optional[dict] = None) -> dict:
    """Check the PDF TOC (main.toc) and, optionally, source/TOC consistency."""
    issues: List[str] = []
    warnings: List[str] = []
    info: dict = {}
    rows = parse_toc(toc_text)
    if not rows:
        issues.append("TOC UNPARSABLE: no \\contentsline entries in main.toc")
        return {"issues": issues, "warnings": warnings, "info": info, "rows": rows}

    labels = [r["label"] for r in rows]
    by_label: Dict[str, dict] = {}
    for r in rows:
        by_label.setdefault(r["label"], r)
    dups = sorted({x for x in labels if labels.count(x) > 1})
    if dups:
        issues.append("TOC DUPLICATE LABELS: " + ",".join(dups))

    # sections must be exactly 0-11 + A-F: this also catches a mis-demoted 07
    # end heading that leaks out as a new section G/H after appendix F.
    secs_all = [r["label"] for r in rows if r["kind"] == "section"]
    expected_sections = [str(i) for i in range(0, 12)] + APPENDIX_LETTERS
    if secs_all != expected_sections:
        issues.append(
            "TOC SECTION STRUCTURE: expected sections 0-11 + A-F; got "
            + (",".join(secs_all) or "(none)")
        )

    # appendix sections A-F
    secs = [r["label"] for r in rows if r["kind"] == "section" and re.fullmatch(r"[A-F]", r["label"])]
    if secs != APPENDIX_LETTERS:
        issues.append(
            "TOC APPENDIX SECTIONS: expected A-F in order; got " + ",".join(secs)
        )

    # D.1-D.10
    d_order = [r["label"] for r in rows if re.fullmatch(r"D\.\d+", r["label"])]
    expected_d = [f"D.{i}" for i in range(1, 11)]
    info["d_numbers"] = [int(x.split(".")[1]) for x in d_order]
    info["d_sub"] = [r["label"] for r in rows if re.fullmatch(r"D\.\d+\.\d+", r["label"])]
    info["d_titles"] = {
        int(r["label"].split(".")[1]): r["title"]
        for r in rows
        if re.fullmatch(r"D\.\d+", r["label"])
    }
    if d_order != expected_d:
        missing = [x for x in expected_d if x not in d_order]
        extra = [x for x in d_order if x not in expected_d]
        detail = []
        if missing:
            detail.append("missing " + ",".join(missing))
        if extra:
            detail.append("unexpected " + ",".join(extra))
        issues.append(
            "TOC D SUBSECTIONS: expected D.1-D.10 in order; got "
            + ",".join(d_order)
            + (" (" + "; ".join(detail) + ")" if detail else "")
        )

    # 11.8 summary / 11.9 checklist
    r118 = by_label.get("11.8")
    r119 = by_label.get("11.9")
    if r118 is None:
        issues.append("TOC 11.8 MISSING: 06 本章小结与易错点 is not numbered 11.8")
    elif "本章小结" not in r118["title"]:
        issues.append(
            f"TOC 11.8 TITLE: expected 本章小结与易错点, got '{r118['title'][:40]}'"
        )
    if r119 is None:
        issues.append("TOC 11.9 MISSING: 06 checklist is not numbered 11.9")
    elif "本章关键断言核对表" not in r119["title"]:
        issues.append(
            f"TOC 11.9 TITLE: expected 本章关键断言核对表, got '{r119['title'][:40]}'"
        )

    # 07 end headings must be subsections F.6/F.7 (either "附录 D–F …" or the
    # legacy "本章…" wording); if they leak out as sections they become G/H.
    r_f6 = by_label.get("F.6")
    r_f7 = by_label.get("F.7")
    if r_f6 is None or "小结" not in r_f6["title"]:
        issues.append(
            "TOC F.6 MISSING/UNEXPECTED: 07 end summary should be F.6 "
            "(附录 D–F 小结与易错点 / 本章小结与易错点)"
        )
    if r_f7 is None or "核对表" not in r_f7["title"]:
        issues.append(
            "TOC F.7 MISSING/UNEXPECTED: 07 end checklist should be F.7 "
            "(附录 D–F 关键断言核对表 / 本章关键断言核对表)"
        )
    info["end_headings"] = {
        "F.6": r_f6["title"] if r_f6 else None,
        "F.7": r_f7["title"] if r_f7 else None,
    }

    # C.5 must be gone
    c5 = [
        lab
        for lab in labels
        if lab == "C.5"
        or (lab.startswith("C.") and "本章关键断言核对表" in by_label[lab]["title"])
    ]
    if c5:
        issues.append(
            "TOC C.5 PRESENT: " + ",".join(c5) + " (06 checklist still falls after appendix C)"
        )

    chk_labels = [
        r["label"]
        for r in rows
        if "本章关键断言核对表" in r["title"]
        and (r["label"].startswith("11.") or r["label"].startswith("C."))
    ]
    info["checklist_06_toc"] = chk_labels[0] if chk_labels else None

    # source vs TOC consistency
    if source_res is not None:
        sinfo = source_res.get("info", {})
        src_d = sinfo.get("d_numbers", [])
        if src_d != info["d_numbers"]:
            issues.append(
                "SOURCE/TOC D MISMATCH: source "
                + ",".join(f"D.{n}" for n in src_d)
                + " vs TOC "
                + ",".join(d_order)
            )
        # verify the D.n titles line up as well (a shifted heading would keep
        # the count while changing which title sits under D.n)
        src_titles = sinfo.get("d_titles", {})
        toc_titles = info.get("d_titles", {})
        for n in sorted(set(src_titles) & set(toc_titles)):
            a = re.sub(r"\s+", "", src_titles[n])
            b = re.sub(r"\s+", "", toc_titles[n])
            if a != b:
                issues.append(
                    f"SOURCE/TOC D TITLE MISMATCH: D.{n}: source '{src_titles[n]}' "
                    f"vs TOC '{toc_titles[n]}'"
                )
        src_chk = sinfo.get("checklist_06_label")
        toc_chk = info["checklist_06_toc"]
        if src_chk is not None and toc_chk is not None and src_chk != toc_chk:
            issues.append(
                f"SOURCE/TOC CHECKLIST MISMATCH: source simulates {src_chk}, TOC has {toc_chk}"
            )
        info["source_d_numbers"] = src_d
        info["source_checklist_06"] = src_chk

    return {"issues": issues, "warnings": warnings, "info": info, "rows": rows}


if __name__ == "__main__":
    # Small self-test on the live project (read-only).
    import sys
    from pathlib import Path

    proj = Path(__file__).resolve().parent.parent
    ch = proj / "chapters"
    chapters = {
        fn: (ch / fn).read_text(encoding="utf-8")
        for fn in ORDER
        if (ch / fn).exists()
    }
    src = source_structure(chapters)
    print("== source structure ==")
    for i in src["issues"]:
        print("ISSUE:", i)
    for w in src["warnings"]:
        print("WARN:", w)
    for k, v in src["info"].items():
        print(f"  {k}: {v}")
    toc_path = proj / "工程文件" / "build" / "main.toc"
    if toc_path.exists():
        print("== toc structure ==")
        print("(build/main.toc is from the last build; run assemble.py to refresh it)")
        toc = toc_structure(toc_path.read_text(encoding="utf-8", errors="replace"), src)
        for i in toc["issues"]:
            print("ISSUE:", i)
        for w in toc["warnings"]:
            print("WARN:", w)
        for k, v in toc["info"].items():
            print(f"  {k}: {v}")
    sys.exit(1 if (src["issues"] or (toc_path.exists() and toc["issues"])) else 0)

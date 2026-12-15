#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Mechanical QA for PHYS-GLC-SURVEY (v1.0 toolchain).

What is checked (FAIL unless noted):
  * chapters present; inline placeholders 待回填 / 待 lead / 待补 / 待核 / TODO / TBD;
  * image embeds: 36 glp-01..glp-36 in the expected per-chapter counts, each
    resolved explicitly against the chapter target (chapters/../assets), the
    deliverable target (deliverables/../assets) and the encyclopedia copy
    (datasets/encyclopedia/pages/../assets);
  * E.2 index: exactly 36 ../assets/glp-NN.jpg entries, NN = 01..36, no dupes;
  * both asset trees hold glp-01..glp-39 (39 files each); glp-37..glp-39 are
    not referenced as files/embeds by the manuscript (prose mentions are fine);
  * citation closure: sources.tsv 35 rows + D.7.1 six in-repo supplementary
    abbreviations + D.7.2 three external supplementary abbreviations + the
    explicit math-side allowlist (CL23).  All nine supplementary abbreviations
    must be declared in D.7; UNKNOWN ABBREV must be empty;
  * structure (via verify_structure.py): appendix headings A-F continuous,
    D.1-D.10 + D.7.1/D.7.2, chapter-end headings H2, 06 checklist before
    appendix A and simulating 11.9, F.3 placeholder detection (reported as WARN:
    the final REVIEW_ROUND2 line is reserved for the release editor; pass
    --strict to treat warnings as failure);
  * $ parity per chapter and the 40-char overlap diagnostic against the two
    encyclopedia reference pages.

Exit code: 0 when no FAIL-level issue is found, 1 otherwise (--strict also
fails on WARN).  The script is read-only: it never edits chapters or build output.
"""
import json, re, sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_structure as vs

ROOT = Path(r"D:\数译发布\gitee_shuyi")
PROJ = ROOT / "papers" / "PHYS-GLC-SURVEY"
CH = PROJ / "chapters"
DEL = PROJ / "deliverables"
PAGES = ROOT / "datasets" / "encyclopedia" / "pages"
ASSETS = ROOT / "datasets" / "encyclopedia" / "assets"
CHAPTER_ASSETS = PROJ / "assets"

ORDER = vs.ORDER

# --- citation coverage: sources.tsv 35 + D.7.1 six + D.7.2 three + explicit extra
D71_SUPPLEMENTARY = ["GR25", "GW21b", "Zhu25", "W11", "W14", "MW13"]
D72_SUPPLEMENTARY = ["GT24", "AFO25", "BZN16"]
EXTRA_ALLOWED = {"CL23"}       # allowed math-side code, not listed in D.7.1/D.7.2
NON_SOURCE_PREFIXES = ("编者按", "附录")

# --- inline placeholders (task-7 D): 待回填 / 待 lead / 待补 / 待核 / TODO / TBD
TODO_RE = re.compile(r"待回填|待\s*lead|待补|待核|TODO|TBD")

# --- images
IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
GLP_RE = re.compile(r"^\.\./assets/(glp-(\d{2})\.jpg)$")
EXPECTED_EMBEDS = {
    "00_front.md": 1,
    "01_start_duality.md": 4,
    "02_hitchin_mirror.md": 14,
    "03_branes.md": 13,
    "04_physics_to_glc.md": 4,
    "05_quantum_6d_status.md": 0,
    "06_ramification_appendices.md": 0,
    "07_appendix_lit_figs.md": 0,
}
EXPECTED_GLP_BODY = {f"glp-{i:02d}.jpg" for i in range(1, 37)}
EXPECTED_GLP_ALL = [f"glp-{i:02d}.jpg" for i in range(1, 40)]


def zh_count(s):
    return len(re.findall(r"[\u4e00-\u9fff]", s))


def main():
    failures = []
    warnings = []

    def fail(msg):
        failures.append(msg)

    def warn(msg):
        warnings.append(msg)

    # ------------------------------------------------------------------ chapters
    chapters = {}
    alltext = ""
    print("== chapter stats ==")
    for fn in ORDER:
        p = CH / fn
        if not p.exists():
            print("MISSING", fn)
            fail(f"MISSING chapter: {fn}")
            continue
        s = p.read_text(encoding="utf-8")
        chapters[fn] = s
        alltext += s + "\n"
        n = zh_count(s)
        imgs = IMAGE_RE.findall(s)
        h2 = len(re.findall(r"^## ", s, flags=re.M))
        h3 = len(re.findall(r"^### ", s, flags=re.M))
        todo_lines = [
            (i, ln)
            for i, ln in enumerate(s.splitlines(), 1)
            if TODO_RE.search(ln)
        ]
        print(
            f"{fn:36s} {len(s):7d} chars  zh={n:6d}  imgs={len(imgs):2d}  "
            f"h2={h2:2d} h3={h3:3d}  todo={len(todo_lines)}"
        )
        for lineno, ln in todo_lines:
            fail(f"TODO marker: {fn}:{lineno}: {ln.strip()[:130]}")

    # -------------------------------------------------------------------- images
    print("\n== images ==")
    embeds = []  # (fn, path)
    for fn in ORDER:
        for m in IMAGE_RE.finditer(chapters.get(fn, "")):
            embeds.append((fn, m.group(1)))

    by_file = {}
    for fn, im in embeds:
        by_file.setdefault(fn, []).append(im)
    embedded_set = {im for _fn, im in embeds}
    embedded_names = set()
    for im in embedded_set:
        m = GLP_RE.match(im)
        if m:
            embedded_names.add(m.group(1))

    # 1) every embed must be a ../assets/glp-NN.jpg path
    for fn, im in embeds:
        if not GLP_RE.match(im):
            fail(f"NONSTANDARD IMG PATH: {fn}: {im}")
    # 2) no duplicate embeds
    for im, c in sorted(Counter(im for _fn, im in embeds).items()):
        if c > 1:
            fail(f"DUP IMAGE EMBED: {im} x{c}")
    # 3) expected glp-01..36 all embedded, nothing else embedded
    unused = sorted(EXPECTED_GLP_BODY - embedded_names)
    unexpected = sorted(embedded_names - EXPECTED_GLP_BODY)
    if unused:
        fail("UNUSED EXPECTED IMAGES: " + ", ".join(unused))
    if unexpected:
        fail("UNEXPECTED IMAGE EMBEDS: " + ", ".join(unexpected))
    # 4) per-chapter embed counts
    for fn, n in EXPECTED_EMBEDS.items():
        got = len(by_file.get(fn, []))
        if got != n:
            fail(f"IMAGE COUNT MISMATCH: {fn}: expected {n}, got {got}")
    print(
        "image embeds: %d (per chapter: %s; expected total 36)"
        % (
            len(embeds),
            " ".join(f"{fn[:2]}:{len(by_file.get(fn, []))}" for fn in ORDER),
        )
    )

    # 5) explicit resolution: chapter target vs deliverable target vs encyclopedia copy
    glp_embeds = sorted(im for im in embedded_set if GLP_RE.match(im))
    targets = [
        ("chapter target  (chapters/../assets)", CH),
        ("deliverable target (deliverables/../assets)", DEL),
        ("encyclopedia copy (pages/../assets)", PAGES),
    ]
    for label, base in targets:
        missing = []
        for im in glp_embeds:
            if not (base / im).exists():
                missing.append(f"{im} -> {(base / im)}")
        ok = len(glp_embeds) - len(missing)
        print(f"{label}: {ok}/{len(glp_embeds)} present")
        if missing:
            fail(f"IMAGE MISSING {label}: " + "; ".join(missing[:6]))

    # 6) E.2 index: 36 rows of ../assets/glp-NN.jpg, NN = 01..36 exactly once
    text07 = chapters.get("07_appendix_lit_figs.md", "")
    m_e2 = re.search(r"^###\s+E\.2(?=\s|$).*?(?=^###\s|\Z)", text07, re.M | re.S)
    if not m_e2:
        fail("E.2 SECTION MISSING in 07_appendix_lit_figs.md")
        e2_refs = []
    else:
        e2_refs = re.findall(r"\.\./assets/glp-(\d{2})\.jpg", m_e2.group(0))
        e2_expected = [f"{i:02d}" for i in range(1, 37)]
        e2_set = set(e2_refs)
        print(
            "E.2 index: %d entries, %d unique (expected 36: 01-36)"
            % (len(e2_refs), len(e2_set))
        )
        if len(e2_refs) != 36:
            fail(f"E.2 INDEX COUNT: expected 36, got {len(e2_refs)}")
        missing = [x for x in e2_expected if x not in e2_set]
        extra = sorted(x for x in e2_set if x not in e2_expected)
        if missing:
            fail("E.2 INDEX MISSING: " + ", ".join("glp-" + x for x in missing))
        if extra:
            fail("E.2 INDEX UNEXPECTED: " + ", ".join("glp-" + x for x in extra))
        dup = [x for x in e2_expected if e2_refs.count(x) > 1]
        if dup:
            fail("E.2 INDEX DUPLICATES: " + ", ".join("glp-" + x for x in dup))
        # the archive-only glp-37..39 must not enter the 36-row E.2 index at all
        stray = sorted(set(re.findall(r"glp-(?:37|38|39)", m_e2.group(0))))
        if stray:
            fail("E.2 INDEX REFERENCES glp-37..39: " + ", ".join(stray))

    # 7) both asset trees hold glp-01..glp-39 (39 glp-*.jpg each)
    for label, d in (
        ("project assets   (papers/PHYS-GLC-SURVEY/assets)", CHAPTER_ASSETS),
        ("encyclopedia assets (datasets/encyclopedia/assets)", ASSETS),
    ):
        names = sorted(p.name for p in d.glob("glp-*.jpg")) if d.exists() else []
        total_files = len(list(d.glob("*"))) if d.exists() else 0
        print(f"{label}: glp-*.jpg={len(names)}, files={total_files}")
        if len(names) != 39:
            fail(f"ASSET COUNT: {label}: expected 39 glp-*.jpg, got {len(names)}")
        missing = [n for n in EXPECTED_GLP_ALL if n not in names]
        extra = [n for n in names if n not in EXPECTED_GLP_ALL]
        if missing:
            fail(f"ASSET MISSING: {label}: " + ", ".join(missing))
        if extra:
            fail(f"ASSET UNEXPECTED: {label}: " + ", ".join(extra))

    # 8) glp-37..39 must not be referenced by the manuscript: no embed and no
    #    ../assets/glp-3x.jpg path anywhere.  Plain prose such as
    #    "glp-01.jpg 至 glp-39.jpg，共 39 个文件" is allowed: it only describes
    #    the archive, not a manuscript figure.
    bad_refs = []
    for fn, s in chapters.items():
        for m in re.finditer(r"\.\./assets/glp-(?:37|38|39)\.jpg", s):
            lineno = s.count("\n", 0, m.start()) + 1
            bad_refs.append(f"{fn}:{lineno}:{m.group(0)}")
        for im in IMAGE_RE.findall(s):
            if re.search(r"glp-(?:37|38|39)", im):
                bad_refs.append(f"{fn}: embed {im}")
    if bad_refs:
        fail("glp-37..39 REFERENCED: " + "; ".join(bad_refs))
    else:
        print(
            "glp-37..39: not referenced by any embed or ../assets/glp-3x.jpg path "
            "(prose range mentions only) OK"
        )

    # ----------------------------------------------------------------- citations
    print("\n== citations ==")
    sources = []
    st = PROJ / "工程文件" / "sources.tsv"
    if st.exists():
        for line in st.read_text(encoding="utf-8").splitlines()[1:]:
            if line.strip():
                sources.append(line.split("\t")[0])
    else:
        fail("sources.tsv missing")
    allowed = (
        set(sources)
        | set(D71_SUPPLEMENTARY)
        | set(D72_SUPPLEMENTARY)
        | EXTRA_ALLOWED
    )

    abbr = Counter()
    non_source = Counter()
    unparsed = []
    for c in re.findall(r"〔([^〕]+)〕", alltext):
        parts = [p.strip() for p in re.split(r"[；;]", c) if p.strip()]
        group_abbrs = []
        for part in parts:
            m = re.match(r"([A-Za-z][A-Za-z0-9\-]*)\b", part)
            # abbreviation codes start with an uppercase letter; lowercase
            # continuations such as "slide 6" are not abbreviations.
            if m and m.group(1)[0].isupper():
                group_abbrs.append(m.group(1))
                abbr[m.group(1)] += 1
        if not group_abbrs:
            if parts and parts[0].startswith(NON_SOURCE_PREFIXES):
                non_source[parts[0][:20]] += 1
            else:
                unparsed.append(c[:90])
    for k, v in sorted(abbr.items(), key=lambda kv: (-kv[1], kv[0])):
        print(f"  {k:12s} {v:4d}")
    print(
        "abbreviations used: %d | allowed: %d = sources.tsv %d + D.7.1 %d + D.7.2 %d + extra %d"
        % (
            len(abbr),
            len(allowed),
            len(sources),
            len(D71_SUPPLEMENTARY),
            len(D72_SUPPLEMENTARY),
            len(EXTRA_ALLOWED),
        )
    )
    if non_source:
        print("non-source bracket groups:", dict(non_source))
    unknown = sorted(set(abbr) - allowed)
    if unknown:
        fail("UNKNOWN ABBREV: " + ", ".join(unknown))
    else:
        print("UNKNOWN ABBREV: none")
    if unparsed:
        fail("UNPARSED CITE: " + "; ".join(unparsed[:10]))

    # supplementary abbreviations must actually be declared in D.7.1/D.7.2
    m_d7 = re.search(
        r"^###\s+D\.7(?=\s|$).*?(?=^###\s+D\.8(?=\s|$))", text07, re.M | re.S
    )
    d7_text = m_d7.group(0) if m_d7 else ""
    missing_supp = [
        a
        for a in D71_SUPPLEMENTARY + D72_SUPPLEMENTARY
        if not re.search(r"(?<![A-Za-z0-9])" + re.escape(a) + r"(?![A-Za-z0-9])", d7_text)
    ]
    if missing_supp:
        fail("SUPPLEMENTARY NOT DECLARED IN D.7: " + ", ".join(missing_supp))
    else:
        print("supplementary abbreviations declared in D.7.1/D.7.2: 9/9")

    # ------------------------------------------- ledger paths (M-04 regression)
    print("\n== ledger paths ==")

    def _audit_paths(items, label):
        total = ok = ph = 0
        bad = []
        for name, v in items:
            total += 1
            if not v:
                bad.append((name, "<empty>"))
            elif str(v).startswith("?"):
                ph += 1
            elif (ROOT / v).exists():
                ok += 1
            else:
                bad.append((name, v))
        print(
            "%s: %d/%d exist, %d '?' placeholders, %d missing"
            % (label, ok, total - ph, ph, len(bad))
        )
        for n, v in bad[:8]:
            fail(f"LEDGER PATH MISSING ({label}): {n}: {v}")

    ts = PROJ / "工程文件" / "sources.tsv"
    if ts.exists():
        tlines = ts.read_text(encoding="utf-8").splitlines()
        thdr = tlines[0].split("\t")
        trows = [ln.split("\t") for ln in tlines[1:] if ln.strip()]
        titems = []
        for f in trows:
            if len(f) != len(thdr):
                fail(f"sources.tsv ragged row: {f[0]} has {len(f)} fields (want {len(thdr)})")
                continue
            for col in (8, 9, 10):
                titems.append((f"{f[0]}.{thdr[col]}", f[col]))
        print("sources.tsv rows:", len(trows), "| fields per row:", len(thdr))
        _audit_paths(titems, "sources.tsv path fields")
        w09 = [f for f in trows if f and f[0] == "W09-6D"]
        if w09 and len(w09[0]) == len(thdr):
            print(
                "W09-6D (M-04) sources.tsv fields exist:",
                [(ROOT / w09[0][c]).exists() for c in (8, 9, 10)],
            )
    else:
        fail("sources.tsv missing")

    jp = PROJ / "工程文件" / "SOURCE_INDEX.json"
    if jp.exists():
        try:
            jdata = json.loads(jp.read_text(encoding="utf-8"))
        except Exception as e:  # pragma: no cover - defensive
            fail(f"SOURCE_INDEX.json unreadable: {e}")
            jdata = []
        jitems = []
        for e in jdata:
            ab = e.get("abbrev", "?")
            jitems.append((f"{ab}.project_path", e.get("project_path", "")))
            for k, v in enumerate(e.get("text_paths", [])):
                jitems.append((f"{ab}.text_paths[{k}]", v))
            jitems.append((f"{ab}.translation_pdf_path", e.get("translation_pdf_path", "")))
        print("SOURCE_INDEX.json entries:", len(jdata))
        _audit_paths(jitems, "SOURCE_INDEX.json path entries")
        w09 = [e for e in jdata if e.get("abbrev") == "W09-6D"]
        if w09:
            e = w09[0]
            vals = [e.get("project_path", "")] + list(e.get("text_paths", [])) + [
                e.get("translation_pdf_path", "")
            ]
            print("W09-6D (M-04) SOURCE_INDEX paths exist:", [(ROOT / v).exists() for v in vals])
    else:
        fail("SOURCE_INDEX.json missing")

    # ----------------------------------------------------------------- structure
    print("\n== structure ==")
    if chapters:
        src = vs.source_structure(chapters)
        sinfo = src["info"]
        app = sinfo.get("appendices", [])
        print(
            "appendix headings:",
            " ".join(f"{c}@{fn[:2]}:{ln}" for c, fn, ln, _t in app) or "(none)",
        )
        print(
            "D subsections:",
            ",".join(f"D.{n}" for n in sinfo.get("d_numbers", [])) or "(none)",
            "| D.7 sub:",
            ",".join(f"D.{a}.{b}" for a, b in sinfo.get("d_sub", [])) or "(none)",
        )
        print(
            "06 checklist: position=%s, simulated PDF number=%s (target %s)"
            % (
                sinfo.get("checklist_06_position"),
                sinfo.get("checklist_06_label"),
                vs.TARGET_CHECKLIST_06,
            )
        )
        eh07 = sinfo.get("end_headings", {}).get("07_appendix_lit_figs.md", [])
        print(
            "07 end headings:",
            "; ".join(f"{t} (L{ln})" for _kind, _lv, t, ln in eh07) or "(none)",
        )
        ph = sinfo.get("f3_placeholders", [])
        print("F.3 placeholders: %d" % len(ph))
        for issue in src["issues"]:
            if issue.startswith("F.3 PLACEHOLDER:"):
                # The final REVIEW_ROUND2 line is reserved for the release
                # editor; report it loudly as WARN, not a hard FAIL (use
                # --strict to make it fatal).
                warn(issue)
            else:
                fail(issue)
        for w in src["warnings"]:
            warn(w)

    # ----------------------------------------------------- dollar parity + front
    print("\n== structural checks ==")
    for fn in ORDER:
        s = chapters.get(fn)
        if s is None:
            continue
        nd = s.count("$")
        print(fn, "dollars", nd, "ODD" if nd % 2 else "even")
        if nd % 2:
            fail(f"DOLLAR PARITY: {fn} has odd $ count ({nd})")
        if fn == "00_front.md" and not s.startswith("# "):
            fail("front no H1 title")

    # ------------------------------------------------------------------- overlap
    print("\n== overlap check (long shared substrings) ==")

    def norm(t):
        return re.sub(r"[ \t\r\n]+", "", t)

    nt = norm(alltext)
    for name in ("geometric-langlands.md", "kapustin-witten.md"):
        p = PAGES / name
        if not p.exists():
            warn(f"overlap reference missing: {name}")
            continue
        nr = norm(p.read_text(encoding="utf-8"))
        L = 40
        found = []
        for i in range(0, len(nt) - L, 50):
            sub = nt[i:i + L]
            if sub in nr:
                found.append(sub)
        print(name, "shared 40-char windows:", len(found))
        for f in found[:5]:
            print("   ", f[:80])

    page = PAGES / "geometric-langlands-physics.md"
    print("encyclopedia page exists:", page.exists())
    if not page.exists():
        warn("encyclopedia page geometric-langlands-physics.md not built yet")

    # ------------------------------------------------------------------- summary
    strict = "--strict" in sys.argv
    print("\n== summary ==")
    print(f"FAIL={len(failures)}  WARN={len(warnings)}" + ("  (strict)" if strict else ""))
    for f in failures:
        print("  FAIL:", f[:220])
    for w in warnings:
        print("  WARN:", w[:220])
    hard = bool(failures) or (strict and bool(warnings))
    if hard:
        print("QA RESULT: FAIL")
        sys.exit(1)
    if warnings:
        print("QA RESULT: PASS (with warnings; --strict treats warnings as failure)")
    else:
        print("QA RESULT: PASS")


if __name__ == "__main__":
    main()

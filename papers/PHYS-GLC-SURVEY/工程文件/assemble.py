#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assemble PHYS-GLC-SURVEY chapters and build Markdown + PDF.

v1.0 toolchain fixes (task-7):
  * build_pdf deletes any stale build/main.pdf before compiling and aborts on a
    non-zero xelatex return code;
  * xelatex is run up to MAX_RUNS=4 passes; a pass is repeated while the log
    contains Rerun / Label(s) may have changed / Table widths have changed;
    the build only succeeds when the final pass reports no rerun warning;
  * Overfull \\hbox/\\vbox boxes are parsed from the final log (count, max,
    serious count, full sorted list) instead of the old broken
    ``or ... and "10.0"`` diagnostic;
  * long repository paths and SHA-256 hex strings inside \\texttt{...} receive
    \\allowbreak points (after ``/``, after long ``\\_`` components, and every
    8 hex digits for SHA-256) so narrow longtable cells do not overflow;
  * after a successful compile, the PDF TOC (main.toc) is checked against the
    source headings: sections 0-11 + A-F, D.1-D.10 (labels + titles), 06
    checklist = 11.9, 07 end headings = F.6/F.7, no C.5 (report only; it never
    rewrites cross references).  A failing TOC check aborts before the PDF is
    copied over deliverables/ (disable with --no-toc-check).
"""
import re, shutil, subprocess, sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_structure as vs

ROOT = Path(r"D:\数译发布\gitee_shuyi")
PROJ = ROOT / "papers" / "PHYS-GLC-SURVEY"
CH = PROJ / "chapters"
DEL = PROJ / "deliverables"
BUILD = PROJ / "工程文件" / "build"
PAGES = ROOT / "datasets" / "encyclopedia" / "pages"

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

MAX_RUNS = 4                 # xelatex passes: repeat while the log asks for a rerun
SERIOUS_OVERFULL_PT = 10.0   # "serious" threshold used by the build report

YAML = '''---
id: page/geometric-langlands-physics
title: 规范场论与几何 Langlands 纲领：物理进路综述
aliases:
  - 几何 Langlands 物理综述
  - 物理中的几何 Langlands
  - gauge theory and geometric Langlands survey
kind: topic
status: reviewed
version: 1.0.0
reviewed_by:
  - lead
reviewed_on: 2026-12-15
updated: 2026-12-15
related:
  - page/geometric-langlands
  - page/kapustin-witten
note: 从物理出发的长篇综述：4d N=4 SYM 的 S-对偶、GL 扭化、Hitchin 模空间、镜像对称、膜与本征膜、c.c. 膜与 D-模，进而连接到量子 Langlands、六维起源、2021 analytic form 与 2024 数学证明。文中的手绘插图来自用户提供的 39 页讲义（2021），图源与权利说明见附录 F。
---

'''

def read_parts():
    parts=[]
    missing=[]
    for fn in ORDER:
        p=CH/fn
        if not p.exists():
            missing.append(fn)
            continue
        parts.append(p.read_text(encoding="utf-8").strip()+"\n\n")
    return parts, missing

def read_chapter_map():
    """Raw chapter texts keyed by ORDER filename (for structure checks)."""
    return {fn: (CH/fn).read_text(encoding="utf-8") for fn in ORDER if (CH/fn).exists()}

def _normalize_chapters(parts):
    out=[]
    for idx,part in enumerate(parts):
        lines=part.splitlines()
        # demote section-level headings written as "## §N.M" and their children
        fixed=[]
        for ln in lines:
            m=re.match(r'^## §(\d+\.\d+)(\s+.*)$', ln)
            if m:
                fixed.append(f"### {m.group(1)}{m.group(2)}")
                continue
            m=re.match(r'^### (\d+\.\d+\.\d+)(\s+.*)$', ln)
            if m:
                fixed.append(f"#### {m.group(1)}{m.group(2)}")
                continue
            m=re.match(r'^#### (\d+\.\d+\.\d+\.\d+)(\s+.*)$', ln)
            if m:
                fixed.append(f"##### {m.group(1)}{m.group(2)}")
                continue
            fixed.append(ln)
        lines=fixed
        # W1 front matter: insert a single §0 section and demote its H2/H3 blocks
        if idx==0:
            # demote existing H2 -> H3 and H3 -> H4 (one pass, avoid double)
            new=[]
            for ln in lines:
                if ln.startswith("### "):
                    new.append("#### "+ln[4:])
                elif ln.startswith("## "):
                    new.append("### "+ln[3:])
                else:
                    new.append(ln)
            lines=new
            # insert §0 after the H1 title (line 0) if not already present
            if lines and lines[0].startswith("# "):
                lines.insert(1, "")
                lines.insert(2, "## §0 导读与约定")
        else:
            # chapter summary/checklist should be subsections, not new chapters.
            # 07 (appendix chapter) may title its end blocks "## 附录 D–F 小结与易错点"
            # / "## 附录 D–F 关键断言核对表"; demote those too, otherwise LaTeX
            # would emit them as new \section entries G/H after appendix F.
            new=[]
            for ln in lines:
                s=ln.strip()
                if s in ("## 本章小结与易错点","## 关键断言核对表","## 本章关键断言核对表") or (
                    s.startswith("## ") and vs.end_heading_kind(s[3:], allow_appendix_range=True)
                ):
                    new.append("### "+ln[3:])
                else:
                    new.append(ln)
            lines=new
        out.append("\n".join(lines).strip()+"\n\n")
    return out

def build_markdown(parts):
    parts=_normalize_chapters(parts)
    body="\n".join(parts)
    body=body.replace("⇒","$\\Rightarrow$").replace("↔","$\\leftrightarrow$").replace("θ","$\\theta$")
    md=YAML+body
    DEL.mkdir(parents=True, exist_ok=True)
    final=DEL/"规范场论与几何Langlands纲领_物理综述_v1.0.md"
    final.write_text(md,encoding="utf-8")
    # also put page into encyclopedia pages dir
    page=PAGES/"geometric-langlands-physics.md"
    page.write_text(md,encoding="utf-8")
    return final, md


def _weights_for(header, n):
    if n == 2:
        return [0.35, 0.65]
    if n == 3:
        if "断言" in header:
            return [0.40, 0.40, 0.20]
        if "路线" in header and "章节" in header:
            return [0.07, 0.20, 0.73]
        if "几何条件" in header:
            return [0.12, 0.58, 0.30]
        return [0.28, 0.44, 0.28]
    if n == 4:
        if "年份" in header and "事件" in header:
            return [0.08, 0.30, 0.27, 0.35]
        if "目标与难度" in header:
            return [0.16, 0.32, 0.16, 0.36]
        if "断言" in header:
            return [0.34, 0.26, 0.18, 0.22]
        if "路线" in header and "内容" in header:
            return [0.10, 0.26, 0.36, 0.28]
        if "关键主题" in header:
            return [0.16, 0.38, 0.16, 0.30]
        if "日期" in header:
            return [0.10, 0.24, 0.36, 0.30]
        return [0.15, 0.27, 0.34, 0.24]
    if n == 5:
        if "图号" in header:
            return [0.08, 0.08, 0.10, 0.28, 0.46]
        if "英文" in header and "记号" in header:
            return [0.15, 0.14, 0.20, 0.39, 0.12]
        if "作者/年份与中英题名" in header:
            if "正式信息" in header:
                # 简称 column needs room for AFO25/BZN16 etc. (0.06 overflowed AFO25)
                return [0.07, 0.21, 0.17, 0.20, 0.35]
            # 简称 column needs room for SCHOLZE1252/ELLIOTT16/BENZVI26/BENZVI21:
            # 0.08 left the 11-char abbreviations 6-23pt too wide (M-03 audit);
            # 0.13 still left SCHOLZE1252 1.05pt over in the temp build, so 0.14.
            return [0.14, 0.21, 0.16, 0.32, 0.17]
        return [0.12, 0.16, 0.20, 0.38, 0.14]
    if n == 8:
        return [0.06, 0.11, 0.22, 0.10, 0.09, 0.23, 0.10, 0.09]
    if n == 7:
        return [0.06, 0.11, 0.22, 0.10, 0.09, 0.22, 0.20]
    return [1.0 / n] * n

def tune_longtables(body):
    pat = re.compile(r"\\begin\{longtable\}\[\]\{@\{\}(.*?)@\{\}\}", re.S)
    def repl(m):
        spec = m.group(1)
        n = spec.count("p{")
        if n == 0:
            return m.group(0)
        # peek at the first part of the table body for the header
        tail = body[m.end():m.end()+1200]
        ws = _weights_for(tail, n)
        idx = [0]
        def wr(mm):
            i = idx[0]
            idx[0] += 1
            w = ws[i] if i < len(ws) else 1.0 / n
            return "\\real{%.4f}" % w
        newspec = re.sub(r"\\real\{[0-9.]+\}", wr, spec)
        return m.group(0).replace(spec, newspec)
    return pat.sub(repl, body)


# ---------------------------------------------------------------------------
# Long \texttt{...} breaking (repository paths + SHA-256)
# ---------------------------------------------------------------------------
TEXTTT_RE = re.compile(r"\\texttt\{([^{}]*)\}")
SHA256_RE = re.compile(r"^[0-9a-fA-F]{64}$")
# Only break texttt contents that are clearly repository paths; ordinary short
# identifiers (sources.tsv, FIGURE_CREDITS.md, ../assets/glp-01.jpg, ...) are
# left untouched.
PATH_PREFIXES = (
    "08\\_source\\_code/",
    "papers/",
    "datasets/",
    "工程文件/",
    "04\\_playbook/",
)
PATH_MIN_LEN = 24          # below this a path fits every column without breaks
_BREAK_AFTER_COMPONENT = 8  # break after \_ only when the finished component is this long


def _break_texttt_content(content):
    """Insert \\allowbreak into one \\texttt{...} payload (idempotent)."""
    if "\\allowbreak" in content:
        return content
    # SHA-256: allow a break every 8 hex digits (64 chars -> 8 chunks).
    if SHA256_RE.match(content):
        return "\\allowbreak ".join(
            content[i:i + 8] for i in range(0, len(content), 8)
        )
    if len(content) < PATH_MIN_LEN or not content.startswith(PATH_PREFIXES):
        return content
    out = []
    i = 0
    n = len(content)
    comp = 0  # length of the path component since the last / or \_
    while i < n:
        if content.startswith("\\_", i):
            out.append("\\_")
            i += 2
            nxt = content[i] if i < n else ""
            if comp >= _BREAK_AFTER_COMPONENT and nxt and nxt not in "/\\":
                out.append("\\allowbreak ")
            comp = 0
            continue
        ch = content[i]
        out.append(ch)
        i += 1
        if ch == "/":
            nxt = content[i] if i < n else ""
            if nxt and nxt not in "/\\":
                out.append("\\allowbreak ")
            comp = 0
        else:
            comp += 1
    return "".join(out)


def break_long_texttt(body):
    """Post-process pandoc LaTeX: break long repo paths / SHA-256 in \\texttt{}."""
    def repl(m):
        content = m.group(1)
        new = _break_texttt_content(content)
        if new == content:
            return m.group(0)
        return "\\texttt{" + new + "}"
    return TEXTTT_RE.sub(repl, body)


def make_appendices(body):
    # Put appendices after \appendix so LaTeX letters them A, B, C, ...
    if re.search(r"\\section\{附录\s*[A-F]", body):
        # insert \appendix before the \clearpage of the first appendix section
        m = re.search(r"\\clearpage\\section\{附录\s*[A-F]", body)
        if m:
            body = body[:m.start()] + "\\appendix\n" + body[m.start():]
        body = re.sub(r"\\section\{附录\s*[A-F][\s　]*", r"\\section{", body)
    return body


def postprocess_body(body):
    """Apply all LaTeX post-processing steps in a deterministic order."""
    # page break before each \section (not starred)
    body = body.replace("\\section{", "\\clearpage\\section{")
    body = body.replace("arXiv:", "arXiv:\\allowbreak ")
    body = tune_longtables(body)
    body = break_long_texttt(body)
    body = make_appendices(body)
    return body


# ---------------------------------------------------------------------------
# Build diagnostics: rerun warnings, LaTeX errors, Overfull boxes
# ---------------------------------------------------------------------------
# Messages with which LaTeX/longtable/hyperref request another pass.  The
# rerunfilecheck package banner ("Rerun checks for auxiliary files") must NOT
# match, hence the specific phrases rather than a bare "Rerun".
RERUN_RE = re.compile(
    r"Rerun to get|Rerun LaTeX|Please rerun LaTeX"
    r"|Label\(s\) may have changed|Table widths have changed"
    r"|Rerun to get outlines right",
    re.I,
)
OVERFULL_RE = re.compile(r"^Overfull \\[hv]box \(([\d.]+)pt too (?:wide|high)\)(.*)$")
LINE_RANGE_RE = re.compile(r"lines? (\d+)(?:--(\d+))?")


def rerun_warnings(log):
    """Lines in the xelatex log that request another LaTeX pass."""
    return [ln.strip() for ln in log.splitlines() if RERUN_RE.search(ln)]


def undefined_warnings(log):
    """Undefined reference/citation warnings (reported, not fatal by themselves)."""
    out = []
    for ln in log.splitlines():
        low = ln.lower()
        if "undefined" in low and ("reference" in low or "citation" in low):
            out.append(ln.strip())
    return out


def log_errors(log):
    """LaTeX error lines and Missing character lines."""
    return [
        ln.strip()
        for ln in log.splitlines()
        if ln.startswith("!") or "Missing character" in ln
    ]


def parse_overfull(log):
    """Parse every Overfull \\hbox/\\vbox line from the xelatex log.

    Returns dicts: pt, kind, line_start, line_end, context, raw.
    """
    lines = log.splitlines()
    items = []
    for i, line in enumerate(lines):
        m = OVERFULL_RE.match(line.strip())
        if not m:
            continue
        pt = float(m.group(1))
        rest = m.group(2)
        lr = LINE_RANGE_RE.search(rest)
        start = int(lr.group(1)) if lr else None
        end = int(lr.group(2)) if lr and lr.group(2) else start
        kind = "vbox" if "\\vbox" in line else "hbox"
        ctx = ""
        for j in range(i + 1, min(i + 4, len(lines))):
            if lines[j].strip():
                ctx = lines[j].strip()[:140]
                break
        items.append(
            {
                "pt": pt,
                "kind": kind,
                "line_start": start,
                "line_end": end,
                "context": ctx,
                "raw": line.strip(),
            }
        )
    return items


def overfull_report(log, serious_pt=SERIOUS_OVERFULL_PT):
    """Return (items_sorted_desc, report_lines) for the final xelatex log.

    ``total`` is the true Overfull count; ``>10pt`` is reported separately so an
    absence of *serious* boxes is never reported as "0 Overfull".
    """
    items = parse_overfull(log)
    items_sorted = sorted(
        items, key=lambda x: (-x["pt"], x["line_start"] if x["line_start"] is not None else 10 ** 9)
    )
    total = len(items)
    max_pt = items_sorted[0]["pt"] if items_sorted else 0.0
    serious = [x for x in items if x["pt"] > serious_pt]
    report = [
        "OVERFULL: total=%d, max=%.2fpt, >%gpt=%d"
        % (total, max_pt, serious_pt, len(serious))
    ]
    if not items:
        report.append("  (no Overfull boxes reported in the final log)")
    for it in items_sorted:
        if it["line_start"] is not None:
            loc = "lines %s--%s" % (it["line_start"], it["line_end"])
        else:
            loc = it["raw"][:80]
        report.append("  [%6.2fpt] %s %s: %s" % (it["pt"], it["kind"], loc, it["context"]))
    return items_sorted, report


def compile_pdf(build_dir=None, max_runs=MAX_RUNS):
    """Compile main.tex, repeating while LaTeX asks for a rerun (max 4 passes).

    * removes a stale main.pdf first, so a failed build can never leave an old
      PDF looking current;
    * aborts immediately on a non-zero xelatex return code;
    * returns (log, passes) only when the final pass shows no rerun warning.
    """
    build_dir = BUILD if build_dir is None else Path(build_dir)
    pdf = build_dir / "main.pdf"
    if pdf.exists():
        pdf.unlink()
        print("REMOVED old", pdf)
    rerun = []
    for run in range(1, max_runs + 1):
        r = subprocess.run(
            ["xelatex", "-interaction=nonstopmode", "main.tex"],
            cwd=str(build_dir),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        if r.returncode != 0:
            log_path = build_dir / "main.log"
            tail = ""
            if log_path.exists():
                errs = log_errors(log_path.read_text(encoding="utf-8", errors="replace"))
                tail = "\n".join("  " + e[:200] for e in errs[:12])
                if tail:
                    tail = "\nLaTeX error lines:\n" + tail
            if r.stdout.strip():
                print(r.stdout[-2000:])
            if r.stderr.strip():
                print(r.stderr[-2000:])
            raise SystemExit(
                "xelatex failed on pass %d/%d (returncode %d); build aborted%s"
                % (run, max_runs, r.returncode, tail)
            )
        if not pdf.exists():
            raise SystemExit(
                "xelatex returned 0 on pass %d/%d but main.pdf was not produced" % (run, max_runs)
            )
        log = (build_dir / "main.log").read_text(encoding="utf-8", errors="replace")
        rerun = rerun_warnings(log)
        if not rerun:
            print("XELATEX: pass %d/%d, no rerun warnings, main.pdf written" % (run, max_runs))
            return log, run
        print(
            "XELATEX: pass %d/%d requested another pass: %s"
            % (run, max_runs, " | ".join(rerun[:3]))
        )
    raise SystemExit(
        "xelatex still requests a rerun after %d passes: %s"
        % (max_runs, " | ".join(rerun[:5]))
    )


def build_pdf(md):
    if not BUILD.exists():
        raise SystemExit("build directory missing: %s" % BUILD)
    for req in ("main.tex", "width.lua"):
        if not (BUILD / req).exists():
            raise SystemExit("missing build input: %s" % (BUILD / req))
    # remove YAML
    text=md
    if text.startswith("---\n"):
        i=text.find("\n---\n",4)
        all_i=text.find("\n---\n",4)
        if all_i!=-1:
            text=text[all_i+5:]
    # remove leading H1 and any H1 (cover handles title)
    text=re.sub(r"^# .*?\n", "", text, count=1, flags=re.M)
    text=re.sub(r"^# .*?\n", "", text, flags=re.M)
    # strip section numbers from headings for automatic LaTeX numbering
    text=re.sub(r"^##\s+§\d+\s+", "## ", text, flags=re.M)
    text=re.sub(r"^###\s+\d+(?:\.\d+)+\s+", "### ", text, flags=re.M)
    text=re.sub(r"^####\s+\d+(?:\.\d+)+\s+", "#### ", text, flags=re.M)
    text=re.sub(r"^#####\s+\d+(?:\.\d+)+\s+", "##### ", text, flags=re.M)
    text=re.sub(r"^###\s+[A-F]\.\d+(?:\.\d+)*\s+", "### ", text, flags=re.M)
    text=re.sub(r"^####\s+[A-F]\.\d+(?:\.\d+)*\s+", "#### ", text, flags=re.M)
    # image paths for LaTeX graphicspath
    text=text.replace("](../assets/glp-", "](glp-")
    pdfmd=BUILD/"survey_pdf.md"
    pdfmd.write_text(text,encoding="utf-8")
    # pandoc fragment
    cmd=["pandoc", str(pdfmd), "-f", "markdown", "-t", "latex",
         "--shift-heading-level-by=-1", "--lua-filter", str(BUILD/"width.lua"),
         "-o", str(BUILD/"body.tex")]
    r=subprocess.run(cmd,capture_output=True,text=True,encoding="utf-8",errors="replace")
    if r.returncode!=0:
        print(r.stdout); print(r.stderr); raise SystemExit("pandoc failed (returncode %d)" % r.returncode)
    body=(BUILD/"body.tex").read_text(encoding="utf-8")
    body=postprocess_body(body)
    (BUILD/"body.tex").write_text(body,encoding="utf-8")
    # compile: stale main.pdf removed, up to MAX_RUNS passes, rerun warnings must clear
    log, runs = compile_pdf(BUILD, MAX_RUNS)

    # ---- build report -------------------------------------------------------
    errs = log_errors(log)
    overfull_items, overfull_lines = overfull_report(log)
    undef = undefined_warnings(log)
    print("\n== build report ==")
    print("xelatex passes: %d (max %d); rerun warnings: 0" % (runs, MAX_RUNS))
    print("LaTeX errors / Missing character: %d" % len(errs))
    for l in errs[:10]:
        print("  ERR:", l[:180])
    if undef:
        print("undefined reference/citation warnings: %d" % len(undef))
        for l in undef[:6]:
            print("  WARN:", l[:180])
    for l in overfull_lines:
        print(l)

    # ---- TOC / source-number consistency check (report only) ----------------
    toc_path = BUILD / "main.toc"
    toc_text = toc_path.read_text(encoding="utf-8", errors="replace") if toc_path.exists() else ""
    src = vs.source_structure(read_chapter_map())
    toc = vs.toc_structure(toc_text, src)
    print("\n== TOC / source-number consistency ==")
    sinfo = src["info"]
    tinfo = toc["info"]
    print(
        "  source D: %s | source 06 checklist: %s"
        % (",".join("D.%d" % n for n in sinfo.get("d_numbers", [])) or "(none)",
           sinfo.get("checklist_06_label"))
    )
    print(
        "  TOC    D: %s | TOC 06 checklist: %s"
        % (",".join("D.%d" % n for n in tinfo.get("d_numbers", [])) or "(none)",
           tinfo.get("checklist_06_toc"))
    )
    end_toc = tinfo.get("end_headings", {})
    print(
        "  TOC 07 end: F.6=%s | F.7=%s"
        % (end_toc.get("F.6"), end_toc.get("F.7"))
    )
    if toc["issues"]:
        print("  TOC CHECK: FAIL (%d issue(s))" % len(toc["issues"]))
        for issue in toc["issues"]:
            print("    -", issue)
    else:
        print(
            "  TOC CHECK: PASS (sections 0-11 + A-F, D.1-D.10, 06 checklist = 11.9, "
            "07 end = F.6/F.7, no C.5)"
        )

    if errs:
        raise SystemExit(
            "xelatex reported %d error/Missing-character line(s); deliverables PDF not overwritten"
            % len(errs)
        )
    if toc["issues"] and "--no-toc-check" not in sys.argv:
        raise SystemExit(
            "TOC/source-number check failed; deliverables PDF not overwritten "
            "(new PDF kept at %s; rerun with --no-toc-check to override)" % (BUILD / "main.pdf")
        )
    outpdf=DEL/"规范场论与几何Langlands纲领_物理综述_v1.0.pdf"
    shutil.copy2(BUILD/"main.pdf",outpdf)
    return outpdf, log


def main():
    parts, missing=read_parts()
    if missing:
        print("MISSING chapters:", missing)
        if "--allow-partial" not in sys.argv:
            raise SystemExit(1)
    final, md=build_markdown(parts)
    print("WROTE", final)
    if "--no-pdf" not in sys.argv:
        outpdf, log=build_pdf(md)
        print("WROTE", outpdf)
        print("PAGES:", end=" ", flush=True)
        subprocess.run(["python","-c",
            "import fitz,sys; d=fitz.open(sys.argv[1]); print(d.page_count)",
            str(outpdf)])
        # print error summary
        errs=log_errors(log)
        print("ERR_LINES", len(errs))
        for l in errs[:10]: print(l)


if __name__=="__main__":
    main()

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把五窗口的审校 TSV 汇总成统一台账，并做基本校验。

用法：
  python tools/audit_import.py                # 只生成汇总，不改台账
  python tools/audit_import.py --append       # 追加未入台账的 open 行
  python tools/audit_import.py --check        # 只校验，有问题时退出码 1
"""

from __future__ import annotations

import argparse
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WINDOW_DIR = ROOT / "analysis" / "audit_windows"
LEDGER = ROOT / "_meta" / "译文审校台账.tsv"
OUT = WINDOW_DIR / "汇总.tsv"
REPORT = WINDOW_DIR / "汇总.md"

WINDOW_HEADER = [
    "project", "section", "location", "severity", "source_quote",
    "translation_quote", "issue", "fix", "source_errata", "status",
    "auditor", "date",
]
LEDGER_HEADER = [
    "project", "section", "pdf_page", "source_line", "trans_line",
    "severity", "category", "source_excerpt", "trans_excerpt", "issue",
    "suggested_fix", "reviewer", "status", "round",
]


def clean(value: str | None) -> str:
    return (value or "").replace("\t", " ").strip()


def first_int(pattern: str, text: str) -> str:
    m = re.search(pattern, text or "")
    return m.group(1) if m else ""


def parse_location(loc: str) -> tuple[str, str, str]:
    """返回 (pdf_page, source_line, trans_line)。"""
    pdf = first_int(r"(?:PDF\s*第\s*|p\.?\s*)(\d+)\s*页?", loc)
    src = first_int(r"(?:原文|source)[^:：]*[:：]\s*(\d+)", loc)
    trans = first_int(r"(?:译文|trans)[^:：]*[:：]\s*(\d+)", loc)
    if not trans:
        # chNN.tex:123 默认按译文行号处理
        trans = first_int(r"\.tex\s*:\s*(\d+)", loc)
    return pdf, src, trans


def category(severity: str, issue: str) -> str:
    if severity == "A":
        return "math"
    if severity == "C":
        return "style"
    if severity == "hold":
        return "hold"
    if "指代" in issue or "代词" in issue:
        return "reference"
    if "句法" in issue or "语序" in issue or "修饰" in issue:
        return "syntax"
    return "terminology"


def load_window(path: Path) -> tuple[list[dict], list[str]]:
    errors: list[str] = []
    rows: list[dict] = []
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        if reader.fieldnames != WINDOW_HEADER:
            errors.append(f"{path.name}: 表头不符：{reader.fieldnames}")
            return rows, errors
        for lineno, raw in enumerate(reader, start=2):
            row = {k: clean(v) for k, v in raw.items() if k in WINDOW_HEADER}
            if not any(row.values()):
                continue
            sev = row["severity"].upper()
            if sev not in {"A", "B", "C", "HOLD"}:
                errors.append(f"{path.name}:{lineno}: severity={row['severity']!r}")
                continue
            if sev in {"A", "B"} and not (row["source_quote"] and row["translation_quote"]):
                errors.append(f"{path.name}:{lineno}: A/B 缺原文或译文引句")
            if not row["fix"]:
                errors.append(f"{path.name}:{lineno}: fix 为空")
            row["severity"] = "hold" if sev == "HOLD" else sev
            row["_file"] = path.name
            row["_row"] = str(lineno)
            rows.append(row)
    return rows, errors


def to_ledger(row: dict) -> dict:
    pdf, src, trans = parse_location(row["location"])
    reviewer = row["auditor"] or re.sub(r".*_(W\d+)\.tsv$", r"\1", row["_file"])
    return {
        "project": row["project"],
        "section": row["section"],
        "pdf_page": pdf,
        "source_line": src,
        "trans_line": trans,
        "severity": row["severity"],
        "category": category(row["severity"], row["issue"]),
        "source_excerpt": row["source_quote"],
        "trans_excerpt": row["translation_quote"],
        "issue": row["issue"],
        "suggested_fix": row["fix"],
        "reviewer": reviewer,
        "status": row["status"] or "open",
        "round": "1",
    }


def ledger_keys() -> set[tuple[str, str, str, str]]:
    keys: set[tuple[str, str, str, str]] = set()
    if not LEDGER.exists():
        return keys
    with LEDGER.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            keys.add((clean(row.get("project")), clean(row.get("section")),
                      clean(row.get("trans_line")), clean(row.get("issue"))[:80]))
    return keys


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--append", action="store_true")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    files = sorted(WINDOW_DIR.glob("SY02-*_W*.tsv"))
    if not files:
        print(f"找不到窗口 TSV：{WINDOW_DIR}")
        return 1

    all_rows: list[dict] = []
    errors: list[str] = []
    for path in files:
        rows, errs = load_window(path)
        all_rows.extend(rows)
        errors.extend(errs)

    existing = ledger_keys()
    fresh: list[dict] = []
    seen: set[tuple[str, str, str, str]] = set()
    for row in all_rows:
        led = to_ledger(row)
        key = (led["project"], led["section"], led["trans_line"], led["issue"][:80])
        if key in existing or key in seen:
            continue
        seen.add(key)
        fresh.append(led)

    with OUT.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=LEDGER_HEADER, delimiter="\t",
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows([to_ledger(r) for r in all_rows])

    counts: dict[tuple[str, str], int] = {}
    for row in all_rows:
        counts[(row["project"], row["severity"])] = counts.get(
            (row["project"], row["severity"]), 0) + 1

    lines = ["# 五窗口审校汇总", ""]
    lines.append(f"- 窗口文件：{len(files)} 个")
    lines.append(f"- 问题行：{len(all_rows)} 条")
    lines.append(f"- 台账已有：{len(existing)} 条")
    lines.append(f"- 新增候选：{len(fresh)} 条")
    lines.append("")
    lines.append("| 工程 | A | B | C | hold | 合计 |")
    lines.append("|---|---:|---:|---:|---:|---:|")
    for project in sorted({r["project"] for r in all_rows}):
        vals = [counts.get((project, s), 0) for s in ("A", "B", "C", "hold")]
        lines.append(f"| {project} | " + " | ".join(map(str, vals)) + f" | {sum(vals)} |")
    if errors:
        lines.append("")
        lines.append("## 校验错误")
        lines.extend(f"- {e}" for e in errors[:50])
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")

    if args.append and fresh:
        with LEDGER.open("a", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=LEDGER_HEADER, delimiter="\t",
                                    lineterminator="\n")
            writer.writerows(fresh)

    print(f"窗口 {len(files)} 个，问题 {len(all_rows)} 条，新增 {len(fresh)} 条，错误 {len(errors)} 条")
    print(f"汇总：{OUT}")
    print(f"报告：{REPORT}")
    return 1 if (args.check and errors) else 0


if __name__ == "__main__":
    sys.exit(main())

# -*- coding: utf-8 -*-
"""整卷体检：源文件规范、占位符、编号连续性、重复编号。

用法： python tools/check_all.py [--strict]
输出： reports/check-all.txt
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "vol1"
REPORTS = ROOT / "reports"
OUT = REPORTS / "check-all.txt"

BAD_PLACEHOLDER = re.compile(r"TODO|FIXME|\?\?\?|\\todo|此处略|从略|略去|（略）|\(略\)")
FORBIDDEN = re.compile(r"\\usepackage|\\documentclass|\\label\b|\\ref\b|\\index\b")
CHAPTER = re.compile(r"\\chapter\b")
FRONT_STEMS = {"preface", "acknowledgements", "introduction", "frontmatter", "backmatter",
               "part1-intro", "part2-intro", "part3-intro", "appendix-intro"}
PNUM = re.compile(r"\\pnum\{(\d+)\.(\d+)\.(\d+)\}")
THMNUM = re.compile(r"\\begin\{(theorem|proposition|lemma|corollary|definition|example|remark|"
                    r"observation|conjecture|question|construction|convention|notation|warning|exercise)\}"
                    r"\[([0-9]+(?:\.[0-9]+){2})\]")
CONSTRNUM = re.compile(r"\\(?:prop|thm)constr\{([0-9]+(?:\.[0-9]+){2})\}")
SOURCE = re.compile(r"^%\s*source:\s*vol1\s*p\.?\s*(\d+)\s*[-–]\s*(\d+)")


def main(strict=False):
    files = sorted(SRC.rglob("*.tex"))
    files = [f for f in files if not (f.parent.name == f.stem and f.name.startswith("ch"))]
    files = [f for f in files if f.name != "preamble.tex"]

    problems = []
    numbers = defaultdict(list)  # (chap, sec) -> [(item, file, line, kind)]
    sources = []

    for f in files:
        rel = f.relative_to(ROOT)
        try:
            text = f.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            problems.append(f"{rel}:0 非 UTF-8")
            continue
        lines = text.splitlines()
        if f.name not in ("frontmatter.tex",):
            m = SOURCE.match(lines[0]) if lines else None
            if not m:
                problems.append(f"{rel}:1 缺首行 % source: vol1 p.X-Y")
            else:
                sources.append((int(m.group(1)), int(m.group(2)), str(rel)))
        for i, line in enumerate(lines, 1):
            if BAD_PLACEHOLDER.search(line):
                problems.append(f"{rel}:{i} 占位符/省略：{line.strip()[:90]}")
            if FORBIDDEN.search(line) or (CHAPTER.search(line) and f.stem not in FRONT_STEMS):
                problems.append(f"{rel}:{i} 禁止命令：{line.strip()[:90]}")
            if "C:/Users" in line or "C:\\Users" in line:
                problems.append(f"{rel}:{i} 含本机绝对路径")
            scope = f.parent.name if f.parent != SRC else f.stem.split("-")[0]
            for m in PNUM.finditer(line):
                numbers[(scope, m.group(1), m.group(2))].append((int(m.group(3)), str(rel), i, "pnum"))
            for m in THMNUM.finditer(line):
                a, b, c = m.group(2).split(".")
                numbers[(scope, a, b)].append((int(c), str(rel), i, m.group(1)))
            for m in CONSTRNUM.finditer(line):
                a, b, c = m.group(1).split(".")
                numbers[(scope, a, b)].append((int(c), str(rel), i, "constr"))

    # 重复编号
    for key, vals in sorted(numbers.items()):
        seen = {}
        for item, rel, ln, kind in vals:
            if item in seen:
                problems.append(f"重复编号 {key[0]}:{key[1]}.{key[2]}.{item}：{seen[item]} 与 {rel}:{ln}（{kind}）")
            else:
                seen[item] = f"{rel}:{ln}"
        # 连续性（仅在该节编号 >= 3 时检查，避免导言 0.x 误报）
        if vals and max(v[0] for v in vals) >= 3:
            missing = sorted(set(range(1, max(v[0] for v in vals) + 1)) - set(seen))
            if missing:
                problems.append(f"编号不连续 {key[0]}:{key[1]}.{key[2]}：缺 {missing}")

    # 页范围重叠/覆盖（同章相邻；允许共享边界页）
    def _ck(item):
        rel = item[2].replace("\\", "/")
        m = re.search(r"/(ch\d\d)/", rel)
        return (int(m.group(1)[2:]) if m else 0, item[0], item[1])
    sources.sort(key=_ck)
    def _chap(rel):
        m = re.search(r"/(ch\d\d)/", rel.replace("\\", "/"))
        return int(m.group(1)[2:]) if m else 0
    for (a1, b1, f1), (a2, b2, f2) in zip(sources, sources[1:]):
        if a1 == a2:
            continue
        if _chap(f1) == 0 or _chap(f2) == 0:
            continue
        if a2 < b1 and not (a2 == b1):
            problems.append(f"页范围重叠：{f1} {a1}-{b1} 与 {f2} {a2}-{b2}")

    lines_out = [
        f"扫描 {len(files)} 个正文文件；问题 {len(problems)} 条。",
        "",
    ]
    lines_out += problems
    OUT.write_text("\n".join(lines_out) + "\n", encoding="utf-8")
    print(lines_out[0])
    for p in problems[:60]:
        print(" ", p)
    if len(problems) > 60:
        print(f"  ……其余见 {OUT.relative_to(ROOT)}")
    return 1 if (strict and problems) else 0


if __name__ == "__main__":
    sys.exit(main("--strict" in sys.argv))

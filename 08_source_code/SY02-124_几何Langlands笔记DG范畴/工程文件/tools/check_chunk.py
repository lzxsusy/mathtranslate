# -*- coding: utf-8 -*-
"""单节译稿体检（SY02-124）。用法：python 工程文件/tools/check_chunk.py s03 [--pages 9,10]

检查：首行 \\section、禁用命令、括号/环境/数学模式配平、页锚单调且覆盖指定页、
编号条目与 nitem 的段首、连续英文段落、CJK 占比、译注类别前缀。
退出码 0 表示全绿。
"""
import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHUNKS = ROOT / "源码" / "chunks"
CJK = re.compile(r"[\u4e00-\u9fff]")
BANNED = [r"\ref", r"\eqref", r"\label", r"\cite", r"\pageref", r"\autoref",
          r"\nocite", r"\bibliography"]
ITEMS = ["thm", "lem", "prop", "cor", "defn", "rem", "quest", "claim", "conj"]


def strip_comments(s):
    return re.sub(r"(?m)(?<!\\)%.*$", "", s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("chunk")
    ap.add_argument("--pages", default="")
    a = ap.parse_args()
    p = CHUNKS / (a.chunk if a.chunk.endswith(".tex") else a.chunk + ".tex")
    if not p.exists():
        print("缺文件", p)
        return 1
    raw = p.read_text(encoding="utf-8")
    s = strip_comments(raw)
    probs = []

    first = next((ln.strip() for ln in raw.splitlines()
                  if ln.strip() and not ln.strip().startswith("%")), None)
    if not first or not re.match(r"\\section\*?\{", first):
        probs.append("首行不是 \\section{…}：%r" % (first or "")[:60])

    for b in BANNED:
        n = len(re.findall(re.escape(b) + r"(?![A-Za-z])", s))
        if n:
            probs.append("禁用命令 %s ×%d" % (b, n))

    t = s.replace(r"\{", "").replace(r"\}", "")
    depth = 0
    bad = False
    for c in t:
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth < 0:
                bad = True
    if bad or depth:
        probs.append("花括号不配平")

    stack = []
    for m in re.finditer(r"\\(begin|end)\{([A-Za-z*]+)\}", t):
        if m.group(1) == "begin":
            stack.append(m.group(2))
        elif not stack or stack[-1] != m.group(2):
            probs.append("环境不配对：\\end{%s}" % m.group(2))
            stack = []
            break
        else:
            stack.pop()
    if stack:
        probs.append("未闭合环境：%s" % ",".join(stack))

    tt = t.replace(r"\$", "")
    if tt.count("$") % 2:
        probs.append("$ 数为奇数")
    if len(re.findall(r"(?<!\\)\\\[", tt)) != len(re.findall(r"(?<!\\)\\\]", tt)):
        probs.append("\\[ \\] 不配平")

    anchors = [int(x) for x in re.findall(r"\\srcpage\{(\d+)\}", s)]
    if not anchors:
        probs.append("没有任何 \\srcpage")
    else:
        if anchors != sorted(anchors):
            probs.append("页锚非单调：%s" % anchors)
        dup = sorted({x for x in anchors if anchors.count(x) > 1})
        if dup:
            probs.append("页锚重复 %s" % dup)
        if a.pages:
            want = [int(x) for x in a.pages.split(",") if x.strip()]
            miss = [x for x in want if x not in anchors]
            if miss:
                probs.append("页锚缺 %s（实有 %s）" % (miss, anchors))
            extra = [x for x in anchors if x not in want]
            if extra:
                probs.append("页锚越界 %s（本节应为 %s）" % (extra, want))

    for m in re.finditer(r"\\begin\{(%s)\}\[([^\]]*)\]" % "|".join(ITEMS), s):
        if re.search(r"\d+\.\d+", m.group(2)):
            probs.append("条目可选参数写死编号：%r" % m.group(2)[:40])

    for para in [x.strip() for x in re.split(r"\n\s*\n", s) if x.strip()]:
        if len(para) < 120 or CJK.search(para):
            continue
        if para.startswith(("\\begin{", "\\end{", "\\srcpage", "\\[", "\\section")):
            continue
        words = re.findall(r"[A-Za-z]{3,}", para)
        if len(words) > 25:
            probs.append("疑似未译段落（%d 词）：%r" % (len(words), para[:60]))
            break

    for m in re.finditer(r"\\yizhu\{", s):
        seg = s[m.end():m.end() + 12]
        if not re.match(r"(术语背景|原文省略|原文笔误|存疑)", seg):
            probs.append("译注缺类别前缀：%r" % seg[:20])

    body = re.sub(r"\\(srcpage|yizhu|term|todo)\{[^}]*\}", "", s)
    body = re.sub(r"\\(section|subsection)\*?\{[^}]*\}", "", body)
    n_all = len(re.sub(r"\s+", "", body))
    n_cjk = len(CJK.findall(body))
    ratio = n_cjk / n_all if n_all else 0
    if n_all > 400 and ratio < 0.12:
        probs.append("CJK 占比过低：%.2f" % ratio)

    print("== %s  行数 %d  页锚 %s  CJK %.2f" % (p.name, len(raw.splitlines()), anchors, ratio))
    if probs:
        for x in probs:
            print("  -", x)
    else:
        print("  全绿")
    return 0 if not probs else 1


if __name__ == "__main__":
    sys.exit(main())

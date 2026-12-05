# -*- coding: utf-8 -*-
"""译块自检：对比 源码/源文/cNN.tex 与 源码/chunks/cNN.tex。

用法: python tools_check_chunk.py c01
返回码 0 = 通过。
"""
import collections
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = os.path.dirname(os.path.abspath(__file__))
ORIG = os.path.join(ROOT, "源码", "源文")
NEW = os.path.join(ROOT, "源码", "chunks")

MATH_ENVS = {
    "equation", "equation*", "align", "align*", "gather", "gather*",
    "multline", "multline*", "eqnarray", "eqnarray*", "displaymath", "math",
    "xy", "array", "matrix", "pmatrix", "bmatrix", "cases", "split", "aligned",
    "gathered", "subequations", "CD",
}
REF_RE = re.compile(r"\\(?:ref|eqref|pageref|cite)\s*(?:\[[^\]]*\])?\{([^}]*)\}")
LBL_RE = re.compile(r"\\label\{([^}]*)\}")
ENV_RE = re.compile(r"\\(begin|end)\{([A-Za-z*]+)\}")


def read(p):
    return open(p, encoding="utf-8").read()


def drop_comments(t):
    return re.sub(r"(?<!\\)%[^\n]*", "", t)


def scan_math(t):
    """返回 (math_segments, text_without_math)。"""
    segs, out = [], []
    i, n = 0, len(t)
    while i < n:
        c = t[i]
        if c == "\\":
            m = re.match(r"\\begin\{([A-Za-z*]+)\}", t[i:])
            if m and m.group(1) in MATH_ENVS:
                env = m.group(1)
                end = "\\end{%s}" % env
                j = t.find(end, i)
                if j < 0:
                    segs.append(t[i:])
                    i = n
                    continue
                segs.append(t[i:j + len(end)])
                out.append(" ")
                i = j + len(end)
                continue
            if t.startswith("\\[", i):
                j = t.find("\\]", i + 2)
                if j >= 0:
                    segs.append(t[i:j + 2])
                    out.append(" ")
                    i = j + 2
                    continue
            if t.startswith("\\(", i):
                j = t.find("\\)", i + 2)
                if j >= 0:
                    segs.append(t[i:j + 2])
                    out.append(" ")
                    i = j + 2
                    continue
            out.append(t[i:i + 2])
            i += 2
            continue
        if t.startswith("$$", i):
            j = t.find("$$", i + 2)
            if j >= 0:
                segs.append(t[i:j + 2])
                out.append(" ")
                i = j + 2
                continue
        if c == "$":
            j = i + 1
            while j < n:
                if t[j] == "\\":
                    j += 2
                    continue
                if t[j] == "$":
                    break
                j += 1
            segs.append(t[i:j + 1])
            out.append(" ")
            i = j + 1
            continue
        out.append(c)
        i += 1
    return segs, "".join(out)


def norm_math(s):
    """把可译的 \\text/\\mbox/\\emph/\\textbf/\\textit 内容替换为 X。"""
    for cmd in ("text", "mbox", "emph", "textbf", "textit", "textrm", "textnormal"):
        pat = re.compile(r"\\" + cmd + r"\s*\{")
        while True:
            m = pat.search(s)
            if not m:
                break
            k = m.end()
            depth = 1
            while k < len(s) and depth:
                if s[k] == "\\":
                    k += 2
                    continue
                if s[k] == "{":
                    depth += 1
                elif s[k] == "}":
                    depth -= 1
                k += 1
            s = s[:m.start()] + "\u0001X\u0001" + s[k:]
    # 布局型记号不参与“数学内容”比较（断行、间距、gathered 包裹）
    for tok in (r"\begin{gathered}", r"\end{gathered}", r"\\", r"\!", r"\,", r"\;", r"\quad", r"\qquad"):
        s = s.replace(tok, " ")
    return re.sub(r"\s+", "", s)


def strip_bib(t):
    return re.sub(r"\\begin\{thebibliography\}.*?\\end\{thebibliography\}", " ", t, flags=re.S)


def main(cid):
    o = read(os.path.join(ORIG, cid + ".tex"))
    try:
        n = read(os.path.join(NEW, cid + ".tex"))
    except FileNotFoundError:
        print(f"✗ 缺文件 源码/chunks/{cid}.tex")
        return 1
    fails = []

    LAYOUT_ENVS = {"gathered", "split", "aligned", "alignedat", "multlined"}
    eo = [e for e in ENV_RE.findall(drop_comments(o)) if e[1] not in LAYOUT_ENVS]
    en = [e for e in ENV_RE.findall(drop_comments(n)) if e[1] not in LAYOUT_ENVS]
    if eo != en:
        fails.append(f"环境序列不一致：源 {len(eo)} 个 / 译 {len(en)} 个；"
                     f"首个差异 {next(((a, b) for a, b in zip(eo, en) if a != b), '长度不同')}")

    lo, ln = LBL_RE.findall(o), LBL_RE.findall(n)
    if lo != ln:
        fails.append(f"label 序列不一致：{set(lo) ^ set(ln) or '顺序不同'}")

    ro = [m.group(1) for m in REF_RE.finditer(o)]
    rn = [m.group(1) for m in REF_RE.finditer(n)]
    if ro != rn:
        fails.append(f"ref/cite 序列不一致：{set(ro) ^ set(rn) or '顺序不同'}")

    so, _ = scan_math(drop_comments(o))
    sn, _ = scan_math(drop_comments(n))
    co = collections.Counter(norm_math(x) for x in so)
    cn = collections.Counter(norm_math(x) for x in sn)
    if co != cn:
        miss = list((co - cn).items())[:6]
        extra = list((cn - co).items())[:6]
        fails.append(f"数学片段不一致：源 {len(so)} 段 / 译 {len(sn)} 段；缺 {miss}；多 {extra}")
    if drop_comments(o).count("$") % 2 != drop_comments(n).count("$") % 2:
        fails.append("$ 数为奇数，可能有未闭合数学")

    body = strip_bib(drop_comments(n)) if cid in ("c12", "c13") else drop_comments(n)
    _, text = scan_math(body)
    text = re.sub(r"\\[A-Za-z@]+\*?(\[[^\]]*\])?", " ", text)
    text = re.sub(r"[{}]", " ", text)
    for m in re.finditer(r"\b[A-Za-z]{2,}(?:\s+[A-Za-z]{2,}){4,}", text):
        fails.append(f"疑似整段英文：{m.group(0)[:80]!r}")
        break

    for pat in ("TODO", "FIXME", "待补", "待核", "XXX", "???"):
        if pat in n:
            fails.append(f"残留标记 {pat}")

    bare = re.sub(r"\$[^$]*\$", "", n)
    bad = re.findall(r"[\u4e00-\u9fff][,;:!?][\u4e00-\u9fff]", bare)
    if bad:
        fails.append(f"汉字间半角标点 {len(bad)} 处，如 {bad[:3]}")

    notes = len(re.findall(r"\\zhnote\s*\{", n))
    if notes < 2:
        fails.append(f"译注只有 {notes} 条（要求 2–3）")
    if notes > 4:
        fails.append(f"译注 {notes} 条（要求 2–3，最多 4）")

    cjk = len(re.findall(r"[\u4e00-\u9fff]", n))
    print(f"{cid}: {len(n.splitlines())} 行 / 汉字 {cjk} / 数学段 {len(sn)} / 译注 {notes}")
    if fails:
        print("✗ 未通过：")
        for f in fails:
            print("  -", f)
        return 1
    print("✓ 通过：环境、label、ref/cite、数学片段一致；无英文残留；标点合格")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))

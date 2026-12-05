#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""译块自查：比对 原文块 与 译文块，输出可读报告。

用法:
    python tools_verify_chunk.py <原文块.tex> <译文块.tex> [--min-note 2] [--max-note 4]

检查项（任一 FAIL 即退出码 1）:
  1. 数学片段多重集（$…$、$$…$$、\\(…\\)、\\[…\\]、公式/图环境体）逐条对齐；
     \\text{}/\\mbox{}/\\emph{} 等「人话」内容用占位符归一，只比数学骨架。
  2. 环境 begin/end 序列、\\label 序列、\\ref/\\eqref 序列、\\cite 序列逐项一致。
  3. 行数（±40% 内）、未转义 $ 奇偶、\\begin/\\end 配对。
  4. \\zhnote 条数与来源标记。
  5. 中文之间不得出现半角标点 , ; : ! ?
  6. 残留：TODO/FIXME/待补/待核/XXX/??? 与「重生」。
  7. 提示（不判错）：疑似未译的英文长串、汉字数。
"""
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass
import unicodedata
from collections import Counter

CJK = re.compile(r"[\u4e00-\u9fff]")
MATH_ENVS = ("equation", "equation*", "align", "align*", "gather", "gather*",
             "gathered", "multline", "split", "cases", "matrix", "pmatrix",
             "bmatrix", "vmatrix", "array", "xymatrix", "tikzpicture", "CD")
TEXT_CMDS = ("text", "mbox", "emph", "textbf", "textit", "textup", "textnormal",
             "textsc", "intertext", "hbox", "textrm", "textsf", "texttt")


def read(p):
    with open(p, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def _find_group(s, i):
    """s[i] 应为 '{'，返回配对 '}' 之后的位置。"""
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == "\\":
            j += 2
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return j + 1
        j += 1
    return len(s)


def normalize(seg):
    """把公式里的人话命令内容替换为占位符，压平空白。"""
    out = []
    i = 0
    while i < len(seg):
        if seg[i] == "\\":
            m = re.match(r"\\([A-Za-z]+)", seg[i:])
            if m and m.group(1) in TEXT_CMDS:
                j = i + len(m.group(0))
                while j < len(seg) and seg[j] in " \t\n":
                    j += 1
                if j < len(seg) and seg[j] == "{":
                    k = _find_group(seg, j)
                    out.append("\\" + m.group(1) + "{TXT}")
                    i = k
                    continue
            out.append(seg[i:i + 2] if i + 1 < len(seg) else seg[i])
            i += 2
            continue
        out.append(seg[i])
        i += 1
    s = "".join(out)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def math_segments(text):
    """抽取数学片段：$…$、$$…$$、\\(…\\)、\\[…\\]、公式/图环境体。"""
    segs = []
    i = 0
    n = len(text)
    while i < n:
        c = text[i]
        if c == "\\" and i + 1 < n:
            nxt = text[i + 1]
            if nxt == "[":
                j = text.find("\\]", i + 2)
                if j < 0:
                    j = n
                segs.append(text[i:j + 2])
                i = j + 2
                continue
            if nxt == "(":
                j = text.find("\\)", i + 2)
                if j < 0:
                    j = n
                segs.append(text[i:j + 2])
                i = j + 2
                continue
            m = re.match(r"\\begin\{([A-Za-z*]+)\}", text[i:])
            if m and m.group(1) in MATH_ENVS:
                env = m.group(1)
                end = text.find("\\end{%s}" % env, i)
                end = n if end < 0 else end + len("\\end{%s}" % env)
                segs.append(text[i:end])
                i = end
                continue
            i += 2
            continue
        if c == "$":
            if text.startswith("$$", i):
                j = text.find("$$", i + 2)
                j = n if j < 0 else j
                segs.append(text[i:j + 2])
                i = j + 2
            else:
                j = i + 1
                while j < n:
                    if text[j] == "\\":
                        j += 2
                        continue
                    if text[j] == "$":
                        break
                    j += 1
                segs.append(text[i:j + 1])
                i = j + 1
            continue
        i += 1
    return segs


def seq(pattern, text, flags=0):
    return [m.group(1) for m in re.finditer(pattern, text, flags)]


def notes(text):
    """返回 \\zhnote{…} 的内容列表。"""
    res = []
    for m in re.finditer(r"\\zhnote\s*\{", text):
        i = text.find("{", m.start())
        j = _find_group(text, i)
        res.append(text[i + 1:j - 1])
    return res


def linewise_ascii(text):
    """疑似未译：去掉数学后仍含 ≥5 个英文单词的行。"""
    t = re.sub(r"\$[^$]*\$", " ", text)
    bad = []
    for ln in t.splitlines():
        words = re.findall(r"[A-Za-z][A-Za-z'\-]+", re.sub(r"\\[A-Za-z]+", " ", ln))
        if len(words) >= 5:
            bad.append(ln.strip()[:100])
    return bad


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    src_p, out_p = sys.argv[1], sys.argv[2]
    min_note, max_note = 2, 4
    if "--min-note" in sys.argv:
        min_note = int(sys.argv[sys.argv.index("--min-note") + 1])
    if "--max-note" in sys.argv:
        max_note = int(sys.argv[sys.argv.index("--max-note") + 1])
    src, out = read(src_p), read(out_p)
    fails, warns = [], []

    # 1. 数学片段多重集
    cs = Counter(normalize(s) for s in math_segments(src))
    co = Counter(normalize(s) for s in math_segments(out))
    missing = cs - co
    extra = co - cs
    if missing:
        fails.append("数学片段缺/改 %d 处" % sum(missing.values()))
        for k, v in list(missing.items())[:6]:
            print("  [缺] x%d  %s" % (v, k[:160].replace("\n", " ")))
    if extra:
        fails.append("数学片段多出/改动 %d 处" % sum(extra.values()))
        for k, v in list(extra.items())[:6]:
            print("  [多] x%d  %s" % (v, k[:160].replace("\n", " ")))

    # 2. 序列
    for name, pat in (("\\begin", r"\\begin\{([^}]+)\}"), ("\\end", r"\\end\{([^}]+)\}"),
                      ("\\label", r"\\label\{([^}]+)\}"),
                      ("\\ref/\\eqref", r"\\(?:ref|eqref)\s*\{([^}]+)\}"),
                      ("\\cite", r"\\cite[a-z]*\s*(?:\[[^\]]*\])?\{([^}]+)\}")):
        a, b = seq(pat, src), seq(pat, out)
        if a != b:
            fails.append("%s 序列不一致（原文 %d 个 / 译文 %d 个）" % (name, len(a), len(b)))
            for i, (x, y) in enumerate(zip(a, b)):
                if x != y:
                    print("  [%s] 第 %d 项: 原文 %s ≠ 译文 %s" % (name, i + 1, x, y))
                    break
            if len(a) != len(b):
                sa, sb = Counter(a), Counter(b)
                d1, d2 = sa - sb, sb - sa
                if d1:
                    print("   仅在原文:", list(d1)[:8])
                if d2:
                    print("   仅在译文:", list(d2)[:8])

    # 3. 行数与配对
    la, lb = src.count("\n") + 1, out.count("\n") + 1
    if abs(lb - la) > max(8, 0.4 * la):
        warns.append("行数差得较多: 原文 %d 行, 译文 %d 行" % (la, lb))
    dollars = len(re.findall(r"(?<!\\)\$", out)) - 2 * len(re.findall(r"\$\$", out))
    if dollars % 2:
        fails.append("译文未转义 $ 个数为奇数(%d)，公式未闭合" % dollars)
    nb, ne = out.count("\\begin{"), out.count("\\end{")
    if nb != ne:
        fails.append("译文 \\begin{%d} 与 \\end{%d} 不配对" % (nb, ne))

    # 4. 译注
    ns = notes(out)
    if not (min_note <= len(ns) <= max_note):
        fails.append("\\zhnote 条数 %d，要求 %d–%d 条" % (len(ns), min_note, max_note))
    for k, n in enumerate(ns):
        if not any(t in n for t in ("[来源：", "[译者按", "[依据：")):
            fails.append("第 %d 条译注缺 [来源：]/[译者按] 标记" % (k + 1))

    # 5. 半角标点
    bare = re.sub(r"\$[^$]*\$", " ", out)
    for m in re.finditer(r"[\u4e00-\u9fff][,;:!?][\u4e00-\u9fff]", bare):
        line = bare[:m.start()].count("\n") + 1
        fails.append("中文之间用了半角标点（第 %d 行：…%s…）" % (line, bare[max(0, m.start() - 12):m.end() + 12]))

    # 6. 残留
    for kw in ("TODO", "FIXME", "待补", "待核", "XXX", "???", "重生"):
        if kw in out:
            fails.append("残留「%s」" % kw)

    # 7. 提示
    sus = linewise_ascii(out)
    if sus:
        warns.append("疑似未译的英文长句 %d 行，例:" % len(sus))
        for s in sus[:5]:
            print("  [疑英]", s)
    cjk = len(CJK.findall(out))
    print("  汉字数: %d，译注 %d 条，行数 %d→%d" % (cjk, len(ns), la, lb))

    print("=" * 60)
    for w in warns:
        print("[提醒] " + w)
    if fails:
        print("未通过（%d 项）:" % len(fails))
        for f in fails:
            print("  ✗ " + f)
        return 1
    print("通过：数学片段/环境/编号序列逐项一致，译注与标点无问题。")
    return 0


if __name__ == "__main__":
    sys.exit(main())

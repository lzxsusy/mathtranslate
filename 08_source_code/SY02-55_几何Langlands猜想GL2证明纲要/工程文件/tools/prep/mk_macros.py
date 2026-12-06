# -*- coding: utf-8 -*-
"""从底本 preamble 抽取符号宏，生成 macros.tex（全部用 \\def 发射，避免重复定义冲突）。"""
import argparse
import re
from pathlib import Path

# 这些不放行：交叉引用宏（正文里会被替换成文字编号）、结构性宏（我们自行定义）
DROP = {"thenotation", "propconstrref", "lemconstrref", "thmref", "qthmref", "qlemref",
        "secref", "lemref", "propref", "corref", "conjref", "remref", "questref",
        "Eisref", "claimref", "eqref", "ref", "label", "cite", "nc", "renc",
        "ssec", "sssec", "section", "subsection", "subsubsection", "paragraph"}

KNOWN = set("""on ol wt bf it rm sf tt cal mathcal mathbb mathfrak mathsf mathtt mathrm
operatorname text textbf textit mathbf mathit binom frac sqrt left right big Big bigl
bigr Bigl Bigr underset overset stackrel to mapsto hookrightarrow twoheadrightarrow
rightarrow longrightarrow Rightarrow Leftarrow leftrightarrow Leftrightarrow
longleftrightarrow implies iff xrightarrow xleftarrow colon mid vert Vert langle rangle
lceil rceil lfloor rfloor lbrace rbrace lbrack rbrack backslash quad qquad hspace vspace
noindent par newline hline cline sum prod int otimes boxtimes times cdot ldots dots cdots
vdots ddots partial nabla infty emptyset varnothing subset supset subseteq supseteq cup cap
setminus cong simeq sim approx neq leq geq ll gg pm mp ast star circ bullet lhd rhd leadsto
phantom hfill hbox mbox raisebox rule color textcolor emph underline""".split())


def find_group(s, i):
    """s[i] 应为 '{'，返回 (start, end_exclusive_of_body, end_pos) 或 (-1,-1,-1)"""
    if i >= len(s) or s[i] != "{":
        return -1, -1, -1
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
                return i, i + 1, j + 1
        j += 1
    return -1, -1, -1


def clean_body(body, defs):
    out = []
    i = 0
    while i < len(body):
        c = body[i]
        if c == "\\":
            m = re.match(r"\\([A-Za-z]+|.)", body[i:])
            if not m:
                i += 1
                continue
            nm = m.group(1)
            if len(nm) > 1 and nm in ("ref", "eqref", "cite", "label", "nocite", "pageref"):
                i += len(m.group(0))
                continue
            out.append(m.group(0))
            i += len(m.group(0))
            continue
        out.append(c)
        i += 1
    return "".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    src = Path(a.src).read_text(encoding="utf-8", errors="replace")
    m = re.search(r"\\begin\{document\}", src)
    pre = src[: m.start()] if m else src[:60000]
    pre = re.sub(r"(?m)(?<!\\)%.*$", "", pre)

    pat = re.compile(r"\\(nc|newcommand|renewcommand|def)\s*")
    defs = {}   # name -> body
    order = []
    line_of = {}
    for mt in pat.finditer(pre):
        kind = mt.group(1)
        j = mt.end()
        brace_form = False
        if j < len(pre) and pre[j] == "{":
            # 可能是 \newcommand{\name} 形式
            k = j + 1
            while k < len(pre) and pre[k] in " \t":
                k += 1
            if k < len(pre) and pre[k] == "\\":
                j = k + 1
                brace_form = True
        if j < len(pre) and pre[j] == "\\":
            j += 1
        nm = re.match(r"([A-Za-z]+)", pre[j:])
        if not nm:
            continue
        name = nm.group(1)
        j += len(name)
        if brace_form and j < len(pre) and pre[j] == "}":
            j += 1
        # 可选参数个数
        while j < len(pre) and pre[j] in " \t\n":
            j += 1
        if j < len(pre) and pre[j] == "[":
            e = pre.find("]", j)
            if e < 0:
                continue
            nargs = pre[j + 1 : e]
            if nargs.strip().isdigit() and int(nargs.strip()) > 0:
                continue
            j = e + 1
        while j < len(pre) and pre[j] in " \t\n":
            j += 1
        s, b0, e = find_group(pre, j)
        if s < 0:
            continue
        body = pre[b0:e - 1]
        if "#" in body:
            continue
        if name in DROP:
            continue
        line_of[name] = pre[: mt.start()].count("\n") + 1
        if name not in defs:
            order.append(name)
        defs[name] = body

    body_txt = src[m.end():] if m else ""
    subs = set(re.findall(r"[_^]\\([A-Za-z]+)", body_txt))

    out = ["%% macros.tex — 自动抽取自底本源文件（1302.2506/source_fixed.tex）的符号宏。",
           "%% 请勿手改；如需新增，写在各节文件里或另行定义。",
           ""]
    kept = 0
    for name in order:
        body = clean_body(defs[name], defs)
        if name in subs and not body.lstrip().startswith("{"):
            body = "{%s}" % body
        out.append("\\def\\%s{%s}" % (name, body))
        kept += 1
    Path(a.out).write_text("\n".join(out) + "\n", encoding="utf-8")
    print("宏 %d 个 → %s" % (kept, a.out))


if __name__ == "__main__":
    main()

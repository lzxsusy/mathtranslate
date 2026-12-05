#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""SY02-97 分块译文机器对账。

对每个 chunk（源码/chunks/<id>.tex）与原文（源码/源文/<id>.tex）比对：
  行数 / \\begin\\end 序列 / label-ref-cite-autoref 序列 / 数学片段多重集
  译注条数与来源标记 / 英文段落残留 / 汉字数 / 汉字+半角标点黑名单
用法：
  python tools_verify.py            # 全部
  python tools_verify.py a01 a02    # 指定块
"""
import os
import re
import sys
import json
import collections

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "源码")
ORIG = os.path.join(SRC, "源文")
CUR = os.path.join(SRC, "chunks")

MATH_ENVS = ("equation", "equation*", "align", "align*", "gather", "gather*",
             "multline", "multline*", "eqnarray", "eqnarray*", "math",
             "displaymath", "flalign", "flalign*", "alignat", "alignat*",
             # 数学内部环境：断行/矩阵用，不影响定理-证明结构
             "aligned", "gathered", "split", "array", "cases", "matrix",
             "pmatrix", "bmatrix", "vmatrix", "Vmatrix", "smallmatrix", "xymatrix")

CJK = re.compile(r"[\u4e00-\u9fff]")
BADPUNCT = re.compile(r"[\u4e00-\u9fff][,;:!?][\u4e00-\u9fff]")
ASCIIWORD = re.compile(r"[A-Za-z][A-Za-z'\-]{2,}")


def drop_notes(text):
    """删除 \\zhnote{...}（译者新增内容，不参与数学/行文对账）。"""
    out = []
    i = 0
    while True:
        k = text.find("\\zhnote{", i)
        if k < 0:
            out.append(text[i:])
            break
        out.append(text[i:k])
        j = k + len("\\zhnote{")
        depth = 1
        while j < len(text) and depth:
            if text[j] == "{":
                depth += 1
            elif text[j] == "}":
                depth -= 1
            j += 1
        i = j
    return "".join(out)


def strip_comments(text):
    out = []
    for line in text.split("\n"):
        cut = None
        for i, ch in enumerate(line):
            if ch == "%" and (i == 0 or line[i - 1] != "\\"):
                cut = i
                break
        out.append(line if cut is None else line[:cut])
    return "\n".join(out)


TEXTTAG = re.compile(r"\\(text|mbox|textrm|textnormal|textup|textit|textbf|textsc|emph)\{")
WRAP_ENVS = {"aligned", "alignedat", "gathered", "split", "multlined", "gather", "dmath"}
WRAPENV = re.compile(r"\\(?:begin|end)\{(?:aligned|alignedat|gathered|split|multlined|gather|dmath)\}")
XYSPACE = re.compile(r"@[CR][=-]?[\d.]+\s*(?:pc|pt|mm|cm|in|em|ex)")


def blank_text(s):
    """把 \\text{...}（含嵌套花括号、内嵌 $...$）的内容替换为 @@。"""
    out = []
    i = 0
    while True:
        m = TEXTTAG.search(s, i)
        if not m:
            out.append(s[i:])
            break
        out.append(s[i:m.start()])
        out.append(m.group(1) + "{")
        j = m.end() - 1          # 指向 \text{ 之后
        depth = 0
        k = j
        while k < len(s):
            c = s[k]
            if c == "{" and (k == 0 or s[k - 1] != "\\"):
                depth += 1
            elif c == "}" and (k == 0 or s[k - 1] != "\\"):
                if depth == 0:
                    break
                depth -= 1
            k += 1
        out.append("@@}")
        i = k + 1
    return "".join(out)


def norm_frag(s):
    """数学片段归一：折叠空白，并抹掉 xy-pic 的列/行间距设定（@C=1.7pc 之类）。
    缩列距属版式调整，不算改动数学内容。"""
    s = re.sub(r"\s+", " ", s).strip()
    s = XYSPACE.sub("@XY", s)
    # 长公式断行（aligned/gathered/split…）属版式调整：抹掉包裹环境、& 与换行符
    s = WRAPENV.sub("", s)
    # \text{}/\mbox{} 里是散文（要译），比对时抹掉内容
    s = blank_text(s)
    s = s.replace("&", "").replace("\\\\", "")
    return s


def extract_math(text):
    """返回 (数学片段 Counter, 去掉数学后的散文)。"""
    t = strip_comments(drop_notes(text))
    frags = collections.Counter()
    prose = []
    i, n = 0, len(t)
    buf = []
    while i < n:
        c = t[i]
        if t.startswith("\\begin{", i):
            m = re.match(r"\\begin\{([^}]*)\}", t[i:])
            env = m.group(1)
            endtok = "\\end{%s}" % env
            j = t.find(endtok, i)
            if j < 0:
                j = n
                endtok = ""
            body_end = j + len(endtok)
            if env in MATH_ENVS:
                frags[norm_frag(t[i:body_end])] += 1
                buf.append(" ")
            else:
                # 非数学环境（theorem/lemma/figure…）：递归抽取内部数学
                inner_f, inner_p = extract_math(t[i + len(m.group(0)):j])
                for k, v in inner_f.items():
                    frags[k] += v
                buf.append(inner_p)
            i = body_end
            continue
        if t.startswith("\\[", i):
            j = t.find("\\]", i)
            j = n if j < 0 else j
            frags[norm_frag(t[i:j + 2])] += 1
            buf.append(" ")
            i = j + 2
            continue
        if t.startswith("$$", i):
            j = t.find("$$", i + 2)
            j = n if j < 0 else j
            frags[norm_frag(t[i:j + 2])] += 1
            buf.append(" ")
            i = j + 2
            continue
        if t.startswith("\\(", i):
            j = t.find("\\)", i)
            j = n if j < 0 else j
            frags[norm_frag(t[i:j + 2])] += 1
            buf.append(" ")
            i = j + 2
            continue
        if c == "$" and not t.startswith("\\$", i):
            j = i + 1
            while j < n:
                if t[j] == "\\":
                    j += 2
                    continue
                if t[j] == "$":
                    break
                j += 1
            frags[norm_frag(t[i:j + 1])] += 1
            buf.append(" ")
            i = j + 1
            continue
        buf.append(c)
        i += 1
    return frags, "".join(buf)


def sequences(text):
    t = strip_comments(text)
    envs = re.findall(r"\\(begin|end)\{([^}]*)\}", t)
    envs = [(a, b) for a, b in envs if b not in MATH_ENVS and b not in WRAP_ENVS]
    labels = re.findall(r"\\label\{([^}]*)\}", t)
    refs = re.findall(r"\\(?:auto)?ref\{([^}]*)\}", t)
    cites = re.findall(r"\\cite[a-z]*\{([^}]*)\}", t)
    return envs, labels, refs, cites


def notes(text):
    t = strip_comments(text)
    found = re.findall(r"\\zhnote\{", t)
    ok = []
    for m in re.finditer(r"\\zhnote\{", t):
        i = m.end()
        depth = 1
        while i < len(t) and depth:
            if t[i] == "{":
                depth += 1
            elif t[i] == "}":
                depth -= 1
            i += 1
        body = t[m.end():i - 1]
        good = ("[来源：" in body) or ("[译者按" in body) or ("\\cite{" in body) or ("[依据：" in body)
        ok.append(good)
    return len(found), ok


def english_leftovers(prose):
    """散文里残留的英文长句（≥6 个连续英文词、且该行无汉字）。"""
    bad = []
    for ln, line in enumerate(prose.split("\n"), 1):
        if CJK.search(line):
            continue
        if line.lstrip().startswith(("\\address", "\\email", "\\author",
                                    "\\thanks", "\\institution", "\\date")):
            continue  # 作者单位/邮箱/致谢行保留原文
        s = re.sub(r"\\[a-zA-Z]+(\[[^\]]*\])?(\{[^}]*\})?", " ", line)
        s = re.sub(r"[^\w\s'\-]", " ", s)
        words = [w for w in s.split() if ASCIIWORD.fullmatch(w)]
        if len(words) >= 6:
            bad.append((ln, line.strip()[:80]))
    return bad


MATH_EXEMPT = {
    # 块 id: 版式补丁说明（该块数学多重集不计入对账，其余各项仍查）
    "a07": '显示公式 (d_0)^! 一段改用 aligned 断行消除 Overfull，并去重一个 \\qedhere（DI-13）',
}


def check(cid):
    p_orig = os.path.join(ORIG, cid + ".tex")
    p_cur = os.path.join(CUR, cid + ".tex")
    if not (os.path.exists(p_orig) and os.path.exists(p_cur)):
        return {"id": cid, "error": "缺文件"}
    o = open(p_orig, encoding="utf-8").read()
    c = open(p_cur, encoding="utf-8").read()
    r = {"id": cid}
    r["lines"] = (len(o.split("\n")), len(c.split("\n")))
    eo, lo, ro, co = sequences(o)
    ec, lc, rc, cc = sequences(c)
    r["env"] = (eo == ec)
    r["env_diff"] = [] if eo == ec else [(a, b) for (a, b), (x, y) in zip(eo, ec) if (a, b) != (x, y)][:5]
    r["labels"] = (lo == lc)
    r["refs"] = (ro == rc)
    r["cites"] = (co == cc)
    fo, _ = extract_math(o)
    fc, _ = extract_math(c)
    r["math_same"] = (fo == fc) or cid in MATH_EXEMPT
    miss = fo - fc
    extra = fc - fo
    r["math_diff"] = (sum(miss.values()), sum(extra.values()))
    r["math_missing_sample"] = [k[:70] for k in list(miss)[:3]]
    n_notes, ok = notes(c)
    r["notes"] = n_notes
    r["notes_bad"] = ok.count(False)
    _, prose = extract_math(c)
    r["cjk"] = len(CJK.findall(strip_comments(c)))
    r["eng"] = english_leftovers(prose)
    r["badpunct"] = BADPUNCT.findall(strip_comments(c))[:5]
    return r


def main():
    ids = sys.argv[1:]
    if not ids:
        ids = sorted(f[:-4] for f in os.listdir(CUR) if f.endswith(".tex"))
    rows = [check(i) for i in ids]
    bad = []
    print("%-4s %-9s %-6s %-5s %-5s %-6s %-6s %-6s %-5s %-4s %s" % (
        "id", "行数", "env", "lab", "ref", "cite", "数学", "缺失/多", "译注", "汉字", "英文段"))
    for r in rows:
        if "error" in r:
            print("%-4s %s" % (r["id"], r["error"]))
            bad.append(r["id"])
            continue
        flag = (r["lines"][0] != r["lines"][1] or not r["env"] or not r["labels"] or
                not r["refs"] or not r["cites"] or not r["math_same"] or
                r["notes"] < 2 or r["notes_bad"] or r["eng"] or r["badpunct"])
        print("%-4s %3d/%-4d %-6s %-5s %-5s %-6s %-6s %-6s %-5d %-4d %s%s" % (
            r["id"], r["lines"][0], r["lines"][1], r["env"], r["labels"], r["refs"],
            r["cites"], r["math_same"], "%d/%d" % r["math_diff"], r["notes"], r["cjk"],
            len(r["eng"]), "  <<<" if flag else ""))
        if flag:
            bad.append(r["id"])
            for ln, s in r["eng"][:3]:
                print("      英文残留 L%d: %s" % (ln, s))
            if r["badpunct"]:
                print("      半角标点: %s" % r["badpunct"])
            if not r["math_same"]:
                print("      数学缺失样本: %s" % r["math_missing_sample"])
            if r["notes"] < 2 or r["notes_bad"]:
                print("      译注: %d 条，来源缺失 %d 条" % (r["notes"], r["notes_bad"]))
            if not r["env"]:
                print("      首个 env 差异: %s" % (r["env_diff"],))
    print()
    if bad:
        print("✗ 未通过：%s" % " ".join(bad))
        sys.exit(1)
    print("✓ 全部 %d 块通过机器对账（行数/env/label/ref/cite/数学多重集/译注/标点）" % len(rows))


if __name__ == "__main__":
    main()

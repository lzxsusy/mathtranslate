# -*- coding: utf-8 -*-
r"""逐块质检：对照 工程文件/work/src_chunks/chNN_src.tex 检查 源码/chunks/chNN.tex。

检查项：
  1 环境配对（每种 \begin{X} 与 \end{X} 计数相等，且与原文同数）
  2 \label 序列一致（严格按序）
  3 \ref / \eqref / \pageref 多重集一致（译注内的引用不计）
  4 \cite 多重集一致
  5 行间公式条数一致（\[ 计数、equation/align/gather/multline/tikzcd 环境数、$$ 计数）
  6 行内 $…$ 对数一致
  7 章节命令数与 \item 数一致
  8 数学环境内不得出现汉字（\text/\mbox/\emph 等参数除外）
  9 汉字之间不得用半角 , ; : ! ?
 10 \zhnote 条数 2–3 且带 [来源：/[译者按/\[依据：/\cite
 11 无 TODO/FIXME/待补/待核/XXX/???
用法：python tools_checkchunks.py [ch01 ch02 ...]
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "工程文件", "work", "src_chunks")
DST = os.path.join(ROOT, "源码", "chunks")

ENV_MATH = (
    "equation", "equation*", "align", "align*", "gather", "gather*",
    "multline", "multline*", "eqnarray", "eqnarray*", "alignat", "alignat*",
    "tikzcd", "array", "matrix", "pmatrix", "bmatrix", "vmatrix", "cases",
    "split", "aligned", "gathered", "alignedat",
)
ENV_THM = ("thm", "prop", "lem", "cor", "conj", "question", "speculation",
           "defn", "example", "rmk", "proof")
TEXT_MACROS = ("text", "mbox", "emph", "mathrm", "textnormal", "operatorname",
               "textit", "textbf", "textsf", "textrm", "hbox")
HAN = re.compile(r"[\u4e00-\u9fff]")


def strip_comment(line):
    out = []
    i = 0
    while i < len(line):
        c = line[i]
        if c == "\\" and i + 1 < len(line):
            out.append(line[i:i + 2])
            i += 2
            continue
        if c == "%":
            break
        out.append(c)
        i += 1
    return "".join(out)


LAYOUT_ENVS = {"gathered", "aligned", "split"}

def strip_macro_calls(s, name):
    """删掉所有 \\name{...} 的平衡花括号参数（连同命令本身）。"""
    out = []
    i = 0
    n = len(s)
    pat = "\\" + name
    while i < n:
        if s.startswith(pat, i) and (i + len(pat) >= n or not s[i + len(pat)].isalpha()):
            j = i + len(pat)
            while j < n and s[j] in " \n\t":
                j += 1
            if j < n and s[j] == "{":
                depth = 0
                k = j
                while k < n:
                    if s[k] == "\\":
                        k += 2
                        continue
                    if s[k] == "{":
                        depth += 1
                    elif s[k] == "}":
                        depth -= 1
                        if depth == 0:
                            k += 1
                            break
                    k += 1
                i = k
                continue
        out.append(s[i])
        i += 1
    return "".join(out)


def expand_be(s):
    """把源文自定义宏 \\be/\\ee（eqnarray 的简写）展开成标准环境名，便于逐环境核对。
    只用于审计用的文本副本，不改写源文件；\\be 等定义本身在 main.tex 前导区。"""
    s = re.sub(r"\\bea(?![A-Za-z])", r"\\begin{eqnarray}", s)
    s = re.sub(r"\\eea(?![A-Za-z])", r"\\end{eqnarray}", s)
    s = re.sub(r"\\be(?![A-Za-z])", r"\\begin{eqnarray}", s)
    s = re.sub(r"\\ee(?![A-Za-z])", r"\\end{eqnarray}", s)
    return s


def load(path):
    with open(path, encoding="utf-8") as f:
        raw = f.read()
    return raw, expand_be("\n".join(strip_comment(l) for l in raw.split("\n")))


def seq(pat, text):
    return re.findall(pat, text)


def env_count(text, name):
    return (len(re.findall(r"\\begin\{" + re.escape(name) + r"\}", text)),
            len(re.findall(r"\\end\{" + re.escape(name) + r"\}", text)))


def remove_macro_args(s):
    """去掉 \text{...} 等宏的平衡花括号参数（保留命令本身之外的内容）。"""
    out = []
    i = 0
    n = len(s)
    while i < n:
        hit = None
        for mac in TEXT_MACROS:
            pat = "\\" + mac
            if s.startswith(pat, i) and (i + len(pat) >= n or not s[i + len(pat)].isalpha()):
                hit = pat
                break
        if hit:
            j = i + len(hit)
            while j < n and s[j] in " \n\t":
                j += 1
            if j < n and s[j] == "[":
                depth = 0
                while j < n:
                    if s[j] == "[":
                        depth += 1
                    elif s[j] == "]":
                        depth -= 1
                        if depth == 0:
                            j += 1
                            break
                    j += 1
            if j < n and s[j] == "{":
                depth = 0
                k = j
                while k < n:
                    if s[k] == "\\":
                        k += 2
                        continue
                    if s[k] == "{":
                        depth += 1
                    elif s[k] == "}":
                        depth -= 1
                        if depth == 0:
                            k += 1
                            break
                    k += 1
                i = k
                continue
        out.append(s[i])
        i += 1
    return "".join(out)


def inline_math(text):
    t = re.sub(r"\$\$(.+?)\$\$", "", text, flags=re.S)
    t = re.sub(r"\\\[(.+?)\\\]", "", t, flags=re.S)
    return [re.sub(r"\s+", "", x) for x in
            re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", t, re.S)]


def math_segments(text):
    segs = []
    for m in re.finditer(r"\$\$(.+?)\$\$", text, re.S):
        segs.append(m.group(1))
    t2 = re.sub(r"\$\$(.+?)\$\$", "", text, flags=re.S)
    for m in re.finditer(r"\\\[(.+?)\\\]", t2, re.S):
        segs.append(m.group(1))
    t3 = re.sub(r"\\\[(.+?)\\\]", "", t2, flags=re.S)
    t4 = t3
    for name in ENV_MATH:
        pat = r"\\begin\{" + re.escape(name) + r"\}(.+?)\\end\{" + re.escape(name) + r"\}"
        for m in re.finditer(pat, t4, re.S):
            segs.append(m.group(1))
        t4 = re.sub(r"\\begin\{" + re.escape(name) + r"\}.+?\\end\{" + re.escape(name) + r"\}",
                    "", t4, flags=re.S)
    for m in re.finditer(r"(?<!\\)\$(.+?)(?<!\\)\$", t4, re.S):
        segs.append(m.group(1))
    return segs


def check_chunk(cid):
    src_path = os.path.join(SRC, cid + "_src.tex")
    dst_path = os.path.join(DST, cid + ".tex")
    problems = []
    if not os.path.exists(dst_path):
        return ["缺文件 " + dst_path], []
    s_raw, s = load(src_path)
    d_raw, d = load(dst_path)
    d_body = strip_macro_calls(d, "zhnote")

    for name in ENV_MATH + ENV_THM:
        b1, e1 = env_count(s, name)
        b2, e2 = env_count(d, name)
        if b2 != e2:
            problems.append("环境 %s: begin=%d end=%d 不配对" % (name, b2, e2))
        if name in LAYOUT_ENVS:
            continue
        if b2 != b1:
            problems.append("环境 %s: 原文 %d 个，译文 %d 个" % (name, b1, b2))

    a = seq(r"\\label\{([^}]*)\}", s)
    b = seq(r"\\label\{([^}]*)\}", d)
    if a != b:
        problems.append("label 序列不一致：%d vs %d" % (len(a), len(b)))
    for label, pat in (("ref", r"\\ref\{([^}]*)\}"),
                       ("eqref", r"\\eqref\{([^}]*)\}"),
                       ("pageref", r"\\pageref\{([^}]*)\}")):
        a = seq(pat, s)
        b = seq(pat, d_body)
        if sorted(a) != sorted(b):
            diff = [x for x in b if x not in a] or [x for x in a if x not in b]
            problems.append("%s 多重集不一致：原文 %d 个，译文 %d 个（差异 %r）"
                            % (label, len(a), len(b), diff[:6]))
    a = seq(r"\\cite(?:\[[^\]]*\])?\{([^}]*)\}", s)
    b = seq(r"\\cite(?:\[[^\]]*\])?\{([^}]*)\}", d)
    if sorted(a) != sorted(b):
        problems.append("cite 多重集不一致：%r vs %r" % (a, b))

    if s.count("\\[") != d.count("\\["):
        problems.append("行间公式 \\[ 条数：原文 %d，译文 %d" % (s.count("\\["), d.count("\\[")))
    if s.count("\\]") != d.count("\\]"):
        problems.append("\\] 条数不一致")
    for name in ("equation", "align", "gather", "multline", "eqnarray", "tikzcd"):
        b1, _ = env_count(s, name)
        b2, _ = env_count(d, name)
        if b1 != b2:
            problems.append("行间环境 %s：原文 %d，译文 %d" % (name, b1, b2))
    if s.count("$$") != d.count("$$"):
        problems.append("$$ 计数：原文 %d，译文 %d" % (s.count("$$"), d.count("$$")))
    n1 = s.count("$") - 2 * s.count("$$")
    n2 = d_body.count("$") - 2 * d_body.count("$$")
    if n1 != n2:
        problems.append("行内 $ 计数：原文 %d，译文 %d" % (n1, n2))
    ia, ib = sorted(inline_math(s)), sorted(inline_math(d_body))
    if ia != ib:
        only_b = [x for x in ib if x not in ia]
        only_a = [x for x in ia if x not in ib]
        problems.append("行内数学片段多重集不一致：多出 %r，缺少 %r"
                        % (only_b[:4], only_a[:4]))

    for cmd in ("\\section{", "\\subsection{", "\\subsubsection{", "\\item"):
        a = s.count(cmd)
        b = d.count(cmd)
        if a != b:
            problems.append("%s 计数：原文 %d，译文 %d" % (cmd, a, b))

    bad = []
    for seg in math_segments(d):
        rest = remove_macro_args(seg)
        if HAN.search(rest):
            bad.append(re.sub(r"\s+", " ", rest.strip())[:60])
    if bad:
        problems.append("数学环境内出现汉字 %d 处：%s" % (len(bad), " | ".join(bad[:3])))

    hits = re.findall(r"[\u4e00-\u9fff][,;:!?][\u4e00-\u9fff]", d)
    if hits:
        problems.append("汉字间半角标点 %d 处：%s" % (len(hits), " ".join(hits[:5])))

    nz = len(re.findall(r"\\zhnote\{", d))
    if nz < 2 or nz > 3:
        problems.append("\\zhnote 条数 = %d（应为 2–3）" % nz)
    for m in re.finditer(r"\\zhnote\{", d):
        body = strip_comment(d[m.end():])
        if not any(k in body[:400] for k in ("[来源：", "[译者按", "[依据：", "\\cite{")):
            problems.append("\\zhnote 缺来源/译者按：%r" % body[:40])

    for pat in (r"TODO", r"FIXME", r"待补", r"待核", r"XXX", r"\?\?\?"):
        if re.search(pat, d):
            problems.append("残留标记 " + pat)

    han = len(HAN.findall(d_raw))
    cn_lines = d_raw.count("\n") + 1
    src_lines = s_raw.count("\n") + 1
    return problems, ["汉字 %d，译注 %d，%d 行（原文 %d 行）" % (han, nz, cn_lines, src_lines)]


def main():
    ids = sys.argv[1:] or ["ch%02d" % i for i in range(1, 9)]
    total_bad = 0
    for cid in ids:
        problems, notes = check_chunk(cid)
        if problems:
            total_bad += 1
            print("%-5s FAIL  %s" % (cid, "；".join(notes)))
            for p in problems:
                print("      - " + p)
        else:
            print("%-5s PASS  %s" % (cid, "；".join(notes)))
    print("\n块数 %d，失败 %d" % (len(ids), total_bad))
    return 1 if total_bad else 0


if __name__ == "__main__":
    sys.exit(main())

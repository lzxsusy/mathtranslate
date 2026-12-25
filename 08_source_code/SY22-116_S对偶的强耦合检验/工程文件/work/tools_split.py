# -*- coding: utf-8 -*-
r"""SY22-116：把 hep-th/9408074v2 的旧式 harvmac 底本规范成标准 LaTeX 派生源（L4，不入库）。

只做显示层／引用层的等价规范化，数学逐字照源：
  * 去 TeX 注释；
  * \eqn\label{body} -> equation + \label；body 内 plain-TeX 的 \eqalign / \pmatrix /
    \matrix 转 aligned / pmatrix / matrix，花括号深度 0 的 \cr 转 \\；\over 等数学 token不动；
  * \foot{...} -> \footnote{...}；\newsec -> \section，\subsec -> \subsection；
  * \nref / \ref 的文献定义抽取到 源码/refs.tex；\ref 也当场转 \cite；\refs{...}（含
    harvmac 的 \keyA-\keyB 区间写法）展开成 \cite{...}；裸引用键转 \cite；
  * 重复定义的键按出现次序加后缀（switten -> switten / switten2；defk -> defk / defk2 等），
    裸用法按“该处之前最近一次定义”解析，保持 harvmac 的重定义语义；
  * 裸公式标签转 \eqref；\mit eff 等转 \mathit，\cal 转 \mathcal。
  * \listrefs 删去；\end 删去。

原始 arxiv_src/Vafa-Witten_9408074.tex 只读不动；本脚本只写 work/normalized_full.tex 与
work/src_chunks/（二者 gitignore）。用法：python 工程文件/work/tools_split.py
"""
import io
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
SRC = os.path.join(ROOT, "arxiv_src", "Vafa-Witten_9408074.tex")
OUT = os.path.join(WORK, "src_chunks")


def strip_comments(s):
    out = []
    for line in s.split("\n"):
        cut = None
        for i, ch in enumerate(line):
            if ch == "%":
                nb = 0
                k = i - 1
                while k >= 0 and line[k] == "\\":
                    nb += 1
                    k -= 1
                if nb % 2 == 0:
                    cut = i
                    break
        out.append(line if cut is None else line[:cut])
    return "\n".join(out)


def eat_group(s, i):
    """s[i]=='{'；返回 (内容, 右括号之后的下标)。反斜杠转义按 TeX 规则跳过下一个字符。"""
    assert s[i] == "{", (i, s[i:i + 30])
    depth, j = 0, i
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
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError("unbalanced braces from %d" % i)


def replace_cr_depth0(s):
    out, i, depth = [], 0, 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            if depth == 0 and s.startswith("\\cr", i) and (
                    i + 3 >= len(s) or not s[i + 3].isalpha()):
                out.append("\\\\")
                i += 3
                continue
            if i + 1 < len(s):
                out.append(s[i:i + 2])
                i += 2
                continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
        out.append(c)
        i += 1
    return "".join(out)


ENV_RE = re.compile(r"\\(eqalign|pmatrix|matrix)\s*\{")


def convert_math_envs(s):
    """递归把 plain-TeX 的 eqalign/pmatrix/matrix 转成 amsmath 环境名与行分隔符。"""
    while True:
        m = ENV_RE.search(s)
        if not m:
            return s
        inner, end = eat_group(s, m.end() - 1)
        inner = replace_cr_depth0(inner)
        inner = convert_math_envs(inner).strip()
        while inner.endswith("\\\\"):
            inner = inner[:-2].rstrip()
        env = {"eqalign": "aligned", "pmatrix": "pmatrix", "matrix": "matrix"}[m.group(1)]
        rep = "\\begin{%s}%s\n\\end{%s}" % (env, inner, env)
        s = s[:m.start()] + rep + s[end:]


def convert_sections(s):
    r"""\newsec{...}/\subsec{...} 用花括号配对取标题。"""
    out = []
    i = 0
    while i < len(s):
        if s.startswith("\\newsec", i) or s.startswith("\\subsec", i):
            m = re.match(r"\\(newsec|subsec)\s*\{", s[i:])
            if m:
                body, end = eat_group(s, i + m.end() - 1)
                out.append(("\\section{" if m.group(1) == "newsec" else "\\subsection{") + body + "}")
                i = end
                continue
        out.append(s[i])
        i += 1
    return "".join(out)


def main():
    raw = io.open(SRC, encoding="utf-8", errors="replace").read()
    body = raw[raw.index("\\newsec{Introduction}"):]
    body = strip_comments(body)
    # 规范源按 work/chunks.json 的 src_lines 切块：在第一行之前插分块哨兵（在去注释后）。
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    lines = body.split("\n")
    for c in plan:
        a = c["src_lines"][0]
        # a 是原始文件 1-based 行号；body 从原始第 95 行开始，故 body 行号 = a-94。
        idx = a - 95
        assert 0 <= idx < len(lines), (c["id"], a, len(lines))
        # 哨兵插在该行之前；该行本身非空（标题行或段首行）。
        assert lines[idx].strip() != "", (c["id"], a, lines[idx][:80])
        lines[idx] = "@@SPLIT_%s@@\n" % c["id"] + lines[idx]
    body = "\n".join(lines)

    out = []
    i = 0
    n = len(body)
    eq_counter = {}
    cite_counter = {}
    active_eq = {}
    active_cite = {}
    eq_store = {}       # id -> (label, body)
    refs = []           # (unique, body)
    key_order = []      # 定义顺序（含重复）
    eq_total = 0
    cite_total = 0
    while i < n:
        c = body[i]
        if c != "\\":
            out.append(c)
            i += 1
            continue
        # \eqn\label{...}
        m = re.match(r"\\eqn\s*\\([A-Za-z@]+)\s*\{", body[i:])
        if m:
            name = m.group(1)
            inner, end = eat_group(body, i + m.end() - 1)
            k = eq_counter.get(name, 0) + 1
            eq_counter[name] = k
            label = name if k == 1 else "%s%d" % (name, k)
            active_eq[name] = label
            eid = len(eq_store) + 1
            eq_store[eid] = (label, inner)
            eq_total += 1
            out.append("\n@@EQN%04d@@\n" % eid)
            i = end
            continue
        # \nref\key{...} / \ref\key{...} / \lref\key{...}
        m = re.match(r"\\(nref|ref|lref)\s*\\([A-Za-z@]+)\s*\{", body[i:])
        if m:
            kind, key = m.group(1), m.group(2)
            inner, end = eat_group(body, i + m.end() - 1)
            k = cite_counter.get(key, 0) + 1
            cite_counter[key] = k
            unique = key if k == 1 else "%s%d" % (key, k)
            active_cite[key] = unique
            refs.append((unique, inner))
            key_order.append(key)
            if kind in ("ref", "lref"):
                out.append("\\cite{%s}" % unique)
                cite_total += 1
            i = end
            continue
        # \refs{...}
        m = re.match(r"\\refs\s*\{", body[i:])
        if m:
            inner, end = eat_group(body, i + m.end() - 1)
            keys = []
            for piece in inner.split(","):
                piece = piece.strip()
                if not piece:
                    continue
                parts = [p.strip().lstrip("\\").strip() for p in piece.split("-")]
                if len(parts) == 2 and parts[0] in key_order and parts[1] in key_order:
                    a = key_order.index(parts[0])
                    b = key_order.index(parts[1])
                    if a > b:
                        a, b = b, a
                    keys += key_order[a:b + 1]
                else:
                    keys += parts
            uniq = []
            for kk in keys:
                u = active_cite.get(kk)
                if u is None:
                    raise KeyError("undefined cite key %r in refs at %d" % (kk, i))
                if u not in uniq:
                    uniq.append(u)
            out.append("\\cite{%s}" % ",".join(uniq))
            cite_total += len(uniq)
            i = end
            continue
        # 普通控制序列
        m = re.match(r"\\([A-Za-z@]+)", body[i:])
        if m:
            name = m.group(1)
            if name in active_cite:
                out.append("\\cite{%s}" % active_cite[name])
                cite_total += 1
                i += m.end()
                continue
            if name in active_eq:
                out.append("\\eqref{%s}" % active_eq[name])
                i += m.end()
                continue
            out.append(m.group(0))
            i += m.end()
            continue
        out.append(c)
        i += 1
    text = "".join(out)

    # 还原 \eqn 环境（含数学环境的等义转换）
    for eid, (label, inner) in eq_store.items():
        inner = convert_math_envs(inner.strip())
        inner = re.sub(r"\n\s*\n", "\n", inner)  # 公式体内部不得有空行（TeX \par）
        rep = "\\begin{equation}\\label{%s}\n%s\n\\end{equation}" % (label, inner)
        text = text.replace("@@EQN%04d@@" % eid, rep)
    assert "@@EQN" not in text

    # 其余显示／结构层旧写法
    text = convert_sections(text)
    text = re.sub(r"\\foot(?![A-Za-z])", "\\\\footnote", text)
    text = convert_math_envs(text)
    text = re.sub(r"\\mit\s+([A-Za-z]+)", r"\\mathit{\1}", text)
    text = re.sub(r"\\cal(?![A-Za-z])", r"\\mathcal", text)
    text = re.sub(r"(?m)^\s*\\listrefs\s*$", "", text)
    text = re.sub(r"(?m)^\s*\\end\s*$", "", text)
    # 正文中间重定义的旧显示宏（\def\tilde{\widetilde} 等）与已展开的显示层等价，删去。
    text = re.sub(r"(?m)^\s*\\def\\[A-Za-z@]+\s*\{[^\n]*\}\s*$", "", text)
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip("\n")

    os.makedirs(OUT, exist_ok=True)
    io.open(os.path.join(WORK, "normalized_full.tex"), "w", encoding="utf-8", newline="\n").write(text + "\n")
    print("SPLIT markers:", re.findall(r"@@SPLIT_([a-z0-9]+)@@", text))
    # 按哨兵切块
    pieces = re.split(r"\n?@@SPLIT_(ch\d+)@@\s*", text)
    # pieces: [pre, id1, text1, id2, text2, ...]; 第一块前可能只有空白
    got = {}
    pre = pieces[0].strip()
    for k in range(1, len(pieces), 2):
        got[pieces[k]] = pieces[k + 1].strip("\n")
    assert pre == "", pre[:200]
    allids = [c["id"] for c in plan]
    assert set(got) == set(allids), (set(allids) ^ set(got))
    for c in plan:
        t = got[c["id"]]
        t = re.sub(r"\n{3,}", "\n\n", t)
        p = os.path.join(OUT, "%s_src.tex" % c["id"])
        io.open(p, "w", encoding="utf-8", newline="\n").write(
            "%% %s  %s  orig lines %d-%d\n" % (c["id"], c["title"], c["src_lines"][0], c["src_lines"][1]) + t + "\n")
        print("%s lines %d-%d chars %d eqs %d foot %d cites %d" % (
            c["id"], c["src_lines"][0], c["src_lines"][1], len(t),
            len(re.findall(r"\\begin\{equation\}", t)),
            len(re.findall(r"\\footnote\{", t)), len(re.findall(r"\\cite\{", t))))
    io.open(os.path.join(WORK, "normalized_full.tex"), "w", encoding="utf-8", newline="\n").write(text + "\n")

    # 写 源码/refs.tex（英文原文照录，仅展开旧显示宏）
    lines = ["% refs.tex：自 arxiv_src/Vafa-Witten_9408074.tex 的 \\nref/\\ref 定义照录 62 条（文献文字未译、未改）；",
             "% 顺序按底本 PDF p98-100 印刷编号 [1]-[62]（与源中定义顺序一致；重复键 switten 分 switten/switten2）。",
             "\\begin{thebibliography}{62}", "\\raggedright"]
    assert len(refs) == 62, len(refs)
    for uniq, rb in refs:
        rb = re.sub(r"\s+", " ", rb).strip()
        rb = rb.replace("{\\it ", "\\emph{").replace("{\\bf ", "\\textbf{")
        rb = rb.replace("{\\sl ", "\\emph{")
        rb = re.sub(r"\\semi(?![A-Za-z])", ";", rb)
        lines.append("\\bibitem{%s} %s" % (uniq, rb))
    lines.append("\\end{thebibliography}")
    dst = os.path.join(ROOT, "源码", "refs.tex")
    io.open(dst, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print("eq_total", eq_total, "cite_total", cite_total, "refs", len(refs))
    # 自检：不得残留旧宏
    bad = re.findall(r"\\(?:eqn|refs|foot|lref|nref|eqalign|pmatrix|matrix|subsec|listrefs)(?![A-Za-z])", text)
    print("bad leftover:", bad[:20])
    print("duplicates eq:", {k: v for k, v in eq_counter.items() if v > 1})
    print("duplicates cite:", {k: v for k, v in cite_counter.items() if v > 1})


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
r"""SY22-10：按 chunks.json 的 src_lines 把 harvmac 底本 hep-th/9608111 规范成标准 LaTeX 源块（L4，不入库）。

底本 arxiv_src/hep-th9608111.tex 是 1996 年 harvmac 稿：正文用
  \newsec{...}、\eqn\label{...}、\ref\key{...}/\nref\key{...}、\refs{\a,\b}、\foot{...}
本脚本只做显示/引用层的等价规范化，不改任何数学符号：
  * \eqn\foo{body} -> \begin{equation}\label{foo} body \end{equation}
    （第 2 个 \effgs 标签源文重复，重名为 effgsb，见疑点清单；两式公式内容逐字不动）
  * body 内的 plain-TeX \cases{a\cr b} -> \begin{cases} a \\ b \end{cases}
  * \newsec{English} -> \section{English}；两个 \centerline{\it/\bf ...} 小标题 -> \subsection*{...}
  * \foot{...} -> \footnote{...}
  * \ref\key{...} -> \cite{key}（同时登记参考文献）；\nref\key{...} -> ''（同时登记）
  * \refs{a - b} -> \cite{a,...,b}；其余 \key -> \cite{key}；公式标签 \foo -> \eqref{foo}
  * \listrefs、\end 去掉；{}from -> from
参考文献由 tools_make_refs.py 另写 源码/refs.tex（照底本 bbl 文字，只把 harvmac 的 \np 宏展开成标准 LaTeX）。

输出的 work/src_chunks/chNN_src.tex 是给译手的规范源（仅本机，gitignore）。
"""
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
SRC = os.path.join(ROOT, "arxiv_src", "hep-th9608111.tex")
OUT = os.path.join(WORK, "src_chunks")
RAW = io.open(SRC, encoding="utf-8").read().split("\n")


def eat_group(s, i):
    """s[i] == '{'；返回 (内容, 右括号之后的下标)。反斜杠转义下一个字符。"""
    assert s[i] == "{", (i, s[i:i + 20])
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
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError("unbalanced braces from %d" % i)


def ref_defs(raw_text):
    """按出现顺序抽取 \ref\key{...} / \nref\key{...} 定义。返回 [(kind,key,body,pos,end)]。"""
    out = []
    for m in re.finditer(r"\\(nref|ref)\\([A-Za-z@]+)\{", raw_text):
        kind, key = m.group(1), m.group(2)
        body, end = eat_group(raw_text, m.end() - 1)
        out.append((kind, key, body, m.start(), end))
    return out


def expand_np(s):
    """\np{B#}{year}{pages} -> Nucl. Phys. {\bf B#} (year) pages（照底本宏定义 50 行）。"""
    out = []
    i = 0
    while True:
        k = s.find("\\np{", i)
        if k < 0:
            out.append(s[i:])
            break
        out.append(s[i:k])
        a, j = eat_group(s, k + 3)
        b, j = eat_group(s, j)
        c, j = eat_group(s, j)
        out.append("Nucl. Phys. {\\bf B%s} (%s) %s" % (a, b, c))
        i = j
    return "".join(out)


def convert_cases(body):
    """把 equation 体里的 \cases{a\cr b\cr} 变成 \begin{cases}a\\b\\\end{cases}（只动环境名/换行）。"""
    out = []
    i = 0
    while True:
        k = body.find("\\cases{", i)
        if k < 0:
            out.append(body[i:])
            break
        out.append(body[i:k])
        inner, j = eat_group(body, k + len("\\cases"))
        # 只把花括号深度 0 处的 \cr 换成 \\；嵌套 cases 罕见，这里递归处理
        inner = re.sub(r"(?<!\\)\\cr(?![A-Za-z])", r"\\\\", inner)
        # amsmath 的 cases 每格在数学模式：底本 plain-TeX 的 “for~ $X$” 写成 \text{for } X（仅人话/定界符层）
        inner = re.sub(r"for\s*~\s*\$([^$]*)\$", r"\\text{for } \1", inner)
        out.append("\\begin{cases}" + inner + "\\end{cases}")
        i = j
    return "".join(out)


def build_refs():
    refs = ref_defs("\n".join(RAW[166:]))
    items = []
    for n, (kind, key, body, a, b) in enumerate(refs, 1):
        body = re.sub(r"\s+", " ", body).strip()
        body = expand_np(body)
        items.append((n, key, body))
    return refs, items


def main():
    refs, items = build_refs()
    keys = [k for (_, k, _) in items]
    assert keys == ["nclp", "dgdb", "bds", "threedone", "threedtwo", "dkps", "sen", "intse",
                    "mandf", "nonren", "aps", "dl", "dbwb", "polwit", "witsmi", "ganoha",
                    "seiwit", "minnem", "swtwo", "ganor"], keys
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    raw = io.open(SRC, encoding="utf-8").read()
    os.makedirs(OUT, exist_ok=True)
    eq_labels = ["cfinf", "cfinfo", "intterm", "phidd", "bpse", "bpsm", "cone", "intterme",
                 "effg", "effgs", "effgsb", "newcurrent", "centraln", "central", "typeIcou",
                 "effcou", "conddi", "conddis", "conddir"]
    eq_seen = {}

    def cite_list(inner):
        inner = inner.strip()
        ks = []
        if "-" in inner:
            a, b = [x.strip() for x in inner.split("-", 1)]
            a = a.lstrip("\\").strip()
            b = b.lstrip("\\").strip()
            i, j = keys.index(a), keys.index(b)
            ks = keys[i:j + 1]
        else:
            for x in inner.split(","):
                x = x.strip().lstrip("\\").strip()
                if x:
                    ks.append(x)
        for k in ks:
            assert k in keys, k
        return "\\cite{" + ",".join(ks) + "}"

    for c in plan:
        a, b = c["src_lines"]
        text = "\n".join(RAW[a - 1:b])
        # 0) 先抽走参考文献定义。\ref 会打印引用，\nref 不打印。
        def repl_def(m):
            kind, key = m.group(1), m.group(2)
            body, end = eat_group(text, m.end() - 1)
            return "\\cite{%s}" % key if kind == "ref" else ""
        # 用逐次扫描避免 re.sub 不支持的嵌套花括号
        out, i = [], 0
        pat = re.compile(r"\\(nref|ref)\\([A-Za-z@]+)\{")
        while True:
            m = pat.search(text, i)
            if not m:
                out.append(text[i:])
                break
            out.append(text[i:m.start()])
            body, end = eat_group(text, m.end() - 1)
            key = m.group(2)
            assert key in keys, key
            if m.group(1) == "ref":
                out.append("\\cite{%s}" % key)
            i = end
        text = "".join(out)
        # 1) \refs{...}
        out, i = [], 0
        while True:
            k = text.find("\\refs{", i)
            if k < 0:
                out.append(text[i:])
                break
            out.append(text[i:k])
            inner, j = eat_group(text, k + len("\\refs"))
            out.append(cite_list(inner))
            i = j
        text = "".join(out)
        # 2) foot -> footnote
        text = re.sub(r"\\foot(?![A-Za-z])", "\\\\footnote", text)
        # 3) \eqn\label{body}
        out, i = [], 0
        pat = re.compile(r"\\eqn\\([A-Za-z@]+)\s*\{")
        while True:
            m = pat.search(text, i)
            if not m:
                out.append(text[i:])
                break
            out.append(text[i:m.start()])
            lab = m.group(1)
            body, end = eat_group(text, m.end() - 1)
            if lab == "effgs":
                eq_seen[lab] = eq_seen.get(lab, 0) + 1
                if eq_seen[lab] == 2:
                    lab = "effgsb"
            assert lab in eq_labels, lab
            body = convert_cases(body.strip())
            out.append("\\begin{equation}\\label{%s}\n%s\n\\end{equation}" % (lab, body))
            i = end
        text = "".join(out)
        # 4) \newsec -> \section
        text = re.sub(r"\\newsec\s*\{([^}]*)\}", r"\\section{\1}", text)
        # 5) 两个居中行内标题
        text = text.replace("\\bigskip\n\\centerline{\\it A Peculiar $U(1)$ Symmetry}",
                            "\\subsection*{A Peculiar $U(1)$ Symmetry}")
        text = text.replace("\\medskip\n\\centerline{\\bf Acknowledgements}",
                            "\\subsection*{Acknowledgements}")
        # 6) 行内引用键 -> \cite{key}（排除已在 \cite{} 里的）
        for key in sorted(keys, key=lambda x: -len(x)):
            text = re.sub(r"\\%s(?![A-Za-z])" % re.escape(key), r"\\cite{%s}" % key, text)
        # 7) 行内公式标签 -> \eqref{label}
        for lab in eq_labels:
            text = re.sub(r"\\%s(?![A-Za-z])" % re.escape(lab), r"\\eqref{%s}" % lab, text)
        # 8) 其余装饰/旧写法
        text = text.replace("{}from", "from")
        text = text.replace("\\listrefs", "")
        text = re.sub(r"(?m)^\\end\s*$", "", text)
        text = re.sub(r"(?m)^\\medskip\s*$", "", text)
        text = re.sub(r"(?m)^\\bigskip\s*$", "", text)
        text = text.replace("\\smallskip\n", "")
        # 被抽走的 \nref 定义留下的空注释行：整行只有 % 的去掉
        text = re.sub(r"(?m)^\s*%\s*$\n?", "", text)
        # plain TeX 的 {\it ...} 强调 -> \emph{...}（仅显示层，字面不动）
        text = text.replace("{\\it ", "\\emph{")
        # 压缩连续空行（最多保留一个）
        text = re.sub(r"\n{3,}", "\n\n", text)
        # 去掉 chunk 首尾多余的空白行
        text = text.strip("\n")
        p = os.path.join(OUT, "%s_src.tex" % c["id"])
        io.open(p, "w", encoding="utf-8", newline="\n").write(
            "%% %s  %s  orig lines %d-%d\n%s\n" % (c["id"], c["title"], a, b, text))
        print("%s orig %d-%d chars %d" % (c["id"], a, b, len(text)))
    # refs.tex
    lines = ["% refs.tex：自 arxiv_src/hep-th9608111.tex 的 \\ref/\\nref 定义照录 20 条（文献文字未译、未改）；",
             "% 仅把 harvmac 的 \\np{B#}{year}{pages} 宏展开为 Nucl. Phys. {\\bf B#} (year) pages，显示层加 raggedright。",
             "\\begin{thebibliography}{20}", "\\raggedright"]
    for n, key, body in items:
        lines.append("\\bibitem{%s} %s" % (key, body))
    lines.append("\\end{thebibliography}")
    dst = os.path.join(ROOT, "源码", "refs.tex")
    io.open(dst, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print("wrote", dst, "bibitems", len(items))
    # 规范全文（L4 派生，供 Lead 通读与页码定位）
    full = []
    for c in plan:
        s = io.open(os.path.join(OUT, "%s_src.tex" % c["id"]), encoding="utf-8").read()
        full.append(s)
    io.open(os.path.join(WORK, "normalized_full.tex"), "w", encoding="utf-8", newline="\n").write("\n\n".join(full))


if __name__ == "__main__":
    main()

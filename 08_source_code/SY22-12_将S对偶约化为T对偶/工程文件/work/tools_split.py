# -*- coding: utf-8 -*-
r"""SY22-12：把 hep-th/9501022v2 的 harvmac 底本规范成标准 LaTeX 派生源（L4，不入库）。

只做显示层／引用层的等价规范化，数学逐字照源：
  * 去 TeX 注释、空行压缩；
  * \eqn\label{body} -> equation + \label；body 内 plain-TeX 的 \eqalign / \pmatrix /
    \matrix 转成 aligned / pmatrix / matrix，花括号深度 0 的 \cr 转成 \\（不改任何符号）；
  * \foot{...} -> \footnote{...}；{\it ...} -> \emph{...}；
  * \lref / \ref 定义抽取成 refs.tex；正文 \refs{...} 与裸引用键 -> \cite{...}；
  * 裸公式标签 -> \eqref{...}；
  * \appendix{A}{...} -> \appendix + 公式编号改为 A.n + \section{...}；\subsec -> \subsection；
  * \centerline{\bf Acknowledgements} -> \section*{Acknowledgements}。

参考文献按底本 PDF p14 的印刷顺序 [1]–[14] 排列（源中 \lref 定义顺序不是印刷顺序）。
原始 arxiv_src/9501022.tex 只读不动；产物均在 gitignore 的 work/src_chunks、normalized_full.tex。
用法：python 工程文件/work/tools_split.py
"""
import io
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
SRC = os.path.join(ROOT, "arxiv_src", "9501022.tex")
OUT = os.path.join(WORK, "src_chunks")

# 底本 PDF p14 的印刷顺序 [1]–[14]；与各键在源中的 \lref / \ref 定义顺序不同。
PRINTED_ORDER = ["mol", "gno", "wol", "nisf", "crdy", "shap", "filq", "sen",
                 "vw", "withoo", "olivrev", "bsv", "bourbaki", "humphreys"]

EQ_LABELS = ["tgt", "stu", "ii", "metlie", "llml", "flds", "vi", "metric", "xiii",
             "gts", "crooti", "dfcroot", "xxix", "xxixb", "xiv", "lieeuc", "cfti",
             "cftii", "dualgpii", "cftiii", "cftiiv", "compare", "xxiii", "qdfrm",
             "qdfrmi", "rotation", "estt", "mstt", "wndg", "wndgi", "genmet",
             "crtiii", "csas", "dulgpiii", "abgss", "finalstp"]


def strip_comments(s):
    return re.sub(r"(?m)(?<!\\)%.*$", "", s)


def eat_group(s, i):
    """s[i] == '{'；返回 (内容, 右括号之后的下标)，处理反斜杠转义。"""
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


DEF_PAT = re.compile(r"\\(lref|nref|ref)\\([A-Za-z@]+)\s*\{")


def ref_defs(text):
    """抽取 \lref\key{...}、\nref\key{...}、\ref\key{...} 定义，按源出现顺序。"""
    out = []
    for m in DEF_PAT.finditer(text):
        if out and m.start() < out[-1][4]:
            continue
        body, end = eat_group(text, m.end() - 1)
        out.append((m.group(1), m.group(2), body, m.start(), end))
    return out


def replace_cr_depth0(s):
    """只在花括号深度 0 把 \cr 换成 \\；保留其余字符与嵌套组。"""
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
        rep = "\\begin{%s}%s\\end{%s}" % (env, inner, env)
        s = s[:m.start()] + rep + s[end:]


def clean_ref_body(body):
    body = re.sub(r"\s+", " ", body).strip()
    body = re.sub(r"\\pl(?![A-Za-z])", "Phys. Lett.", body)
    body = re.sub(r"\\semi(?![A-Za-z])", ";", body)
    # 仅文献显示层：plain-TeX 字体开关换成等价 LaTeX 命令，文献文字逐字未改。
    body = body.replace("{\\sl ", "\\textit{").replace("{\\it ", "\\emph{").replace("{\\bf ", "\\textbf{")
    return body.strip()


def token_replace(s, mapping):
    """把 \name 记号换成映射值；按完整控制序列名匹配，避免前缀误替换。"""
    def repl(m):
        name = m.group(1)
        return mapping.get(name, m.group(0))
    return re.sub(r"\\([A-Za-z@]+)", repl, s)


def main():
    raw_all = strip_comments(io.open(SRC, encoding="latin-1").read())
    defs = ref_defs(raw_all)
    bodies = {key: clean_ref_body(body) for kind, key, body, a, b in defs}
    assert len(defs) == 14 and len(bodies) == 14, [(x[0], x[1]) for x in defs]
    assert set(bodies) == set(PRINTED_ORDER), (sorted(bodies), sorted(PRINTED_ORDER))
    keys = PRINTED_ORDER
    # 核对正文引用与公式标签
    raw_eq = re.findall(r"\\eqn\s*\\([A-Za-z@]+)", raw_all)
    assert raw_eq == EQ_LABELS, (raw_eq, EQ_LABELS)
    os.makedirs(OUT, exist_ok=True)
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    full = []
    cite_total = 0
    for c in plan:
        a, b = c["src_lines"]
        text = "\n".join(raw_all.split("\n")[a - 1:b])
        # 0) 去掉块内 \ref/\lref/\nref 定义（本稿只有 Note added 内的 \ref\bsv）
        out, i = [], 0
        while True:
            m = DEF_PAT.search(text, i)
            if not m:
                out.append(text[i:])
                break
            out.append(text[i:m.start()])
            body, end = eat_group(text, m.end() - 1)
            kind, key = m.group(1), m.group(2)
            assert key in bodies, key
            if kind in ("ref", "lref"):
                out.append("\\cite{%s}" % key)
            i = end
        text = "".join(out)
        # 1) \refs{...} -> \cite{...}
        out, i = [], 0
        while True:
            k = text.find("\\refs{", i)
            if k < 0:
                out.append(text[i:])
                break
            out.append(text[i:k])
            inner, j = eat_group(text, k + len("\\refs"))
            ks = [x.strip().lstrip("\\").strip() for x in inner.split(",") if x.strip()]
            assert ks and all(x in keys for x in ks), (c["id"], ks)
            out.append("\\cite{%s}" % ",".join(ks))
            i = j
        text = "".join(out)
        # 2) \foot -> \footnote
        text = re.sub(r"\\foot(?![A-Za-z])", "\\\\footnote", text)
        # 3) \eqn\label{body} -> equation
        out, i = [], 0
        pat = re.compile(r"\\eqn\s*\\([A-Za-z@]+)\s*\{")
        while True:
            m = pat.search(text, i)
            if not m:
                out.append(text[i:])
                break
            out.append(text[i:m.start()])
            lab = m.group(1)
            body, end = eat_group(text, m.end() - 1)
            assert lab in EQ_LABELS, lab
            body = convert_math_envs(body.strip())
            out.append("\\begin{equation}\\label{%s}\n%s\n\\end{equation}" % (lab, body))
            i = end
        text = "".join(out)
        # 4) 结构标题
        def apx(m):
            return ("\\appendix\n\\renewcommand{\\theequation}{A.\\arabic{equation}}\n"
                    "\\setcounter{equation}{0}\n\\section{%s}" % m.group(1))
        text = re.sub(r"\\appendix\s*\{A\}\s*\{([^{}]*)\}", apx, text)
        text = re.sub(r"\\subsec\s*\{([^{}]*)\}", r"\\subsection{\1}", text)
        text = re.sub(r"\\centerline\s*\{\\bf\s+Acknowledgements\s*\}", r"\\section*{Acknowledgements}", text)
        # 5) 裸引用键与裸公式标签
        text = token_replace(text, {k: "\\cite{%s}" % k for k in keys})
        text = token_replace(text, {k: "\\eqref{%s}" % k for k in EQ_LABELS})
        # 6) 其余旧显示写法
        text = text.replace("{}from", "from").replace("{\\it ", "\\emph{")
        text = re.sub(r"(?m)^\s*\\(?:bigskip|medskip|smallskip)\s*$", "", text)
        text = re.sub(r"(?m)^\s*\\listrefs\s*$", "", text)
        text = re.sub(r"(?m)^\s*\\end\s*$", "", text)
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"\n{3,}", "\n\n", text).strip("\n")
        # 校验：无旧宏残留、无未解析标签
        bad = re.findall(r"\\(?:eqn|refs|foot|lref|nref|eqalign|pmatrix|matrix|subsec|listrefs|cr)(?![A-Za-z])", text)
        assert not bad, (c["id"], bad[:10])
        assert not re.search(r"\\eqn\s*\\", text)
        nc = len(re.findall(r"\\cite\{", text))
        cite_total += nc
        p = os.path.join(OUT, "%s_src.tex" % c["id"])
        header = "%% %s  %s  orig lines %d-%d\n" % (c["id"], c["title"], a, b)
        io.open(p, "w", encoding="utf-8", newline="\n").write(header + text + "\n")
        full.append(header + text + "\n")
        print("%s orig %d-%d chars %d cites %d eqs %d" %
              (c["id"], a, b, len(text), nc, len(re.findall(r"\\begin\{equation\}", text))))
    io.open(os.path.join(WORK, "normalized_full.tex"), "w", encoding="utf-8", newline="\n").write("\n\n".join(full))
    lines = ["% refs.tex：自 arxiv_src/9501022.tex 的 \\lref/\\ref 定义照录 14 条（文献文字未译、未改）；",
             "% 顺序按底本 PDF p14 [1]–[14]；仅把 harvmac 的 \\pl、\\semi 等显示宏展开，加 raggedright。",
             "\\begin{thebibliography}{14}", "\\raggedright"]
    for n, key in enumerate(PRINTED_ORDER, 1):
        lines.append("\\bibitem{%s} %s" % (key, bodies[key]))
    lines.append("\\end{thebibliography}")
    dst = os.path.join(ROOT, "源码", "refs.tex")
    io.open(dst, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print("wrote", dst, "bibitems", len(PRINTED_ORDER), "total cites", cite_total)


if __name__ == "__main__":
    main()

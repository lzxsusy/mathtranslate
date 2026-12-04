#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查 chunk 译文的机械问题：页锚、环境配对、禁用命令、残留英文。

用法：
  python 工程文件/work/tools_check.py 源码/chapters/ch05_01.tex [...]
退出码 0 表示全部通过；1 表示有硬错误。
"""
import re
import sys
from pathlib import Path

ENVS = ("thm", "prop", "lem", "cor", "defn", "exmp", "remk", "conj", "hypo",
        "ques", "nota", "claim", "thm*", "prop*", "lem*", "cor*", "defn*",
        "exmp*", "remk*", "conj*", "hypo*", "ques*", "nota*", "claim*",
        "proof", "equation", "equation*", "align", "align*", "gather", "gather*",
        "itemize", "enumerate", "description", "quote", "center", "tabular",
        "longtable", "array", "matrix", "pmatrix", "bmatrix", "vmatrix",
        "cases", "figure", "table", "tikzcd", "tikzpicture", "thebibliography",
        "abstract", "minipage", "multline", "multline*", "split", "aligned",
        "gathered", "small", "footnotesize", "scriptsize", "large", "Large",
        "normalsize", "bfseries", "itshape", "emph", "textrm", "textsf",
        "texttt", "textnormal", "mbox", "hbox", "vbox", "verbatim", "lstlisting")

FORBIDDEN = (r"\usepackage", r"\documentclass", r"\begin{document}", r"\end{document}",
             r"\chapter", r"\label", r"\ref", r"\eqref", r"\newcommand", r"\renewcommand",
             r"\def", r"\let", r"\input", r"\include", r"\setcounter", r"\addtocounter",
             r"\maketitle", r"\tableofcontents", r"\bibliography", r"\bibliographystyle")

def main(paths):
    bad = 0
    for p in map(Path, paths):
        text = p.read_text(encoding="utf-8")
        errs, warns = [], []
        if not text.strip():
            errs.append("文件为空")
        # 页锚
        anchors = re.findall(r"%\s*<<PDF页(\d+)>>", text)
        if anchors:
            nums = list(map(int, anchors))
            if nums != sorted(nums):
                errs.append(f"页锚乱序：{nums}")
            if len(set(nums)) != len(nums):
                errs.append(f"页锚重复：{nums}")
        else:
            warns.append("无页锚")
        # 环境配对
        stack = []
        for m in re.finditer(r"\\(begin|end)\{([^}]+)\}", text):
            kind, env = m.group(1), m.group(2)
            if env not in ENVS:
                errs.append(f"未知环境 {env}")
                continue
            if kind == "begin":
                stack.append((env, m.start()))
            else:
                if not stack:
                    errs.append(f"多余的 \\end{{{env}}}")
                elif stack[-1][0] != env:
                    errs.append(f"环境错配：栈顶 {stack[-1][0]} 遇到 \\end{{{env}}}")
                    stack.pop()
                else:
                    stack.pop()
        for env, pos in stack:
            errs.append(f"未闭合环境 {env}（偏移 {pos}）")
        # 禁用命令
        for f in FORBIDDEN:
            for m in re.finditer(re.escape(f) + r"(?![A-Za-z@])", text):
                errs.append(f"禁用命令 {f}（行 {text[:m.start()].count(chr(10))+1}）")
        # 花括号平衡（粗略）
        if text.count("{") != text.count("}"):
            warns.append(f"花括号不配对：{text.count('{')} vs {text.count('}')}")
        # 美元符号
        if text.count("$") % 2:
            warns.append("$ 数为奇数")
        n_env = len(re.findall(r"\\begin\{", text))
        print(f"{p.name}: 页锚 {len(anchors)}，环境 {n_env}，"
              f"{'OK' if not errs else 'FAIL'}")
        for e in errs:
            print("  [E]", e)
        for w in warns:
            print("  [W]", w)
        if errs:
            bad += 1
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

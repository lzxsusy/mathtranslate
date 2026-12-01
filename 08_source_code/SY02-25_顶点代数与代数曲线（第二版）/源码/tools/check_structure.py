# -*- coding: utf-8 -*-
"""结构完整性审计：括号、环境配对、label 重复、组件完整性（流水线 07 §4）。

用法：  python tools/check_structure.py
"""
import glob
import io
import os
import re
import sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def strip_comments(s):
    return re.sub(r"(?<!\\)%.*", "", s)


def main():
    files = sorted(glob.glob(os.path.join(SRC, "chunks", "*.tex"))) + \
        sorted(glob.glob(os.path.join(SRC, "front", "*.tex"))) + \
        sorted(glob.glob(os.path.join(SRC, "back", "*.tex"))) + \
        [os.path.join(SRC, "main.tex"), os.path.join(SRC, "preamble.tex")]
    bad = 0
    labels = {}
    for p in files:
        s = strip_comments(io.open(p, encoding="utf-8").read())
        name = os.path.relpath(p, SRC)
        # 花括号（去掉 \{ \} 与 \$ 之类）
        t = re.sub(r"\\[{}]", "", s)
        opens, closes = t.count("{"), t.count("}")
        if opens != closes:
            print("[花括号] %s: { %d vs } %d" % (name, opens, closes))
            bad += 1
        # $ 配对
        d = len(re.findall(r"(?<!\\)\$", t))
        if d % 2:
            print("[美元号] %s: 奇数 %d" % (name, d))
            bad += 1
        # 环境配对
        beg = re.findall(r"\\begin\{([^}]+)\}", t)
        end = re.findall(r"\\end\{([^}]+)\}", t)
        if sorted(beg) != sorted(end):
            only_b = set(beg) - set(end)
            only_e = set(end) - set(beg)
            print("[环境] %s: 只 begin %s 只 end %s" % (name, only_b or "-", only_e or "-"))
            bad += 1
        # label 收集
        for m in re.finditer(r"\\label\{([^}]+)\}", t):
            labels.setdefault(m.group(1), []).append(name)
        # 禁用命令
        for cmd in ("\\newcommand", "\\def\\", "\\renewcommand", "\\eqnarray", "$$"):
            if cmd in t and name != "preamble.tex":
                print("[禁用] %s 含 %s" % (name, cmd))
                bad += 1
        # Markdown 残留：**加粗**、行内 `代码`、[文字](链接)
        for i, line in enumerate(t.split("\n"), 1):
            if "**" in line:
                print("[Markdown] %s:%d 含 ** 加粗标记" % (name, i))
                bad += 1
            if re.search(r"(?<!\\)`", line):
                print("[Markdown] %s:%d 含反引号" % (name, i))
                bad += 1
            if re.search(r"\]\((https?://|[^)]*[\u4e00-\u9fff])", line):
                print("[Markdown] %s:%d 含链接语法" % (name, i))
                bad += 1
        # 未译长英文行（>80 字符且无汉字）
        for i, line in enumerate(t.split("\n"), 1):
            if len(line) > 80 and not re.search(r"[\u4e00-\u9fff]", line) \
               and not line.lstrip().startswith(("\\", "%")) \
               and not re.search(r"[\\&_^{}]", line):
                print("[未译?] %s:%d %s" % (name, i, line[:60]))
                bad += 1

    for k, v in labels.items():
        if len(v) > 1 and name != "preamble.tex":
            print("[重复 label] %s: %s" % (k, v))
            bad += 1

    print("-" * 50)
    print("结构审计问题：%d 处" % bad)
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

# -*- coding: utf-8 -*-
"""SY02-59 分节体检：页锚、条目编号、括号/环境/数学模式、未译段落、译注类别。

用法：python 工程文件/tools/check_sections.py [s01] [--verbose]
退出码 0 表示全绿。
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHUNKS = ROOT / "源码" / "chunks"
WORK = ROOT / "工程文件" / "work"

BANNED = [r"\ref", r"\eqref", r"\label", r"\cite", r"\pageref", r"\autoref",
          r"\nocite", r"\bibliography"]
CJK = re.compile(r"[\u4e00-\u9fff]")


def strip_comments(s):
    return re.sub(r"(?m)(?<!\\)%.*$", "", s)


def brackets_ok(s):
    t = strip_comments(s).replace(r"\{", "").replace(r"\}", "")
    depth = 0
    for c in t:
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth < 0:
                return False
    return depth == 0


def env_ok(s):
    t = strip_comments(s)
    stack = []
    for m in re.finditer(r"\\(begin|end)\{([A-Za-z*]+)\}", t):
        kind, name = m.group(1), m.group(2)
        if kind == "begin":
            stack.append(name)
        else:
            if not stack or stack[-1] != name:
                return "环境不配对：\\end{%s}（栈顶 %s）" % (name, stack[-1] if stack else "空")
            stack.pop()
    if stack:
        return "未闭合环境：%s" % ",".join(stack)
    return None


def check_one(sec, verbose=False):
    nn = sec["sec"]
    p = CHUNKS / ("s%02d.tex" % nn)
    probs = []
    if not p.exists():
        return ["缺文件 chunks/s%02d.tex" % nn]
    raw = p.read_text(encoding="utf-8")
    s = strip_comments(raw)

    # 1 页锚
    pages = sec["pages"]
    anchors = [int(x) for x in re.findall(r"\\srcpage\{(\d+)\}", s)]
    if not anchors:
        probs.append("没有任何 \\srcpage")
    else:
        if anchors[0] != pages[0]:
            probs.append("首锚 %d ≠ 本节首页 %d" % (anchors[0], pages[0]))
        if anchors != sorted(anchors):
            probs.append("页锚非单调：%s" % anchors)
        missing = [pg for pg in pages if pg not in anchors]
        if missing:
            probs.append("页锚缺 %s" % missing)
        extra = [a for a in anchors if a not in pages]
        if extra:
            probs.append("页锚越界 %s" % extra)
        dup = [a for a in set(anchors) if anchors.count(a) > 1]
        if dup:
            probs.append("页锚重复 %s" % dup)

    # 2 禁用命令
    for b in BANNED:
        n = len(re.findall(re.escape(b) + r"(?![A-Za-z])", s))
        if n:
            probs.append("出现禁用命令 %s ×%d" % (b, n))

    # 3 括号 / 环境 / 数学模式
    if not brackets_ok(raw):
        probs.append("花括号不配平")
    e = env_ok(raw)
    if e:
        probs.append(e)
    t = s.replace(r"\$", "")
    if t.count("$") % 2:
        probs.append("$ 数为奇数")
    if len(re.findall(r"\\\[", t)) != len(re.findall(r"\\\]", t)):
        probs.append("\\[ \\] 不配平")

    # 4 条目编号：单调、不重复、属于本节页码范围
    items = re.findall(r"\\itemnum\{([0-9.]+)\}", s)
    if not items:
        probs.append("没有任何 \\itemnum 条目")
    else:
        def key(x):
            return tuple(int(y) for y in x.split(".") if y)
        ks = [key(x) for x in items]
        if len(set(items)) != len(items):
            probs.append("条目编号重复")
        if ks != sorted(ks):
            probs.append("条目编号非单调")
        top = set(x.split(".")[0] for x in items)
        if str(sec.get("section", "")) not in top and len(top) > 1:
            probs.append("条目跨节：%s" % sorted(top))

    # 5 标题未译
    for m in re.finditer(r"\\(section|subsection|subsubsection)\*?\{([^{}]*)\}", s):
        ttl = m.group(2).strip()
        if len(ttl) >= 4 and not CJK.search(ttl) and re.search(r"[A-Za-z]{4,}", ttl):
            probs.append("标题未译：%r" % ttl[:50])

    # 6 连续英文段落
    paras = [x.strip() for x in re.split(r"\n\s*\n", s) if x.strip()]
    for para in paras:
        if len(para) < 120 or CJK.search(para):
            continue
        if para.startswith(("\\begin{", "\\end{", "\\srcpage", "\\[")):
            continue
        words = re.findall(r"[A-Za-z]{3,}", para)
        if len(words) > 25:
            probs.append("疑似未译段落（%d 词）：%r" % (len(words), para[:60]))
            break

    # 7 译注类别
    for m in re.finditer(r"\\yizhu\{", s):
        seg = s[m.end():m.end() + 12]
        if not re.match(r"(术语背景|原文省略|原文笔误|存疑)", seg):
            probs.append("译注缺类别前缀：%r" % seg[:20])

    if verbose and probs:
        for x in probs:
            print("   -", x)
    return probs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("only", nargs="?")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args()
    secs = json.loads((WORK / "sections.json").read_text(encoding="utf-8"))
    bad = 0
    total = 0
    for sec in secs:
        if a.only and ("s%02d" % sec["sec"]) != a.only:
            continue
        probs = check_one(sec, a.verbose)
        n_items = len(re.findall(r"\\itemnum\{", (CHUNKS / ("s%02d.tex" % sec["sec"])).read_text(encoding="utf-8"))) if (CHUNKS / ("s%02d.tex" % sec["sec"])).exists() else 0
        total += n_items
        print("[%s] s%02d %2d 页 %3d 条目 %s" % ("FAIL" if probs else "PASS", sec["sec"],
              len(sec["pages"]), n_items, "；".join(probs) if probs else ""))
        bad += 1 if probs else 0
    print("—— 共 %d 节，%d 节有问题；条目总计 %d" % (len(secs), bad, total))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-115 分块自查器（译手自用，Lead 也用同一脚本复核）。

用法:
    python tools_selfcheck.py c03            # 自查 c03
    python tools_selfcheck.py c03 --quiet    # 只打印结论行

比对 `工程文件/work/orig/cNN.tex`（原文切片）与 `源码/chunks/cNN.tex`（译文），检查：
  1. 环境配对与各环境计数一致；
  2. \\label / \\ref / \\eqref / \\cite 序列一致（集合与多重集）；
  3. 数学片段多重集一致（\\text{}/\\mbox{}/\\textrm{}/\\emph{} 内的英文允许翻译，比对时统一打码）；
  4. 译注条数 2--3；
  5. 汉字数、段落数、每段是否含中文；
  6. 汉字之间不得出现半角 , ; : ! ?
  7. 黑名单词为零。
退出码 0 = 全部通过，1 = 有硬性问题。
"""
import io
import json
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
ORIG = os.path.join(HERE, "orig")
CHUNKS = os.path.join(ROOT, "源码", "chunks")

BLACK = ["知乎", "百度百科", "CSDN", "csdn", "简书", "博客园", "个人博客", "公众号", "B站", "bilibili"]
CJK = re.compile(r"[\u4e00-\u9fff]")
TEXT_MACROS = ("\\text{", "\\mbox{", "\\textrm{", "\\emph{", "\\textit{", "\\textbf{")


def read(p):
    with io.open(p, encoding="utf-8") as fh:
        return fh.read()


def mask_text(s):
    """把 \\text{...} 等宏的括号内容替换成占位符（内容允许翻译）。"""
    out = []
    i = 0
    n = len(s)
    while i < n:
        hit = None
        for m in TEXT_MACROS:
            if s.startswith(m, i):
                hit = m
                break
        if hit is None:
            out.append(s[i])
            i += 1
            continue
        out.append(hit)
        depth = 1
        j = i + len(hit)
        while j < n and depth:
            if s[j] == "{":
                depth += 1
            elif s[j] == "}":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        out.append("<TXT>")
        if j < n:
            out.append("}")
        i = j + 1
    return "".join(out)


def strip_notes(s):
    """删去 \\zhnote{...} 的整段（译注内的数学不计入片段多重集比对）。"""
    out = []
    i = 0
    tag = "\\zhnote{"
    while True:
        k = s.find(tag, i)
        if k < 0:
            out.append(s[i:])
            break
        out.append(s[i:k])
        j = k + len(tag)
        depth = 1
        while j < len(s) and depth > 0:
            if s[j] == "{":
                depth += 1
            elif s[j] == "}":
                depth -= 1
            j += 1
        i = j
    return "".join(out)


def math_fragments(s):
    """抽取数学片段（$..$、$$..$$、\\(..\\)、\\[..\\]、equation/align 类环境体）。"""
    s = mask_text(s)
    frags = []
    # 环境体
    for m in re.finditer(r"\\begin\{(equation\*?|align\*?|gather\*?|eqnarray\*?|multline\*?|split)\}(.*?)\\end\{\1\}",
                         s, re.S):
        frags.append("ENV:" + m.group(1) + ":" + m.group(2))
    # 行间 $$...$$
    for m in re.finditer(r"\$\$(.+?)\$\$", s, re.S):
        frags.append("D:" + m.group(1))
    # \[...\] 与 \(...\)
    for m in re.finditer(r"\\\[(.+?)\\\]", s, re.S):
        frags.append("B:" + m.group(1))
    for m in re.finditer(r"\\\((.+?)\\\)", s, re.S):
        frags.append("b:" + m.group(1))
    # 行内 $...$（排除已匹配的 $$）
    s2 = re.sub(r"\$\$(.+?)\$\$", "", s, flags=re.S)
    s2 = re.sub(r"\\\[.+?\\\]", "", s2, flags=re.S)
    for m in re.finditer(r"(?<!\$)\$(?!\$)(.+?)(?<!\$)\$(?!\$)", s2, re.S):
        frags.append("I:" + m.group(1))
    return Counter(" ".join(f.split()) for f in frags)


def env_counts(s):
    c = Counter()
    for m in re.finditer(r"\\begin\{([^}]+)\}", s):
        c[m.group(1)] += 1
    for m in re.finditer(r"\\end\{([^}]+)\}", s):
        c["/end:" + m.group(1)] += 1
    return c


def refs(s, macro):
    return Counter(re.findall(r"\\%s\{([^}]*)\}" % macro, s))


def paragraphs(tex):
    """按空行切段，去掉纯命令行与数学环境。"""
    out = []
    for blk in re.split(r"\n\s*\n", tex):
        t = blk.strip()
        if not t:
            continue
        if re.fullmatch(r"(\\(sub)*section\*?\{.*\}|\\begin\{.*\}|\\end\{.*\}|\\label\{.*\}|\\includegraphics.*|\\caption\{.*\}|\\centering|%.*)",
                        t, re.S):
            continue
        out.append(t)
    return out


def check(cid, quiet=False):
    po = os.path.join(ORIG, cid + ".tex")
    pt = os.path.join(CHUNKS, cid + ".tex")
    msgs = []
    hard = []
    if not os.path.exists(pt):
        print("[FAIL] %s: 译文缺失 %s" % (cid, pt))
        return False
    orig = read(po)
    tr = read(pt)
    if "PLACEHOLDER" in tr:
        hard.append("译文仍是占位文件")
    # 1 环境
    eo, et = env_counts(orig), env_counts(tr)
    if eo != et:
        diff = {k: (eo.get(k, 0), et.get(k, 0)) for k in set(eo) | set(et) if eo.get(k, 0) != et.get(k, 0)}
        hard.append("环境计数不一致 %s" % diff)
    # 2 交叉引用
    for mac in ("label", "ref", "eqref", "cite"):
        ro, rt = refs(orig, mac), refs(tr, mac)
        if ro != rt:
            hard.append("\\%s 不一致: 原文 %s / 译文 %s" % (mac, dict(ro), dict(rt)))
    # 3 数学片段
    mo, mt = math_fragments(orig), math_fragments(strip_notes(tr))
    if mo != mt:
        miss = [k for k in mo if mo[k] > mt.get(k, 0)]
        extra = [k for k in mt if mt[k] > mo.get(k, 0)]
        hard.append("数学片段不一致：缺 %d 段 %s / 多 %d 段 %s"
                    % (len(miss), [x[:60] for x in miss[:3]],
                       len(extra), [x[:60] for x in extra[:3]]))
    # 4 译注
    notes = len(re.findall(r"\\zhnote\{", tr)) + len(re.findall(r"\\tutornote\{", tr))
    if not (2 <= notes <= 3):
        hard.append("译注 %d 条（要求 2--3）" % notes)
    for m in re.finditer(r"\\zhnote\{(.+?)\}", tr, re.S):
        body = m.group(1)
        if not re.search(r"\[来源：|\[译者按|\[依据：|\\cite\{", body):
            hard.append("译注缺来源: %s" % body[:40])
    # 5 汉字/段落
    nhan = len(CJK.findall(tr))
    min_han = 60 if cid == "c14" else 200      # 参考文献块以英文条目为主
    if nhan < min_han:
        hard.append("汉字仅 %d 个（下限 %d，疑未译）" % (nhan, min_han))
    paras = paragraphs(tr)
    if cid != "c14":                            # 参考文献条目无需中文
        nopar = [p[:40] for p in paras if not CJK.search(p)]
        if nopar:
            hard.append("含 %d 个中文段落缺中文（前 %s）" % (len(nopar), nopar[:3]))
    # 6 汉字间半角标点
    bad = re.findall(r"[\u4e00-\u9fff][,;:!?][\u4e00-\u9fff]", tr)
    if bad:
        hard.append("汉字间半角标点 %d 处: %s" % (len(bad), bad[:5]))
    # 7 黑名单
    for w in BLACK:
        if w in tr:
            hard.append("命中黑名单词「%s」" % w)
    # 8 残留
    for w in ("TODO", "FIXME", "待补", "待核", "XXX", "???"):
        if w in tr:
            hard.append("残留标记「%s」" % w)
    # 结论
    status = "PASS" if not hard else "FAIL"
    if quiet:
        print("%s %s  汉字=%d 段=%d 译注=%d 行=%d" % (status, cid, nhan, len(paras), notes, tr.count("\n") + 1))
    else:
        print("=" * 60)
        print("%s %s" % (status, cid))
        print("  原文 %d 行 / 译文 %d 行；汉字 %d；段落 %d；译注 %d 条"
              % (orig.count("\n") + 1, tr.count("\n") + 1, nhan, len(paras), notes))
        for h in hard:
            print("  [硬伤] " + h)
        for m in msgs:
            print("  [提示] " + m)
    return not hard


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    ids = sys.argv[1:]
    quiet = "--quiet" in ids
    ids = [i for i in ids if not i.startswith("--")]
    if ids == ["all"]:
        ids = [c["id"] for c in json.load(io.open(os.path.join(HERE, "chunks.json"), encoding="utf-8"))]
    ok = True
    for cid in ids:
        ok = check(cid, quiet) and ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

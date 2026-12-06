# -*- coding: utf-8 -*-
"""SY02-55 分节体检：逐节核对结构、页锚、条目序列、禁用的交叉引用等。

用法：
    python tools/check_sections.py                 # 全部 12 节
    python tools/check_sections.py s03 --verbose   # 只查 s03，打印细节
退出码 0 表示全绿。
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]          # 工程根
SRC = ROOT / "源码"
CHUNKS = SRC / "chunks"
WORK = ROOT / "工程文件" / "work"

BANNED = [r"\ref", r"\eqref", r"\label", r"\cite", r"\pageref", r"\autoref",
          r"\nocite", r"\bibliography"]
# 原文条目类型 → 译稿环境名（与 工程文件/work/sections.json 的 seq 对应）
TYPE2ENV = {
    "Theorem": "thm", "Proposition": "prop", "Proposition-Construction": "propconstr",
    "Lemma": "lem", "Lemma-Construction": "lemconstr", "Corollary": "cor",
    "Definition": "defn", "Conjecture": "conj", "Remark": "rem", "Axiom": "ax",
    "Quasi-Theorem": "qthm", "Quasi-Lemma": "qlem", "Quasi-Proposition": "qprop",
    "Corollary-of-Conjecture": "corconj", "Question": "quest", "Claim": "claim",
}

ITEMS = ["thm", "lem", "prop", "cor", "conj", "defn", "rem", "qthm", "qlem",
         "qprop", "propconstr", "lemconstr", "corconj", "ax", "quest", "claim"]

CJK = re.compile(r"[\u4e00-\u9fff]")


def strip_comments(s):
    return re.sub(r"(?m)(?<!\\)%.*$", "", s)


def find_file(nn):
    p = CHUNKS / ("s%02d.tex" % nn)
    return p if p.exists() else None


def headings(s):
    out = []
    for m in re.finditer(r"\\(ssec|sssec)\{", s):
        out.append(m.group(1))
    return out


def brackets_ok(s):
    """去注释、去 \\{ \\} 后花括号是否配平。"""
    t = strip_comments(s)
    t = t.replace(r"\{", "").replace(r"\}", "")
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


def check_one(nn, sec, verbose=False):
    p = find_file(nn)
    probs = []
    if p is None:
        return ["缺文件 chunks/s%02d.tex" % nn]
    raw = p.read_text(encoding="utf-8")
    s = strip_comments(raw)
    body = strip_comments(raw)

    # 1 节标题
    first = None
    for line in raw.splitlines():
        ls = line.strip()
        if not ls or ls.startswith("%"):
            continue
        first = ls
        break
    if first is None or not re.match(r"\\section\*?\{", first):
        probs.append("首行不是 \\section{…}：%r" % (first or "")[:60])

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
    t = strip_comments(raw).replace(r"\$", "")
    if t.count("$") % 2:
        probs.append("$ 数为奇数")
    if len(re.findall(r"\\\[", t)) != len(re.findall(r"\\\]", t)):
        probs.append("\\[ \\] 不配平")

    # 4 页锚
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

    # 5 条目序列
    seq = [m.group(1) for m in re.finditer(r"\\begin\{(%s)\}" % "|".join(ITEMS), s)]
    raw = sec.get("seq") or []
    exp = []
    for it in raw:
        t = it[0] if isinstance(it, (list, tuple)) and it else it
        exp.append(TYPE2ENV.get(t, t) if isinstance(t, str) else t)
    if seq != exp:
        probs.append("条目序列不符：实得 %s / 应为 %s" % (seq, exp))

    # 6 可选参数里不许手写编号
    for m in re.finditer(r"\\begin\{(%s)\}\[([^\]]*)\]" % "|".join(ITEMS), s):
        if re.search(r"\b\d+\.\d+", m.group(2)):
            probs.append("条目可选参数写死了编号：%r" % m.group(2)[:40])

    # 7 小节计数
    h = headings(s)
    if h.count("ssec") != sec.get("ssec", 0):
        probs.append("\\ssec 数 %d ≠ %d" % (h.count("ssec"), sec.get("ssec", 0)))
    if h.count("sssec") != sec.get("sssec", 0):
        probs.append("\\sssec 数 %d ≠ %d" % (h.count("sssec"), sec.get("sssec", 0)))

    # 8 标题未被翻译
    for m in re.finditer(r"\\(ssec|sssec)\{([^{}]*)\}", s):
        ttl = m.group(2).strip()
        if len(ttl) >= 4 and not CJK.search(ttl) and re.search(r"[A-Za-z]{4,}", ttl):
            probs.append("标题未译：%r" % ttl[:50])

    # 9 连续英文段落（未翻译）
    paras = [x.strip() for x in re.split(r"\n\s*\n", s) if x.strip()]
    for para in paras:
        if len(para) < 120:
            continue
        if CJK.search(para):
            continue
        if para.startswith(("\\begin{", "\\end{", "\\srcpage", "\\[")):
            continue
        words = re.findall(r"[A-Za-z]{3,}", para)
        if len(words) > 25:
            probs.append("疑似未译段落（%d 词）：%r" % (len(words), para[:60]))
            break

    # 10 译注类别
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
    total_items = 0
    for sec in secs:
        nn = sec["sec"]
        if a.only and ("s%02d" % nn) != a.only:
            continue
        probs = check_one(nn, sec, a.verbose)
        total_items += sec.get("n_items", 0)
        tag = "FAIL" if probs else "PASS"
        print("[%s] s%02d  %2d 页  %2d 条目  %s" % (tag, nn, sec["n_pages"], sec.get("n_items", 0),
                                                  "；".join(probs) if probs else ""))
        bad += 1 if probs else 0
    print("—— 共 %d 节，%d 节有问题；条目总计 %d" % (len(secs), bad, total_items))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

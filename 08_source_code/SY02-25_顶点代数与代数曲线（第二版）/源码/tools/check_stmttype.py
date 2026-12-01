# -*- coding: utf-8 -*-
"""核对断言类型：底本 "N.M.K. Theorem." 之类与译文 \\statement{类型}{N.M.K}{} 比对。

用法：python tools/check_stmttype.py
只报类型不一致与「原文是定理/引理…而译文没写成 \\statement」两类。
"""
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "chunks")
BLOCKS = os.path.normpath(os.path.join(ROOT, "..", "..", "..", "..", "_底本",
                                       "SY02-25", "ch_blocks"))

EN = {
    "Definition": "定义", "Theorem": "定理", "Lemma": "引理",
    "Proposition": "命题", "Corollary": "推论", "Remark": "注",
    "Example": "例", "Exercise": "习题", "Conjecture": "猜想",
    "Construction": "构造", "Claim": "断言", "Assertion": "断言",
    "Question": "问题", "Notation": "记号", "Convention": "约定",
}

NUM = r"(?:\d+\.\d+\.\d+|A\.\d+\.\d+)"
SRC_RE = re.compile(r"^(" + NUM + r")\.\s*(Definition|Theorem|Lemma|Proposition|"
                    r"Corollary|Remark|Example|Exercise|Conjecture|Construction|"
                    r"Claim|Assertion|Question|Notation|Convention)\b")
STMT_RE = re.compile(r"\\statement\{([^}]*)\}\{(" + NUM + r")\}")
PARA_RE = re.compile(r"\\para\{(" + NUM + r")\}")


def source_types(block):
    path = os.path.join(BLOCKS, block + ".txt")
    if not os.path.exists(path):
        return None
    got = {}
    for line in io.open(path, encoding="utf-8"):
        m = SRC_RE.match(line.strip())
        if m:
            num, kind = m.group(1), m.group(2)
            got.setdefault(num, EN[kind])
    return got


PARA_OK = {"注", "例", "构造", "习题", "记号", "约定"}


def norm(kind):
    kind = kind.split("--")[0].split("–")[0]
    kind = re.sub(r"[（(].*?[)）]", "", kind).strip()
    return {"练习": "习题"}.get(kind, kind)


def tex_types(block):
    text = io.open(os.path.join(SRC, block + ".tex"), encoding="utf-8").read()
    got = {}
    for kind, num in STMT_RE.findall(text):
        got[num] = kind
    for num in PARA_RE.findall(text):
        got.setdefault(num, "\\para")
    return got


def ok(src_kind, tex_kind):
    if tex_kind is None:
        return False
    t = norm(tex_kind)
    if t == src_kind:
        return True
    return t == "\\para" and src_kind in PARA_OK


def main():
    blocks = sorted(f[:-4] for f in os.listdir(SRC) if f.endswith(".tex"))
    bad = 0
    for b in blocks:
        src = source_types(b)
        if src is None:
            continue
        tex = tex_types(b)
        wrong = [(n, src[n], tex.get(n, "缺")) for n in sorted(src)
                 if not ok(src[n], tex.get(n))]
        if wrong:
            bad += len(wrong)
            print("[%s]" % b)
            for n, a, t in wrong:
                print("    %-9s 原书 %-4s / 译文 %s" % (n, a, t))
    print("--------------------------------------------------------------")
    print("断言类型比对：不一致 %d 处" % bad)
    return 0 if bad == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

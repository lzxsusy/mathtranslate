# -*- coding: utf-8 -*-
r"""SY22-09 逐块自查：把 源码/chunks/chNN.tex 与 工程文件/work/src_chunks/chNN_src.tex 对照。
（沿用已交付样板 SY22-08 的 tools_checkchunks.py；块清单读 chunks.json；\text/\mbox/\hbox
 内的人话不参与数学比对；\cite/\ref 参数按折叠空白后的多重集比对。源块与译文均先把
 旧式公式宏规范为标准环境后再比，防止排版层差异掩盖符号改动。）

用途：机器判"数学零改动 + 结构未漂移 + 译注合规 + 标点合规"。
用法：
  python 工程文件/work/tools_checkchunks.py            # 全部块
  python 工程文件/work/tools_checkchunks.py ch07       # 单块
  python 工程文件/work/tools_checkchunks.py ch07 -v    # 打印差异细节

检查项
  1 \label 集合、2 \ref/\eqref 多重集、3 \cite 多重集
  4 行内数学 $...$ 多重集、5 行间公式（equation/align/gather/multline/eqnarray/$$）体
  6 环境计数（含 itemize/enumerate/figure/proof）
  7 \section/\subsection 条数与层级
  8 汉字数、译注条数、译注来源标记缺失数
  9 中文之间的半角标点
 10 残留标记（TODO/待补/待核/???）
 11 译注密度提示
"""
import io
import json
import os
import re
import sys
from collections import Counter

if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
SRCDIR = os.path.join(WORK, "src_chunks")
CHUNKS = os.path.join(ROOT, "源码", "chunks")

CJK = re.compile(r"[\u4e00-\u9fff]")
HALF = re.compile(r"[\u4e00-\u9fff][,;:!?][\u4e00-\u9fff]")
BADMARK = re.compile(r"(TODO|FIXME|待补|待核|XXX|\?\?\?)")

MATH_ENVS = ("equation", "align", "gather", "multline", "eqnarray", "aligned",
             "gathered", "split", "matrix", "pmatrix", "bmatrix", "smallmatrix",
             "array", "cases", "align*", "equation*", "gather*", "aligned*")


def strip_notes(t):
    """去掉 \\zhnote{...}（花括号配对），避免译注里的中文/数学干扰对照。"""
    out, i = [], 0
    while True:
        m = re.search(r"\\zhnote\s*\{", t[i:])
        if not m:
            out.append(t[i:])
            break
        s = i + m.start()
        out.append(t[i:s])
        j = i + m.end()
        depth = 1
        while j < len(t) and depth > 0:
            c = t[j]
            if c == "\\":
                j += 2
                continue
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            j += 1
        i = j
    return "".join(out)


def norm(s):
    """比对数学时把 \text{...} 的内容屏蔽掉：\text 里的字是"人话"，按纪律要译成中文，
    不属数学本体。\text{ (mod } n) 这类公式内记号照旧保留（译不译都不影响本比对）。
    """
    prev = None
    while prev != s:
        prev = s
        s = re.sub(r"\\(?:text|mbox|hbox)\{(?:[^{}]|\{[^{}]*\})*\}", "", s)
    return re.sub(r"\s+", " ", s).strip()


def take_display(t):
    """取出 $$...$$ 与各类行间数学环境的完整体，返回 (剩余文本, 体列表)。"""
    bodies = []

    def grab_env(text, name):
        nonlocal bodies
        pat = re.compile(r"\\begin\{(%s\*?)\}(.*?)\\end\{\1\}" % re.escape(name), re.S)
        while True:
            m = pat.search(text)
            if not m:
                break
            bodies.append(norm(m.group(2)))
            text = text[:m.start()] + " " + text[m.end():]
        return text

    for e in MATH_ENVS:
        t = grab_env(t, e)
    pat = re.compile(r"\$\$(.*?)\$\$", re.S)
    while True:
        m = pat.search(t)
        if not m:
            break
        bodies.append(norm(m.group(1)))
        t = t[:m.start()] + " " + t[m.end():]
    pat2 = re.compile(r"\\\[(.*?)\\\]", re.S)
    while True:
        m = pat2.search(t)
        if not m:
            break
        bodies.append(norm(m.group(1)))
        t = t[:m.start()] + " " + t[m.end():]
    return t, bodies


def inline_math(t):
    """取剩余文本里的 $...$（已去掉 $$…$$）。"""
    t, _ = take_display(t)          # 去掉行间公式
    out = []
    i = 0
    while i < len(t):
        if t[i] == "$" and (i == 0 or t[i - 1] != "\\"):
            j = i + 1
            while j < len(t):
                if t[j] == "$" and t[j - 1] != "\\":
                    break
                j += 1
            if j < len(t):
                out.append(norm(t[i + 1:j]))
                i = j + 1
                continue
        i += 1
    return out


ENV_ALIAS = {"exa": "example", "cla": "claim"}


def canon(s):
    rules = [
        (r"\\beq(?![A-Za-z])", r"\\begin{equation}"),
        (r"\\eeq(?![A-Za-z])", r"\\end{equation}"),
        (r"\\be(?![A-Za-z])", r"\\begin{equation}"),
        (r"\\ee(?![A-Za-z])", r"\\end{equation}"),
        (r"\\ba(?![A-Za-z])", r"\\begin{aligned}"),
        (r"\\ea(?![A-Za-z])", r"\\end{aligned}"),
        (r"\\nn(?![A-Za-z])", r"\\nonumber"),
    ]
    for old, new in rules:
        s = re.sub(old, new, s)
    return s


def counts(t):
    """环境计数。源块沿用底本的环境名（exa/cla），译文为让 gate 的路线偏离检查
    认得出"例/断言"，改用 example/claim；两者按同一名字归一后再比。"""
    c = Counter()
    for m in re.finditer(r"\\begin\{([A-Za-z*]+)\}", t):
        c[ENV_ALIAS.get(m.group(1), m.group(1))] += 1
    return c


def one(cid, verbose=False):
    src_p = os.path.join(SRCDIR, "%s_src.tex" % cid)
    tex_p = os.path.join(CHUNKS, "%s.tex" % cid)
    fails, notes = [], []

    if not os.path.exists(tex_p):
        return ["%s: 缺译稿 %s" % (cid, tex_p)], 0
    src = src_p if os.path.exists(src_p) else ""
    if not src:
        return ["%s: 缺源块 %s" % (cid, src_p)], 0
    S = io.open(src, encoding="utf-8").read()
    T = io.open(tex_p, encoding="utf-8").read()
    S_comm = re.sub(r"(?m)(?<!\\)%.*$", "", S)
    T_comm = re.sub(r"(?m)(?<!\\)%.*$", "", T)
    S_n = strip_notes(canon(S_comm))
    T_n = strip_notes(canon(T_comm))

    # 1 label
    ls, lt = set(re.findall(r"\\label\{([^}]*)\}", S_n)), set(re.findall(r"\\label\{([^}]*)\}", T_comm))
    if ls != lt:
        fails.append("label 不一致: 缺 %s / 多 %s" % (sorted(ls - lt), sorted(lt - ls)))
    # 2 ref / eqref / cite —— 在去掉译注后比对，允许译注里引用定理（\ref）
    for cmd in ("ref", "eqref", "cite"):
        normarg = lambda a: re.sub(r"\s+", " ", a).replace(", ", ",").strip()
        rs = Counter(normarg(a) for a in re.findall(r"\\%s\*?\{([^}]*)\}" % cmd, S_n))
        rt = Counter(normarg(a) for a in re.findall(r"\\%s\*?\{([^}]*)\}" % cmd, T_n))
        if rs != rt:
            fails.append("\\%s 不一致: 源 %s 译 %s" % (cmd, dict(rs), dict(rt)))

    # 4/5 数学
    _, ds = take_display(S_n)
    _, dt = take_display(T_n)
    if Counter(ds) != Counter(dt):
        only_s = Counter(ds) - Counter(dt)
        only_t = Counter(dt) - Counter(ds)
        fails.append("行间公式不一致: 源独有 %d 条 / 译独有 %d 条" % (sum(only_s.values()), sum(only_t.values())))
        if verbose:
            for k in list(only_s)[:3]:
                notes.append("  源有: " + k[:160])
            for k in list(only_t)[:3]:
                notes.append("  译有: " + k[:160])
    ims, imt = Counter(inline_math(S_n)), Counter(inline_math(T_n))
    if ims != imt:
        d1, d2 = Counter(ims) - Counter(imt), Counter(imt) - Counter(ims)
        fails.append("行内数学不一致: 源独有 %d 个 / 译独有 %d 个" % (sum(d1.values()), sum(d2.values())))
        if verbose:
            for k in list(d1)[:6]:
                notes.append("  源有: $%s$" % k[:120])
            for k in list(d2)[:6]:
                notes.append("  译有: $%s$" % k[:120])

    # 6 环境计数
    cs, ct = counts(S_n), counts(T_n)
    for k in sorted(set(cs) | set(ct)):
        if cs.get(k, 0) != ct.get(k, 0):
            fails.append("环境 %s 计数 %d → %d" % (k, cs.get(k, 0), ct.get(k, 0)))

    # 7 section 条数
    for lvl in ("section", "subsection"):
        a = len(re.findall(r"\\%s\*?\{" % lvl, S_n))
        b = len(re.findall(r"\\%s\*?\{" % lvl, T_n))
        if a != b:
            fails.append("\\%s 条数 %d → %d" % (lvl, a, b))

    # 8 译注
    notes_list = re.findall(r"\\zhnote\s*\{", T)
    nonotes = 0
    for m in re.finditer(r"\\zhnote\s*\{", T):
        j, depth = m.end(), 1
        body = ""
        while j < len(T) and depth > 0:
            c = T[j]
            if c == "\\":
                j += 2
                continue
            if c == "{":
                depth += 1
            elif c == "}":
                depth -= 1
            j += 1
        body = T[m.end():j - 1]
        if not any(k in body for k in ("[来源：", "[译者按", "[依据：")):
            nonotes += 1
    nhan = len(CJK.findall(T_n))
    if nonotes:
        fails.append("译注缺来源标记 %d 条" % nonotes)

    # 9 半角标点
    bad = [m.group(0) for m in HALF.finditer(strip_notes(T_n))]
    if bad:
        fails.append("中文间半角标点 %d 处: %s" % (len(bad), bad[:5]))

    # 10 残留
    res = [m.group(0) for m in BADMARK.finditer(T)]
    if res:
        fails.append("残留标记 %d 处: %s" % (len(res), res[:5]))

    # 11 译注密度
    if nhan > 300:
        dens = len(notes_list) / (nhan / 1000.0)
        if dens > 5:
            notes.append("  [提示] 译注密度 %.1f 条/千字（偏高）" % dens)

    return fails, nhan, len(notes_list), notes


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    verbose = "-v" in sys.argv
    if args:
        ids = args
    else:
        plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
        ids = [c["id"] for c in plan]
    ids = [i[:-4] if i.endswith(".tex") else i for i in ids]
    tot_fail = 0
    tot_han = tot_note = 0
    for cid in ids:
        r = one(cid, verbose)
        if len(r) == 2:
            fails, han = r
            notes, nn = [], 0
        else:
            fails, han, nn, notes = r
        tot_han += han
        tot_note += nn
        if fails:
            tot_fail += len(fails)
            print("FAIL %s  (%d 汉字, %d 译注)" % (cid, han, nn))
            for f in fails:
                print("   ✗ " + f)
        else:
            print("PASS %s  (%d 汉字, %d 译注)" % (cid, han, nn))
        if verbose:
            for n in notes:
                print(n)
    print("\n合计：汉字 %d，译注 %d，失败项 %d" % (tot_han, tot_note, tot_fail))
    return 1 if tot_fail else 0


if __name__ == "__main__":
    sys.exit(main())

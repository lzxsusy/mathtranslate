# -*- coding: utf-8 -*-
"""逐块质检：数学零改动、环境/标签/引用序列、汉字数、全角标点、译注条数。
用法： python tools_check_chunk.py a01 [a02 ...]   或   python tools_check_chunk.py all
"""
import os
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.abspath(__file__))
CH = os.path.join(ROOT, "源码", "chunks")
FRONT = {"a00", "b00"}   # 卷首块：题名+摘要，篇幅短，豁免字数与译注下限

MATH_ENVS = r"(?:equation\*?|align\*?|aligned|alignat\*?|gather\*?|gathered|multline\*?|" \
            r"eqnarray\*?|split|array|matrix|pmatrix|bmatrix|vmatrix|Vmatrix|smallmatrix|" \
            r"cases|xy|tikzcd|tikzpicture|displaymath|math)"
CJK = re.compile(r"[\u4e00-\u9fff]")
PUNCT_ASCII = ",.;:?!"
CJK_RANGE = r"\u4e00-\u9fff\u3000-\u303f\uff00-\uffef"


def strip_comments(t):
    return re.sub(r"(?<!\\)%.*", "", t)


def norm_math(s):
    s = re.sub(r"\\(text|mbox|emph|textbf|textit|textrm|operatorname\*?)\s*\{(?:[^{}]|\{[^{}]*\})*\}",
               r"\\\1{}", s)
    s = re.sub(r"\s+", "", s)
    return s


def math_segments(t):
    """所有公式片段（不含环境体里的散文）。"""
    t = strip_comments(t)
    segs = []
    # 环境体
    for m in re.finditer(r"\\begin\{(%s)\}" % MATH_ENVS, t):
        env = m.group(1)
        start = m.end()
        endm = re.search(r"\\end\{%s\}" % re.escape(env), t[start:])
        if endm:
            segs.append(t[start:start + endm.start()])
    # $$..$$、\[..\]、\(..\)、$..$：单趟扫描，避免 $$ 被当成两个 $ 
    i, n = 0, len(t)
    while i < n:
        if t.startswith("$$", i):
            j = t.find("$$", i + 2)
            if j < 0:
                break
            segs.append(t[i:j + 2])
            i = j + 2
            continue
        if t[i] == "$":
            j = i + 1
            while j < n and not (t[j] == "$" and t[j - 1] != "\\"):
                j += 1
            if j >= n:
                break
            segs.append(t[i:j + 1])
            i = j + 1
            continue
        if t.startswith("\\[", i):
            j = t.find("\\]", i + 2)
            if j < 0:
                break
            segs.append(t[i:j + 2])
            i = j + 2
            continue
        if t.startswith("\\(", i):
            j = t.find("\\)", i + 2)
            if j < 0:
                break
            segs.append(t[i:j + 2])
            i = j + 2
            continue
        i += 1
    return Counter(norm_math(s) for s in segs if norm_math(s))


def env_seq(t):
    return re.findall(r"\\(begin|end)\{([^{}]+)\}", strip_comments(t))


def cmd_args(t, name):
    out, pat = [], "\\" + name + "{"
    i = 0
    while True:
        j = t.find(pat, i)
        if j < 0:
            return out
        k, depth = j + len(pat), 1
        while k < len(t) and depth:
            if t[k] == "{":
                depth += 1
            elif t[k] == "}":
                depth -= 1
            k += 1
        out.append(t[j + len(pat):k - 1])
        i = k


def check(cid):
    front = cid in FRONT
    sp = os.path.join(CH, cid + ".src.txt")
    tp = os.path.join(CH, cid + ".tex")
    fails, warns = [], []
    if not os.path.exists(tp):
        return [f"{cid}: 缺译文 {cid}.tex"], []
    src = open(sp, encoding="utf-8").read()
    out = open(tp, encoding="utf-8").read()

    # 1 数学多重集
    ms, mo = math_segments(src), math_segments(out)
    if ms != mo:
        only_s, only_o = ms - mo, mo - ms
        msg = f"数学片段不一致：原文多 {sum(only_s.values())} 段、译文多 {sum(only_o.values())} 段"
        ex = list(only_s.elements())[:2] + list(only_o.elements())[:2]
        fails.append(msg + "；样例：" + " | ".join(x[:60] for x in ex))

    # 2 环境序列
    es, eo = env_seq(src), env_seq(out)
    if es != eo:
        for i, (x, y) in enumerate(zip(es, eo)):
            if x != y:
                fails.append(f"环境序列第 {i+1} 处不同：原文 {x} / 译文 {y}")
                break
        else:
            fails.append(f"环境个数不同：原文 {len(es)} / 译文 {len(eo)}")

    # 3 label / ref / cite
    for name in ("label", "ref", "eqref", "cite", "bib"):
        a, b = cmd_args(src, name), cmd_args(out, name)
        if name in ("label", "bib"):
            if a != b:
                fails.append(f"\\{name} 序列与原文不一致（原文 {len(a)} 个 / 译文 {len(b)} 个）")
        elif Counter(a) != Counter(b):
            fail_s, fail_o = Counter(a) - Counter(b), Counter(b) - Counter(a)
            fails.append(f"\\{name} 多重集不一致：少 {dict(fail_s)} 多 {dict(fail_o)}")

    # 4 汉字数
    han = len(CJK.findall(strip_comments(out)))
    if han < (60 if front else 200):
        fails.append(f"汉字只有 {han} 字，疑似没译")
    elif han < len(re.sub(r"\s", "", strip_comments(src))) * 0.15:
        warns.append(f"汉字/原文字符 = {han}/{len(strip_comments(src))}，偏低（可能有大段英文残留）")

    # 5 全角标点：两个汉字之间不得出现半角标点
    for m in re.finditer(r"[%s][%s][%s]" % (CJK_RANGE, re.escape(PUNCT_ASCII), CJK_RANGE), out):
        fails.append(f"汉字之间用了半角标点：…{m.group(0)}…（应改全角）")
        break
    # 6 译注
    n = len(re.findall(r"\\zhnote\s*\{", out))
    if n < 2 and not front:
        fails.append(f"译注只有 {n} 条（要求 ≥2，目标 2–3）")
    elif n > 4:
        warns.append(f"译注 {n} 条，偏多（目标 2–3）")

    # 7 行数比（提示）
    ls = len([x for x in src.split("\n") if x.strip()])
    lo = len([x for x in out.split("\n") if x.strip()])
    if lo and (lo / ls > 1.3 or lo / ls < 0.7):
        warns.append(f"非空行数 {ls}→{lo}（比 {lo/ls:.2f}）")
    return fails, warns, han


def main():
    ids = sys.argv[1:]
    if not ids or ids[0] == "all":
        ids = sorted({f[:-8] for f in os.listdir(CH) if f.endswith(".src.txt")})
        ids = [i for i in ids if os.path.exists(os.path.join(CH, i + ".tex"))]
    bad = 0
    for cid in ids:
        r = check(cid)
        if isinstance(r[0], str):
            print("MISSING", r[0]); bad += 1; continue
        fails, warns, han = r if len(r) == 3 else (r[0], r[1], 0)
        for w in warns:
            print(f"  [提示] {cid}: {w}")
        if fails:
            bad += 1
            print(f"FAIL {cid}")
            for f in fails:
                print("   ✗ " + f)
        else:
            print(f"PASS {cid}  汉字 {han}")
    print("=== 全部 PASS" if not bad else f"=== {bad} 块未通过")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

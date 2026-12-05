# -*- coding: utf-8 -*-
"""核对 chunks/<id>.tex 与 源文/<id>.tex：数学段逐字相同、环境/label/ref/cite 序列相同、段落数相同。

用法: python tools_verify_chunks.py [id ...]   不给 id 则核对全部已存在的块。
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRCD = os.path.join(ROOT, "源码", "源文")
DSTD = os.path.join(ROOT, "源码", "chunks")

MATH_ENVS = (r"equation\*?|align\*?|gather\*?|multline\*?|array|matrix|pmatrix|bmatrix|"
             r"Bmatrix|vmatrix|Vmatrix|smallmatrix|xy|tikzpicture|tikzcd|cases|split|"
             r"aligned|subequations|dmath\*?")


def strip_comments(t):
    return "\n".join(re.sub(r"(?<!\\)%.*$", "", ln) for ln in t.split("\n"))


def norm_layout(x):
    # 排版专用包装（不改变数学内容）
    for a, b in ((r"\resizebox{\linewidth}{!}{$\displaystyle", ""), (r"\allowbreak", ""),
                 (r"\displaystyle", "")):
        x = x.replace(a, b)
    if x.endswith("$}"):
        x = x[:-2]
    return x


def math_segments(t):
    segs = []
    pats = [
        re.compile(r"\$\$.*?\$\$", re.S),
        re.compile(r"(?<!\$)\$(?!\$).*?(?<!\$)\$(?!\$)", re.S),
        re.compile(r"\\\[.*?\\\]", re.S),
        re.compile(r"\\\(.*?\\\)", re.S),
        re.compile(r"\\begin\{(?:" + MATH_ENVS + r")\}.*?\\end\{(?:" + MATH_ENVS + r")\}", re.S),
    ]
    spans = []
    for p in pats:
        for m in p.finditer(t):
            spans.append((m.start(), m.end(), m.group(0)))
    spans.sort()
    last = -1
    for a, b, s in spans:
        if a >= last:
            s = s.replace(r"\resizebox{\linewidth}{!}{$\displaystyle", "")
            if s.endswith("$}\\]") or s.endswith("$}"):
                s = s[: s.rfind("$}")] + r"\]"
            elif s.endswith("$}$$"):
                s = s[:-4] + "$$"
            s = s.replace(r"\allowbreak", "").replace(r"\displaystyle", "")
            # 去掉 wrappers 后重新配平 $$ 以外的定界符
            segs.append(s)
            last = b
    return segs


def _strip_macro_arg(t, macro):
    out, i = [], 0
    pat = "\\" + macro + "{"
    while True:
        j = t.find(pat, i)
        if j < 0:
            out.append(t[i:])
            break
        out.append(t[i:j] + "\\" + macro + "{}")
        k = j + len(pat)
        depth = 1
        while k < len(t) and depth:
            if t[k] == "{":
                depth += 1
            elif t[k] == "}":
                depth -= 1
            k += 1
        i = k
    return "".join(out)


def norm_math(t):
    """\\text{}/\\mbox{} 内的文字允许翻译；空白差异忽略。"""
    for m in ("text", "mbox"):
        t = _strip_macro_arg(t, m)
    t = re.sub(r"\s+", "", t).rstrip("$")
    return re.sub(r"[,.;:]+$", "", t)


def cmds(t, name):
    return re.findall(r"\\" + name + r"\{[^}]*\}", t)


def envs(t):
    return re.findall(r"\\(begin|end)\{[^}]*\}", t)


def paras(t):
    return len([b for b in re.split(r"\n\s*\n", t.strip()) if b.strip()])


def check(cid):
    sp = os.path.join(SRCD, cid + ".tex")
    dp = os.path.join(DSTD, cid + ".tex")
    if not os.path.exists(dp):
        return cid, ["缺目标文件"], {}
    s = strip_comments(open(sp, encoding="utf-8").read())
    d = strip_comments(open(dp, encoding="utf-8").read())
    ms = [norm_math(x) for x in math_segments(s)]
    md = [norm_math(x) for x in math_segments(d)]
    issues = []
    # 数学段按多重集比较：中文语序可移动公式位置，但不许增删改
    from collections import Counter
    cs, cd = Counter(ms), Counter(md)
    if cs != cd:
        miss = list((cs - cd).elements())
        extra = list((cd - cs).elements())
        msg = f"数学段不同：缺 {len(miss)} 增 {len(extra)}"
        if miss:
            msg += f"；缺例 {miss[0][:50]!r}"
        if extra:
            msg += f"；增例 {extra[0][:50]!r}"
        issues.append(msg)
    es, ed = envs(s), envs(d)
    if es != ed:
        issues.append(f"环境 begin/end 序列不同（{len(ed)} vs {len(es)}）")
    for nm in ("label", "item"):
        a, b = cmds(s, nm), cmds(d, nm)
        if a != b:
            issues.append(f"\\{nm} 序列不同（{len(b)} vs {len(a)}）")
    for nm in ("ref", "eqref", "cite"):
        a, b = Counter(cmds(s, nm)), Counter(cmds(d, nm))
        if a != b:
            issues.append(f"\\{nm} 多重集不同（{sum(b.values())} vs {sum(a.values())}）")
    ps, pd = paras(s), paras(d)
    if ps != pd:
        issues.append(f"段落数 {pd} != {ps}")
    n_cjk = len(re.findall(r"[\u4e00-\u9fff]", d))
    if n_cjk < 50:
        issues.append(f"中文字符仅 {n_cjk}")
    return cid, issues, {"math": len(ms), "paras": ps, "cjk": n_cjk}


def main():
    ids = sys.argv[1:] or sorted(f[:-4] for f in os.listdir(SRCD) if f.endswith(".tex"))
    ok = 0
    for cid in ids:
        cid, issues, info = check(cid)
        if issues:
            print(f"✗ {cid}: " + "；".join(issues))
        else:
            print(f"✓ {cid}  math={info['math']} paras={info['paras']} cjk={info['cjk']}")
            ok += 1
    print(f"\n{ok}/{len(ids)} 通过")


if __name__ == "__main__":
    main()

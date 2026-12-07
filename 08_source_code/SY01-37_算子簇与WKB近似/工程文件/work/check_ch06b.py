# -*- coding: utf-8 -*-
"""ch06b 自检：数学内容逐字对比、括号配平、表格/图/脚注计数。"""
import re, sys, unicodedata

base = r"C:\Users\admin\Desktop\GMN系列\01_翻译\SY01-37_算子簇与WKB近似\源码\chunks"
orig = open(base + r"\orig_ch06b.tex", encoding="utf-8").read()
new = open(base + r"\ch06b.tex", encoding="utf-8").read()


def masks(s):
    """返回 (去掉所有数学与环境的骨架, 数学块列表)。"""
    math_blocks = []
    # 显示环境
    envs = ["equation", "align", "gather", "multline", "tabular", "itemize", "center"]
    pat = re.compile(r"\\begin\{(" + "|".join(envs) + r")\}(.*?)\\end\{\1\}", re.S)
    skel = s
    for m in reversed(list(pat.finditer(s))):
        math_blocks.append(m.group(1) + "|" + m.group(2))
        skel = skel[: m.start()] + "\x00" + skel[m.end():]
    # 行内数学
    for m in reversed(list(re.finditer(r"(?<!\\)\$(.+?)(?<!\\)\$", skel, re.S))):
        math_blocks.append("$|" + m.group(1))
        skel = skel[: m.start()] + "\x00" + skel[m.end():]
    return skel, math_blocks


so, mo = masks(orig)
sn, mn = masks(new)

norm = lambda x: re.sub(r"\s+", " ", x).strip()
mo_n = sorted(norm(x) for x in mo)
mn_n = sorted(norm(x) for x in mn)

print("原始数学块数:", len(mo), " 译文本:", len(mn))
if mo_n == mn_n:
    print("数学块逐字一致: OK")
else:
    print("数学块不一致:")
    from collections import Counter
    co, cn = Counter(mo_n), Counter(mn_n)
    for k in (co - cn):
        print("  仅原文:", k[:200])
    for k in (cn - co):
        print("  仅译文:", k[:200])

# 行内代码（命令、标签、引用）对比
for name, rx in [("label", r"\\label\{[^}]*\}"), ("cite", r"\\cite\{[^}]*\}"),
                 ("eqref", r"\\eqref\{[^}]*\}"), ("autoref", r"\\autoref\{[^}]*\}"),
                 ("insfigscaled", r"\\insfigscaled\{[^}]*\}\{[^}]*\}"),
                 ("footnote", r"\\footnote\{"), ("num", r"\\num\{"),
                 ("sisetup", r"\\sisetup\{[^}]*\}")]:
    a = sorted(re.findall(rx, orig))
    b = sorted(re.findall(rx, new))
    print(f"{name:14s} orig={len(a):3d} new={len(b):3d} {'OK' if a==b else 'DIFF'}")
    if a != b:
        print("   orig:", a)
        print("   new :", b)

# 括号配平
def bal(s):
    d = {"{": 0, "}": 0, "[": 0, "]": 0}
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\":
            i += 2
            continue
        if c in d:
            d[c] += 1
        i += 1
    return d

print("原文括号:", bal(orig), " 译文括号:", bal(new))

# 裸 % 与中文残留英文
bad_pct = [ln for ln in new.splitlines() if "%" in ln]
print("含 % 的行:", bad_pct if bad_pct else "无")

# 中文行内连续英文单词（>3 个字母、非数学、非命令）
prose = sn
suspect = []
for seg in re.split(r"\x00", prose):
    for m in re.finditer(r"[A-Za-z]{4,}(?:[ -][A-Za-z]{4,})*", seg):
        suspect.append(m.group(0))
print("骨架中拉丁词（应为专名/标签区）:", sorted(set(suspect)))

print("译文行数:", len(new.splitlines()))

# -*- coding: utf-8 -*-
"""SY02-159 分块自检（lead 用）：页锚、环境配对、非法命令、节标题。"""
import os, re, sys, glob
ROOT = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-159_自守表示导论"
CH = os.path.join(ROOT, "源码", "chunks")
EXPECTED_PAGES = {
    1: range(3, 10), 2: range(10, 19), 3: range(19, 29), 4: range(29, 38),
    5: range(38, 47), 6: range(47, 55), 7: range(55, 64), 8: range(64, 73),
    9: range(73, 82), 10: range(82, 90),
}
def strip_comments(s):
    return re.sub(r'(?<!\\)%.*', '', s)
bad = 0
for n in range(1, 11):
    p = os.path.join(CH, f"ch{n:02d}.tex")
    if not os.path.exists(p):
        print(f"[MISS] ch{n:02d}.tex"); bad += 1; continue
    s = open(p, encoding="utf-8").read()
    body = strip_comments(s)
    anchors = set(int(x) for x in re.findall(r'\\ysrc\{(\d+)\}', body))
    miss = [x for x in EXPECTED_PAGES[n] if x not in anchors]
    extra = sorted(anchors - set(EXPECTED_PAGES[n]))
    # env pairs
    begins = re.findall(r'\\begin\{([^}]+)\}', body)
    ends = re.findall(r'\\end\{([^}]+)\}', body)
    from collections import Counter
    cb, ce = Counter(begins), Counter(ends)
    envbad = {k: (cb[k], ce[k]) for k in set(cb) | set(ce) if cb[k] != ce[k]}
    # brace balance ignoring escaped
    bal = 0; minbal = 0
    i = 0
    while i < len(body):
        c = body[i]
        if c == '\\': i += 2; continue
        if c == '{': bal += 1
        elif c == '}': bal -= 1; minbal = min(minbal, bal)
        i += 1
    dollars = body.count('$')
    secs = re.findall(r'\\section\{([^}]*)\}', body)
    print(f"ch{n:02d}: chars={len(s)} anchors={len(anchors)} missing={miss} extra={extra} envbad={envbad} brace={bal}/{minbal} dollars={dollars} sections={secs}")
    if miss or envbad or bal != 0 or minbal < 0 or dollars % 2: bad += 1
print("RESULT:", "OK" if bad == 0 else f"{bad} chunk(s) with issues")

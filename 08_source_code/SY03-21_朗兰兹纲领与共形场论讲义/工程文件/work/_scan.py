# -*- coding: utf-8 -*-
"""统计：逐块汉字数 / 环境数 / 译注数，以及全书合计。用法：python _scan.py"""
import os, re, glob, json

def _find_root(d):
    for _ in range(6):
        if os.path.isdir(os.path.join(d, "源码")):
            return d
        d = os.path.dirname(d)
    return d

ROOT = _find_root(os.path.dirname(os.path.abspath(__file__)))
rows = []
tot_han = tot_zh = 0
envs = ["equation", "matrix", "thm", "lem", "conj", "array", "align", "picture"]
env_tot = {e: 0 for e in envs}
for f in sorted(glob.glob(os.path.join(ROOT, "源码", "chunks", "c*.tex"))):
    t = open(f, encoding="utf-8").read()
    han = len(re.findall(r"[\u4e00-\u9fff]", t))
    zh = len(re.findall(r"\\begin\{zhunote\}", t))
    cnt = {e: len(re.findall(r"\\begin\{" + e + r"\}", t)) for e in envs}
    for e in envs:
        env_tot[e] += cnt[e]
    tot_han += han
    tot_zh += zh
    rows.append((os.path.basename(f), len(t.splitlines()), han, zh, cnt))

print("| 块 | 行数 | 汉字 | 译注 | " + " | ".join(envs) + " |")
print("|" + "---|" * (4 + len(envs)))
for name, nl, han, zh, cnt in rows:
    print("| %s | %d | %d | %d | %s |" % (name, nl, han, zh, " | ".join(str(cnt[e]) for e in envs)))
print("| **合计** | | **%d** | **%d** | %s |" % (tot_han, tot_zh, " | ".join(str(env_tot[e]) for e in envs)))
json.dump({"chunks": len(rows), "han": tot_han, "zhunote": tot_zh, "env": env_tot},
          open(os.path.join(ROOT, "工程文件", "work", "_stats.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

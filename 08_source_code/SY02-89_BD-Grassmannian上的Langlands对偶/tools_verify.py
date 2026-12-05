# -*- coding: utf-8 -*-
"""校验单个/全部译文块的结构是否与原文备份一致。

用法：
  python tools_verify.py ch05
  python tools_verify.py            # 校验全部
  python tools_verify.py ch05 --diff
"""
import difflib
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.stdout.reconfigure(encoding="utf-8")

BK = os.path.join(ROOT, "工程文件", "work", "backup")
CH = os.path.join(ROOT, "源码", "chunks")

# 纯排版用数学环境（允许为断行而增删，不计入结构）
IGNORE_ENVS = ("gathered", "aligned", "alignedat", "split", "cases",
               "matrix", "pmatrix", "bmatrix", "smallmatrix", "array")
ENV_RE = re.compile(r"\\begin\{((?!(?:" + "|".join(IGNORE_ENVS) + r")\})[^}]+)\}")


def read(p):
    return open(p, encoding="utf-8").read()


def paragraphs(t):
    return [b for b in re.split(r"\n\s*\n", t) if b.strip()]


def count(t, pat):
    return len(re.findall(pat, t))


def env_names(t):
    return ENV_RE.findall(t)


def arg_seq(t, cmd):
    return re.findall(r"\\" + cmd + r"\{([^}]*)\}", t)


def stats(t):
    return {
        "lines": t.count("\n") + 1,
        "paras": len(paragraphs(t)),
        "chars": len(t),
        "begin": len(ENV_RE.findall(t)),
        "end": len(re.findall(r"\\end\{(?!(?:" + "|".join(IGNORE_ENVS) + r")\})[^}]+\}", t)),
        "dollar": count(t, r"\$"),
        "bracket": count(t, r"\\\[") + count(t, r"\\\]"),
        "label": len(arg_seq(t, "label")),
        "ref": len(arg_seq(t, "ref")) + len(arg_seq(t, "eqref")) + len(arg_seq(t, "pageref")),
        "cite": len(arg_seq(t, "cite")),
        "zhnote": count(t, r"\\zhnote\{"),
        "envs": tuple(env_names(t)),
        "labels": tuple(arg_seq(t, "label")),
        "cites": tuple(arg_seq(t, "cite")),
    }


KEYS = ["paras", "begin", "end", "dollar", "bracket", "label", "ref", "cite", "envs", "labels", "cites"]


def check(cid, show_diff=False):
    p1 = os.path.join(BK, cid + ".tex")
    p2 = os.path.join(CH, cid + ".tex")
    if not (os.path.exists(p1) and os.path.exists(p2)):
        print(f"{cid}: 缺文件（{p1} / {p2}）")
        return False
    a, b = read(p1), read(p2)
    sa, sb = stats(a), stats(b)
    print(f"\n=== {cid} ===")
    print(f"  段落 {sa['paras']} → {sb['paras']}；行 {sa['lines']} → {sb['lines']}；字符 {sa['chars']} → {sb['chars']}")
    print(f"  begin/end {sa['begin']}/{sa['end']} → {sb['begin']}/{sb['end']}")
    print(f"  $ {sa['dollar']} → {sb['dollar']}；\\[ \\] {sa['bracket']} → {sb['bracket']}")
    print(f"  label/ref/cite {sa['label']}/{sa['ref']}/{sa['cite']} → {sb['label']}/{sb['ref']}/{sb['cite']}")
    print(f"  zhnote {sb['zhnote']}（限 2–3）")
    bad = [k for k in KEYS if sa[k] != sb[k]]
    if bad:
        print(f"  结果: FAIL，不一致项 {bad}")
        if show_diff:
            for line in difflib.unified_diff(a.splitlines(), b.splitlines(), lineterm="", n=1):
                print(line)
        return False
    print("  结果: PASS")
    return True


def main():
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    show_diff = "--diff" in sys.argv
    if args:
        ids = args
    else:
        ids = sorted(f[:-4] for f in os.listdir(BK) if f.endswith(".tex"))
    ok = [check(i, show_diff) for i in ids]
    print(f"\n总计 {len(ids)} 块，PASS {sum(ok)}，FAIL {len(ok) - sum(ok)}")
    sys.exit(0 if all(ok) else 1)


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""Print paired statement environments (src vs tgt) for a chapter."""
import io, re, sys

ROOT = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-76_几何Langlands猜想II_Kac-Moody局部化与FLE"
SRC = ROOT + r"\工程文件\work\source_sections\%s.tex"
TGT = ROOT + r"\源码\chunks\%s.tex"

ch = sys.argv[1]
envs = sys.argv[2].split(",") if len(sys.argv) > 2 else ["thm", "prop", "cor", "lem", "defn", "quest"]
only = sys.argv[3] if len(sys.argv) > 3 else None

def load(p):
    return io.open(p, encoding="utf-8").read().replace("\r\n", "\n")

a, b = load(SRC % ch), load(TGT % ch)

def blocks(s, env):
    out = []
    for m in re.finditer(r"\\begin\{%s\}(.*?)\\end\{%s\}" % (env, env), s, re.S):
        body = m.group(1)
        lab = re.search(r"\\label\{([^}]*)\}", body)
        out.append((lab.group(1) if lab else "?", body))
    return out

for env in envs:
    A, B = blocks(a, env), blocks(b, env)
    print("#" * 30, env, "src=%d tgt=%d" % (len(A), len(B)))
    for k in range(max(len(A), len(B))):
        ba = A[k] if k < len(A) else ("—", "(none)")
        bb = B[k] if k < len(B) else ("—", "(none)")
        if only and only not in (ba[0] + bb[0]):
            continue
        print("=" * 20, "%s[%d] label=%s" % (env, k, ba[0]))
        print("--SRC--")
        print(re.sub(r"\n{3,}", "\n\n", ba[1]).strip())
        print("--TGT--")
        print(re.sub(r"\n{3,}", "\n\n", bb[1]).strip())

# -*- coding: utf-8 -*-
r"""行内数学比对：剔除 \zhnote{...} 后，按空白归一化比较 $...$ 片段多重集。"""
import collections, io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def strip_zhnote(t):
    out = []
    i = 0
    while True:
        j = t.find("\\zhnote{", i)
        if j < 0:
            out.append(t[i:])
            return "".join(out)
        out.append(t[i:j])
        k = j + len("\\zhnote{")
        depth = 1
        while k < len(t) and depth:
            if t[k] == "{" and t[k - 1] != "\\":
                depth += 1
            elif t[k] == "}" and t[k - 1] != "\\":
                depth -= 1
            k += 1
        i = k


def spans(t):
    t = strip_zhnote(t).replace("\\$", "")
    return [re.sub(r"\s+", "", s) for s in re.findall(r"\$([^$]*)\$", t)]


def main():
    bad = 0
    for c in sorted(os.listdir(os.path.join(ROOT, "源码", "chunks"))):
        if not c.endswith(".tex"):
            continue
        a = spans(io.open(os.path.join(ROOT, "源码", "源文", c), encoding="utf-8").read())
        b = spans(io.open(os.path.join(ROOT, "源码", "chunks", c), encoding="utf-8").read())
        ca, cb = collections.Counter(a), collections.Counter(b)
        miss, extra = ca - cb, cb - ca
        print("%s: %d / %d spans | missing %d | extra %d"
              % (c, len(a), len(b), sum(miss.values()), sum(extra.values())))
        for k, v in list(miss.items())[:12]:
            print("   - %r x%d" % (k[:70], v))
        for k, v in list(extra.items())[:12]:
            print("   + %r x%d" % (k[:70], v))
        if sum(miss.values()):
            bad += 1
    print("RESULT", "FAIL" if bad else "OK")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

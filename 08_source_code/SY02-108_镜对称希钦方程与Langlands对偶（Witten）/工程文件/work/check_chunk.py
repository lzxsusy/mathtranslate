# -*- coding: utf-8 -*-
"""逐块结构校验：源码/源文/cNN.tex 对比 源码/chunks/cNN.tex。"""
import io, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def stat(p):
    t = io.open(p, encoding="utf-8").read()
    return dict(d=t.count("$"), b=len(re.findall(r"\\begin\{", t)), e=len(re.findall(r"\\end\{", t)),
                cite=re.findall(r"\\cite\{([^}]*)\}", t), lab=re.findall(r"\\label\{([^}]*)\}", t),
                ref=re.findall(r"\\(?:eq)?ref\{([^}]*)\}", t), dfn=re.findall(r"\\def\\([A-Za-z]+)", t),
                blank=sum(1 for l in t.split(chr(10)) if not l.strip()), lines=t.count(chr(10)))

def main():
    bad = 0
    for c in sorted(os.listdir(os.path.join(ROOT, "源码", "chunks"))):
        if not c.endswith(".tex"):
            continue
        a = stat(os.path.join(ROOT, "源码", "源文", c))
        b = stat(os.path.join(ROOT, "源码", "chunks", c))
        chk = [("begin", a["b"], b["b"]), ("end", a["e"], b["e"]), ("cite", len(a["cite"]), len(b["cite"])),
               ("label", len(a["lab"]), len(b["lab"])), ("ref", len(a["ref"]), len(b["ref"])),
               ("def", a["dfn"], b["dfn"]), ("blank", a["blank"], b["blank"])]
        for name, x, y in chk:
            if x != y:
                bad += 1
                print("MISMATCH %s %s: %r != %r" % (c, name, x, y))
        print("%s: $ %d->%d | begin %d/%d end %d/%d | cite %d/%d | label %d/%d | ref %d/%d | def %s/%s | blank %d/%d | lines %d->%d"
              % (c, a["d"], b["d"], a["b"], b["b"], a["e"], b["e"], len(a["cite"]), len(b["cite"]),
                 len(a["lab"]), len(b["lab"]), len(a["ref"]), len(b["ref"]), a["dfn"], b["dfn"],
                 a["blank"], b["blank"], a["lines"], b["lines"]))
    print("RESULT", "FAIL" if bad else "OK")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())

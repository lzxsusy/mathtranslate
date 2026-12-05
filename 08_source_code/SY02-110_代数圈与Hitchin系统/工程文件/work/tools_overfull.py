# -*- coding: utf-8 -*-
r"""逐块定位 Overfull \hbox：把 main.tex 的前导区 + 单个 chunk + refs/尾部拼成探针文件，
编译一遍，解析 main.log 里的 Overfull \hbox 行号与宽度，输出到本块源文件的哪一行。

用法：python tools_overfull.py [ch02 ch03 ...]      # 省略则探测全部存在的 chunk
产物：源码/probe_<id>.tex, probe_<id>.log（保留以便复查）
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "源码")
CHUNKS = os.path.join(SRC, "chunks")
MIKTEX = "C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64"


def split_main():
    text = open(os.path.join(SRC, "main.tex"), encoding="utf-8").read()
    m = re.search(r"\\input\{chunks/ch01\}", text)
    k = re.search(r"\\input\{refs\}", text)
    head = text[:m.start()]
    tail = text[k.start():]
    return head, tail


def probe(cid, head, tail):
    body = head + "\\input{chunks/%s}\n" % cid + tail
    tex = os.path.join(SRC, "probe_%s.tex" % cid)
    with open(tex, "w", encoding="utf-8", newline="\n") as f:
        f.write(body)
    env = dict(os.environ)
    env["PATH"] = MIKTEX + ";" + env.get("PATH", "")
    proc = subprocess.run(["xelatex", "-interaction=nonstopmode", "-halt-on-error",
                           "-jobname=probe_%s" % cid, "probe_%s.tex" % cid],
                          cwd=SRC, env=env, timeout=600,
                          stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    log = open(os.path.join(SRC, "probe_%s.log" % cid), encoding="utf-8",
               errors="replace").read()
    out = []
    if "!" in log:
        errs = [l for l in log.split("\n") if l.startswith("!")]
        out.append(("ERROR", errs[:5]))
    for m in re.finditer(r"Overfull \\hbox \(([\d.]+)pt too wide\) detected at line (\d+)", log):
        out.append(("OVERFULL", float(m.group(1)), int(m.group(2))))
    for m in re.finditer(r"Overfull \\hbox \(([\d.]+)pt too wide\) in paragraph at lines (\d+)--(\d+)", log):
        out.append(("OVERFULL-PARA", float(m.group(1)), int(m.group(2)), int(m.group(3))))
    if proc.returncode != 0:
        out.append(("RETURN", proc.returncode))
    return out


def show_source(cid, lineno, width=0):
    path = os.path.join(CHUNKS, cid + ".tex")
    lines = open(path, encoding="utf-8").read().split("\n")
    lo = max(1, lineno - 2)
    hi = min(len(lines), lineno + 1)
    print("      chunk 行 %d（宽 %.1fpt）:" % (lineno, width))
    for i in range(lo, hi + 1):
        print("        %4d| %s" % (i, lines[i - 1].rstrip()[:150]))


def main():
    ids = sys.argv[1:] or [c for c in ("ch%02d" % i for i in range(1, 11))
                           if os.path.exists(os.path.join(CHUNKS, c + ".tex"))
                           and os.path.getsize(os.path.join(CHUNKS, c + ".tex")) > 200]
    head, tail = split_main()
    total = 0
    for cid in ids:
        out = probe(cid, head, tail)
        over = [o for o in out if o[0].startswith("OVERFULL")]
        errs = [o for o in out if o[0] in ("ERROR", "RETURN")]
        print("%s: %d 个 Overfull hbox%s" % (cid, len(over),
              "" if not errs else "，另有错误 %r" % errs))
        total += len(over)
        for o in over:
            if o[0] == "OVERFULL":
                show_source(cid, o[2], o[1])
            else:
                lineno = o[3]
                show_source(cid, lineno, o[1])
                print("        （跨行段落 %d–%d）" % (o[2], o[3]))
    print("\n合计 Overfull hbox = %d" % total)
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())

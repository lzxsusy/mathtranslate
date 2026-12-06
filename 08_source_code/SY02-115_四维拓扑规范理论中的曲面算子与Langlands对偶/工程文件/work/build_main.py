#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-115 装配与编译脚本。

用法:
    python build_main.py            # 装配 main.tex + 三遍 xelatex + 汇总诊断
    python build_main.py --gen      # 只装配 main.tex，不编译
    python build_main.py --final    # 装配 + 编译 + 拷到 成品/

装配规则: 源码/main.tex = preamble_head.tex + preamble_body.tex + preamble_tail.tex
                          + 摘要/导读/目录 + chunk 汇入 + \end{document}
"""
import io
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))           # 工程文件/work
ROOT = os.path.dirname(os.path.dirname(HERE))               # SY02-115_.../
SRC = os.path.join(ROOT, "源码")
CHUNKS = os.path.join(SRC, "chunks")
MAIN = os.path.join(SRC, "main.tex")
OUT_PDF = os.path.join(ROOT, "成品",
                       "SY02-115_四维拓扑规范理论中的曲面算子与Langlands对偶.pdf")
XELATEX = r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64/xelatex.exe"
ENV = dict(os.environ)
ENV["PATH"] = (r"C:/Users/admin/AppData/Local/Programs/MiKTeX/miktex/bin/x64;"
               + ENV.get("PATH", ""))


def read(p):
    with io.open(p, encoding="utf-8") as fh:
        return fh.read()


def chunk_ids():
    import json
    data = json.load(io.open(os.path.join(HERE, "chunks.json"), encoding="utf-8"))
    return [c["id"] for c in data]


def gen():
    head = read(os.path.join(HERE, "preamble_head.tex"))
    body = read(os.path.join(HERE, "preamble_body.tex"))
    tail = read(os.path.join(HERE, "preamble_tail.tex"))
    parts = [head, body, tail]
    parts.append("\n\\begin{zhabstract}\n\\input{front/摘要}\n\\end{zhabstract}\n")
    parts.append("\n\\clearpage\n\\input{front/导读}\n")
    parts.append("\n\\clearpage\n\\tableofcontents\n\\clearpage\n\n")
    for cid in chunk_ids():
        parts.append("\\input{chunks/%s}\n\n" % cid)
    parts.append("\\end{document}\n")
    text = "".join(parts)
    with io.open(MAIN, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("main.tex: %d 字节, %d 行, %d 块"
          % (len(text.encode("utf-8")), text.count("\n"), len(chunk_ids())))


def compile_pdf(passes=3):
    missing = [c for c in chunk_ids()
               if not os.path.exists(os.path.join(CHUNKS, c + ".tex"))]
    if missing:
        print("!! 缺块文件: %s（先让译手交稿）" % ",".join(missing))
        return None
    logp = os.path.join(SRC, "main.log")
    for i in range(passes):
        r = subprocess.run([XELATEX, "-interaction=nonstopmode", "-halt-on-error",
                            "-file-line-error", "main.tex"],
                           cwd=SRC, env=ENV, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT)
        if r.returncode != 0:
            print("!! 第 %d 遍 xelatex 失败 (rc=%d)，见 main.log" % (i + 1, r.returncode))
            errs = [l for l in read(logp).split("\n") if l.startswith("!")][:12]
            for e in errs:
                print("   " + e)
            return None
    log = read(logp)
    stats = {
        "error": len([l for l in log.split("\n") if l.startswith("!")]),
        "overfull_hbox": log.count("Overfull \\hbox"),
        "overfull_vbox": log.count("Overfull \\vbox"),
        "missing_char": log.count("Missing character"),
        "undef_ref": len(re.findall(r"Reference `[^']*' on page \d+ undefined", log)),
        "undef_cite": len(re.findall(r"Citation `[^']*' on page", log)),
        "pages": None,
    }
    m = re.search(r"Output written on main\.pdf \((\d+) pages", log)
    if m:
        stats["pages"] = int(m.group(1))
    print("error=%d  Overfull hbox=%d  Overfull vbox=%d  Missing char=%d  未定义引用=%d  未定义引文=%d  页数=%s"
          % (stats["error"], stats["overfull_hbox"], stats["overfull_vbox"],
             stats["missing_char"], stats["undef_ref"], stats["undef_cite"],
             stats["pages"]))
    # 列出前若干条诊断，便于逐条修
    for pat, tag in ((r"Overfull \\hbox \(([\d.]+)pt too wide\) in paragraph at lines (\d+)", "hbox"),
                     (r"Overfull \\vbox \(([\d.]+)pt too high\)[^\n]*?lines? (\d+)", "vbox"),
                     (r"Missing character: There is no (.) in font", "char")):
        hits = re.findall(pat, log)
        if hits:
            print("  [%s] %d 条: %s" % (tag, len(hits), hits[:8]))
    und = re.findall(r"Reference `([^']*)' on page (\d+) undefined", log)
    if und:
        print("  [ref] 未定义: %s" % und[:10])
    return stats


def main():
    args = sys.argv[1:]
    gen()
    if "--gen" in args:
        return
    st = compile_pdf()
    if st is None:
        sys.exit(1)
    if "--final" in args:
        src = os.path.join(SRC, "main.pdf")
        if not os.path.isdir(os.path.dirname(OUT_PDF)):
            os.makedirs(os.path.dirname(OUT_PDF))
        shutil.copyfile(src, OUT_PDF)
        print("已拷到成品: %s (%d 字节)" % (OUT_PDF, os.path.getsize(OUT_PDF)))


if __name__ == "__main__":
    main()

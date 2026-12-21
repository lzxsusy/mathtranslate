# -*- coding: utf-8 -*-
"""按 chunks.json 的 src_lines 切出英文源块（L4，不入库）。原文取自 arxiv_src/frozenpaper7.tex。"""
import io, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
SRC = os.path.join(ROOT, "arxiv_src", "frozenpaper7.tex")
OUT = os.path.join(WORK, "src_chunks")
def main():
    raw = io.open(SRC, encoding="utf-8").read().split("\n")
    plan = json.load(io.open(os.path.join(WORK, "chunks.json"), encoding="utf-8"))
    os.makedirs(OUT, exist_ok=True)
    for c in plan:
        a, b = c["src_lines"]
        body = "\n".join(raw[a - 1:b])
        p = os.path.join(OUT, "%s_src.tex" % c["id"])
        io.open(p, "w", encoding="utf-8", newline="\n").write("%% %s  %s  src lines %d-%d\n%s\n" % (c["id"], c["title"], a, b, body))
        print("%s  lines %d-%d  %d chars" % (c["id"], a, b, len(body)))
if __name__ == "__main__":
    main()

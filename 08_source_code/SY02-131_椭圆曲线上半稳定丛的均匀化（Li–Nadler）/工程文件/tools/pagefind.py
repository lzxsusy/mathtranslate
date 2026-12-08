# -*- coding: utf-8 -*-
"""在底本 OCR 文字层里按短语定位页码（真实页锚）。

用法：
    python pagefind.py "Preliminaries on category theory" "Grothendieck construction"
输出：每条短语命中的页码（多页则全部列出），并给出该页内的上下文片段。
"""
import io
import re
import sys

TXT = r"C:/Users/admin/Downloads/_tasks/sy02129_text.txt"


def load():
    raw = io.open(TXT, encoding="utf-8").read()
    parts = re.split(r"===== PAGE (\d+) =====", raw)
    pages = {}
    for i in range(1, len(parts), 2):
        pages[int(parts[i])] = parts[i + 1]
    return pages


def norm(s):
    s = s.replace("\u2019", "'").replace("\u201c", '"').replace("\u201d", '"')
    s = re.sub(r"[^0-9A-Za-z\u4e00-\u9fff]+", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def main():
    pages = load()
    npages = {p: norm(t) for p, t in pages.items()}
    for q in sys.argv[1:]:
        n = norm(q)
        hits = [p for p in sorted(npages) if n and n in npages[p]]
        if not hits:
            # 退化为按词集合匹配，容忍 OCR 断词
            words = [w for w in n.split() if len(w) > 3]
            hits = [p for p in sorted(npages) if words and all(w in npages[p] for w in words)]
            tag = " (宽松匹配)"
        else:
            tag = ""
        if hits:
            print("%-55s -> p%s%s" % (q, ",".join(map(str, hits)), tag))
            for p in hits[:2]:
                txt = pages[p]
                idx = norm(txt).find(n)
                # 在原文里找回大致位置
                raw_idx = 0
                print("    p%d: %s" % (p, txt.strip().replace("\n", " ")[:160]))
        else:
            print("%-55s -> 未命中" % q)


if __name__ == "__main__":
    main()

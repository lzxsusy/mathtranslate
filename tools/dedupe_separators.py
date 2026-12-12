# -*- coding: utf-8 -*-
"""清理残留的 `=======` 分隔符：若其上 K 行与分隔符后 K 行完全相同，则删掉重复的上半段与分隔符。
用法: python tools/dedupe_separators.py <file> [...]
"""
import sys

def clean(lines):
    changed = True
    removed = 0
    while changed:
        changed = False
        for i, ln in enumerate(lines):
            if ln.strip() != "=======":
                continue
            for k in range(1, min(12, i, len(lines) - i - 1) + 1):
                before = lines[i - k:i]
                after = lines[i + 1:i + 1 + k]
                if [x.rstrip() for x in before] == [x.rstrip() for x in after] and all(x.strip() for x in before):
                    del lines[i - k:i + 1]
                    removed += k + 1
                    changed = True
                    break
            if changed:
                break
    return removed

for p in sys.argv[1:]:
    raw = open(p, "rb").read()
    bom = raw.startswith(b"\xef\xbb\xbf")
    lines = raw.decode("utf-8-sig").split("\n")
    n = clean(lines)
    open(p, "w", encoding="utf-8-sig" if bom else "utf-8", newline="\n").write("\n".join(lines))
    print("%s: 删除 %d 行" % (p, n))

# -*- coding: utf-8 -*-
"""清理文件里残留的 Git 冲突标记：由内向外逐块解析，默认取「theirs」（最后一段）。
用法: python tools/resolve_markers.py <file> [<file> ...] [--ours]
"""
import re, sys

def resolve(text, keep="theirs"):
    # 循环处理最内层冲突（块内不含 <<<<<<<）
    pat = re.compile(r"(?ms)^<{7} .*?\n(.*?)^={7}\n(.*?)^>{7} .*?\n")
    while True:
        m = pat.search(text)
        if not m:
            break
        body = m.group(0)
        if "<<<<<<<" in body[len(body.split("\n")[0]) + 1:]:
            # 内层还有冲突：先处理内层
            inner_start = text.find("<<<<<<<", m.start() + 7)
            inner = re.compile(r"(?ms)^<{7} .*?\n(.*?)^={7}\n(.*?)^>{7} .*?\n")
            m2 = inner.search(text, inner_start)
            if m2:
                rep = m2.group(2) if keep == "theirs" else m2.group(1)
                text = text[:m2.start()] + rep + text[m2.end():]
                continue
        rep = m.group(2) if keep == "theirs" else m.group(1)
        text = text[:m.start()] + rep + text[m.end():]
    return text

if __name__ == "__main__":
    keep = "theirs"
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--ours" in sys.argv:
        keep = "ours"
    for p in args:
        raw = open(p, "rb").read()
        bom = raw.startswith(b"\xef\xbb\xbf")
        s = raw.decode("utf-8-sig")
        n0 = s.count("<<<<<<<")
        out = resolve(s, keep)
        with open(p, "w", encoding="utf-8-sig" if bom else "utf-8", newline="\n") as f:
            f.write(out)
        print("%s: %d 块 -> 剩 %d" % (p, n0, out.count("<<<<<<<")))

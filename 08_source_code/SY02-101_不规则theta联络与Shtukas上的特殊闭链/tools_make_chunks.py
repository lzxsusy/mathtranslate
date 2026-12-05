# -*- coding: utf-8 -*-
"""把两篇正文切成译文块（chunks/*.src.tex），并生成 工程文件/work/chunks.json。
切分点：\\section / \\subsection / \\appendix / \\begin{bibdiv}；超大块再按空行二次切。
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
ROOT = os.path.dirname(os.path.abspath(__file__))
SR = os.path.join(ROOT, "源码")
CH = os.path.join(SR, "chunks")
WORK = os.path.join(ROOT, "工程文件", "work")
os.makedirs(CH, exist_ok=True)
os.makedirs(WORK, exist_ok=True)

MAXCH = 16500     # 单块源文件字符上限
TARGET = 14500    # 累积到此长度即收块


def env_balanced(s):
    """s 里各环境的 \\begin/\\end 是否配平。"""
    beg = re.findall(r"\\begin\{([^{}]*)\}", s)
    end = re.findall(r"\\end\{([^{}]*)\}", s)
    return sorted(beg) == sorted(end)


def markers(txt):
    """返回 (pos, kind, title) 列表。"""
    out = []
    for m in re.finditer(r"(?m)^[ \t]*(\\(?:section|subsection)\*?\{|\\appendix|\\begin\{bibdiv\})", txt):
        s = m.group(0).strip()
        if s.startswith("\\section") or s.startswith("\\subsection"):
            kind = "section" if s.startswith("\\section") else "subsection"
            brace = m.end() - 1
            depth, j = 0, brace
            while j < len(txt):
                if txt[j] == "\\":
                    j += 2
                    continue
                if txt[j] == "{":
                    depth += 1
                elif txt[j] == "}":
                    depth -= 1
                    if depth == 0:
                        break
                j += 1
            out.append((m.start(), kind, txt[brace + 1:j].replace("\n", " ")))
        elif s.startswith("\\appendix"):
            out.append((m.start(), "appendix", "appendix"))
        else:
            out.append((m.start(), "bib", "references"))
    return out


def split_file(txt, prefix):
    """按标记切块，返回 [(kind, title, text)]。"""
    ms = markers(txt)
    if not ms or ms[0][0] != 0:
        ms = [(0, "start", "front")] + ms
    pieces = []
    for i, (pos, kind, title) in enumerate(ms):
        end = ms[i + 1][0] if i + 1 < len(ms) else len(txt)
        pieces.append([kind, title, txt[pos:end]])

    # 二级切分：超长块按「环境配平的空行」切
    def chop(kind, title, body):
        out = []
        while len(body) > MAXCH:
            cands = [m.start() for m in re.finditer(r"\n[ \t]*\n", body[:MAXCH + 4000])]
            cands = [c for c in cands if 3000 < c and env_balanced(body[:c])]
            cut = cands[-1] if cands else MAXCH
            out.append(body[:cut + 1])
            body = body[cut + 1:]
        out.append(body)
        return [[kind, title + ("（续%d）" % (j + 1) if j else ""), c] for j, c in enumerate(out)]

    flat = []
    for kind, title, body in pieces:
        flat.extend(chop(kind, title, body))

    # 顺序累积成块
    merged, cur = [], []
    def flush():
        nonlocal cur
        if cur:
            merged.append([cur[0][0], " / ".join(x[1] for x in cur), "".join(x[2] for x in cur)])
            cur = []
    for p in flat:
        if cur and len("".join(x[2] for x in cur)) + len(p[2]) > MAXCH:
            flush()
        cur.append(p)
        if len("".join(x[2] for x in cur)) >= TARGET:
            flush()
    flush()
    return merged


def main():
    index = []
    for part, fn in (("A", "body_A_test.tex"), ("B", "body_B_test.tex")):
        txt = open(os.path.join(SR, fn), encoding="utf-8").read()
        if part == "B":
            ie = txt.index("\\bibliographystyle") if "\\bibliographystyle" in txt else len(txt)
            txt = txt[:ie]
        for j, (kind, title, body) in enumerate(split_file(txt, part), 1):
            cid = "%s%02d" % (part.lower(), j)
            path = os.path.join(CH, cid + ".src.txt")
            open(path, "w", encoding="utf-8", newline="\n").write(body)
            index.append({"id": cid, "part": part, "kind": kind, "title": title,
                          "chars": len(body), "lines": body.count("\n") + 1,
                          "src": "chunks/%s.src.txt" % cid})
    json.dump(index, open(os.path.join(WORK, "chunks.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    tot = 0
    for it in index:
        tot += it["chars"]
        print("%-5s %-10s %6d chars %4d 行  %s" % (it["id"], it["kind"], it["chars"], it["lines"], it["title"][:60]))
    print("共 %d 块，%d 字符" % (len(index), tot))


if __name__ == "__main__":
    main()

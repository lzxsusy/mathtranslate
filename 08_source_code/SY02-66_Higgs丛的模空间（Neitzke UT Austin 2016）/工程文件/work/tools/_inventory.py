# -*- coding: utf-8 -*-
"""全书编号清单（唯一权威来源）。

原文有三套互相独立的编号，格式上都会打印成 "X.Y"，必须靠上下文区分：

1. **章**：1 … 7；
2. **小节**：`5.3 Connections versus representations` —— 每章从 1 起；
3. **定理类陈述**（Definition / Proposition / Theorem / Lemma / Corollary / Example / Remark）：
   也是 `Definition 5.1 (Degree of a vector bundle).` 这样「章.序号」，每章从 1 起 ——
   和小节编号撞格式，但内容是两回事（同一页上可能既有小节 5.2 又有命题 5.2）；
4. **习题**：`Exercise 3.12`，又是独立的一套，§3 就有 47 道。

抽取要点：
* 文本层会把「类型 / 编号 / (标题)」拆到不同行，所以先整页 `\\s+ → 空格` 归一；
* 交叉引用（"by Proposition 5.6"、"[35] Proposition 7.1.14"）会造成假命中，所以用
  「编号从 1 起连续递增」的贪心恢复，并排除多级引用 `7.1.14`；
* 小节与章直接从目录页（p1–p8）的 dot-leader 条目读，带真实页码。
"""
import re, io, os, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TYPES = r"(Definition|Proposition|Theorem|Lemma|Corollary|Example|Remark)"
BODY = re.compile(rf"{TYPES}\s+(\d{{1,2}})\.(\d{{1,3}})(?!\.\d)(\s*\(([^()]{{0,90}})\))?")
EXER = re.compile(r"Exercise\s+(\d{1,2})\.(\d{1,3})(?!\.\d)")
TOC_SUB = re.compile(r"(\d{1,2})\.(\d{1,2})\s+([A-Z][^.]{2,70}?)\s*(?:\.\s*){3,}\s*(\d{1,3})\b")
# 章条目没有 dot leader：「4 Transition to infinite dimensions 63」
TOC_CH = re.compile(r"(?<![\d.])([1-7])\s+([A-Z][A-Za-z][^.]{2,60}?)\s+(\d{1,3})\b")


def _pages():
    return {int(re.search(r"p(\d+)", f).group(1)): io.open(f, encoding="utf-8").read()
            for f in sorted(glob.glob(os.path.join(ROOT, "pages", "p*.txt")))}


PAGES = _pages()
NORM = {n: re.sub(r"\s+", " ", PAGES[n]) for n in PAGES}
FIRST = 9          # PDF 第 9 页起才是正文（前面是扉页与目录）


def statements():
    out = []
    for sec in range(2, 8):
        want = 1
        for n in sorted(NORM):
            if n < FIRST:
                continue
            for m in BODY.finditer(NORM[n]):
                if int(m.group(2)) != sec or int(m.group(3)) != want:
                    continue
                out.append({"key": f"{sec}.{m.group(3)}", "sec": sec, "num": int(m.group(3)),
                            "type": m.group(1), "title": (m.group(5) or "").strip(), "page": n})
                want += 1
    out.sort(key=lambda d: (d["sec"], d["num"]))
    return out


def exercises():
    out = []
    for sec in range(2, 8):
        want = 1
        for n in sorted(NORM):
            if n < FIRST:
                continue
            for m in EXER.finditer(NORM[n]):
                if int(m.group(1)) != sec or int(m.group(2)) != want:
                    continue
                out.append({"key": f"E{sec}.{m.group(2)}", "sec": sec, "num": int(m.group(2)), "page": n})
                want += 1
    out.sort(key=lambda d: (d["sec"], d["num"]))
    return out


def subsections():
    """目录里的「X.Y 小节标题 …… 页码」条目。

    目录同时列了陈述（`3.29 Proposition (title) ... 42`），靠「标题以陈述类型词开头」排除。
    """
    toc = " ".join(NORM[n] for n in sorted(NORM) if n < FIRST)
    out, seen = [], set()
    for m in TOC_SUB.finditer(toc):
        title = m.group(3).strip()
        if re.match(TYPES, title) or re.match(r"Exercise|Problem", title):
            continue
        key = f"{m.group(1)}.{m.group(2)}"
        if key in seen:
            continue
        seen.add(key)
        out.append({"key": key, "sec": int(m.group(1)), "num": int(m.group(2)),
                    "title": title, "page": int(m.group(4))})
    out.sort(key=lambda d: (d["sec"], d["num"]))
    return out


def chapters():
    toc = " ".join(NORM[n] for n in sorted(NORM) if n < FIRST)
    out, seen = [], set()
    for m in TOC_CH.finditer(toc):
        num = int(m.group(1))
        if num < 1 or num > 7 or num in seen:
            continue
        title = m.group(2).strip()
        if len(title) < 4:
            continue
        seen.add(num)
        out.append({"num": num, "title": title, "page": int(m.group(3))})
    out.sort(key=lambda d: d["num"])
    return out


if __name__ == "__main__":
    st, ex, sb, ch = statements(), exercises(), subsections(), chapters()
    print(f"章 {len(ch)}，陈述 {len(st)}，习题 {len(ex)}，小节 {len(sb)}")
    for c in ch:
        print(f"  §{c['num']} {c['title']}  p{c['page']}")
    for sec in range(2, 8):
        print(f"  §{sec}: 陈述 {sum(1 for s in st if s['sec']==sec)}，"
              f"习题 {sum(1 for e in ex if e['sec']==sec)}，"
              f"小节 {sum(1 for s in sb if s['sec']==sec)}")

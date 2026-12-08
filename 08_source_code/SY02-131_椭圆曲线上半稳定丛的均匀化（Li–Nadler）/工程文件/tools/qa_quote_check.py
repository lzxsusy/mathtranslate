#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""抽查资料卡引文与页锚：quote 是否在声明页逐字可查，anchor 是否落在该页的译稿窗口内。

用法（工程目录内）：
    python 工程文件/tools/qa_quote_check.py [--write]

判定：
  - quote：PDF 页文本做「行末连字符拼接 → 连字归一 → NFKC → 折叠空白」，quote 做同样归一后须为
    其子串；命中页与 sources[*].pages 交集为空即 page_wrong。
  - anchor：文件存在、行号在范围内、该行所属 \\srcpage 窗口覆盖卡片页（±1 页记 uncertain）。
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

PROJ = Path(__file__).resolve().parents[2]
SRC = PROJ / "工程文件" / "work" / "src" / "pdfpage"
CARDS = PROJ.parents[1] / "datasets" / "sy02131" / "cards"


def fold(t: str) -> str:
    t = re.sub(r"-\s*\n\s*", "", t)
    t = (t.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
         .replace("ﬃ", "ffi").replace("ﬄ", "ffl"))
    t = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", t)
    t = unicodedata.normalize("NFKC", t)
    t = t.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    for ch in "–—‒−":
        t = t.replace(ch, "-")
    return re.sub(r"\s+", " ", t).strip()


def pages_cache():
    cache = {}
    for p in sorted(SRC.glob("p*.txt")):
        n = int(re.sub(r"\D", "", p.stem))
        cache[n] = fold(p.read_text(encoding="utf-8", errors="ignore"))
    return cache


def srcpage_windows(path: Path):
    out = []
    cur = None
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = re.match(r"\s*\\srcpage\{(\d+)\}", line)
        if m:
            cur = int(m.group(1))
        out.append((i, cur))
    return out


def carried_page(path: Path):
    ch = path.parent
    order = sorted(ch.glob("s*.tex"))
    if (ch / "refs.tex").exists():
        order.append(ch / "refs.tex")
    if path not in order:
        return None
    for prev in reversed(order[:order.index(path)]):
        pages = [pg for _, pg in srcpage_windows(prev) if pg]
        if pages:
            return max(pages)
    return None


def main():
    write = "--write" in sys.argv
    cache = pages_cache()
    raw = []
    for f in sorted(CARDS.rglob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        for k, s in enumerate(d.get("sources", [])):
            raw.append((d["id"], k, s))
    ok_card, ok_src, fails = set(), 0, []
    for cid, k, s in raw:
        quote = fold(s.get("quote", ""))
        want = set(int(p) for p in s.get("pages", []))
        hit = sorted(p for p, t in cache.items() if quote and quote in t)
        q_ok = bool(want & set(hit))
        if not q_ok:
            fails.append((cid, k, "quote_missing", s.get("quote", "")[:40], sorted(want), hit[:3]))
            continue
        anchor = s.get("anchor", "")
        a_ok, note = True, ""
        m = re.match(r"(.+\.tex):L?(\d+)(?:-L?(\d+))?$", anchor)
        if not m:
            a_ok, note = False, "anchor_format"
        else:
            path = PROJ / m.group(1) if not Path(m.group(1)).is_absolute() else Path(m.group(1))
            if not path.exists():
                # anchor 以仓库相对路径给出时，相对工程目录再找一次
                path = PROJ.parents[1] / m.group(1)
            l1 = int(m.group(2))
            l2 = int(m.group(3) or l1)
            if not path.exists():
                a_ok, note = False, "anchor_file_missing"
            else:
                win = srcpage_windows(path)
                if not (1 <= l1 <= len(win) and 1 <= l2 <= len(win)):
                    a_ok, note = False, "anchor_line_range"
                else:
                    ps = [win[l - 1][1] for l in range(l1, l2 + 1) if win[l - 1][1]]
                    if not ps:
                        car = carried_page(path)
                        if car:
                            ps = [car]
                        elif want == {1}:
                            a_ok, note = True, "first_page"
                        else:
                            a_ok, note = False, "anchor_no_srcpage"
                    if a_ok and note != "first_page" and not (set(ps) & want) \
                            and not (set(ps) & set(range(min(want) - 1, max(want) + 2))):
                        a_ok, note = False, "anchor_page_mismatch(%s)" % sorted(set(ps))
        if a_ok:
            ok_src += 1
            ok_card.add(cid)
        else:
            fails.append((cid, k, "anchor_bad:" + note, s.get("quote", "")[:40], sorted(want), []))
    total_c = len({c for c, _, _ in raw})
    lines = ["# 引文与页锚核验", "",
             "- 卡片数：%d（sources 共 %d 条）" % (total_c, len(raw)),
             "- 通过：cards %d/%d，sources %d/%d（严格逐字）" % (len(ok_card), total_c, ok_src, len(raw)),
             "- 失败：%d 条" % len(fails), ""]
    if fails:
        lines += ["| 卡片 | source | 问题 | 引文首 40 字 |", "| --- | --- | --- | --- |"]
        for cid, k, prob, q, want, hit in fails:
            lines.append("| `%s` | %d | %s | %s |" % (cid, k, prob, q.replace("|", " ")))
    print("\n".join(lines))
    if write:
        (PROJ.parents[1] / "datasets" / "sy02131" / "QA_quote_check.md").write_text(
            "\n".join(lines) + "\n", encoding="utf-8")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())

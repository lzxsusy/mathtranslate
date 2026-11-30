# -*- coding: utf-8 -*-
"""生成完整的条款索引：全文 184 条编号条目（定理类 + 编号正文段）。
输出 工程文件/work/_index_body.md，供 资料卡/03-条款索引.md 引用。"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W = os.path.join(ROOT, "工程文件", "work")

KIND = {"Theorem": "定理", "Lemma": "引理", "Proposition": "命题", "Corollary": "推论",
        "Claim": "断言", "Definition": "定义", "Remark": "注", "Example": "例",
        "Proposition-Construction": "命题—构造"}

# 行首：可选类型词 + 编号 + 可选点 + 正文
PAT = re.compile(r'^\s*(?:(Theorem|Lemma|Proposition-Construction|Proposition|Corollary|'
                 r'Claim|Definition|Remark|Example)\s+)?([0-9]{1,2})\.([0-9]{1,2})\.?'
                 r'(?:\s+|$)')

entries = {}
order = []
for n in range(1, 62):
    p = os.path.join(W, "pages", "p%03d.txt" % n)
    if not os.path.exists(p):
        continue
    raw = io.open(p, encoding="utf-8").read()
    for a, b in (("\ufb01", "fi"), ("\ufb02", "fl"), ("\ufb00", "ff"),
                 ("\ufb03", "ffi"), ("\ufb04", "ffl")):
        raw = raw.replace(a, b)
    lines = raw.split("\n")
    for i, line in enumerate(lines):
        if line.startswith("====="):
            continue
        m = PAT.match(line)
        if not m:
            continue
        kind, a, b = m.group(1), m.group(2), m.group(3)
        num = "%s.%s" % (a, b)
        if num in entries:
            continue
        rest = line[m.end():].strip()
        j = i + 1
        # 若本行几乎为空，接下一行
        while len(rest) < 6 and j < len(lines):
            rest = (rest + " " + lines[j].strip()).strip()
            j += 1
        rest = re.sub(r"\s+", " ", rest).strip()
        rest = rest.lstrip(".").strip()
        # 术语正文段的 run-in 小标题：形如 "Refresher on semi-simple Lie algebras."
        title = ""
        if not kind:
            mm = re.match(r"([A-Z][^.]{2,60})\.(\s|$)", rest)
            if mm and not any(w in mm.group(1) for w in ("we ", "We ", "the ", "The ")):
                title = mm.group(1)
                rest = rest[mm.end():].strip()
        entries[num] = (KIND.get(kind, "正文段"), "p%03d" % n, title, rest)
        order.append(num)

out = []
cur = None
for num in order:
    sec = num.split(".")[0]
    if sec != cur:
        cur = sec
        out.append("\n## §%s\n" % sec)
        out.append("| 编号 | 类型 | 页 | 起始内容（缩写） |")
        out.append("|---|---|---|---|")
    kind, pg, title, rest = entries[num]
    cell = (title + "。" if title else "") + rest
    if len(cell) > 70:
        cell = cell[:70].rstrip() + "…"
    cell = cell.replace("|", "\\|")
    out.append("| %s | %s | %s | %s |" % (num, kind, pg, cell))

kinds = {}
for num, v in entries.items():
    kinds[v[0]] = kinds.get(v[0], 0) + 1
stat = "；".join("%s %d" % (k, kinds[k]) for k in
                 ["定理", "命题", "命题—构造", "推论", "引理", "断言", "定义", "注", "例", "正文段"]
                 if k in kinds)
io.open(os.path.join(W, "_index_body.md"), "w", encoding="utf-8").write(
    "\n".join(out) + "\n\n共 %d 条编号条目：%s。\n" % (len(entries), stat))

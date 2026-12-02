import json, glob, os, re, sys

BASE = r"C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code\SY02-81_手征代数\资料卡\cards"
SRC = r"C:\Users\admin\Downloads\bd_src"

def norm(s):
    s = s.replace("\u00ad", "")
    s = re.sub(r"[-‐]\s*\n\s*", "", s)
    s = re.sub(r"\s+", " ", s)
    return s

pages = {}
for p in range(3, 378):
    f = os.path.join(SRC, f"p{p:03d}.txt")
    if os.path.exists(f):
        pages[p] = norm(open(f, encoding="utf-8").read())

files = sorted(glob.glob(os.path.join(BASE, "**", "*.json"), recursive=True))
ids = set()
cards = {}
errs, warns = [], []
for f in files:
    try:
        c = json.load(open(f, encoding="utf-8"))
    except Exception as e:
        errs.append(f"{os.path.basename(f)}: JSON 解析失败 {e}")
        continue
    cid = c.get("id", "")
    if not cid.startswith("SY02-81."):
        errs.append(f"{f}: id 前缀错误 {cid}")
    if cid in ids:
        errs.append(f"{f}: id 重复 {cid}")
    ids.add(cid)
    cards[cid] = c
    common = ("type", "source", "rights", "status")
    for k in common:
        if k not in c:
            errs.append(f"{cid}: 缺字段 {k}")
    if c.get("type") == "concept":
        for k in ("title", "summary"):
            if k not in c:
                errs.append(f"{cid}: 缺字段 {k}")
    src = c.get("source", {})
    pgs = src.get("pages") or []
    pdfp = src.get("pdf_pages") or []
    if pgs and pdfp and any(b - a != 2 for a, b in zip(pgs, pdfp)):
        warns.append(f"{cid}: pages/pdf_pages 不是 +2 关系 {pgs}/{pdfp}")
    q = src.get("quote", "")
    if not q:
        warns.append(f"{cid}: 无 quote")
    elif pages:
        nq = norm(q)
        if not any(nq[:60] in txt for txt in pages.values()):
            warns.append(f"{cid}: quote 在前 60 字符内未在源文找到")
    if c.get("type") == "concept":
        if not c.get("definition") or len(str(c["definition"])) < 20:
            errs.append(f"{cid}: concept 缺 definition")
    if c.get("type") == "statement":
        for k in ("number", "kind", "hypotheses", "conclusion", "proof_skeleton"):
            if k not in c:
                errs.append(f"{cid}: 缺字段 {k}")

for cid, c in cards.items():
    for d in c.get("depends_on") or []:
        if d not in ids:
            warns.append(f"{cid}: depends_on 指向不存在 {d}")

print(f"cards={len(cards)} errs={len(errs)} warns={len(warns)}")
for e in errs[:40]:
    print("ERROR", e)
for w in warns[:40]:
    print("WARN ", w)
sys.exit(1 if errs else 0)

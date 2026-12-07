import fitz, re, sys, collections

path = sys.argv[1]
doc = fitz.open(path)
num = re.compile(r'^\((\d+)\.(\d+)([a-z]?)\)$')
seq = []
for pno in range(len(doc)):
    page = doc[pno]
    W = page.rect.width
    d = page.get_text("dict")
    for b in d["blocks"]:
        for l in b.get("lines", []):
            txt = "".join(s["text"] for s in l["spans"]).strip()
            m = num.match(txt)
            if m and l["bbox"][2] > W - 100:
                seq.append((pno + 1, f"({m.group(1)}.{m.group(2)}{m.group(3)})"))
out = []
for p, e in seq:
    if not out or out[-1][1] != e:
        out.append((p, e))
print("PDF pages:", len(doc))
print("count:", len(out))
sec = collections.Counter(e.strip("()").split(".")[0] for p, e in out)
print("per section:", dict(sorted(sec.items(), key=lambda kv: int(kv[0]))))
c = collections.Counter(e for p, e in out)
print("dups:", {k: v for k, v in c.items() if v > 1})
for p, e in out:
    print(p, e, end="  |  ")
print()

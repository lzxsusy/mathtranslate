# -*- coding: utf-8 -*-
"""把 arXiv 源按节切成 10 个源块 + 前置页 + 参考文献，并写入 chunks.json（含 PDF 页码）。"""
import json, os, re, glob

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, "arxiv_src", "Motive_Hitchin.tex")
OUT = os.path.join(ROOT, "工程文件", "work", "src_chunks")
os.makedirs(OUT, exist_ok=True)

lines = open(SRC, encoding="utf-8").read().split("\n")
print("total lines", len(lines))

CHUNKS = [
    ("ch01", 228, 452, "§0 引言"),
    ("ch02", 453, 662, "§1 Higgs 丛的模空间"),
    ("ch03", 663, 897, "§2.1 动机背景"),
    ("ch04", 898, 1057, "§2.2 紧化 Jacobi 簇"),
    ("ch05", 1058, 1195, "§2.3 定理 2.3(b) 与 2.5 的证明"),
    ("ch06", 1196, 1444, "§2.4-2.5 抛物 Higgs：一般残数与幂零残数"),
    ("ch07", 1445, 1762, "§3 投影子与 Springer 理论"),
    ("ch08", 1763, 1914, "§4.1-4.2 层论操作：专化与对应"),
    ("ch09", 1915, 2136, "§4.3 主定理的证明"),
    ("ch10", 2137, 2220, "§5 问题与猜想"),
]

for cid, a, b, title in CHUNKS:
    seg = "\n".join(lines[a - 1:b])
    open(os.path.join(OUT, cid + "_src.tex"), "w", encoding="utf-8").write(seg + "\n")
    print(cid, a, b, "chars", len(seg), "|", lines[a - 1][:60].strip(), "||", lines[b - 1][:40].strip())

open(os.path.join(OUT, "front_src.tex"), "w", encoding="utf-8").write("\n".join(lines[186:227]) + "\n")
open(os.path.join(OUT, "refs_src.tex"), "w", encoding="utf-8").write("\n".join(lines[2220:]) + "\n")
print("front chars", len("\n".join(lines[186:227])), "refs chars", len("\n".join(lines[2220:])))

# PDF 页码定位：取每块开头一句的前 8 个词，在 fulltext 的逐页文本里找
pages_dir = os.path.join(ROOT, "工程文件", "work", "pages")
page_txt = []
for f in sorted(glob.glob(os.path.join(pages_dir, "p*.txt"))):
    t = open(f, encoding="utf-8", errors="ignore").read()
    t = t.split("=====", 2)[-1] if t.startswith("=====") else t
    page_txt.append((os.path.basename(f), re.sub(r"\s+", " ", t)))

def norm(s):
    s = re.sub(r"\\[a-zA-Z]+\*?", " ", s)
    s = re.sub(r"[{}$\\]", " ", s)
    return re.sub(r"\s+", " ", s).strip()

def find_page(line_text):
    words = norm(line_text).split()[:7]
    if not words:
        return None
    probe = " ".join(words[:5])
    for name, t in page_txt:
        if probe in t:
            return int(re.search(r"p(\d+)", name).group(1))
    # 退化：只找前 3 个词
    probe = " ".join(words[:3])
    for name, t in page_txt:
        if probe in t:
            return int(re.search(r"p(\d+)", name).group(1))
    return None

starts = []
for cid, a, b, title in CHUNKS:
    # 往后找第一条非空、非命令的正文行作为定位锚
    p = None
    for k in range(a - 1, min(b, a + 30)):
        ln = lines[k].strip()
        if not ln or ln.startswith("\\") or ln.startswith("%"):
            continue
        p = find_page(ln)
        if p:
            print(cid, "anchor line", k + 1, "-> page", p, "|", ln[:50])
            break
    starts.append(p)
print("starts", starts)

# 生成 chunks.json
pages = len(glob.glob(os.path.join(pages_dir, "p*.txt")))
chunks = []
for i, (cid, a, b, title) in enumerate(CHUNKS):
    frm = starts[i] or (1 if i == 0 else (chunks[-1]["to"] + 1))
    to = (starts[i + 1] - 1) if (i + 1 < len(CHUNKS) and starts[i + 1]) else pages
    if to < frm:
        to = frm
    seg = "\n".join(lines[a - 1:b])
    cjk = 0
    chunks.append({"id": cid, "from": frm, "to": to,
                   "chars": len(seg), "tokens": len(seg) // 4,
                   "title": title, "src_lines": [a, b]})
json.dump(chunks, open(os.path.join(ROOT, "工程文件", "work", "chunks.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(chunks, ensure_ascii=False, indent=1))

# -*- coding: utf-8 -*-
"""抽取底本第 5–7 讲的文本与页面 PNG，并切块。"""
import fitz, json, os, sys

PDF = r"C:\Users\admin\xwechat_files\wxid_x0ix6rgox7aq22_4797\msg\file\2026-12\On The Langlands Program  Endoscopy and Beyond (Wee Teck Gan   Dihua Jiang   Lei Zhang etc.) (z-library.sk  1lib.sk  z-lib.sk)(1).pdf"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "工程文件", "work")
SRC = os.path.join(WORK, "src_text")
PNG = os.path.join(WORK, "pages_png")

# chapter: (id, first_pdf_page, last_pdf_page, first_printed)
CHAPTERS = {
    "ch05": (260, 327, 247),
    "ch06": (328, 391, 315),
    "ch07": (392, 449, 379),
}
# 每块 10–12 页
CHUNKS = {
    "ch05": [(260, 271), (272, 283), (284, 295), (296, 307), (308, 319), (320, 327)],
    "ch06": [(328, 338), (339, 349), (350, 360), (361, 371), (372, 382), (383, 391)],
    "ch07": [(392, 403), (404, 415), (416, 427), (428, 439), (440, 449)],
}

os.makedirs(SRC, exist_ok=True)
os.makedirs(PNG, exist_ok=True)
doc = fitz.open(PDF)
page_index = {}

for ch, (a, b, first_printed) in CHAPTERS.items():
    out = []
    chdir = os.path.join(PNG, ch)
    os.makedirs(chdir, exist_ok=True)
    for pno in range(a, b + 1):
        page = doc[pno - 1]
        text = page.get_text("text")
        printed = pno - 13
        assert printed == first_printed + (pno - a), (pno, printed)
        page_index[str(pno)] = {"printed": printed, "chapter": ch, "text": text}
        out.append(f"%%% PAGE pdf={pno} printed={printed} %%%\n{text}")
        png_path = os.path.join(chdir, f"p{pno:04d}.png")
        if not os.path.exists(png_path):
            pix = page.get_pixmap(dpi=150)
            pix.save(png_path)
    with open(os.path.join(SRC, f"{ch}.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))

    for i, (ca, cb) in enumerate(CHUNKS[ch], 1):
        cid = f"{ch}_{i:02d}"
        body = []
        for pno in range(ca, cb + 1):
            body.append(f"%%% PAGE pdf={pno} printed={pno-13} %%%\n" + page_index[str(pno)]["text"])
        with open(os.path.join(SRC, f"{cid}.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(body))

with open(os.path.join(WORK, "page_index.json"), "w", encoding="utf-8") as f:
    json.dump(page_index, f, ensure_ascii=False, indent=0)

meta = []
for ch, chunks in CHUNKS.items():
    for i, (a, b) in enumerate(chunks, 1):
        meta.append({"chunk": f"{ch}_{i:02d}", "chapter": ch, "pdf": [a, b],
                     "printed": [a - 13, b - 13], "pages": b - a + 1,
                     "src": f"工程文件/work/src_text/{ch}_{i:02d}.txt",
                     "tex": f"源码/chapters/{ch}_{i:02d}.tex"})
with open(os.path.join(WORK, "chunks.json"), "w", encoding="utf-8") as f:
    json.dump(meta, f, ensure_ascii=False, indent=2)
print("ok", len(page_index), "pages,", len(meta), "chunks")

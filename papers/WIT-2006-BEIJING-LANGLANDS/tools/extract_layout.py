#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""W06 底本版式原始层：只读地从源 PDF 抽取文本 run、字体、字号、颜色、坐标。
不保存源 PDF、页面位图或嵌入位图本身；只落可核查的元数据。
用法: python tools/extract_layout.py <source.pdf> <outdir>
"""
import sys, os, json, hashlib
import fitz

WORK_ID = "WIT-2006-BEIJING-LANGLANDS"


def canon_color(c):
    return f"{c & 0xFFFFFF:06x}"


def main(pdf_path, outdir):
    os.makedirs(outdir, exist_ok=True)
    doc = fitz.open(pdf_path)
    sha = hashlib.sha256(open(pdf_path, "rb").read()).hexdigest()
    meta = {
        "work_id": WORK_ID,
        "source_filename": os.path.basename(pdf_path),
        "sha256": sha,
        "bytes": os.path.getsize(pdf_path),
        "pages": doc.page_count,
        "page_size_pt": [round(doc[0].rect.width, 2), round(doc[0].rect.height, 2)],
        "pdf_metadata": {k: v for k, v in doc.metadata.items() if v},
        "extractor": "PyMuPDF %s / fitz" % fitz.VersionBind,
    }
    runs_all = []
    slides_all = []
    for i, page in enumerate(doc):
        slide = i + 1
        d = page.get_text("dict")
        runs = []
        ri = 0
        for b in d["blocks"]:
            if b.get("type") != 0:
                continue
            for line in b.get("lines", []):
                for s in line.get("spans", []):
                    txt = s["text"]
                    if not txt.strip():
                        continue
                    ri += 1
                    font = s["font"]
                    flags = s["flags"]
                    runs.append({
                        "run_id": f"W06-S{slide:02d}-R{ri:02d}",
                        "work_id": WORK_ID,
                        "slide": slide,
                        "run": ri,
                        "text": txt,
                        "bbox_pt": [round(x, 2) for x in s["bbox"]],
                        "font": font,
                        "size_pt": round(s["size"], 2),
                        "color": canon_color(s["color"]),
                        "flags": flags,
                        "italic": bool(("Italic" in font) or (flags & 2)),
                        "bold": bool(("Bold" in font) or (flags & 16)),
                        "superscript": bool(flags & 1),
                        "line_bbox_pt": [round(x, 2) for x in line["bbox"]],
                    })
        draws = []
        for dd in page.get_drawings():
            r = dd["rect"]
            draws.append({
                "bbox_pt": [round(r.x0, 2), round(r.y0, 2), round(r.x1, 2), round(r.y1, 2)],
                "items": len(dd["items"]),
                "fill": None if dd.get("fill") is None else [round(x, 3) for x in dd["fill"]],
                "color": None if dd.get("color") is None else [round(x, 3) for x in dd["color"]],
                "width": None if dd.get("width") is None else round(dd["width"], 2),
            })
        images = []
        for im in page.get_images(full=True):
            xref = im[0]
            for rr in page.get_image_rects(xref):
                images.append({
                    "xref": xref,
                    "px": [im[2], im[3]],
                    "bbox_pt": [round(rr.x0, 2), round(rr.y0, 2), round(rr.x1, 2), round(rr.y1, 2)],
                })
        runs_all.extend(runs)
        slides_all.append({
            "work_id": WORK_ID, "slide": slide,
            "size_pt": [round(page.rect.width, 2), round(page.rect.height, 2)],
            "text_runs": len(runs),
            "images": images,
            "drawings": draws,
            "text_chars": sum(len(r["text"].strip()) for r in runs),
            "font_sizes": sorted(set(r["size_pt"] for r in runs)),
            "colors": sorted(set(r["color"] for r in runs)),
        })
    with open(os.path.join(outdir, "source_meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)
        f.write("\n")
    with open(os.path.join(outdir, "layout_runs.jsonl"), "w", encoding="utf-8") as f:
        for r in runs_all:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(os.path.join(outdir, "layout_slides.jsonl"), "w", encoding="utf-8") as f:
        for s in slides_all:
            f.write(json.dumps(s, ensure_ascii=False) + "\n")
    print(json.dumps({"pages": doc.page_count, "runs": len(runs_all), "sha256": sha}, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

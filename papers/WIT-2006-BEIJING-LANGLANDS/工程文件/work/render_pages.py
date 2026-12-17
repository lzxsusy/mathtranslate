import fitz, os, json
from PIL import Image, ImageDraw
wd = r"C:\Users\admin\Downloads\witten_beijing_2006_work"
doc = fitz.open(os.path.join(wd, "source.pdf"))
print("pages", doc.page_count)
meta = []
for i, page in enumerate(doc):
    pix = page.get_pixmap(dpi=120, colorspace=fitz.csRGB, alpha=False)
    fn = os.path.join(wd, "pages", f"p{i+1:03d}.png")
    pix.save(fn)
    blocks = page.get_text("dict")["blocks"]
    nimg = sum(1 for b in blocks if b.get("type") == 1)
    txt = page.get_text("text").strip()
    meta.append({"page": i + 1, "chars": len(txt), "images": nimg, "w": pix.width, "h": pix.height})
print("chars total", sum(m["chars"] for m in meta), "min", min(m["chars"] for m in meta), "max", max(m["chars"] for m in meta))
print("images on", [(m["page"], m["images"]) for m in meta if m["images"]])
for m in meta:
    print(m)
for s in range(0, doc.page_count, 12):
    subset = list(range(s, min(s + 12, doc.page_count)))
    tw, th = 560, 396
    sheet = Image.new("RGB", (3 * tw, 4 * th), "#888888")
    for j, idx in enumerate(subset):
        im = Image.open(os.path.join(wd, "pages", f"p{idx+1:03d}.png")).convert("RGB")
        im.thumbnail((tw, th))
        x = (j % 3) * tw
        y = (j // 3) * th
        sheet.paste(im, (x, y))
        d = ImageDraw.Draw(sheet)
        d.rectangle([x + 2, y + 2, x + 70, y + 26], fill="#ffdd00")
        d.text((x + 6, y + 5), f"p{idx+1}", fill="black")
    sheet.save(os.path.join(wd, "sheets", f"sheet_{s//12+1}.png"))
json.dump(meta, open(os.path.join(wd, "meta_pages.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

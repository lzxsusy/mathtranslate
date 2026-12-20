import pymupdf, glob, os
root=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for f in sorted(glob.glob(os.path.join(root,"arxiv_src","*.pdf"))):
    d=pymupdf.open(f); p=d[0]
    print(os.path.basename(f), d.page_count, round(p.rect.width,1), round(p.rect.height,1), "textchars", len(p.get_text().strip()))
d=pymupdf.open(os.path.join(root,"source","main.pdf"))
print("main",d.page_count, d[0].rect)
for i in range(d.page_count):
    print("page",i+1,"images",len(d[i].get_images()),"drawings",len(d[i].get_drawings()))

# -*- coding: utf-8 -*-
"""检测某页中被上划线（\\overline 或 \\bar）覆盖的文本 span。

用法：python bars.py <起始页> <结束页>
判据：在行上方 10px 带内存在 1--3 行「几乎整列全黑」的像素行（上划线极细），
      且该黑行上方一行是干净的；斜体/数学字形的粗黑块会占很多行，据此排除。
"""
import sys
import numpy as np
import fitz

SCALE = 200.0 / 72.0


def page_lines(pno):
    doc = fitz.open('底本.pdf')
    page = doc[pno - 1]
    pix = page.get_pixmap(dpi=200, colorspace=fitz.csGRAY)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
    dark = img < 128
    lines = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            spans = [sp for sp in l['spans'] if sp['text'].strip()]
            if spans:
                lines.append((l['bbox'], spans))
    return dark, lines


def overlined(dark, bbox, span):
    top = int(round(bbox[1] * SCALE))
    x0 = int(round(span['bbox'][0] * SCALE))
    x1 = int(round(span['bbox'][2] * SCALE))
    if x1 - x0 < 4:
        return False
    seg = dark[max(0, top - 11):max(1, top - 2), x0:x1]
    if seg.size == 0:
        return False
    frac = seg.mean(axis=1)
    hits = [i for i, f in enumerate(frac) if f > 0.75]
    if not (1 <= len(hits) <= 3):
        return False
    # 黑行上方一行必须是干净的（排除字形笔画）
    i0 = hits[0]
    if i0 > 0 and frac[i0 - 1] > 0.35:
        return False
    # 该 span 的字符本身不应伸进这条带
    return True


def main(a, b):
    for p in range(a, b + 1):
        dark, lines = page_lines(p)
        for bbox, spans in lines:
            toks = []
            for sp in spans:
                t = sp['text']
                toks.append('\\ov{' + t + '}' if overlined(dark, bbox, sp) else t)
            print('p%d | %s' % (p, ''.join(toks)))


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else int(sys.argv[1]))

"""Extract 8 evenly spaced probe frames per lecture and build a labelled contact sheet.

usage: python tools/probe_frames.py --part p01
Outputs only under _local/frames/probe/ (never committed).
"""
import argparse
import os
import sys

from PIL import Image, ImageDraw

import paths
from grab import grab, hms


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--part', required=True)
    ap.add_argument('--n', type=int, default=8)
    args = ap.parse_args()
    key, info = paths.part_dir(args.part)
    total = float(info['seconds'])
    # fractions avoid the very first/last seconds; adapt to actual duration
    fracs = [0.015, 0.12, 0.25, 0.40, 0.55, 0.70, 0.85, 0.975]
    times = [round(total * f, 1) for f in fracs[:args.n]]
    got, outdir = grab(key, times, subdir='probe')
    cols = 2
    tw, th = 640, 360
    rows = (len(got) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * tw, rows * th), (20, 20, 20))
    draw = ImageDraw.Draw(sheet)
    for i, g in enumerate(got):
        im = Image.open(os.path.join(outdir, os.path.basename(g['file']))).convert('RGB')
        im.thumbnail((tw, th))
        x = (i % cols) * tw
        y = (i // cols) * th
        sheet.paste(im, (x, y))
        label = '%s  req %.1f s  actual %.3f s  (%s)' % (key, g['requested'], g['actual'], hms(g['actual'], ms=False))
        draw.rectangle([x, y, x + tw, y + 22], fill=(0, 0, 0))
        draw.text((x + 5, y + 4), label, fill=(255, 255, 0))
    sheet_path = os.path.join(paths.FRAMES, 'probe', key + '_sheet.jpg')
    sheet.save(sheet_path, quality=90)
    print('probe frames: %d -> %s' % (len(got), outdir))
    print('contact sheet:', sheet_path)
    for g in got:
        print('  %.1f -> %.3f  %s' % (g['requested'], g['actual'], g['file']))


if __name__ == '__main__':
    main()

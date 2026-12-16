"""Concatenate the four lecture notes into one reading volume.

usage: python tools/build_collection.py

Writes notes/BLK-007_四讲笔记合集.md.  The per-lecture files remain the source
of truth; this only adds a title page and horizontal rules.
"""
import os

import paths

TITLE = """# BLK-007 · David Ben-Zvi · The Langlands Program as Electric-Magnetic Duality

> Isaac Newton Institute (Cambridge), workshop NC2W01, 2022-08-01 至 08-05，共四讲。
> 整理：英中对照语料 + 中文导读笔记（B 级）。四讲单行本见 `notes/pNN_lecture_note.md`，
> 语料见 `source/pNN/BLK-007_pNN_corpus_en_zh.md`，术语见 `source/BLK-007_glossary.tsv`。
> 录像/音频/原始抽帧不入仓；笔记内少量关键帧见 `notes/figures/`，每张注有 [t=] 时间戳。

---
"""


def main():
    out = [TITLE]
    for i in range(1, 5):
        p = os.path.join(paths.BLK, 'notes', 'p%02d_lecture_note.md' % i)
        text = open(p, encoding='utf-8').read().rstrip()
        out.append('\n\n---\n\n')
        out.append(text)
    target = os.path.join(paths.BLK, 'notes', 'BLK-007_四讲笔记合集.md')
    open(target, 'w', encoding='utf-8').write(''.join(out).rstrip() + '\n')
    print(target)


if __name__ == '__main__':
    main()

"""Merge the 11 listening-note PDFs into one book and write notes/README.md.

usage: python build_notes_book.py

Writes notes/BLK-003_听课笔记_合订本_v1.pdf (bookmarks per lecture) and
notes/README.md (index with page counts and figures).
"""
import json
import os
import sys

import fitz

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass


def main():
    notes = os.path.join(paths.BLK, 'notes')
    os.makedirs(notes, exist_ok=True)
    out = fitz.open()
    toc = []
    rows = []
    page = 0
    for i in range(1, 12):
        part = 'p%02d' % i
        d = os.path.join(notes, part)
        pdf = os.path.join(d, 'BLK-003_%s_听课笔记_v1.pdf' % part)
        if not os.path.exists(pdf):
            print('MISSING', pdf)
            return 1
        spec = json.load(open(os.path.join(paths.BLK, 'source', part,
                                           'BLK-003_%s_sections.json' % part), encoding='utf-8'))
        doc = fitz.open(pdf)
        n = doc.page_count
        figs = sorted(f for f in os.listdir(os.path.join(d, 'figures'))
                      if f.lower().endswith(('.png', '.jpg', '.jpeg'))) \
            if os.path.isdir(os.path.join(d, 'figures')) else []
        title = spec['lecture_title']
        toc.append([1, '%s · %s' % (part, title), page + 1])
        out.insert_pdf(doc)
        rows.append((part, title, n, len(figs), paths.META[part]['duration'],
                     '%s/BLK-003_%s_听课笔记_v1.pdf' % (part, part)))
        page += n
        doc.close()
    out.set_toc(toc)
    book = os.path.join(notes, 'BLK-003_听课笔记_合订本_v1.pdf')
    out.save(book, garbage=3, deflate=True)
    out.close()

    with open(os.path.join(notes, 'README.md'), 'w', encoding='utf-8') as f:
        f.write('# BLK-003 · Sheridan 2013 HMS · 听课笔记索引\n\n')
        f.write('由 `source/pXX/BLK-003_pXX_alignment.jsonl` 的英中对照语料整理；'
                '每讲一篇中文重述笔记（ctexart / xelatex），附 2–4 张黑板截图。'
                '结构与写作纪律见 `04_playbook/24_视频讲义提取与笔记规范_v1.md` §6。\n\n')
        f.write('**合订本**：[BLK-003_听课笔记_合订本_v1.pdf](BLK-003_听课笔记_合订本_v1.pdf)'
                '（%d 页，11 讲书签）。\n\n' % page)
        f.write('| 分讲 | 标题 | 时长 | 页数 | 截图 | 单讲 PDF |\n|---|---|---:|---:|---:|---|\n')
        for part, title, n, nf, dur, link in rows:
            f.write('| %s | %s | %s | %d | %d | [PDF](%s) |\n'
                    % (part, title, dur, n, nf, link))
        f.write('\n**口径**：B 级（未核）。每篇含元数据摘要、导读、论证线、主题小节（含 `\\slq` 引文与 '
                '`[t=hh:mm:ss]` 锚点）、讲者留下的问题、术语与记号表、时间轴、方法与可信度八节；'
                '黑板截图取自本地录像（`_local/notes_frames/` 候选，选定后复制到每讲 `figures/`），'
                '图注为整理者描述。讲者原话、板书与录像权利归 Nick Sheridan / IAS；'
                '中文叙述与整理为本仓自产。\n')
    print('book %d pages -> %s' % (page, book))
    return 0


if __name__ == '__main__':
    sys.exit(main())

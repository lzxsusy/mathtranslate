#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""GMW2 合稿后式号审计：把译文 PDF 右缘的式号序列与 eq_stream.tsv（原文 1172 式）逐一对账。
用法: python 工程文件/qa3_eqnum.py [pdf路径]
输出：前若干处「译文多出/缺失/错号」窗口，以及全局统计。
"""
import io, os, re, sys
import fitz

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else os.path.join(ROOT, '工程文件', 'work', 'build_full', 'main.pdf')
EQ = re.compile(r'^\(\s*([0-9]+|[A-Z])\s*\.\s*([0-9]+)\s*\)$')


def pdf_eqnums(path):
    doc = fitz.open(path)
    seq = []
    for pno in range(len(doc)):
        page = doc[pno]
        w = page.rect.width
        words = page.get_text('words')
        # 只取右缘单词（式号），按 y 聚类成行
        rows = {}
        for x0, y0, x1, y1, txt, *_ in words:
            if x0 > 0.62 * w and EQ.match(txt.strip()):
                key = round(y0 / 4)
                rows.setdefault(key, []).append((x0, txt.strip()))
        for key in sorted(rows):
            for _, t in sorted(rows[key]):
                m = EQ.match(t)
                if m:
                    seq.append('%s.%s' % (m.group(1), m.group(2)))
    doc.close()
    return seq


def main():
    import csv
    exp = []
    with io.open(os.path.join(ROOT, '工程文件', 'work', 'eq_stream.tsv'), encoding='utf-8') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            exp.append('%s.%s' % (r['sec_no'], r['eq']))
    got = pdf_eqnums(PDF)
    print('原文式号 %d，译文检出 %d' % (len(exp), len(got)))
    # 用最长公共子序列思想做简单对账：顺序比对，容错 3
    i = j = 0
    problems = []
    while i < len(exp) and j < len(got) and len(problems) < 40:
        if exp[i] == got[j]:
            i += 1; j += 1; continue
        # 译文多出一个号？
        if j + 1 < len(got) and got[j + 1] == exp[i]:
            problems.append(('译文多出', got[j], '在', exp[i], '之前'))
            j += 1; continue
        if i + 1 < len(exp) and exp[i + 1] == got[j]:
            problems.append(('译文缺失', exp[i], '在', got[j], '之前'))
            i += 1; continue
        problems.append(('错号', '原 %s' % exp[i], '译 %s' % got[j]))
        i += 1; j += 1
    for p in problems:
        print(' ', *p)
    print('对账问题 %d 处（最多列 40）；尾部 原剩 %d / 译剩 %d' % (len(problems), len(exp) - i, len(got) - j))
    if not problems and i == len(exp) and j == len(got):
        print('✅ 式号完全一致')


if __name__ == '__main__':
    main()

# -*- coding: utf-8 -*-
import fitz
orig = r'C:\Users\admin\Desktop\GMN系列\00_原文\GMN3_1006.0146\1006.0146v2.pdf'
doc = fitz.open(orig)
needles = [
    'formal Wilson line operators',
    'with (5.34)',
    'is (5.34)',
    '5.23',
    '5.29',
    'Appendix F',
    'appendix F',
]
seen = set()
for p in doc:
    t = p.get_text()
    for n in needles:
        i = t.find(n)
        if i >= 0:
            key = (p.number, n)
            if key in seen: continue
            seen.add(key)
            print('=== PAGE %d [%s] ===' % (p.number+1, n))
            print(t[max(0,i-260):i+260].replace('\n',' | '))

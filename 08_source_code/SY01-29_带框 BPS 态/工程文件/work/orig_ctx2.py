# -*- coding: utf-8 -*-
import fitz
orig = r'C:\Users\admin\Desktop\GMN系列\00_原文\GMN3_1006.0146\1006.0146v2.pdf'
doc = fitz.open(orig)
for p in doc:
    t = p.get_text()
    for needle in ['compatible with the discussion', 'when specialized to y = 1', 'evaluated at y = 1']:
        i = t.find(needle)
        if i >= 0:
            print('PAGE', p.number+1, '|', needle)
            print(t[max(0,i-400):i+400].replace('\n',' | '))

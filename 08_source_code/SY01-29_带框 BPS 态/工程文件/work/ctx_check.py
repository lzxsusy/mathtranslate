# -*- coding: utf-8 -*-
import fitz
def ctx(path, needle, before=200, after=300):
    doc = fitz.open(path)
    for p in doc:
        t = p.get_text()
        i = t.find(needle)
        if i >= 0:
            print('PAGE', p.number+1)
            print(t[max(0,i-before):i+after].replace('\n',' | '))
            return
    print('NOT FOUND', needle)

orig = r'C:\Users\admin\Desktop\GMN系列\00_原文\GMN3_1006.0146\1006.0146v2.pdf'
ours = r'C:\Users\admin\Desktop\GMN系列\01_翻译\GMN3_1006.0146\源码\main.pdf'
print('=== ORIG ===')
ctx(orig, 'ring relations become those of equations')
print('=== OURS ===')
ctx(ours, '上述诸环关系就成为式')

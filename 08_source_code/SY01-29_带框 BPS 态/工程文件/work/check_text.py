# -*- coding: utf-8 -*-
import fitz, sys
doc = fitz.open(r'C:\Users\admin\Desktop\GMN系列\01_翻译\GMN3_1006.0146\源码\main.pdf')
needles = ['在朴素的经典极限下', '对应于基础表示之权的项有两项', '库仑分支', 'Wilson 线算子']
for n in needles:
    hits = [p.number + 1 for p in doc if n in p.get_text()]
    print(repr(n), hits[:8])

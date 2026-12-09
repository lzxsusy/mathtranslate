# -*- coding: utf-8 -*-
import re, glob, io, collections
files = sorted(glob.glob(r'C:\Users\admin\Desktop\GMN系列\01_翻译\GMN3_1006.0146\源码\chunks\ch*.tex'))
shapes = collections.Counter()
inline = []
for f in files:
    s = open(f, encoding='utf-8').read()
    for i, line in enumerate(s.splitlines(), 1):
        if '% TODO' not in line:
            continue
        k = line.index('% TODO')
        pre, com = line[:k], line[k:]
        c = re.sub(r'\\(?:eq)?ref\{[^}]*\}', 'R', com)
        c = re.sub(r'\s+', ' ', c)
        shapes[c] += 1
        # text after the last ref on the line (same line)
        m = list(re.finditer(r'\\(?:eq)?ref\{[^}]*\}', com))
        tail = com[m[-1].end():] if m else com[len('% TODO'):]
        if tail.strip():
            inline.append((f, i, pre[-60:], com[:160], tail[:80]))
out = io.open(r'C:\Users\admin\Desktop\GMN系列\01_翻译\GMN3_1006.0146\工程文件\work\todo_shapes.txt', 'w', encoding='utf-8')
for c, n in shapes.most_common():
    out.write('%3d | %s\n' % (n, c))
out.write('\n==== INLINE (text after last ref) %d ====\n' % len(inline))
for f, i, pre, com, tail in inline:
    out.write('%s:%d\n  PRE: %s\n  COM: %s\n  TAIL: %s\n' % (f.split('chunks')[-1], i, pre, com, tail))
out.close()
print(len(shapes), len(inline))

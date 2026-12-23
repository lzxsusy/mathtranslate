# -*- coding: utf-8 -*-
"""解析 main.log：按当前输入文件归档 Overfull/Underfull/Missing character 警告。
用法: python parse_layout.py [main.log] [--json out.json]
"""
import re, sys, os, json
sys.stdout.reconfigure(encoding='utf-8')
logp = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('--') else 'main.log'
with open(logp, 'r', encoding='utf-8', errors='replace') as f:
    lines = f.read().splitlines()
cur = '?'
out = []
i = 0
n = len(lines)
file_re = re.compile(r'\(\./((?:chunks|front)/[^)\s]+\.tex)|\(((?:chunks|front)/[^)\s]+\.tex)')
while i < n:
    l = lines[i]
    for m in file_re.finditer(l):
        cur = m.group(1) or m.group(2)
    if l.startswith('Overfull \\hbox') or l.startswith('Overfull \\vbox') or l.startswith('Underfull \\hbox') or l.startswith('Underfull \\vbox'):
        kind = l.split(' ', 1)[0] + ' ' + l.split(' ', 2)[1] if l.startswith('Overfull') or l.startswith('Underfull') else l
        # kind e.g. 'Overfull \\hbox (45.75pt too wide) detected at line 25'
        # gather continuation until blank line (but box display lines follow)
        detail = [l]
        j = i + 1
        while j < n and lines[j].strip() != '' and not lines[j].startswith('Overfull') and not lines[j].startswith('Underfull') and not lines[j].startswith('['):
            detail.append(lines[j])
            j += 1
        out.append({'type': 'hbox' if '\\hbox' in l else 'vbox', 'level': 'Overfull' if l.startswith('Overfull') else 'Underfull', 'file': cur, 'line': l, 'detail': '\n'.join(detail)})
        i = j
        continue
    if l.startswith('Missing character'):
        out.append({'type': 'missing', 'level': 'Missing', 'file': cur, 'line': l, 'detail': l})
    i += 1
if '--json' in sys.argv:
    p = sys.argv[sys.argv.index('--json') + 1]
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
for k, o in enumerate(out, 1):
    print('%3d %s %-8s %s | %s' % (k, o['level'], o['type'], o['file'], o['line'][:150]))
print('TOTAL', len(out), 'overfull hbox', sum(1 for o in out if o['level']=='Overfull' and o['type']=='hbox'),
      'overfull vbox', sum(1 for o in out if o['level']=='Overfull' and o['type']=='vbox'),
      'underfull', sum(1 for o in out if o['level']=='Underfull'), 'missing', sum(1 for o in out if o['type']=='missing'))

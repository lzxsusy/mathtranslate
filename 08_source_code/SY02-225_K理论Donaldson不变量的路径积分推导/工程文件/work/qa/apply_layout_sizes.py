# -*- coding: utf-8 -*-
"""SY02-225 排版清零辅助（Lead）：对 main.log 中 Overfull hbox 的展示公式，按超出量在环境外
加局部字号组 `{<size> ... }`（只改字号分组，不改任何数学 token）。可重复运行：已有 `{<size>` 前缀的跳过。
用法: python apply_layout_sizes.py <layout_warnings.json> [--apply]
"""
import json, re, sys, os
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SRC = os.path.join(ROOT, '源码')

# 依据 amsart 11pt：small 10pt, footnotesize 9pt, scriptsize 8pt, tiny 6pt
def pick_size(amt):
    if amt <= 25:
        return 'small'
    if amt <= 58:
        return 'footnotesize'
    if amt <= 93:
        return 'scriptsize'
    return 'tiny'


def map_env(L, b):
    """Return (start,end,kind) for display environment ending at line b, or None."""
    s = L[b - 1].strip()
    kind = None
    if s.startswith('\\end{'):
        kind = s[len('\\end{'):].split('}')[0]
    elif s.startswith('\\eea'):
        kind = 'bea'
    elif s.startswith('\\ee'):
        kind = 'be'
    if kind is None:
        return None
    if kind == 'be':
        for t in range(b - 1, 0, -1):
            if re.match(r'^\s*\\be(?![A-Za-z])', L[t - 1]):
                return (t, b, 'be')
        return None
    if kind == 'bea':
        for t in range(b - 1, 0, -1):
            if re.match(r'^\s*\\bea(?![A-Za-z])', L[t - 1]):
                return (t, b, 'bea')
        return None
    tok = '\\begin{%s}' % kind
    for t in range(b - 1, 0, -1):
        if tok in L[t - 1]:
            # ensure it is the matching begin not nested same env (rare)
            return (t, b, kind)
    return None


def main():
    jp = sys.argv[1]
    apply = '--apply' in sys.argv
    ws = json.load(open(jp, encoding='utf-8'))
    edits = {}  # file -> list of (start,end,size,amt)
    skipped = []
    seen = set()
    for w in ws:
        if w['type'] != 'hbox' or not w['level'] == 'Overfull':
            continue
        l = w['line']
        if ' in alignment ' in l:
            continue
        m = re.search(r'\((.*?)pt too wide\)', l)
        amt = float(m.group(1))
        mm = re.search(r'detected at line (\d+)', l)
        if not mm:
            skipped.append((w['file'], l[:80]))
            continue
        b = int(mm.group(1))
        rel = w['file']
        p = os.path.join(SRC, rel.replace('/', os.sep))
        L = open(p, encoding='utf-8').read().split('\n')
        env = map_env(L, b)
        if not env:
            skipped.append((w['file'], l[:100]))
            continue
        st, en, kind = env
        key = (rel, st, en)
        if key in seen:
            continue
        seen.add(key)
        size = pick_size(amt)
        edits.setdefault(rel, []).append((st, en, size, amt, kind))
    for rel, es in edits.items():
        p = os.path.join(SRC, rel.replace('/', os.sep))
        s = open(p, encoding='utf-8', newline='').read()
        crlf = '\r\n' in s
        s = s.replace('\r\n', '\n')
        L = s.split('\n')
        for st, en, size, amt, kind in sorted(es, key=lambda x: -x[0]):
            a = L[st - 1]
            b = L[en - 1]
            if re.match(r'^\s*\{\\(small|footnotesize|scriptsize|tiny)\b', a):
                print('SKIP already wrapped', rel, st, en); continue
            L[st - 1] = '{\\' + size + ' ' + a
            L[en - 1] = b + '}'
            print('%s L%d-%d %-13s %.1fpt (%s)' % (rel, st, en, size, amt, kind))
        if apply:
            open(p, 'w', encoding='utf-8', newline='').write('\n'.join(L))
    if skipped:
        print('SKIPPED (manual):')
        for x in skipped:
            print(' ', x)
    print('EDITS', sum(len(v) for v in edits.values()), 'in files', len(edits), 'APPLIED' if apply else 'DRY')

if __name__ == '__main__':
    main()

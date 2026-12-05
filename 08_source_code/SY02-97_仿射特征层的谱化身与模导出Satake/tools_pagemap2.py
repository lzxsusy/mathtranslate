#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""按「节标题」标定原书页：从源文抽取 \\section/\\subsection 标题，在逐页文本里按页序单调查找首现页。

输出：
  工程文件/work/secpages.json   {id: {"sec": [...(level,title,page)...], "from": p, "to": p}}
  控制台打印 chunk 页范围与节表
"""
from __future__ import print_function, unicode_literals
import io, json, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(ROOT, '工程文件', 'work')
PG = os.path.join(WORK, 'pages')

HEAD = re.compile(r'\\(section|subsection)\*?\{')

def norm(s):
    s = s.lower()
    return re.sub(r'[^a-z0-9]+', '', s)

def find_brace(t, i):
    """i 指向 '{'，返回配对的 '}' 之后位置与内容"""
    assert t[i] == '{'
    d = 0
    j = i
    while j < len(t):
        if t[j] == '{':
            d += 1
        elif t[j] == '}':
            d -= 1
            if d == 0:
                return j + 1, t[i+1:j]
        j += 1
    return j, t[i+1:]

def headings(path, lo, hi):
    t = io.open(path, encoding='utf-8').read()
    out = []
    for m in HEAD.finditer(t):
        if not (lo <= t.count('\n', 0, m.start()) + 1 <= hi):
            continue
        ln = t.count('\n', 0, m.start()) + 1
        j, title = find_brace(t, m.end() - 1)
        out.append((ln, m.group(1), title))
    return out

def main():
    files = sorted(f for f in os.listdir(PG) if f.endswith('.txt'))
    pnorm = {}
    for f in files:
        n = int(re.sub(r'\D', '', f))
        pnorm[n] = norm(io.open(os.path.join(PG, f), encoding='utf-8').read())
    meta = json.load(io.open(os.path.join(WORK, 'chunks.json'), encoding='utf-8'))
    parts = {
        'A': (os.path.join(ROOT, 'source', 'texA', '140726.hecke.tex'), 70, 2861, 1, 28),
        'B': (os.path.join(ROOT, 'source', 'texB', 'b.tex'), 368, 3102, 29, 66),
    }
    res = {}
    for part, (path, lo, hi, p0, p1) in parts.items():
        hs = headings(path, lo, hi)
        cur = p0
        rows = []
        for ln, kind, title in hs:
            key = norm(re.sub(r'\\[a-zA-Z]+', ' ', title))[:40]
            page = None
            if key:
                for n in range(cur, p1 + 1):
                    if key in pnorm.get(n, ''):
                        page = n
                        break
            if page is None:
                page = cur
            else:
                cur = page
            rows.append({'line': ln, 'level': kind, 'title': title, 'page': page})
        res[part] = rows
    # chunk 页范围
    for c in meta:
        cid = c['id']
        part = c.get('part', '?')
        if part not in res:
            continue
        rows = res[part]
        start = int(c['src_lines'].split('-')[0])
        pg = None
        for r in rows:
            if r['line'] <= start:
                pg = r['page']
        c['page_from'] = pg
    # 页终 = 下一块页始-1
    for i, c in enumerate(meta):
        nxt = None
        for j in range(i + 1, len(meta)):
            if meta[j].get('page_from'):
                nxt = meta[j]['page_from']
                break
        c['page_to'] = (nxt - 1) if nxt else (28 if c.get('part') == 'A' else 66)
    json.dump(res, io.open(os.path.join(WORK, 'secpages.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    json.dump(meta, io.open(os.path.join(WORK, 'chunks.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    for c in meta:
        print('%s\t%s\tp%s-%s' % (c['id'], c.get('part'), c.get('page_from'), c.get('page_to')))
    print('--- 节表 ---')
    for part in ('A', 'B'):
        for r in res[part]:
            print('%s\t%s\tp%s\t%s' % (part, r['level'], r['page'], r['title']))

if __name__ == '__main__':
    main()

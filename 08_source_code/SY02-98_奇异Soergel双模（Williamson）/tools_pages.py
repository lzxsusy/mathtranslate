# -*- coding: utf-8 -*-
"""用 arXiv 底本 PDF 的文字层定位每块的起始页（印刷页码）。
写入 工程文件/work/chunks.json 的 page_from/page_to/pages 字段。
用法：python tools_pages.py
"""
import json, os, re, sys, io, unicodedata

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ROOT = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(ROOT, '工程文件', 'work')
PAGES = os.path.join(WORK, 'pages')
SRCDIR = os.path.join(ROOT, '源码', '源文')


def norm(s):
    s = unicodedata.normalize('NFKC', s).lower()
    return re.sub(r'[^a-z0-9]+', '', s)


def page_texts():
    out = []
    for fn in sorted(os.listdir(PAGES)):
        if not fn.endswith('.txt'):
            continue
        t = open(os.path.join(PAGES, fn), encoding='utf-8').read()
        t = re.sub(r'-\s*\n\s*', '', t)
        out.append(norm(t))
    return out


def words_runs(line):
    """把一行里的纯英文词串提取出来（去掉公式、命令）。"""
    s = re.sub(r'\\label\{[^}]*\}', ' ', line)
    s = re.sub(r'\$[^$]*\$', ' ', s)
    s = re.sub(r'\\[A-Za-z]+\*?', ' ', s)
    s = re.sub(r'[^A-Za-z ]+', ' ', s)
    return re.findall(r'(?:[A-Za-z]{2,}\s+){3,}[A-Za-z]{2,}', s)


def snippet_of(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    cands = []
    for l in lines[:50]:
        m = re.match(r'\s*\\(?:sub)*section\{(.+?)\}', l)
        if m:
            cands.append(m.group(1))
        for r in words_runs(l):
            cands.append(r)
    return cands


def main():
    ptexts = page_texts()
    meta = json.load(open(os.path.join(WORK, 'chunks.json'), encoding='utf-8'))
    prev = 1
    for m in meta:
        snips = snippet_of(os.path.join(SRCDIR, m['id'] + '.tex'))
        found = None
        for s in snips:
            n = norm(s)
            if len(n) < 22:
                continue
            for i, t in enumerate(ptexts):
                if n in t and i + 1 >= prev:
                    found = i + 1
                    break
            if found:
                print('   %s 命中 %r' % (m['id'], s[:60]))
                break
        if not found:
            print('%s 未定位' % m['id'])
        m['page_from'] = found
        if found:
            prev = found
        print('%s  起页 %s' % (m['id'], found))
    # 回填末页
    for i, m in enumerate(meta):
        nxt = None
        for j in range(i + 1, len(meta)):
            if meta[j]['page_from']:
                nxt = meta[j]['page_from']
                break
        if nxt is None:
            nxt = 72
        if m['page_from']:
            m['page_to'] = max(m['page_from'], nxt - 1)
            m['pages'] = 'p%03d–p%03d' % (m['page_from'], m['page_to'])
        else:
            m['page_to'] = None
            m['pages'] = ''
    json.dump(meta, open(os.path.join(WORK, 'chunks.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print('已写回 chunks.json')


if __name__ == '__main__':
    main()

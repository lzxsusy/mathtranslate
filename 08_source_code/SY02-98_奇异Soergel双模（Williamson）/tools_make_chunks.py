# -*- coding: utf-8 -*-
"""按固定边界切分 source/tex/ssbim.tex 的正文。
输出：源码/源文/cNN.tex、源码/refs.tex、工程文件/work/chunks.json
用法：python tools_make_chunks.py
"""
import json, os, re, sys, io, bisect

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'source', 'tex', 'ssbim.tex')
OUTDIR = os.path.join(ROOT, '源码', '源文')
WORK = os.path.join(ROOT, '工程文件', 'work')
PAGES = os.path.join(WORK, 'pages')

TOK = re.compile(r'\\(begin|end)\{([A-Za-z*]+)\}|\\\[|\\\]|\$\$|\$|\\.', re.S)

# 正文边界（源文件 1-indexed 行号），最后一块到 3691（\end{document} 前）
CUTS = [219, 351, 571, 807, 1033, 1239, 1432, 1601, 1782, 1947,
        2177, 2408, 2648, 2898, 3091, 3283, 3422, 3515]
END = 3692           # 开区间终点
REFS_RANGE = (3283, 3421)   # 第一份 thebibliography，单独成 refs.tex


def mask_excise(text):
    out = list(text)
    i = 0
    while True:
        j = text.find('\\excise{', i)
        if j < 0:
            break
        k = j + len('\\excise{')
        d = 1
        while k < len(text) and d:
            ch = text[k]
            if ch == '\\':
                k += 2
                continue
            if ch == '{':
                d += 1
            elif ch == '}':
                d -= 1
            k += 1
        for p in range(j, k):
            if text[p] != '\n':
                out[p] = ' '
        i = k
    return ''.join(out)


def state_ok(text, offs, i):
    """行 i 的起始处是否处于干净状态（无环境、无公式）。"""
    env, disp, inl = [], False, False
    pos = 0
    for m in TOK.finditer(text):
        if m.end() > offs[i]:
            break
        tok = m.group(0)
        if m.group(1) == 'begin':
            if m.group(2) != 'document':
                env.append(m.group(2))
        elif m.group(1) == 'end':
            if m.group(2) == 'document':
                pass
            elif env and env[-1] == m.group(2):
                env.pop()
            elif m.group(2) in env:
                while env and env.pop() != m.group(2):
                    pass
        elif tok == '\\[':
            disp = True
        elif tok == '\\]':
            disp = False
        elif tok == '$$':
            disp = not disp
        elif tok == '$':
            if not disp:
                inl = not inl
        pos = m.end()
    return (not env) and (not disp) and (not inl)


def norm(s):
    import unicodedata
    s = unicodedata.normalize('NFKC', s).lower()
    s = re.sub(r'[^a-z0-9]+', '', s)
    return s


def page_texts():
    out = []
    if not os.path.isdir(PAGES):
        return out
    for fn in sorted(os.listdir(PAGES)):
        if fn.endswith('.txt'):
            t = open(os.path.join(PAGES, fn), encoding='utf-8').read()
            t = re.sub(r'-\s*\n\s*', '', t)   # 去断词连字符
            out.append(norm(t))
    return out


def find_page(ptexts, snippet):
    sn = norm(snippet)[:40]
    if len(sn) < 12:
        return None
    for i, t in enumerate(ptexts):
        if sn in t:
            return i + 1
    return None


def strip_latex(s):
    s = re.sub(r'\\label\{[^}]*\}', ' ', s)
    s = re.sub(r'\\ref\{[^}]*\}', ' ', s)
    s = re.sub(r'\\eqref\{[^}]*\}', ' ', s)
    s = re.sub(r'\\cite(\[[^\]]*\])?\{[^}]*\}', ' ', s)
    s = re.sub(r'\$[^$]*\$', ' ', s)
    s = re.sub(r'\\[A-Za-z]+\*?(\[[^\]]*\])?', ' ', s)
    s = re.sub(r'[${}\\]', ' ', s)
    return re.sub(r'\s+', ' ', s)


def main():
    text = open(SRC, encoding='utf-8').read()
    lines = text.split('\n')
    offs, o = [], 0
    for l in lines:
        offs.append(o)
        o += len(l) + 1
    masked = mask_excise(text)

    # 校验边界：切点行首处于干净状态，且上一行为空行
    bad = []
    for c in CUTS[1:]:
        if lines[c - 2].strip() != '':
            bad.append((c, 'prev-not-blank', lines[c - 2][:50]))
        if not state_ok(masked, offs, c - 1):
            bad.append((c, 'not-clean', ''))
    if not state_ok(masked, offs, END - 1):
        bad.append((END, 'end-not-clean', ''))
    if bad:
        print('边界不合法：', bad)
        sys.exit(1)

    ptexts = page_texts()
    print('页文本 %d 页' % len(ptexts))

    # 组装块
    spans = []
    for k in range(len(CUTS) - 1):
        spans.append((CUTS[k], CUTS[k + 1] - 1))
    spans.append((CUTS[-1], END - 1))
    # 剔除 refs 区间，生成两块之间的“空隙”说明
    os.makedirs(OUTDIR, exist_ok=True)
    os.makedirs(WORK, exist_ok=True)

    # refs.tex
    a, b = REFS_RANGE
    with open(os.path.join(ROOT, '源码', 'refs.tex'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines[a - 1:b]) + '\n')
    print('refs.tex  %d-%d  %d 行' % (a, b, b - a + 1))

    meta = []
    n = 0
    for (s, e) in spans:
        if s == a:      # refs 区间不单独成块
            continue
        n += 1
        cid = 'c%02d' % n
        body = lines[s - 1:e]
        with open(os.path.join(OUTDIR, cid + '.tex'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('\n'.join(body) + '\n')
        # 找页：用第一段散文
        first = ''
        for l in body:
            sl = strip_latex(l).strip()
            if len(sl) > 25 and re.search(r'[A-Za-z]{3}', sl):
                first = l
                break
        pg = find_page(ptexts, strip_latex(first))
        # 末尾页 = 下一块起始页 - 1（无则最后一页）
        meta.append({'id': cid, 'from': s, 'to': e, 'lines': len(body),
                     'chars': sum(len(x) + 1 for x in body),
                     'src': '源码/源文/%s.tex' % cid,
                     'out': '源码/chunks/%s.tex' % cid,
                     'page_from': pg, 'first': first[:100],
                     'title': None, 'desc': None, 'pages': None})
        print('%s 行 %4d-%4d  %3d 行 %6d 字符  起页 %s | %s' %
              (cid, s, e, len(body), meta[-1]['chars'], pg, strip_latex(first)[:50]))
    # 页范围
    for i, m in enumerate(meta):
        nxt = meta[i + 1]['page_from'] if i + 1 < len(meta) else 71
        if m.get('page_from') and nxt:
            m['page_to'] = max(m['page_from'], nxt - 1)
        else:
            m['page_to'] = None
        m['pages'] = ('p%03d–p%03d' % (m['page_from'], m['page_to'])) if m.get('page_from') and m.get('page_to') else ''
    with open(os.path.join(WORK, 'chunks.json'), 'w', encoding='utf-8') as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    print('共 %d 块，总字符 %d' % (len(meta), sum(m['chars'] for m in meta)))
    print('总行数 %d' % sum(m['lines'] for m in meta))


if __name__ == '__main__':
    main()

# -*- coding: utf-8 -*-
"""逐块比对：数学片段多重集、环境序列、label/ref/cite 序列是否与源文一致。
用法：
  python tools_mathcheck.py            # 检查全部块
  python tools_mathcheck.py c03 c07    # 只查指定块
退出码 0 = 全部一致。
"""
import collections, json, os, re, sys, io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ROOT = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(ROOT, '工程文件', 'work')

DMATH = {'equation', 'equation*', 'align', 'align*', 'alignat', 'alignat*',
         'flalign', 'flalign*', 'gather', 'gather*', 'multline', 'multline*',
         'eqnarray', 'eqnarray*', 'displaymath', 'math'}
NONMATH_KEEP = ('theorem', 'theorem*', 'proposition', 'lemma', 'corollary', 'definition',
                'remark', 'example', 'conjecture', 'proof', 'enumerate', 'itemize',
                'thebibliography', 'de prop', 'deprop', 'introtheorem', 'introconjecture',
                'center', 'quote', 'abstract')


def strip_comments(text):
    out = []
    for line in text.split('\n'):
        i = 0
        cut = None
        while i < len(line):
            if line[i] == '\\':
                i += 2
                continue
            if line[i] == '%':
                cut = i
                break
            i += 1
        out.append(line if cut is None else line[:cut])
    return '\n'.join(out)


def take_braced(s, i):
    """s[i]=='{'; 返回匹配的 '}' 之后的位置。"""
    d = 0
    while i < len(s):
        c = s[i]
        if c == '\\':
            i += 2
            continue
        if c == '{':
            d += 1
        elif c == '}':
            d -= 1
            if d == 0:
                return i + 1
        i += 1
    return len(s)


def kill_text(s):
    """把 \\text{...}/\\mbox{...} 的内容替换为空（人话可译）。"""
    out = []
    i = 0
    while i < len(s):
        m = re.compile(r'\\(text|mbox|textrm|textit)\s*\{').match(s, i)
        if m:
            j = take_braced(s, m.end() - 1)
            out.append(m.group(0) + '}')
            i = j
        else:
            out.append(s[i])
            i += 1
    return ''.join(out)


def extract(text):
    """返回 dict：display 列表、inline 列表、env 序列、labels/refs/cites。"""
    t = strip_comments(text)
    disp, inline, envs = [], [], []
    labels = re.findall(r'\\label\{([^}]*)\}', t)
    refs = re.findall(r'\\(?:eq)?ref\{([^}]*)\}', t)
    pagerefs = re.findall(r'\\pageref\{([^}]*)\}', t)
    cites = []
    for m in re.finditer(r'\\cite\[[^\]]*\]\{([^}]*)\}|\\cite\{([^}]*)\}', t):
        cites.extend(x.strip() for x in (m.group(1) or m.group(2)).split(','))
    i = 0
    buf = []
    n = len(t)
    while i < n:
        c = t[i]
        if c == '\\':
            m = re.compile(r'\\(begin|end)\{([A-Za-z*]+)\}').match(t, i)
            if m:
                kind, name = m.group(1), m.group(2)
                if name in DMATH:
                    if kind == 'begin':
                        # 找配对的 end（允许嵌套同名？不允许）
                        depth = 0
                        j = i
                        endpos = None
                        for mm in re.finditer(r'\\(begin|end)\{' + re.escape(name) + r'\}', t[i:]):
                            depth += 1 if mm.group(1) == 'begin' else -1
                            if depth == 0:
                                endpos = i + mm.start()
                                break
                        body = t[m.end():endpos] if endpos else t[m.end():]
                        disp.append((name, body))
                        i = (endpos + len('\\end{' + name + '}')) if endpos else n
                        continue
                else:
                    envs.append(name)
                i = m.end()
                continue
            m2 = re.compile(r'\\\[|\\\]').match(t, i)
            if m2:
                if m2.group(0) == '\\[':
                    j = t.find('\\]', m2.end())
                    if j < 0:
                        j = n
                    disp.append(('\\[', t[m2.end():j]))
                    i = j + 2
                    continue
                i += 2
                continue
            if t.startswith('$$', i):
                j = t.find('$$', i + 2)
                if j < 0:
                    j = n
                disp.append(('$$', t[i + 2:j]))
                i = j + 2
                continue
            i += 2
            continue
        if c == '$':
            j = i + 1
            while j < n:
                if t[j] == '\\':
                    j += 2
                    continue
                if t[j] == '$':
                    break
                j += 1
            inline.append(t[i + 1:j])
            i = j + 1
            continue
        i += 1
    return {'disp': disp, 'inline': inline, 'envs': envs, 'labels': labels,
            'refs': refs, 'pagerefs': pagerefs, 'cites': cites}


def norm_math(s):
    s = strip_comments(s)
    s = kill_text(s)
    s = re.sub(r'\\label\{[^}]*\}', '', s)
    # 允许排版性断行与对齐（用户规则第 4 条：拆长公式解决 Overfull），
    # 只忽略换行/对齐记号与 gathered/aligned 包装，不改动任何数学符号。
    s = re.sub(r'\\(begin|end)\{(gathered|aligned|split|alignedat)\*?\}', '', s)
    s = s.replace('\\\\', '').replace('&', '')
    s = re.sub(r'\s+', '', s)
    return s


def excise_bodies(text):
    out = []
    i = 0
    while True:
        j = text.find('\\excise{', i)
        if j < 0:
            break
        k = take_braced(text, j + len('\\excise'))
        out.append(text[j + len('\\excise{'):k - 1])
        i = k
    return out


def check(cid):
    src_p = os.path.join(ROOT, '源码', '源文', cid + '.tex')
    tr_p = os.path.join(ROOT, '源码', 'chunks', cid + '.tex')
    if not os.path.exists(tr_p):
        return ['%s: 译文缺失 %s' % (cid, tr_p)]
    a = open(src_p, encoding='utf-8').read()
    b = open(tr_p, encoding='utf-8').read()
    ea, eb = excise_bodies(a), excise_bodies(b)
    probs = []
    if len(ea) != len(eb):
        probs.append('%s: \\excise 块数 %d != %d' % (cid, len(ea), len(eb)))
    for k, (x, y) in enumerate(zip(ea, eb)):
        if re.sub(r'\s+', '', x) != re.sub(r'\s+', '', y):
            probs.append('%s: 第 %d 个 \\excise 内容被改动' % (cid, k + 1))
    A, B = extract(a), extract(b)
    ca = collections.Counter(norm_math(x[1]) for x in A['disp'])
    cb = collections.Counter(norm_math(x[1]) for x in B['disp'])
    miss = ca - cb
    extra = cb - ca
    for k, v in list(miss.items())[:4]:
        probs.append('%s: 显示公式缺失 x%d: %s' % (cid, v, k[:120]))
    for k, v in list(extra.items())[:4]:
        probs.append('%s: 显示公式多出 x%d: %s' % (cid, v, k[:120]))
    ia = collections.Counter(norm_math(x) for x in A['inline'])
    ib = collections.Counter(norm_math(x) for x in B['inline'])
    for k, v in list((ia - ib).items())[:4]:
        probs.append('%s: 行内公式缺失 x%d: %s' % (cid, v, k[:120]))
    for k, v in list((ib - ia).items())[:4]:
        probs.append('%s: 行内公式多出 x%d: %s' % (cid, v, k[:120]))
    if A['envs'] != B['envs']:
        import difflib
        d = list(difflib.unified_diff(A['envs'], B['envs'], lineterm='', n=1))[:14]
        probs.append('%s: 环境序列不一致:\n   ' % cid + '\n   '.join(d))
    if A['labels'] != B['labels']:
        probs.append('%s: label 序列不一致 (源 %d / 译 %d)' % (cid, len(A['labels']), len(B['labels'])))
    for key, name in (('refs', 'ref/eqref'), ('pagerefs', 'pageref'), ('cites', 'cite')):
        if A[key] != B[key]:
            probs.append('%s: %s 序列不一致' % (cid, name))
    return probs


def main():
    args = [x for x in sys.argv[1:] if not x.startswith('-')]
    meta = json.load(open(os.path.join(WORK, 'chunks.json'), encoding='utf-8'))
    ids = args or [m['id'] for m in meta]
    bad = 0
    for cid in ids:
        p = check(cid)
        if p:
            bad += 1
            print('✗ ' + cid)
            for x in p:
                print('   ' + x)
        else:
            print('✓ ' + cid)
    print('一致 %d / %d' % (len(ids) - bad, len(ids)))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()

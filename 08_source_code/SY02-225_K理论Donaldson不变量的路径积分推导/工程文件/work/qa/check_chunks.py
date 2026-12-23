# -*- coding: utf-8 -*-
"""SY02-225 块级结构对账（Lead 用，只读 chunks/excerpts，不改译文）。
检查：行数、控制序列多重集与次序、数学片段多重集、CJK 字数、英文残留粗筛。
用法: python check_chunks.py [ch01 ...]
"""
import re, sys, json, os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
EX = os.path.join(ROOT, '工程文件', 'work', 'excerpts')
TR = os.path.join(ROOT, '源码', 'chunks')

CS = re.compile(r'\\(?:[A-Za-z@]+\*?|.)', re.S)
CJK = re.compile(r'[\u3400-\u4dbf\u4e00-\u9fff]')


def read(p):
    with open(p, 'r', encoding='utf-8', newline='') as f:
        return f.read().replace('\r\n', '\n').replace('\r', '\n')


def math_segments(s):
    """抽取 $...$ 与 $$...$$、\\(...\\)、\\[...\\] 的行内/陈列公式（不解析环境）。"""
    out = []
    i = 0
    n = len(s)
    while i < n:
        c = s[i]
        if c == '\\':
            # escaped char / control word: skip command name only
            m = re.match(r'\\(?:[A-Za-z@]+\*?|.)', s[i:], re.S)
            if m:
                tok = m.group(0)
                if tok == '\\(':
                    j = s.find('\\)', i + 2)
                    if j > 0:
                        out.append(s[i:j + 2]); i = j + 2; continue
                if tok == '\\$':
                    i += 2; continue
                i += len(tok); continue
            i += 1
        elif c == '$':
            if s.startswith('$$', i):
                j = s.find('$$', i + 2)
                if j > 0:
                    out.append(s[i:j + 2]); i = j + 2; continue
            j = i + 1
            while j < n:
                if s[j] == '\\':
                    j += 2; continue
                if s[j] == '$':
                    break
                j += 1
            if j < n:
                out.append(s[i:j + 1]); i = j + 1; continue
            i += 1
        else:
            i += 1
    return out


def check(cid):
    ex = read(os.path.join(EX, cid + '.tex'))
    trp = os.path.join(TR, cid + '.tex')
    if not os.path.exists(trp):
        return {'id': cid, 'missing': True}
    tr = read(trp)
    r = {'id': cid}
    r['ex_lines'] = ex.count('\n') + 1
    r['tr_lines'] = tr.count('\n') + 1
    r['lines_ok'] = r['ex_lines'] == r['tr_lines']
    r['cjk'] = len(CJK.findall(tr))
    r['ex_cjk'] = len(CJK.findall(ex))
    r['tr_chars'] = len(tr)
    ce, ct = Counter(CS.findall(ex)), Counter(CS.findall(tr))
    r['cs_eq'] = ce == ct
    r['cs_diff'] = {k: [ce[k], ct[k]] for k in set(ce) | set(ct) if ce[k] != ct[k]}
    r['cs_order_ok'] = CS.findall(ex) == CS.findall(tr)
    me, mt = math_segments(ex), math_segments(tr)
    r['math_n_ex'] = len(me); r['math_n_tr'] = len(mt)
    r['math_eq'] = me == mt
    if me != mt:
        cm = Counter(me) - Counter(mt); cmt = Counter(mt) - Counter(me)
        r['math_diff'] = {'lost': [(k[:80], v) for k, v in list(cm.items())[:5]],
                          'added': [(k[:80], v) for k, v in list(cmt.items())[:5]]}
    # 英文残留粗筛：去掉所有数学片段、控制序列、label/ref/cite 参数后，连续 3+ 个英文单词
    plain = re.sub(r'\$[^$]*\$', ' ', tr)
    plain = re.sub(r'\\begin\{[^}]*\}|\\end\{[^}]*\}', ' ', plain)
    plain = re.sub(r'\\(?:label|ref|eqref|cite|includegraphics|bibitem|url)(?:\[[^\]]*\])?\{[^}]*\}', ' ', plain)
    plain = re.sub(r'\\[A-Za-z@]+\*?', ' ', plain)
    plain = re.sub(r'\\(?:.|$)', ' ', plain)
    # 去掉环境体中的数学？粗筛只在纯英文单词行给提示
    words = re.findall(r'[A-Za-z][A-Za-z\'-]{2,}', plain)
    r['eng_words_after_strip'] = len(words)
    r['eng_sample'] = words[:20]
    return r


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    ids = sys.argv[1:] or ['ch%02d' % i for i in range(1, 50)]
    rows = [check(i) for i in ids]
    for r in rows:
        if r.get('missing'):
            print(r['id'], 'MISSING'); continue
        flags = []
        if not r['lines_ok']: flags.append('LINES %d/%d' % (r['tr_lines'], r['ex_lines']))
        if not r['cs_eq']: flags.append('CS_DIFF %s' % r['cs_diff'])
        if not r['cs_order_ok'] and r['cs_eq']: flags.append('CS_ORDER')
        if not r['math_eq']: flags.append('MATH_DIFF ex%d/tr%d %s' % (r['math_n_ex'], r['math_n_tr'], r.get('math_diff')))
        print('%s lines=%d/%d cjk=%d chars=%d cs=%d math=%d/%d eng=%d %s %s' % (
            r['id'], r['tr_lines'], r['ex_lines'], r['cjk'], r['tr_chars'], sum(Counter(CS.findall(read(os.path.join(TR, r['id'] + '.tex')))).values()),
            r['math_n_tr'], r['math_n_ex'], r['eng_words_after_strip'], '; '.join(flags) if flags else 'OK',
            (' | ' + ' '.join(r['eng_sample'][:12])) if flags or r['eng_words_after_strip'] > 0 else ''))
    tot = sum(r.get('cjk', 0) for r in rows)
    print('TOTAL cjk=%d' % tot)

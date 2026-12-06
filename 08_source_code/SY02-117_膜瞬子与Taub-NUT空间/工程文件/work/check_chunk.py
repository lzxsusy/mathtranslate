# -*- coding: utf-8 -*-
"""逐块自查：原文切片 vs 译文切片。
用法： python check_chunk.py ch03     （或 all）
检查项：行数比、环境配对与计数、label 序列、ref/eqref/cite 多重集、
        数学片段多重集（剥 \\text{} 内容后）、\\text{}/\\mbox{} 计数、
        \\def 与 \\includegraphics 逐字保留、译注条数、残留英文、禁用词、半角标点。
"""
import os, re, sys, collections, io

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRCD = os.path.join(ROOT, '工程文件', 'work', 'src_chunks')
DSTD = os.path.join(ROOT, '源码', 'chunks')

MATH_ENVS = ('equation', 'equation*', 'align', 'align*', 'gather', 'multline',
             'eqnarray', 'displaymath', 'cases', 'pmatrix', 'matrix', 'array', 'split')


def read(p):
    return io.open(p, encoding='utf-8').read()


def strip_comments(s):
    return re.sub(r'(?<!\\)%.*', '', s)


def math_spans(s):
    """抽出所有数学片段（行内、$$、\\[ \\]、数学环境体），返回 normalized 列表。"""
    out = []
    # 数学环境体
    for env in MATH_ENVS:
        for m in re.finditer(r'\\begin\{' + re.escape(env) + r'\}(.*?)\\end\{' + re.escape(env) + r'\}', s, re.S):
            out.append(('env:' + env, m.group(1)))
    # 先挖掉环境，避免重复计入
    s2 = s
    for env in MATH_ENVS:
        s2 = re.sub(r'\\begin\{' + re.escape(env) + r'\}.*?\\end\{' + re.escape(env) + r'\}', ' ', s2, flags=re.S)
    for m in re.finditer(r'(?<!\\)\$\$(.+?)(?<!\\)\$\$', s2, re.S):
        out.append(('$$', m.group(1)))
    s2 = re.sub(r'(?<!\\)\$\$(.+?)(?<!\\)\$\$', ' ', s2, flags=re.S)
    for m in re.finditer(r'\\\[(.+?)\\\]', s2, re.S):
        out.append(('\\[', m.group(1)))
    s2 = re.sub(r'\\\[(.+?)\\\]', ' ', s2, flags=re.S)
    for m in re.finditer(r'(?<![\\$])\$(.+?)(?<![\\])\$', s2, re.S):
        out.append(('$', m.group(1)))
    return out


def norm_math(t):
    t = re.sub(r'\\label\{[^}]*\}', '', t)
    t = re.sub(r'\\text\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}', r'\\text{@}', t)
    t = re.sub(r'\\mbox\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}', r'\\mbox{@}', t)
    t = re.sub(r'\\emph\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}', r'\\emph{@}', t)
    t = re.sub(r'\s+', '', t)
    return t


def seq(pattern, s):
    return re.findall(pattern, s)


def cnt(pattern, s):
    return collections.Counter(re.findall(pattern, s))


def check(cid):
    a = read(os.path.join(SRCD, cid + '.tex'))
    b = read(os.path.join(DSTD, cid + '.tex'))
    a, b = strip_comments(a), strip_comments(b)
    errs, warns, notes = [], [], []

    # 1 行数
    la, lb = a.count('\n') + 1, b.count('\n') + 1
    if not (0.35 * la <= lb <= 2.4 * la):
        errs.append('行数异常：原文 %d 行，译文 %d 行' % (la, lb))
    notes.append('行数 %d → %d' % (la, lb))

    # 2 环境
    ea = cnt(r'\\begin\{([a-zA-Z*]+)\}', a)
    eb = cnt(r'\\begin\{([a-zA-Z*]+)\}', b)
    if dict(ea) != dict(eb):
        for k in set(list(ea) + list(eb)):
            if ea.get(k, 0) != eb.get(k, 0):
                errs.append('环境 \\begin{%s} 数：原文 %d，译文 %d' % (k, ea.get(k, 0), eb.get(k, 0)))
    for k in set(list(ea) + list(eb)):
        n1 = len(re.findall(r'\\begin\{' + re.escape(k) + r'\}', b))
        n2 = len(re.findall(r'\\end\{' + re.escape(k) + r'\}', b))
        if n1 != n2:
            errs.append('环境 %s 未配对：%d begin / %d end' % (k, n1, n2))

    # 3 label 序列
    la_, lb_ = seq(r'\\label\{([^}]*)\}', a), seq(r'\\label\{([^}]*)\}', b)
    if la_ != lb_:
        miss = [x for x in la_ if x not in lb_]
        extra = [x for x in lb_ if x not in la_]
        errs.append('label 序列不一致（缺 %s；多 %s；顺序%s）' % (
            miss[:6], extra[:6], '一致' if sorted(la_) == sorted(lb_) else '也不一致'))

    # 4 ref/cite 多重集
    for pat, name in ((r'\\(?:eq)?ref\{([^}]*)\}', 'ref/eqref'),
                      (r'\\pageref\{([^}]*)\}', 'pageref'),
                      (r'\\cite\{([^}]*)\}', 'cite')):
        ca, cb = cnt(pat, a), cnt(pat, b)
        if ca != cb:
            errs.append('%s 多重集不一致：仅原文 %s；仅译文 %s' % (
                name, {k: v for k, v in ca.items() if cb.get(k, 0) != v},
                {k: v for k, v in cb.items() if ca.get(k, 0) != v}))

    # 5 数学片段多重集
    ma = collections.Counter((k, norm_math(v)) for k, v in math_spans(a))
    mb = collections.Counter((k, norm_math(v)) for k, v in math_spans(b))
    if ma != mb:
        only_a = [k[1][:70] for k in (ma - mb)][:5]
        only_b = [k[1][:70] for k in (mb - ma)][:5]
        errs.append('数学片段多重集不一致：原文独有 %d 处 %s；译文独有 %d 处 %s' % (
            sum((ma - mb).values()), only_a, sum((mb - ma).values()), only_b))
    notes.append('数学片段 %d 处' % sum(ma.values()))

    # 6 \text/\mbox/\emph 计数
    for mac in ('text', 'mbox', 'emph'):
        ca = len(re.findall(r'\\' + mac + r'\{', a))
        cb = len(re.findall(r'\\' + mac + r'\{', b))
        if ca != cb:
            errs.append('\\%s{} 数：原文 %d，译文 %d' % (mac, ca, cb))

    # 7 \def 与 \includegraphics 逐字保留
    for m in re.findall(r'\\def\\[a-zA-Z]+\{[^\n]*', a):
        if m.strip() not in b:
            errs.append('\\def 未逐字保留：%s' % m[:60])
    ga = re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{[^}]*\}', a)
    gb = re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{[^}]*\}', b)
    if ga != gb:
        errs.append('\\includegraphics 不一致：原文 %s；译文 %s' % (ga, gb))

    # 8 译注
    nz = len(re.findall(r'\\zhnote\{', b))
    bad = [x[:40] for x in re.findall(r'\\zhnote\{(.*?)\}\s*$', b, re.M)
           if not re.search(r'\[来源：|\[译者按', x)]
    notes.append('译注 %d 条' % nz)
    if cid != 'refs':
        if nz < 2:
            errs.append('译注少于 2 条（实为 %d 条）' % nz)
        elif nz > 3:
            warns.append('译注 %d 条，超过 3 条（纪律要求 2–3 条）' % nz)

    # 9 禁用词
    for w in ('TODO', 'FIXME', '待补', '待核', 'XXX', '???', '⟨'):
        if w in b:
            errs.append('残留标记：%s' % w)

    # 10 汉字数
    han = len(re.findall(r'[\u4e00-\u9fff]', b))
    notes.append('汉字 %d' % han)
    if cid != 'refs' and han < 400:
        errs.append('汉字数偏低：%d（可能漏译）' % han)

    # 11 残留英文（剥数学后）
    s = b
    for env in MATH_ENVS:
        s = re.sub(r'\\begin\{' + re.escape(env) + r'\}.*?\\end\{' + re.escape(env) + r'\}', ' ', s, flags=re.S)
    s = re.sub(r'(?<!\\)\$\$.*?(?<!\\)\$\$', ' ', s, flags=re.S)
    s = re.sub(r'\\\[.*?\\\]', ' ', s, flags=re.S)
    s = re.sub(r'(?<![\\$])\$[^$]*\$', ' ', s)
    s = re.sub(r'\\(?:label|ref|eqref|cite|includegraphics|begin|end|def)\{[^}]*\}', ' ', s)
    s = re.sub(r'\\[a-zA-Z]+', ' ', s)
    s = re.sub(r'\{|\}|\[|\]', ' ', s)
    runs = re.findall(r'(?:\b[A-Za-z][A-Za-z\'\-]{0,}\b[ ,]+){5,}', s)
    if runs:
        warns.append('疑似残留英文 %d 段，例：%s' % (len(runs), [r[:50] for r in runs[:3]]))

    # 12 汉字间半角标点
    badp = re.findall(r'[\u4e00-\u9fff][,;:!?][\u4e00-\u9fff]', b)
    if badp:
        errs.append('汉字间出现半角标点 %d 处：%s' % (len(badp), badp[:5]))

    status = 'PASS' if not errs else 'FAIL'
    print('=' * 70)
    print('[%s] %s  %s' % (status, cid, ' | '.join(notes)))
    for w in warns:
        print('  ! ' + w)
    for e in errs:
        print('  X ' + e)
    return not errs


if __name__ == '__main__':
    ids = sys.argv[1:] or ['all']
    if ids == ['all']:
        ids = [f[:-4] for f in sorted(os.listdir(SRCD)) if f.endswith('.tex')]
    ok = all([check(c) for c in ids])
    print('=' * 70)
    print('全部通过' if ok else '存在未通过项')
    sys.exit(0 if ok else 1)

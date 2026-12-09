# -*- coding: utf-8 -*-
"""把 chunks 里的 % TODO 硬编码式号/节号改成 \\ref/\\eqref。
默认 dry-run，写报告；加 --apply 才改文件。
"""
import re, glob, io, os, sys

PROJ = r'C:\Users\admin\Desktop\GMN系列\01_翻译\GMN3_1006.0146'
CH = os.path.join(PROJ, '源码', 'chunks')
AUX = os.path.join(PROJ, '源码', 'main.aux')

aux = open(AUX, encoding='utf-8', errors='replace').read()
labels = {}
for m in re.finditer(r'\\newlabel\{([^}]+)\}\{\{([^}]*)\}', aux):
    labels.setdefault(m.group(1), m.group(2).strip())

SLOT = re.compile(
    r'第\s*([0-9A-G][0-9A-G.]*)\s*([节章])'
    r'|式\s*\(([0-9A-G][0-9A-G.]*)\)'
    r'|附录\s*([A-G](?:\.[0-9]+)?)'
    r'|图\s*([0-9]+)'
    r'|\(([0-9A-G][0-9A-G.]*)\)'
)
REF = re.compile(r'\\(eqref|ref)\{([^}]+)\}')
LIST = re.compile(r'第\s*([0-9A-G.]+(?:\s*[、，和与]\s*[0-9A-G.]+)+)\s*([节章])$')

# 已核对原文、确认原文即 label 所指编号（译文硬编码号写错了）的情形
ALLOW = {
    ('app:traffic', 'F', 'F.2'),
    ('eq:SU2-formring-1', '4.50', '4.49'),
    ('eq:star-formal-Wilson', '5.24', '5.23'),
    ('eq:quant-mod-eq', '5.34', '5.29'),
    ('eq:SU2-formring-5', '4.54', '4.53'),
}

def parse_comment(rest):
    s = rest[len('% TODO'):]
    s = s.lstrip('，。、 ')
    s = re.sub(r'^(合稿时统一改|合稿时改|合稿改|合稿|统一改)\s*', '', s)
    ms = list(REF.finditer(s))
    tail = s[ms[-1].end():] if ms else s
    return [(m.group(1), m.group(2)) for m in ms], tail

def kind_of(m):
    if m.group(1):
        return ('section', m.group(1), m.group(2))
    if m.group(3):
        return ('eq', m.group(3), '式')
    if m.group(4):
        return ('app', m.group(4), None)
    if m.group(5):
        return ('fig', m.group(5), None)
    return ('eqbare', m.group(6), None)

def build_new_line(line):
    k = line.index('% TODO')
    V, rest = line[:k], line[k:]
    refs, tail = parse_comment(rest)
    if not refs:
        return None, 'noref'
    # 多号码连写：第 6.3、6.4、7.3.1、7.3.2 节
    lm = LIST.search(V)
    if lm and len([x for x in re.split(r'\s*[、，和与]\s*', lm.group(1)) if x]) == len(refs):
        nums = [x for x in re.split(r'\s*[、，和与]\s*', lm.group(1)) if x]
        for num, (cmd, key) in zip(nums, refs):
            if labels.get(key) != num:
                return None, 'num-mismatch:%s!=%s(%s)' % (num, labels.get(key), key)
        rep = '第~' + '、'.join('\\ref{%s}' % k2 for _, k2 in refs) + '~' + lm.group(2)
        return V[:lm.start()] + rep + V[lm.end():] + tail.rstrip(), 'ok-list'
    slots = list(SLOT.finditer(V))
    if len(slots) < len(refs):
        return None, 'too-few-slots(%d slots/%d refs)' % (len(slots), len(refs))
    use = slots[-len(refs):]
    notes = []
    for m, (cmd, key) in zip(use, refs):
        target = labels.get(key)
        if target is None:
            return None, 'undef:' + key
        kind, num, unit = kind_of(m)
        if num != target:
            if (key, num, target) in ALLOW:
                notes.append('fixed-hardcode:%s->%s' % (num, target))
            else:
                return None, 'num-mismatch:%s!=%s(%s)' % (num, target, key)
        if kind in ('section', 'app', 'fig') and cmd != 'ref':
            return None, 'cmd-mismatch:%s/%s' % (kind, cmd)
        if kind in ('eq', 'eqbare') and cmd != 'eqref':
            return None, 'cmd-mismatch:%s/%s' % (kind, cmd)
    out, last = [], 0
    for m, (cmd, key) in zip(use, refs):
        kind, num, unit = kind_of(m)
        seg = V[last:m.start()]
        if kind == 'section':
            rep = '第~\\ref{%s}~%s' % (key, unit)
        elif kind == 'eq':
            rep = '式~\\eqref{%s}' % key
        elif kind == 'app':
            rep = '附录~\\ref{%s}' % key
        elif kind == 'fig':
            rep = '图~\\ref{%s}' % key
        else:
            rep = '\\eqref{%s}' % key
            if seg.endswith(' '):
                seg = seg[:-1] + '~'
        out.append(seg)
        out.append(rep)
        last = m.end()
    out.append(V[last:])
    return ''.join(out) + tail.rstrip(), 'ok' + ((';' + ';'.join(notes)) if notes else '')

HEADER = re.compile(r'^(.*?)(暂写原文编号并加 |一律硬编码原文编号，行尾 |行尾留 )% TODO.*$')

def main():
    apply = '--apply' in sys.argv
    only = None
    if '--only' in sys.argv:
        only = sys.argv[sys.argv.index('--only') + 1]
    report = io.open(os.path.join(PROJ, '工程文件', 'work', 'todo_change_report.txt'), 'a' if only else 'w', encoding='utf-8')
    stats = {'ok': 0, 'manual': 0}
    for f in sorted(glob.glob(os.path.join(CH, 'ch*.tex'))):
        if only and os.path.basename(f) != only:
            continue
        src = open(f, encoding='utf-8').read()
        lines = src.splitlines(keepends=True)
        newlines, changed = [], 0
        for i, raw in enumerate(lines, 1):
            line = raw.rstrip('\n')
            if '% TODO' not in line:
                newlines.append(raw)
                continue
            if line.lstrip().startswith('%'):
                m = HEADER.match(line)
                if m:
                    nl = m.group(1) + '已改用 \\ref/\\eqref。'
                    report.write('%s:%d HEADER\n  OLD: %s\n  NEW: %s\n' % (f, i, line, nl))
                    newlines.append(nl + '\n')
                    changed += 1
                    stats['ok'] += 1
                else:
                    report.write('%s:%d HEADER-NOMATCH: %s\n' % (f, i, line))
                    newlines.append(raw)
                    stats['manual'] += 1
                continue
            if line.count('% TODO') > 1:
                # ch03.tex:30 一段两处，人工给定
                if f.endswith('ch03.tex') and i == 30:
                    nl = line.replace(
                        '例如考虑 Wilson 线算子 (2.10)% TODO 合稿改 \\eqref{eq:Susy-Wilson-Zeta}',
                        '例如考虑 Wilson 线算子~\\eqref{eq:Susy-Wilson-Zeta}')
                    nl = nl.replace(
                        '式 (10.33)% TODO 合稿改 \\eqref{eq:wilson-vev-nf0}',
                        '式~\\eqref{eq:wilson-vev-nf0}')
                    assert '% TODO' not in nl
                    report.write('%s:%d MULTI-FIXED\n  OLD: %s\n  NEW: %s\n' % (f, i, line, nl))
                    newlines.append(nl + '\n')
                    changed += 1
                    stats['ok'] += 1
                else:
                    report.write('%s:%d MULTI-TODO: %s\n' % (f, i, line))
                    newlines.append(raw)
                    stats['manual'] += 1
                continue
            nl, why = build_new_line(line)
            if nl is None:
                report.write('%s:%d FAIL(%s)\n  OLD: %s\n' % (f, i, why, line))
                newlines.append(raw)
                stats['manual'] += 1
            else:
                report.write('%s:%d %s\n  OLD: %s\n  NEW: %s\n' % (f, i, why, line, nl))
                newlines.append(nl + '\n')
                changed += 1
                stats['ok'] += 1
        if apply and changed:
            open(f, 'w', encoding='utf-8').write(''.join(newlines))
    report.close()
    print(stats)

if __name__ == '__main__':
    main()

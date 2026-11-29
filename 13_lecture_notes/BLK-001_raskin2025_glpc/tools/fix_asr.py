"""Apply the hand-checked ASR correction table to a transcript.

usage: python fix_asr.py <raw.json> <fixed.json>

The table is asr/asr_fixes.tsv next to this script's parent directory
(wrong<TAB>right, applied longest-first, case-insensitive, whole-word-ish:
the wrong side may be multi-word).  The raw transcript is never touched, so
the corpus stays auditable -- see asr/asr_fixes.tsv.

Pitfall #6 of the elliott-2021-glkw pipeline: the separator MUST be a real tab.
A literal backslash-t silently makes every row inert, so we assert on it.
"""
import json
import os
import re
import sys

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, '..', 'asr', 'asr_fixes.tsv')


def load_fixes():
    fixes = []
    with open(TABLE, encoding='utf-8') as f:
        for n, line in enumerate(f, 1):
            line = line.rstrip('\n')
            if not line or line.startswith('#'):
                continue
            if '\t' not in line:
                raise SystemExit('row %d of %s has no real TAB: %r' % (n, TABLE, line))
            wrong, right = line.split('\t')[:2]
            fixes.append((wrong, right))
    fixes.sort(key=lambda p: -len(p[0]))
    return fixes


def compile_fixes(fixes):
    out = []
    for wrong, right in fixes:
        pat = re.compile(r'(?<![\w-])' + re.escape(wrong) + r'(?![\w-])', re.IGNORECASE)
        out.append((pat, right))
    return out


def main():
    src, dst = sys.argv[1], sys.argv[2]
    rows = json.load(open(src, encoding='utf-8'))
    fixes = load_fixes()
    compiled = compile_fixes(fixes)
    hits = {w: 0 for w, _ in fixes}
    for r in rows:
        t = r['text']
        for (pat, right), (wrong, _) in zip(compiled, fixes):
            t2, k = pat.subn(right, t)
            if k:
                hits[wrong] += k
            t = t2
        r['text'] = t
    json.dump(rows, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    used = [(w, h) for w, h in hits.items() if h]
    used.sort(key=lambda p: -p[1])
    print('%d rows, %d table entries used, %d substitutions'
          % (len(rows), len(used), sum(h for _, h in used)))
    for w, h in used:
        print('  %3d  %s' % (h, w))


if __name__ == '__main__':
    main()

"""Apply the hand-checked ASR correction table to a transcript.

usage: python fix_asr.py <raw.jsonl> <fixed.json>

The table is paths.FIXES (source/<part>/BLK-006_<part>_fixes.tsv, wrong<TAB>right,
applied longest-first, case-insensitive, whole-word-ish).  The raw transcript is
never touched, so the corpus stays auditable.

Pitfall: the separator MUST be a real tab.  A literal backslash-t silently makes
every row inert, so we assert on it.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

TABLE = paths.FIXES
OVERRIDES = paths.FIXES.replace('_fixes.tsv', '_overrides.json')


def load_fixes():
    fixes = []
    if not os.path.exists(TABLE):
        return fixes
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
    ov = {}
    if os.path.exists(OVERRIDES):
        ov = json.load(open(OVERRIDES, encoding='utf-8'))
    for i, r in enumerate(rows):
        t = r['text']
        for (pat, right), (wrong, _) in zip(compiled, fixes):
            t2, k = pat.subn(right, t)
            if k:
                hits[wrong] += k
            t = t2
        if str(i) in ov:
            t = ov[str(i)]
        r['text'] = t
    json.dump(rows, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    used = [(w, h) for w, h in hits.items() if h]
    used.sort(key=lambda p: -p[1])
    print('%d rows, %d table entries used, %d substitutions'
          % (len(rows), len(used), sum(h for _, h in used)))
    if ov:
        print('%d manual segment overrides applied' % len(ov))
    for w, h in used:
        print('  %3d  %s' % (h, w))


if __name__ == '__main__':
    main()

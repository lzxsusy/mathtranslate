"""Merge the subagents' batch_*.zh.json answers into alignment.jsonl.

usage: python collect_zh.py [--trans DIR] [--align alignment.jsonl]

Every batch present is checked before it is used: same number of rows as the
batch it answers, ids identical, no empty zh.  Batches without an answer are
reported as missing (a partial alignment can be filled in later).
"""
import argparse
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--trans', default=paths.TRANS)
    ap.add_argument('--align', default=paths.ALIGN)
    args = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap_ = args.align if os.path.isabs(args.align) else os.path.join(root, args.align)

    zh = {}
    for bp in sorted(glob.glob(os.path.join(args.trans, 'batch_[0-9][0-9].json'))):
        zp = bp[:-5] + '.zh.json'
        if not os.path.exists(zp):
            continue
        src = json.load(open(bp, encoding='utf-8'))
        got = json.load(open(zp, encoding='utf-8'))
        want = [r['id'] for r in src]
        have = [r['id'] for r in got]
        if want != have:
            raise SystemExit('%s: ids mismatch %s vs %s' % (os.path.basename(zp), want, have))
        for r in got:
            if not str(r.get('zh', '')).strip():
                raise SystemExit('%s: empty zh at id %s' % (os.path.basename(zp), r['id']))
            zh[r['id']] = r['zh'].strip()

    rows = [json.loads(l) for l in open(ap_, encoding='utf-8') if l.strip()]
    miss = [r['id'] for r in rows if r['id'] not in zh and not r.get('zh')]
    for r in rows:
        if r['id'] in zh:
            r['zh'] = zh[r['id']]
    with open(ap_, 'w', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    print('merged %d translations; %d rows; missing ids: %s'
          % (len(zh), len(rows), miss or 'none'))


if __name__ == '__main__':
    main()

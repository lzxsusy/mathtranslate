"""Split raw blocks into eight balanced local translation batches.

Outputs _local/work/translations/group{1..8}_in.jsonl with only id, times and
untouched en_raw. Translators write groupN_out.jsonl; export_corpus.py merges.
"""
import json
import os
import paths

def main():
    blocks = json.load(open(os.path.join(paths.WORK,'work','blocks_raw.json'),encoding='utf-8'))
    target = sum(len(b['en_raw'].split()) for b in blocks) / 8.0
    d = os.path.join(paths.WORK,'work','translations')
    os.makedirs(d, exist_ok=True)
    groups, cur, wc = [], [], 0
    for b in blocks:
        cur.append(b); wc += len(b['en_raw'].split())
        if len(cur) >= 17 and (wc >= target or len(groups) == 7):
            groups.append(cur); cur = []; wc = 0
    if cur:
        groups[-1].extend(cur)
    assert len(groups) == 8
    for i,g in enumerate(groups,1):
        with open(os.path.join(d,'group%d_in.jsonl' % i),'w',encoding='utf-8',newline='\n') as f:
            for b in g:
                f.write(json.dumps({k:b[k] for k in ('id','t_start','t_end','en_raw')},ensure_ascii=False)+'\n')
        print('group%d %s--%s: %d blocks, %d raw words' %
              (i,g[0]['id'],g[-1]['id'],len(g),sum(len(b['en_raw'].split()) for b in g)))

if __name__ == '__main__':
    main()

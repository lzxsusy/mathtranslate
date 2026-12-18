"""Build series-level aggregate corpus and timeline from completed parts.

Outputs:
  source/BLK-008_en_zh.jsonl   all blocks, with global_index and cumulative global times
  source/timeline.jsonl        all theme rows, with part-local t0/t1 and cumulative t0_global/t1_global
  source/BLK-008_zh_全译.md    time-ordered continuous Chinese translation
Only parts with metadata status == 完成 are included; the script never fills in
unfinished lectures.
"""
import json
import os
import sys

import paths


def hms(t):
    t = int(t)
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def main():
    meta = json.load(open(os.path.join(paths.SOURCE, 'metadata.json'), encoding='utf-8'))
    completed = [p for p in meta['parts'] if p.get('status') == '完成']
    offset = 0
    agg = []
    tl_agg = []
    md = ['# BLK-008 · BPS geometry（Les Houches 2024）· 中文全译稿（按讲、按时间）\n',
          '> B 级：由校订后的分块中译连续排列；[t=hh:mm:ss] 为该讲录像内部时间。原始 ASR、校订英文与中译分层见 source/pXX/ 与 BLK-008_en_zh.jsonl。\n']
    for p in completed:
        key = p['part']
        rows = [json.loads(l) for l in open(os.path.join(paths.SOURCE, key, 'BLK-008_%s_en_zh.jsonl' % key), encoding='utf-8') if l.strip()]
        md.append('\n## 第 %d 讲 · %s（%s，%d s，cid %s）\n' % (p['index'], p['title_zh'], p['title_en'], p['seconds'], p['cid']))
        for r in rows:
            rr = dict(r)
            rr['global_index'] = len(agg) + 1
            rr['global_t_start'] = round(offset + r['t_start'], 2)
            rr['global_t_end'] = round(offset + r['t_end'], 2)
            agg.append(rr)
            md.append('\n**[%s–%s] %s**（%s）\n\n%s\n' % (hms(r['t_start']), hms(r['t_end']), r['id'], r.get('section') or '旁支', r['zh']))
        tlfile = os.path.join(paths.SOURCE, key, 'BLK-008_%s_timeline.jsonl' % key)
        for t in [json.loads(l) for l in open(tlfile, encoding='utf-8') if l.strip()]:
            tt = dict(t)
            tt['seq_local'] = t['seq']
            tt['seq'] = len(tl_agg) + 1
            tt['t0_global'] = offset + t['t0']
            tt['t1_global'] = offset + t['t1']
            tt['global_t0_str'] = hms(tt['t0_global'])
            tt['global_t1_str'] = hms(tt['t1_global'])
            tl_agg.append(tt)
        offset += p['seconds']
    with open(os.path.join(paths.SOURCE, 'BLK-008_en_zh.jsonl'), 'w', encoding='utf-8') as f:
        for r in agg:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    with open(os.path.join(paths.SOURCE, 'timeline.jsonl'), 'w', encoding='utf-8') as f:
        for t in tl_agg:
            f.write(json.dumps(t, ensure_ascii=False) + '\n')
    with open(os.path.join(paths.SOURCE, 'BLK-008_zh_全译.md'), 'w', encoding='utf-8') as f:
        f.write(''.join(md))
    print('aggregated completed parts', [p['part'] for p in completed])
    print('rows', len(agg), 'timeline rows', len(tl_agg), 'time offset sum', offset, 's')
    if len(completed) == 4:
        assert offset == 23004
        assert tl_agg[0]['t0_global'] == 0 and tl_agg[-1]['t1_global'] == 23004
        for a, b in zip(tl_agg, tl_agg[1:]):
            assert a['t1_global'] == b['t0_global']


if __name__ == '__main__':
    main()

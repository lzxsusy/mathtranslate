"""Assemble the full English--Chinese corpus for BLK-017 p01.

Inputs (local working data; media and raw ASR never copied into source/):
  _local/work/blocks_raw.json           unchanged ASR text + times
  _local/work/translations/group?_out.jsonl   per-block lightly edited en + zh
  source/timeline.jsonl                 15 themes covering the video
Outputs:
  source/BLK-017_en_zh.jsonl  source/BLK-017_en_zh.md
  source/BLK-017_zh.md        source/verification.json
"""
import json
import os
import re
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import paths

TRANS = os.path.join(paths.WORK, 'work', 'translations')
TIER = ('ASR large-v3 raw + minimal context-checked English + block-aligned '
        'Simplified Chinese translation; B-level, unverified copy')

def hms(t):
    t=int(round(float(t))); h,r=divmod(t,3600); m,s=divmod(r,60)
    return '%02d:%02d:%02d' % (h,m,s)

def load_out():
    got = {}
    for n in range(1, 9):
        p = os.path.join(TRANS, 'group%d_out.jsonl' % n)
        rows = [json.loads(x) for x in open(p, encoding='utf-8') if x.strip()]
        for r in rows:
            assert set(('id','en','zh')) <= set(r), r
            if r['id'] in got:
                raise SystemExit('duplicate id ' + r['id'])
            got[r['id']] = r
    return got

def main():
    blocks = json.load(open(os.path.join(paths.WORK,'work','blocks_raw.json'),encoding='utf-8'))
    themes = [json.loads(x) for x in open(os.path.join(paths.SOURCE,'timeline.jsonl'),encoding='utf-8') if x.strip()]
    trans = load_out()
    ids = [b['id'] for b in blocks]
    if set(ids) != set(trans):
        raise SystemExit('id mismatch: missing %s extra %s' % (sorted(set(ids)-set(trans)), sorted(set(trans)-set(ids))))
    rows = []
    for b in blocks:
        t = trans[b['id']]
        theme = next((x for x in themes if x['t0'] <= b['t_start'] < x['t1']), None)
        if theme is None:
            raise SystemExit('no theme for ' + b['id'])
        en = ' '.join(str(t['en']).split())
        zh = ' '.join(str(t['zh']).split())
        if not en or not zh:
            raise SystemExit('empty translation for ' + b['id'])
        rows.append({'id':b['id'],'t_start':b['t_start'],'t_end':b['t_end'],'frame':b['frame'],
                     'en_raw':b['en_raw'],'en':en,'zh':zh,'asr_segments':b['asr_segments'],
                     'section':theme['title'],'timeline_seq':theme['seq'],'kind':theme['kind'],
                     'cards':[],'confidence':t.get('confidence','medium'),
                     'uncertainty':t.get('uncertainty',''),'source_tier':TIER})
    out = os.path.join(paths.SOURCE, paths.ID + '_en_zh.jsonl')
    with open(out,'w',encoding='utf-8',newline='\n') as f:
        for r in rows:
            f.write(json.dumps(r,ensure_ascii=False)+'\n')
    md = ['# BLK-017 · p01 全量英中对照语料','',
          '> B 级（可用待校）：`en_raw` 为 faster-whisper large-v3 未改原文；`en` 为语境轻校；`zh` 为逐块简体中文全译。',
          '> 时间锚点均指 Bilibili `BV1CpQPByE9d` 第 2 P（cid 37394317621）；原始音轨只留在 `_local/`。','',
          '共 %d 块；时间 %.2f–%.2f s。' % (len(rows),rows[0]['t_start'],rows[-1]['t_end']),'']
    for r in rows:
        md += ['## %s · %s–%s · %s' % (r['id'],hms(r['t_start']),hms(r['t_end']),r['section']),'',
               '**原始 ASR（未校）**：'+r['en_raw'],'',
               '**轻校英文（%s）**：%s' % (r['confidence'],r['en']),'',
               '**中文全译**：'+r['zh'],'']
        if r['uncertainty']:
            md += ['> 校译疑点：'+r['uncertainty'],'']
    with open(os.path.join(paths.SOURCE, paths.ID + '_en_zh.md'),'w',encoding='utf-8',newline='\n') as f:
        f.write('\n'.join(md))
    zh = ['# BLK-017 · p01 中文全译（逐块）','',
          '> B 级机助草稿：依据 large-v3 ASR 逐块轻校后全译，未逐句回听；方括号时间是原视频可回查处。','']
    for r in rows:
        zh += ['**%s—%s**　%s' % (hms(r['t_start']),hms(r['t_end']),r['zh']),'']
    with open(os.path.join(paths.SOURCE, paths.ID + '_zh.md'),'w',encoding='utf-8',newline='\n') as f:
        f.write('\n'.join(zh))
    raw_words = sum(len(r['en_raw'].split()) for r in rows)
    en_words = sum(len(r['en'].split()) for r in rows)
    zh_han = sum(len(re.findall(r'[\u4e00-\u9fff]',r['zh'])) for r in rows)
    stats = {'blocks':len(rows),'asr_segments':sum(r['asr_segments'] for r in rows),
             'raw_words':raw_words,'en_words':en_words,'zh_hanzi':zh_han,
             'first_start':rows[0]['t_start'],'last_end':rows[-1]['t_end'],
             'timeline_themes':len(themes),
             'confidence':{k:sum(r['confidence']==k for r in rows) for k in ('high','medium','low')},
             'blocks_corrected':sum(r['en'] != r['en_raw'] for r in rows)}
    json.dump(stats,open(os.path.join(paths.SOURCE,'verification.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
    print('exported %d blocks; %d raw words; %d checked English words; %d Chinese hanzi; confidence %s' %
          (len(rows),raw_words,en_words,zh_han,stats['confidence']))

if __name__ == '__main__':
    main()

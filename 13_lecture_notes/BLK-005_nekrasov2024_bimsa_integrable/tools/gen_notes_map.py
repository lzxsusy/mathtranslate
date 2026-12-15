"""Generate notes_map.md: lecture outline sections ↔ blocks / time ranges.

usage: python gen_notes_map.py

There is no companion lecture-notes PDF; the outline is our own sectioning of
the transcript (sections.json).  The map is the audit trail from each outline
section to its blocks and timestamps.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass


def ts(t):
    t = int(round(t))
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def main():
    spec = json.load(open(os.path.join(paths.SOURCE, '%s_sections.json' % paths.TAG), encoding='utf-8'))
    rows = [json.loads(l) for l in open(paths.ALIGN, encoding='utf-8') if l.strip()]
    out = ['# %s · %s 主题小节 ↔ 语料块对照' % (paths.TAG, paths.INFO['lecture']), '',
           '本课程为黑板讲座，无官方讲义页，故 `page` 留空；有把握时 `anchor` 指向伴行讲义 ChN（arXiv:2512.23099）的章节/页码，仅表示内容对应；',
           '`section` 指向下面由转写内容切出的主题大纲。时间锚点来自 ASR 段边界。', '',
           '| 节 | 标题 | 时间范围 | 块 | 类型 |', '|---|---|---|---|---|']
    for s in spec['sections']:
        sub = [r for r in rows if r['section'] == s['code']]
        if sub:
            tr = '%s–%s' % (ts(sub[0]['t0']), ts(sub[-1]['t1']))
            bl = '%d–%d（%d 块）' % (sub[0]['id'], sub[-1]['id'], len(sub))
        else:
            tr, bl = '—', '—'
        out.append('| §%s | %s | %s | %s | %s |' % (s['code'], s['title'], tr, bl, s.get('kind', 'lecture')))
    out += ['', '说明：本讲没有未讲的讲义小节可比对；逐段的英文转写见 `%s_corpus_en.md`，'
            '英中对照见 `%s_corpus_en_zh.md`。' % (paths.TAG, paths.TAG), '']
    open(paths.NOTES_MAP, 'w', encoding='utf-8').write('\n'.join(out))
    print('wrote', paths.NOTES_MAP)


if __name__ == '__main__':
    main()

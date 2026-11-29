"""Render notes_map.md: which part of the lecture notes the recording actually covers.

usage: python gen_notes_map.py [--align alignment.jsonl]

The subsection list and numbering come from 源码/sections/*.tex (\\subsection) and
main.aux (\\newlabel, copied to pipeline/labels.json), so the table matches the
notes text verbatim.  Which subsections are "covered" is read off alignment.jsonl,
not hard-coded, so the same script serves every part (and partial runs).
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

SUBS = [
    ('1.1', '第一讲', '层论'),
    ('1.2', '第一讲', '几何类域论，亦称「交换几何 Langlands」'),
    ('1.3', '第一讲', '非交换理论'),
    ('2.1', '第二讲', '尖点性'),
    ('2.2', '第二讲', '系数'),
    ('3.1', '第三讲', '系数（续）'),
    ('3.2', '第三讲', 'Fourier 变换'),
    ('3.3', '第三讲', '几何 Langlands 对应'),
    ('4.1', '第四讲', 'Hecke 函子'),
    ('4.2', '第四讲', 'Hecke 性质'),
    ('4.3', '第四讲', '几何 Langlands 对应'),
    ('5.1', '第五讲', 'Whittaker 系数'),
    ('5.2', '第五讲', '范畴化的几何 Langlands 等价'),
]
KIND_ZH = {'theorem': '定理', 'definition': '定义', 'example': '例', 'remark': '注',
           'construction': '构造', 'corollary': '推论', 'exercise': '练习',
           'motivation': '引子', 'aside': '题外', 'equation': '公式'}


def ts(t):
    t = int(round(t))
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def spans(rows, anchor):
    return [r for r in rows if r['anchor'] == anchor]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--align', default=paths.ALIGN)
    args = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap_ = args.align if os.path.isabs(args.align) else os.path.join(root, args.align)
    rows = [json.loads(l) for l in open(ap_, encoding='utf-8') if l.strip()]
    labels = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                         'labels.json'), encoding='utf-8'))

    info = paths.INFO
    covered = {r['section'] for r in rows}
    secs = [s[0] for s in SUBS if s[0] in covered]
    t0, t1 = ts(rows[0]['t0']), ts(rows[-1]['t1'])
    partial = rows[-1]['t1'] < info['seconds'] - 120

    L = ['# notes_map：讲义《射影曲线上的几何 Langlands》与 Hadamard 2026 %s录像的对应'
         % info['lecture'], '',
         '录像（B 站 `BV1pKwNzrEKK` 分 P %s，%s）对应这组讲义；本次覆盖 %s–%s，'
         '内容落在 %s。' % (info['ratio'], info['duration'], t0, t1,
                          '、'.join('§' + s for s in secs) or '（无）')]
    if partial:
        L.append('这是 90 分钟切分的第一段，余下 %s–%s 次日续做；本表与英中对照只统计本段。'
                 % (t1, ts(info['seconds'])))
    L.append('表中的「讲次」是讲义自身的讲次编号，不是 Hadamard 系列的第几讲；'
             '本讲是系列第 %s 讲，按录像内容覆盖 %s。'
             % (info['ratio'], '、'.join('§' + s for s in secs) or '（无）'))
    L += ['', '页码为讲义原文页码（tex 里 `\\srcpage{N}` 的页码 +1，见 README「页码口径」）。', '',
          '## 逐节总表', '',
          '| 节 | 讲次 | 标题 | 录像情况 |', '| --- | --- | --- | --- |']
    for sub, lec, title in SUBS:
        if sub in covered:
            n = len([r for r in rows if r['section'] == sub])
            st = '本次录像 %d 块' % n
        else:
            st = '未讲'
        L.append('| §%s | %s | %s | %s |' % (sub, lec, title, st))
    L.append('')

    for sub in secs:
        items = [x for x in labels if x['sub'] == sub]

        # 按录像里出现的先后排；讲义编号顺序与讲者顺序不同时以说话顺序为准
        def _t(x):
            h = [r['t0'] for r in rows if r['anchor'] == x['label']]
            return min(h) if h else 1e9

        items = sorted(items, key=_t)
        L += ['## §%s 逐条对应' % sub, '',
              '| 编号 | 锚点 | 类型 | 标题 | 块 | 时间 | 页 |',
              '| --- | --- | --- | --- | --- | --- | --- |']
        for it in items:
            hits = spans(rows, it['label'])
            if not hits:
                L.append('| %s | `%s` | %s | %s | — | — | %s |'
                         % (it['number'], it['label'],
                            KIND_ZH.get(it['kind'], it['kind']),
                            it['title'] or '', it['pdfpage']))
                continue
            ids = [h['id'] for h in hits]
            blk = '%d–%d' % (min(ids), max(ids)) if len(ids) > 1 else str(ids[0])
            L.append('| %s | `%s` | %s | %s | %s | %s–%s | %s |'
                     % (it['number'], it['label'],
                        KIND_ZH.get(it['kind'], it['kind']),
                        (it['title'] or '').replace('|', '\\|')[:28], blk,
                        ts(hits[0]['t0']), ts(hits[-1]['t1']), hits[0]['page']))
        intro = [r['id'] for r in rows if r['anchor'] == 'sec:' + sub]
        if intro:
            L += ['', '节首的引子段落（讲义里没有 `\\label`）挂在 `sec:%s` 上，块：%s。'
                  % (sub, ', '.join(str(i) for i in intro)), '']
        else:
            L.append('')

    aside = [r for r in rows if not r['anchor']]
    L += ['## 钉不上讲义的段（`kind=aside`，共 %d 块）' % len(aside), '',
          '这些段是听众提问、转场、临场发挥，讲义正文里没有对应条目，故 `anchor=null`：', '',
          '| 块 | 时间 | 时长 | 内容 |', '| --- | --- | --- | --- |']
    for r in aside:
        L.append('| %d | %s–%s | %ds | %s |'
                 % (r['id'], ts(r['t0']), ts(r['t1']), round(r['t1'] - r['t0']),
                    r['en'][:46].replace('|', '/') + '…'))
    L.append('')
    open(paths.NOTES_MAP, 'w', encoding='utf-8').write('\n'.join(L))
    print('notes_map.md written: %d subsections covered (%s), %d aside blocks -> %s'
          % (len(secs), ', '.join(secs), len(aside), paths.NOTES_MAP))


if __name__ == '__main__':
    main()

"""Render notes_map.md: which part of the lecture notes the recording actually covers.

usage: python gen_notes_map.py [--align alignment.jsonl]

章节清单与编号取自 源码/sections/*.tex 的 \\subsection 与 main.aux 的 \\newlabel
（pipeline/labels.json），因此表里的编号与讲义正文逐字一致。
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

SUBS = [
    ('1.1', '第一讲', '层论', '未讲'),
    ('1.2', '第一讲', '几何类域论，亦称「交换几何 Langlands」', '未讲'),
    ('1.3', '第一讲', '非交换理论', '未讲'),
    ('2.1', '第二讲', '尖点性', '未讲'),
    ('2.2', '第二讲', '系数', '未讲'),
    ('3.1', '第三讲', '系数（续）', '未讲'),
    ('3.2', '第三讲', 'Fourier 变换', '未讲'),
    ('3.3', '第三讲', '几何 Langlands 对应', '未讲'),
    ('4.1', '第四讲', 'Hecke 函子', '未讲'),
    ('4.2', '第四讲', 'Hecke 性质', '未讲'),
    ('4.3', '第四讲', '几何 Langlands 对应', '部分：仅在 §5.2 中回顾 thm:gl-general'),
    ('5.1', '第五讲', 'Whittaker 系数', '本次录像主体之一'),
    ('5.2', '第五讲', '范畴化的几何 Langlands 等价', '本次录像主体之一'),
]
KIND_ZH = {'theorem': '定理', 'definition': '定义', 'example': '例', 'remark': '注',
           'construction': '构造', 'corollary': '推论', 'exercise': '练习',
           'motivation': '引子', 'aside': '题外', 'equation': '公式'}


def ts(t):
    t = int(round(t))
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def spans(rows, anchor):
    hits = [r for r in rows if r['anchor'] == anchor]
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--align', default=paths.ALIGN)
    args = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap_ = args.align if os.path.isabs(args.align) else os.path.join(root, args.align)
    rows = [json.loads(l) for l in open(ap_, encoding='utf-8') if l.strip()]
    labels = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'labels.json'), encoding='utf-8'))

    L = ['# notes_map：讲义《射影曲线上的几何 Langlands》与 2025-07-11 录像的对应', '',
         '录像（B 站 BV1FrugzBEj2，84:08）是这组讲义的**第五讲**：',
         '开头黑板写「Motto: Rep(Ĝ)_Ran lets us glue all the Whittaker coefficients」，',
         '结尾在 rem:concrete 处致谢组织者，与 `源码/sections/s05-whittaker.tex` 逐条对得上。',
         '§1、§2、§3、§4 不在本录像中（§4.3 的 thm:gl-general 被以「昨天讲过的具体定理」方式回顾），',
         '下表逐节写明。', '',
         '页码为讲义原文页码（BRIEF 表口径：讲 5 = p16–18；tex 里的 `\\srcpage` 标 15/17，见 README）。', '',
         '## 逐节总表', '',
         '| 节 | 讲次 | 标题 | 录像情况 |', '| --- | --- | --- | --- |']
    for sub, lec, title, state in SUBS:
        L.append('| §%s | %s | %s | %s |' % (sub, lec, title, state))
    L.append('')

    for sub in ('5.1', '5.2'):
        items = [x for x in labels if x['sub'] == sub]
        # 按录像里出现的先后排，讲义编号顺序与讲者顺序不同时（5.1.2/5.1.3）以
        # 说话顺序为准，读者顺着读才不会跳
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
                         % (it['number'], it['label'], KIND_ZH.get(it['kind'], it['kind']),
                            it['title'] or '', it['pdfpage']))
                continue
            ids = [h['id'] for h in hits]
            blk = '%d–%d' % (min(ids), max(ids)) if len(ids) > 1 else str(ids[0])
            L.append('| %s | `%s` | %s | %s | %s | %s–%s | %s |'
                     % (it['number'], it['label'], KIND_ZH.get(it['kind'], it['kind']),
                        (it['title'] or '').replace('|', '\\|')[:28], blk,
                        ts(hits[0]['t0']), ts(hits[-1]['t1']), hits[0]['page']))
        L += ['', '节首的引子段落（讲义里没有 `\\label`）挂在 `sec:%s` 上，块：%s。'
              % (sub, ', '.join(str(r['id']) for r in rows if r['anchor'] == 'sec:' + sub) or '—'), '']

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
    print('notes_map.md written: %d subsections, %d aside blocks -> %s' % (len(SUBS), len(aside), paths.NOTES_MAP))


if __name__ == '__main__':
    main()

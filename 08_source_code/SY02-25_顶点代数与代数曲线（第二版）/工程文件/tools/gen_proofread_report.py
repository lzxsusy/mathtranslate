# -*- coding: utf-8 -*-
"""汇总第二轮校对的 10 份 校对-pN.tsv，生成 工程文件/校订记录-第二轮.md。"""
import csv, glob, io, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPORTS = os.path.join(ROOT, 'block-reports')

GROUP_NAME = {
    'p1': '导论与第 1–2 章（intro_a、intro_b、ch01、ch02a）',
    'p2': '第 2–3 章（ch02b、ch03）',
    'p3': '第 4–5 章（ch04、ch05a、ch05b）',
    'p4': '第 6–7 章（ch06a、ch06b、ch07）',
    'p5': '第 8–9 章（ch08a、ch08b、ch09）',
    'p6': '第 10–11 章（ch10a、ch10b、ch11）',
    'p7': '第 12–15 章（ch12、ch13、ch14、ch15a）',
    'p8': '第 15–16 章（ch15b、ch16a、ch16b）',
    'p9': '第 17–18 章（ch17a、ch17b、ch18a、ch18b）',
    'p10': '第 19–20 章与附录（ch19a、ch19b、ch20a、ch20b、appendix）',
}

CAT_ORDER = ['误译', '漏译', '公式', '术语', '中文', '原文如此', '未定']


def clean(s):
    s = s.replace('\t', ' ')
    s = re.sub(r'\s+', ' ', s).strip()
    return s


def trim(s, n=110):
    s = clean(s)
    return s if len(s) <= n else s[:n] + '…'


rows = []
for path in sorted(glob.glob(os.path.join(REPORTS, '校对-p*.tsv'))):
    gid = re.search(r'校对-(p\d+)\.tsv', path).group(1)
    with io.open(path, encoding='utf-8') as fh:
        rd = csv.reader(fh, delimiter='\t')
        header = next(rd)
        for r in rd:
            if not r or not r[0].strip():
                continue
            r = (r + [''] * 7)[:7]
            rows.append({'组': gid, 'pdf': r[0], '块': r[1], '类别': r[2],
                         '原文': r[3], '现译': r[4], '改为': r[5], '判据': r[6]})

total = len(rows)
by_cat = {}
by_group = {}
for r in rows:
    by_cat[r['类别']] = by_cat.get(r['类别'], 0) + 1
    by_group.setdefault(r['组'], []).append(r)

out = []
w = out.append
w('# 校订记录 · 第二轮（2026-11-23）')
w('')
w('第二轮校对以「数学有没有错 / 有没有漏 / 有没有读反」为唯一判据，对全书 34 个块')
w('逐块重读底本页面图与译文，改动量汇总如下。判据一律回底本页面图，文字层不作准。')
w('')
w('- 参与：10 个校对组，每组负责 2–5 个块，只改自己名下的 `源码/chunks/<块>.tex`。')
w('- 记录：每组把发现写进 `工程文件/block-reports/校对-<组>.tsv`（7 列：pdf页/块/类别/原文/现译/改为/判据）。')
w('- 类别口径：**误译**＝读反或读错数学；**漏译**＝原文有、译文无；**公式**＝符号、上下标、箭头方向、');
w('  公式编号错；**术语**＝与 glossary 定名不符；**中文**＝中文语句不通或错字；')
w('  **原文如此**＝底本自身的笔误或排印瑕疵（照排不改，登记 `勘误表.md`）；**未定**＝证据不足，交 Lead 复核。')
w('')
w('## 一、总量')
w('')
w('| 组 | 负责块 | 条数 |')
w('| --- | --- | --- |')
for gid in ['p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7', 'p8', 'p9', 'p10']:
    if gid not in by_group:
        continue
    cnt = len(by_group[gid])
    w('| %s | %s | %d |' % (gid, GROUP_NAME.get(gid, ''), cnt))
w('| **合计** | 34 块 | **%d** |' % total)
w('')
w('按类别：' + '、'.join('%s %d' % (c, by_cat[c]) for c in CAT_ORDER if c in by_cat) + '。')
w('')
w('其中 **原文如此 %d 条**已并入 `勘误表.md` 第三节；**未定 %d 条**的处理见本文第三节。'
  % (by_cat.get('原文如此', 0), by_cat.get('未定', 0)))
w('')
w('## 二、逐条明细')
w('')
for gid in ['p1', 'p2', 'p3', 'p4', 'p5', 'p6', 'p7', 'p8', 'p9', 'p10']:
    if gid not in by_group:
        continue
    w('### %s　%s' % (gid, GROUP_NAME.get(gid, '')))
    w('')
    cur = None
    for r in by_group[gid]:
        if r['块'] != cur:
            cur = r['块']
            w('**%s**' % cur)
            w('')
            w('| PDF 页 | 类别 | 原文要点 | 原译 → 改为 | 判据 |')
            w('| --- | --- | --- | --- | --- |')
        w('| %s | %s | %s | %s | %s |' % (clean(r['pdf']), clean(r['类别']),
                                          trim(r['原文'], 90).replace('|', '\\|'),
                                          (trim(r['现译'], 60) + ' → ' + trim(r['改为'], 60)).replace('|', '\\|'),
                                          trim(r['判据'], 90).replace('|', '\\|')))
    w('')

undecided = [r for r in rows if r['类别'] == '未定']
w('## 三、未定条目的处理')
w('')
if undecided:
    w('| PDF 页 | 块 | 争点 | Lead 结论 |')
    w('| --- | --- | --- | --- |')
    for r in undecided:
        w('| %s | %s | %s | %s |' % (clean(r['pdf']), r['块'], trim(r['判据'] or r['原文'], 120).replace('|', '\\|'),
                                     '见下方说明'))
    w('')
else:
    w('本轮未留未定条目。')
    w('')
w('## 四、复跑')
w('')
w('改动后逐块 `python tools/check_chunk.py <块>`，再 `python tools/build.py` 三遍；')
w('结果记 `工程文件/STATUS.md`。')
w('')
with io.open(os.path.join(ROOT, '校订记录-第二轮.md'), 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(out))
print('写出 校订记录-第二轮.md：%d 条（原文如此 %d，未定 %d）'
      % (total, by_cat.get('原文如此', 0), by_cat.get('未定', 0)))

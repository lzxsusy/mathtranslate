# -*- coding: utf-8 -*-
"""汇总第三轮（通读比对）的 4 份 三校-qN.tsv，生成 工程文件/校订记录-第三轮.md。"""
import csv, glob, io, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REPORTS = os.path.join(ROOT, 'block-reports')

GROUP_NAME = {
    'q1': '导论与第 1–5 章（intro_a、intro_b、ch01、ch02a、ch02b、ch03、ch04、ch05a、ch05b）',
    'q2': '第 6–10 章（ch06a、ch06b、ch07、ch08a、ch08b、ch09、ch10a、ch10b）',
    'q3': '第 11–16 章（ch11、ch12、ch13、ch14、ch15a、ch15b、ch16a、ch16b）',
    'q4': '第 17–20 章与附录（ch17a、ch17b、ch18a、ch18b、ch19a、ch19b、ch20a、ch20b、appendix）',
}

# 早期写成缩写的两条，按内容归类
FIX_CAT = {('q4', '299'): '中文', ('q4', '301'): '数学'}

CAT_ORDER = ['数学', '误译', '漏译', '术语', '中文', '未定']


def clean(s):
    return re.sub(r'\s+', ' ', s.replace('\t', ' ')).strip()


def trim(s, n=110):
    s = clean(s)
    return s if len(s) <= n else s[:n] + '…'


rows = []
for path in sorted(glob.glob(os.path.join(REPORTS, '三校-q*.tsv'))):
    gid = re.search(r'三校-(q\d)\.tsv', path).group(1)
    with io.open(path, encoding='utf-8') as fh:
        rd = csv.reader(fh, delimiter='\t')
        next(rd)
        for r in rd:
            if not r or not r[0].strip():
                continue
            r = (r + [''] * 7)[:7]
            cat = FIX_CAT.get((gid, r[0].strip()), r[2].strip())
            rows.append({'组': gid, '页': r[0], '块': r[1], '类别': cat,
                         '原文': r[3], '现译': r[4], '改为': r[5], '判据': r[6]})

by_cat, by_group = {}, {}
for r in rows:
    by_cat[r['类别']] = by_cat.get(r['类别'], 0) + 1
    by_group.setdefault(r['组'], []).append(r)
blocks = len({r['块'] for r in rows if r['类别'] != '未定'})

out = []
w = out.append
w('# 校订记录 · 第三轮（通读比对，2026-11-23）')
w('')
w('第三轮换读法：不再逐条核对编号与公式，而是把译文当中文文章通读，随时对照英文原文，')
w('只找「我们说的和原书不一样」的地方。全书 34 个块分给 4 个校对组，每组 8–9 块。')
w('')
w('- 判据：**数学**＝数学事实与原书不同；**误译**＝读反读偏；**漏译**＝原文有译文无；')
w('  **术语**＝与 `glossary.tsv` 冻结译名冲突；**中文**＝中文不成句或易读错；')
w('  **未定**＝证据不足，交 Lead 定夺（不擅改正文）。')
w('- 纪律：`勘误表.md` 里已定案的【原文如此】只核对在位，不改、不重登。')
w('')
w('## 一、总量')
w('')
w('| 组 | 负责块 | 条数 |')
w('| --- | --- | --- |')
for gid in ['q1', 'q2', 'q3', 'q4']:
    if gid in by_group:
        w('| %s | %s | %d |' % (gid, GROUP_NAME.get(gid, ''), len(by_group[gid])))
w('| **合计** | 34 块（记录覆盖 %d 块） | **%d** |' % (blocks, len(rows)))
w('')
w('按类别：' + '、'.join('%s %d' % (c, by_cat[c]) for c in CAT_ORDER if c in by_cat) + '。')
w('')
w('其中已实际改动正文 **%d 条**，未定 **%d 条**（处理见第三节）。'
  % (len([r for r in rows if r['类别'] != '未定']), by_cat.get('未定', 0)))
w('')
w('## 二、逐条明细')
w('')
for gid in ['q1', 'q2', 'q3', 'q4']:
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
            w('| 原书页 | 类别 | 原文要点 | 原译 → 改为 | 判据 |')
            w('| --- | --- | --- | --- | --- |')
        pair = trim(r['现译'], 50) + ' → ' + trim(r['改为'], 50) if r['改为'].strip() else trim(r['现译'], 60)
        w('| %s | %s | %s | %s | %s |' % (
            clean(r['页']), r['类别'], trim(r['原文'], 80).replace('|', '\\|'),
            pair.replace('|', '\\|'), trim(r['判据'], 90).replace('|', '\\|')))
    w('')

w('## 三、未定条目的处理')
w('')
und = [r for r in rows if r['类别'] == '未定']
if und:
    w('| 原书页 | 块 | 争点 | Lead 结论 |')
    w('| --- | --- | --- | --- |')
    conclusions = {
        ('211', 'ch12'): '原书 p.211 先写 "Denote them by $P(z)$ and $Q(z)$"，紧接即作 $Q(w)$，全段其余亦为 $Q(w)$。判为底本笔误，**径改**作 $Q(w)$，登记 E145。',
        ('217', 'ch12'): '原书 $W_{\\nu,k}=M_{\\mathfrak g}\\otimes\\pi^{2(k+h^\\vee)}_\\nu$ 多一个因子 2，与本节其余 $(k+h^\\vee)$ 不一致。判为底本笔误，**照排 + 【原文如此】**，登记 E146。',
        ('273', 'ch16a'): '原书 "for any $C\\in V^0$" 指 Proposition 16.2.4 证明中的任意常数向量，照译无误，**不改**。',
        ('275', 'ch16a'): '原书同一符号先作 $\\mathrm{Vir}^\\lambda_\\infty$、后作 $Vir^\\lambda_\\infty$（正体/斜体混用），属底本排印不一致，勘误表已记；**照排，不改**。',
        ('348', 'ch19b'): '两条译注自相矛盾（第二条说「连向量空间都不分裂」，与「任何向量空间短正合列都分裂」冲突）。**Lead 改写**第二条为「没有典范的向量空间分裂」，与第一条一致。',
    }
    for r in und:
        key = (clean(r['页']), r['块'])
        w('| %s | %s | %s | %s |' % (clean(r['页']), r['块'],
                                     trim(r['判据'] or r['原文'], 100).replace('|', '\\|'),
                                     conclusions.get(key, '见 Lead 说明').replace('|', '\\|')))
    w('')
else:
    w('本轮未留未定条目。')
    w('')

w('## 四、复跑')
w('')
w('改动后逐块 `python tools/check_chunk.py <块>`；整书 `python tools/build.py` 三遍；')
w('结果记 `工程文件/STATUS.md`。')
w('')
with io.open(os.path.join(ROOT, '校订记录-第三轮.md'), 'w', encoding='utf-8') as fh:
    fh.write('\n'.join(out))
print('写出 校订记录-第三轮.md：%d 条（未定 %d）' % (len(rows), by_cat.get('未定', 0)))

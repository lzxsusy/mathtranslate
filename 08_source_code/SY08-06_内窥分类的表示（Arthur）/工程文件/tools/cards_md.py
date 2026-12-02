#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 docs/cards.json 渲染成 docs/资料卡.md（人读版）。"""
import json, os, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(ROOT, 'docs', 'cards.json'), encoding='utf-8'))

order = []
groups = collections.OrderedDict()
for c in data:
    g = c['group']
    if g not in groups:
        groups[g] = []
        order.append(g)
    groups[g].append(c)

out = []
out.append('# 资料卡：《表示的内窥分类》\n')
out.append('> 由 `docs/cards.json` 渲染（`python tools/cards_md.py`）。共 %d 张卡，%d 组。\n' % (len(data), len(groups)))
out.append('> 用法：每张卡给出「一句话 → 精确陈述 → 位置 → 作用 → 易错 → 关联」。想深入时按「位置」回原书，按「关联」跳卡。\n')

out.append('\n## 卡片索引\n')
out.append('| 编号 | 组 | 类型 | 标题 | 一句话 |')
out.append('|---|---|---|---|---|')
for c in data:
    out.append('| %s | %s | %s | %s | %s |' % (c['id'], c['group'], c['type'], c['title_zh'], c['one_liner'].replace('|', '\\|')))

for g in order:
    out.append('\n---\n\n## %s\n' % g)
    for c in groups[g]:
        out.append('### %s %s（%s）\n' % (c['id'], c['title_zh'], c['type']))
        out.append('**%s** — *%s*\n' % (c['title_en'], c['one_liner']))
        out.append('**陈述**：%s\n' % c['statement'])
        out.append('**位置**：%s；%s\n' % (c['where'], c['page']))
        out.append('**作用**：%s\n' % c['role'])
        out.append('**易错**：%s\n' % c['pitfalls'])
        out.append('**关联**：%s\n' % '、'.join(c['related']))
        out.append('**来源**：%s\n' % '；'.join(c['sources']))

txt = '\n'.join(out) + '\n'
p = os.path.join(ROOT, 'docs', '资料卡.md')
open(p, 'w', encoding='utf-8', newline='').write(txt)
print('wrote', p, len(txt), 'chars,', len(data), 'cards')

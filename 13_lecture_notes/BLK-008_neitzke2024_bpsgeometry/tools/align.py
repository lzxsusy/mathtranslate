"""Attach section/page/kind/confidence anchors to a translated corpus.

The official preliminary notes (18 pages, 2024-08-16) are a summary, not a
transcript; the video follows them thematically but expands and takes questions.
Anchors below are editorial alignments from the actual block content, at the
level of official section.  `page` is the page WHERE THE SECTION STARTS, not a
claim that the block is on that printed page.  Blocks that cannot be pinned
(opening remarks, after-lecture Q&A, pure digressions) keep section/page = null
and are explicitly labelled aside/qa.

usage: python tools/align.py --part p01 [--dry-run]
Rewrites source/<part>/BLK-008_<part>_en_zh.jsonl and writes
source/<part>/BLK-008_<part>_notes_map.md.
"""
import argparse
import json
import os
import sys

import paths

# Official notes: section -> (start page, title in Chinese)
SECTION_INFO = {
    '1.1': (1, '定义 N=2 场论的数据（例 1.1–1.4）'),
    '1.2': (2, '输出：执行摘要'),
    '1.3': (2, 'Coulomb 分支'),
    '1.4': (4, '电荷格'),
    '1.5': (4, '中心荷'),
    '1.6': (4, 'class S 的例子'),
    '2.1': (5, 'BPS 态：婴儿例子'),
    '2.2': (7, 'N=2 理论中的 BPS 态'),
    '2.3': (8, 'BPS 指数'),
    '3.1': (9, '评注与联系'),
    '3.2': (9, '穿墙'),
    '3.3': (10, '穿墙公式'),
    '4.1': (12, '各种解释'),
    '4.2': (13, '代数'),
    '4.3': (14, '线缺陷的 UV-IR 映射'),
    '4.4': (15, '回到穿墙公式'),
    '4.5': (15, '约化到三维'),
    '4.6': (16, '扭量空间'),
}

# Each row: (first block suffix number, last block suffix number, section|null, kind, confidence, editorial note)
# kind: exposition | example | question | aside | summary | qa | transition
ALIGN = {
    'p01': [
        (1, 3, None, 'aside', 'high', '开场致谢、板书/notes 说明与本次报告范围；非正文'),
        (4, 19, '1.1', 'exposition', 'high', 'N=2 数据的四类来源（纯非阿贝尔、纯阿贝尔、class S、Calabi–Yau 紧化）与 audience 插问'),
        (20, 24, '1.2', 'exposition', 'high', '输出执行摘要：B、Γ、Z、Ω'),
        (25, 68, '1.3', 'exposition', 'high', 'Coulomb 分支、纯 SU(2) 与 Seiberg–Witten 曲线；含多段 audience 问答'),
        (69, 82, '1.4', 'exposition', 'high', '电磁荷格、DSZ 斜配对、flavor 扩张与 Hilbert 空间按电荷分块'),
        (83, 91, '1.5', 'exposition', 'high', '中心荷 Z、超对称代数中心生成元与纯 SU(2) 的周期积分'),
        (92, 108, '1.6', 'exposition', 'high', 'class S：二次微分空间、谱曲线二重覆叠、奇部同调、T*C 重言 1-形式与周期；末尾小结'),
        (109, 115, None, 'qa', 'high', '课后问答：Calabi–Yau 完备性、几何工程是否算四维场论等，未写入官方 notes'),
    ],
    'p02': [
        (1, 3, None, 'aside', 'high', '开场复习上一讲的输入/输出四件套与未兑现的 BPS 指数伏笔；非新正文'),
        (4, 29, '2.1', 'exposition', 'high', '婴儿例子：M 上 L² 微分形式、Laplace 算符、Lie 超代数 S、分次酉表示、短/长表示与形变不变指标 χ'),
        (30, 63, '2.2', 'exposition', 'high', '四维 N=2 ：Hilbert 空间按电荷分块、超代数 S 与小代数、静止系表示、M≥|Z|、BPS/非 BPS 与短/长多重态 V_n、W_n'),
        (64, 110, '2.3', 'exposition', 'high', 'BPS 指数＝第二螺旋度超迹；纯 SU(2) 大 |u| 半经典谱（例 2.1）；class S 的鞍连接 +1、环域 −2 带权计数与谱网络动画（例 2.2，官方 notes 续到 p9 顶部）'),
    ],
    'p03': [
        (1, 5, None, 'aside', 'high', '开场复习前两讲的数据→Coulomb 分支／电荷格／中心荷／BPS 指数，以及前次谱网络计算实验；非新正文'),
        (6, 19, '3.1', 'exposition', 'high', '评注与联系：与 Nekrasov 讲座（证明 vs 图景）、Bridgeland、Gukov／Chern–Simons、Marino 的对照；间隙中复习纯 SU(2) 大 u 谱'),
        (20, 42, '3.2', 'exposition', 'high', '穿墙：形变不变论证在墙上失效；多粒子连续谱使单粒子空间在墙上不良定义；Marginal stability wall、纯 SU(2) 单墙（例 3.1）、Denef–Moore／BPS 黑洞背景'),
        (43, 92, '3.3', 'exposition', 'high', 'Kontsevich–Soibelman 穿墙公式：A_u、K_γ、(3.1)(3.2)；⟨γ₁,γ₂⟩=1 的有限五边形恒等式；=2 的无穷乘积与 Ω=−2；Spec A_u 上 x_γ 的解释；与纯 SU(2) 谱吻合'),
        (93, 104, '4.2', 'preview', 'medium', '第 3 讲录像末尾 t≈1:22:13 起转讲半 BPS 线缺陷与 UV 代数 A_ζ：这是官方 notes 第 4 讲 §4.2（p13）的主题而非 §3；如实标为「提前预告」，第 4 讲将正式重述并推进 UV–IR 映射'),
    ],
    'p04': [
        (1, 4, None, 'aside', 'high', '开场问候、四讲回顾与今日路线（为穿墙公式给物理解释；再用线缺陷与三维约化通向超凯勒度量）；非新正文'),
        (5, 15, '4.1', 'exposition', 'high', '纯 SU(2) 中 BPS 粒子的多种解释：鞍连接／闭轨、特殊拉格朗日曲面／三维球面、2-Kronecker 箭图、M 理论膜与谱网络等'),
        (16, 29, '4.2', 'exposition', 'high', '线的代数：半 BPS 线缺陷与子代数 S_ζ；UV 代数 A_ζ、IR 代数 A^{IR}_{u,ζ}=A_u；纯 U(1) Wilson 线、class S 的 skein 代数与环面代数'),
        (30, 48, '4.3', 'exposition', 'high', '线缺陷的 UV–IR 映射 RG_{u,ζ}；framed BPS 态与不等式 E≥−Re(Z_γ/ζ)；framed BPS 指标 Ω̄ 及其形变不变性、与 Witten 指标的类比'),
        (49, 64, '4.4', 'exposition', 'high', '回到穿墙公式：framed 指标的墙跳变、近墙核–晕图像、dressing 给出 K_γ^{Ω(γ)}；绕回路单值性与 RG 像足够大推出 ∏K_γ^{Ω(γ)}=1；Gaiotto–Moore–Neitzke 论文'),
        (65, 84, '4.5', 'exposition', 'high', '约化到三维（R³×S¹）：三维阿贝尔规范理论──sigma 模型、环面纤维化与半平坦度量 g^{sf}；BPS 粒子绕圆的指数修正 O(e^{−RM})；婴儿例子 U(1)+一个带电超多重态；Hitchin 系统对照'),
        (85, 113, '4.6', 'exposition', 'high', '扭量空间：超凯勒的三个复结构／辛形式、S²→CP¹ 全纯族 Ω_ζ；线缺陷绕圆给 ee 的全纯函数 F_L；Darboux 坐标 X_γ 的渐近、墙跳变、实条件与积分方程；末尾问答（Hitchin 度量、高阶修正、q-形变、与 Fei Yan 合作等）'),
    ],
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--part', required=True)
    ap.add_argument('--dry-run', action='store_true')
    args = ap.parse_args()
    key, _ = paths.part_dir(args.part)
    src = os.path.join(paths.SOURCE, key, 'BLK-008_%s_en_zh.jsonl' % key)
    rows = [json.loads(l) for l in open(src, encoding='utf-8') if l.strip()]
    spec = ALIGN.get(key)
    if not spec:
        raise SystemExit('no alignment table for ' + key)
    by_id = {r['id']: r for r in rows}
    covered = []
    notes_map = []
    for first, last, section, kind, conf, note in spec:
        ids = ['%s_b%03d' % (key, n) for n in range(first, last + 1)]
        for rid in ids:
            if rid not in by_id:
                raise SystemExit('missing block ' + rid)
            r = by_id[rid]
            page = SECTION_INFO[section][0] if section else None
            r['section'] = section
            r['page'] = page
            r['kind'] = kind
            r['confidence'] = conf
            r['anchor_note'] = note
            covered.append(rid)
        t0 = by_id[ids[0]]['t_start']
        t1 = by_id[ids[-1]]['t_end']
        notes_map.append({'section': section, 'page': page, 'status': 'covered',
                          't0': t0, 't1': t1, 'blocks': [ids[0], ids[-1]], 'note': note})
    if len(covered) != len(rows) or len(set(covered)) != len(rows):
        raise SystemExit('alignment coverage mismatch: %d covered of %d rows' % (len(covered), len(rows)))
    if not args.dry_run:
        with open(src, 'w', encoding='utf-8') as f:
            for r in rows:
                f.write(json.dumps(r, ensure_ascii=False) + '\n')
        out = os.path.join(paths.SOURCE, key, 'BLK-008_%s_notes_map.md' % key)
        with open(out, 'w', encoding='utf-8') as f:
            f.write('# BLK-008 %s · 官方 preliminary notes 小节对照（notes_map）\n\n' % key)
            f.write('> 官方讲义：Andrew Neitzke, *BPS geometry*, preliminary notes, 18 页, 2024-08-16，`https://houches24.github.io/notes/Neitzke.pdf`。\n')
            f.write('> 小节起点页码：§1.1 p1；§1.2 p2；§1.3 p2；§1.4–1.6 p4；§2.1 p5；§2.2 p7；§2.3 p8；§3.1–3.2 p9；§3.3 p10；§4.1 p12；§4.2 p13；§4.3 p14；§4.4–4.5 p15；§4.6 p16。`page` 记小节起始页，不表示逐页对应；讲义是综述，录像含大量口语展开与问答。\n\n')
            f.write('| 小节 | 官方起始页 | 录像覆盖（本讲时间，s） | 起止块 | 状态与说明 |\n|---|---:|---|---|---|\n')
            for m in notes_map:
                f.write('| %s | %s | %.1f–%.1f | %s–%s | %s |\n' % (
                    m['section'] or '（旁支）', m['page'] or '—', m['t0'], m['t1'], m['blocks'][0], m['blocks'][1], m['note']))
        print('aligned %s: %d rows -> %s' % (key, len(rows), src))
        print('notes_map ->', out)
        for m in notes_map:
            print('  %-4s p%-2s %6.1f..%6.1f  %s' % (m['section'] or '-', m['page'] or '-', m['t0'], m['t1'], m['blocks'][0] + '..' + m['blocks'][1]))
    else:
        print('dry-run ok', len(rows), 'rows')


if __name__ == '__main__':
    main()

"""Assemble the published VLN-019 corpus from the local reviewed layer.

Inputs (only under _local/, produced by the lead's校译 workflow):
  _local/translate/blocks_input.json   merged ASR blocks + frame/page anchors
  _local/translate/part{1..5}.jsonl    light-corrected English + full Chinese
  _local/analysis/slide_timeline.json  matched page states (optional for slide map)

Outputs: source/VLN-019_en_zh.jsonl, source/VLN-019_en_zh.md,
source/VLN-019_zh_全译.md, source/timeline.jsonl, source/terms.tsv,
source/slides_shown.tsv, source/corrections.tsv.

No network/model call.  Run from tools/ or pass absolute path to this file.
"""
import csv
import json
import os
import re
import sys

import paths

ID_RE = re.compile(r'^B(\d{4})$')
EXPECT = 225


def hhmmss(t, with_ms=False):
    if with_ms:
        ms = int(round((t - int(t)) * 1000))
        if ms == 1000:
            t += 1
            ms = 0
    s = int(t)
    h, r = divmod(s, 3600)
    m, sec = divmod(r, 60)
    base = '%02d:%02d:%02d' % (h, m, sec)
    return base + ('.%03d' % ms if with_ms else '')


def load_inputs():
    tr = os.path.join(paths.WORK, 'translate')
    blocks = json.load(open(os.path.join(tr, 'blocks_input.json'), encoding='utf-8'))
    assert len(blocks) == EXPECT, len(blocks)
    assert [b['id'] for b in blocks] == ['B%04d' % i for i in range(1, EXPECT + 1)]
    trans = {}
    for i in range(1, 6):
        fp = os.path.join(tr, 'part%d.jsonl' % i)
        with open(fp, encoding='utf-8') as f:
            for ln, line in enumerate(f, 1):
                if not line.strip():
                    continue
                r = json.loads(line)
                assert set(r) == {'id', 'en', 'zh', 'confidence', 'uncertainty'}, (fp, ln, list(r))
                assert r['id'] not in trans, 'duplicate ' + r['id']
                assert isinstance(r['en'], str) and r['en'].strip()
                assert isinstance(r['zh'], str) and r['zh'].strip()
                assert r['confidence'] in ('high', 'medium', 'low'), r['id']
                trans[r['id']] = r
    assert len(trans) == EXPECT, len(trans)
    return blocks, trans


SECTION_BY_NUM = [
    (1, 12, 'S01 开场：弦理论的三脚架与报告缘起'),
    (13, 23, 'S02 玻色弦：无质量纯规范态与总导数'),
    (24, 55, 'S03 有质量零态：BRST、顶形式与边界证明'),
    (56, 113, 'S04 从守恒流到 Ward 恒等式'),
    (114, 148, 'S05 超弦的转折：Ramond 顶点与超模空间'),
    (149, 172, 'S06 超模空间上的超对称 Ward 恒等式'),
    (173, 191, 'S07 边界分量、时空超荷与 Goldstone 费米子'),
    (192, 225, 'S08 致谢、邀请与问答'),
]


def section_kind(b):
    n = int(b['id'][1:])
    sec = next(name for lo, hi, name in SECTION_BY_NUM if lo <= n <= hi)
    kind = 'content'
    if n <= 12:
        kind = 'intro'
    if n in (192, 193, 194):
        kind = 'announcement'
    if n >= 195:
        kind = 'qa'
    if n == 225:
        kind = 'closing'
    return sec, kind


TERMS = [
    ('supersymmetry', '超对称', 'T1936', '本讲特指时空超对称。'),
    ('worldsheet / world-sheet', '世界面', 'T2194', '仓内条目拼作 world-sheet；ASR 多作 worldsheet。'),
    ('vertex operator', '顶点算子', '本条目新增', '对应一个插入世界面的局域共形场。'),
    ('(1,1) primary state', '(1,1) 初级态', 'T1500', 'primary field 初级场；整数为全纯/反全纯共形权。'),
    ('pure gauge', '纯规范', '本条目新增', '应为零态、从 S 矩阵脱耦的规范自由度。'),
    ('null state / null vector', '零态 / 零矢量', '本条目新增', 'V=L_{-1}W 或 {Q,W} 等。'),
    ('conformal field theory', '共形场论', 'T0366', '算符--态对应、顶点算子与守恒流的框架。'),
    ('Virasoro generator', 'Virasoro 生成元', '本条目新增', 'L_{-1} 对应全纯导数；有质量例子含 L_{-2} 与 L_{-1}^2。'),
    ('ghost number', '鬼数', 'T0813', '未积分顶点 Vcal 为 (1,1)，规范参数 W 少一。'),
    ('BRST operator', 'BRST 算符', 'T0211', '本稿记 Q；与时空超荷 Q_alpha 不同。'),
    ('antighost insertion', '反鬼场插入', '本条目新增', '封闭弦计数 6g-6+2n。'),
    ('moduli space', '模空间', 'T1264', 'M_{g,n}；frozen 条目已有统一译名。'),
    ('Riemann surface', '黎曼面', '本条目新增', '库内有 T0339 compact Riemann surface 紧黎曼面。'),
    ('differential form', '微分形式', '本条目新增', '模空间上关于反鬼场插入依赖的微分形式。'),
    ('exterior derivative', '外微分', '本条目新增', 'd；BRST 算符在模空间形式层面的对应物。'),
    ('Stokes theorem', 'Stokes 定理 / 斯托克斯定理', '本条目新增', '把恰当形式的积分化为边界积分。'),
    ('fibration / forgetful fibration', '纤维化 / 遗忘纤维化', 'T0663', 'fibre 纤维、base 底空间；遗忘一个穿刺点。'),
    ('conserved current', '守恒流', '本条目新增', '库内 T0435 current 只译“流”。'),
    ('Ward identity', 'Ward 恒等式', 'T2150', '本稿讨论普通守恒流与时空超对称两种 Ward 恒等式。'),
    ('Goldstone boson / Goldstone fermion', 'Goldstone 玻色子 / Goldstone 费米子', '本条目新增', '超对称破缺候选是费米子；p89 与 p93 原文有 fermion/boson 字面差异。'),
    ('spontaneous symmetry breaking', '自发对称破缺', '本条目新增', '有质量规范对称性与超对称均可发生。'),
    ('Neveu--Schwarz sector', 'Neveu–Schwarz 扇区（NS）', 'T1323', '无质量 NS 规范不变性与玻色弦无本质差别。'),
    ('Ramond sector', 'Ramond 扇区（R）', 'T1610', '无质量 R 态是引力微子；顶点与超几何绑定。'),
    ('gravitino', '引力微子', '本条目新增', '无质量 Ramond 规范场。'),
    ('supercharge', '超荷', 'T1924', '本稿时空超荷记 Q_alpha。'),
    ('supercurrent', '超流', 'T1926', '讲者口语把 S_alpha 既称费米顶点算子也称超流；不是普通世界面守恒流。'),
    ('spacetime supersymmetry', '时空超对称', '本条目新增', '报告主角。'),
    ('Ramond vertex operator', 'Ramond 顶点算子', '本条目新增', '插入点是超黎曼面几何的一部分。'),
    ('branch point', '分支点', '本条目新增', '奇坐标 theta 在 Ramond 插入处的平方根分支点。'),
    ('super Riemann surface', '超黎曼面', '本条目新增', '超共形结构可沿除子退化。'),
    ('supermanifold', '超流形', '本条目新增', '其上用积分形式版 Stokes 定理。'),
    ('supermoduli space', '超模空间', '本条目新增', 'frak M_{g,n}；有超对称 Ward 恒等式的分部积分舞台。'),
    ('integration by parts', '分部积分', '本条目新增', '报告的统一技术。'),
    ('picture changing', '变图（图像变换）', '本条目新增', 'picture-changing operator 变图算符/图像变换算符；全译多作“变图”，讲记并用“图像变换”；问答称超几何核心概念。'),
    ('integral form', '积分形式', '本条目新增', '超流形上实际被积分的对象，可视为微分形式的 picture-changed 版本。'),
    ('spin field', '自旋场', '本条目新增', '与几何耦合特殊，不能只当普通 twist 场。'),
    ('twist field', '扭转场（扭曲场）', '本条目新增', 'orbifold 中扭曲物质量场；抽象上无移动障碍；全译作“扭转场”，讲记亦写 twist 场。'),
    ('orbifold', '轨形', 'T1394', '问答关于 twist fields 的例子；库内另有 T1395。'),
    ('heterotic string', '杂化弦（异弦）', '本条目新增', '全译多作“杂化弦”，讲记简称“异弦”；例子为紧化到 Calabi-Yau 的 SO(32) 杂化弦。'),
    ('Calabi--Yau manifold', 'Calabi–Yau 流形', '本条目新增', '异弦紧化背景。'),
    ('one-loop', '单圈 / 一圈', 'T1376', 'Goldstone 贡献出现的微扰阶。'),
    ('FMS fermion vertex operator', 'FMS 费米顶点算子', '本条目新增', 'Friedan–Martinec–Shenker 的 S_alpha。'),
    ('spinor / pure spinor', '旋量 / 纯旋量', 'T1546', '开场提纯旋量表述有类比，报告未展开。'),
    ('operator-state correspondence', '算符--态对应', '本条目新增', '把态 V 与顶点算子 V 相互翻译。'),
    ('S-matrix', 'S 矩阵', '本条目新增', '散射振幅的渐近意义；报告以世界面路径积分定义其属 g 贡献。'),
]


def build_timeline(blocks, by_id):
    # (first block, last block, kind, title, gist)
    spec = [
        ('B0001', 'B0012', 'intro', '致谢、三脚架与一个好玩的问题',
         '把弦论基础比作微扰弦论、非微扰对偶之网、规范/引力对偶三脚架；微扰弦论同辈居首，但基础需澄清。只讲 RNS 超弦时空超对称的初等而容易忽略之点；纯旋量有类比。'),
        ('B0013', 'B0023', 'lecture', '玻色弦无质量纯规范态：世界面上的全导数',
         '(1,1) 初级态代表引力子或 B 场；纯规范 L_{-1}W 或反全纯对应物使 V=∂W 为全导数，∫_ΣV=0。'),
        ('B0024', 'B0033', 'lecture', '有质量零态与 BRST 未积分顶点',
         '有质量零矢量可为 (L_{-2}+(3/2)L_{-1}^2)W，不一定是全导数；用 BRST 不变 Vcal=tilde c c V，鬼数 (1,1)、维数 (0,0)；零态条件变 Vcal={Q,W}。'),
        ('B0034', 'B0044', 'lecture', '反鬼场插入、顶形式与亏格 g 振幅',
         '为补鬼数需 6g-6+2n 个反鬼场插入；路径积分对插入的依赖给出 M_{g,n} 上顶次形式 F_{V1...Vn}；振幅是模空间积分。'),
        ('B0045', 'B0055', 'lecture', 'BRST 映到外微分；Stokes 证明骨架',
         'V1={Q,W} 时换为 W 少一次反鬼场，得低一次形式；F_{V...}=dF_{W...}；∫_M F=∫_∂M F_W；纯规范脱耦需边界贡献为零，报告未逐项展开相消。'),
        ('B0056', 'B0070', 'lecture', '模空间分部积分的道德、遗忘纤维化与自发破缺',
         '纵向模式脱耦总靠分部积分，但一般须在完整模空间；遗忘一个穿刺的纤维化中先移 V1；无质量第一步即全导数，有质量仅最后整体积分；有质量规范对称性自发破缺、无守恒律，无质量一般不破缺、有守恒律。'),
        ('B0071', 'B0089', 'lecture', '零动量极限：同一个恒等式与动量/绕数守恒',
         'W=barc(epsilon·∂X)e^{ikX}；k≠0 为无质量纯规范；k=0 时 {Q,W}=0，LHS 平凡为零而边界分量非平凡，它们之和为零给动量与绕数线性组合守恒；纯动量或绕数需与复共轭组合。'),
        ('B0090', 'B0113', 'lecture', '玻色弦的世界面守恒流证明与自动性',
         'k=0 去掉鬼场得反全纯守恒流；小圈积分定义荷 ∮W·Vi=2πi qi Vi，Ward 恒等式要求 Σqi=0；树图守恒流推出任意亏格、各阶微扰全局对称性，没有 Goldstone 玻色子能破坏；超对称不然。'),
        ('B0114', 'B0127', 'lecture', '超弦的转折：Ramond 顶点内建于超几何',
         'NS 无质量态同玻色；无质量 Ramond 态（引力微子）不同。Ramond 插入点绑定几何：奇坐标 theta 的平方根分支点，或超共形结构沿除子退化；不能移动 Ramond 顶点而不改变曲面。'),
        ('B0128', 'B0148', 'lecture', '两段平行三句；需超模空间而非世界面或纤维',
         '引力微子零态脱耦与时空超对称须用有质量玻色零态的形式体系；玻色顶点可移动但不够，Ramond 顶点不能移动；需超模空间上分部积分；遗忘 Ramond 穿刺的纤维化无类比。'),
        ('B0149', 'B0163', 'lecture', '重述 BRST 框架；超流形上的 Stokes；引力微子生成元',
         '超流形上的形式积分、d、Stokes 是标准事实但今天不证；F_{V...}=dF_{W...}、∫_{frak M}=∫_{∂frak M}；部分无质量引力微子需要重机器。生成元 W=exp(ikX)ζ^αS_α，k·Γζ=0；k=0 取 W=S_α，{Q,S_α}=0。'),
        ('B0164', 'B0172', 'lecture', '超对称 Ward 恒等式：模空间边界求和；多数分量不贡献',
         '0=∫_{∂frak M_{g,n}}F_{S_α,V2...Vn}；按边界分量 D_i 展开为 Σ∫_{D_i}⟨S_α·V1...Vn⟩；必要的在壳动量条件淘汰多数分量，讲者未展开。'),
        ('B0173', 'B0188', 'lecture', '边界第一类产生时空超荷；第二类是 Goldstone 费米子',
         '一侧含 S_α 与恰一个 V，左部路径积分换成有效算符 {Q_α,V} 定义时空超荷；仅此类项时得 0=Σ⟨...{Q_α,Vi}...⟩。一侧只有 S_α 可从真空产生 Goldstone 费米子再耦到全部 V，破坏守恒；一圈 SO(32) 异弦 on Calabi–Yau 出现，引 Dine–Ichinose–Seiberg、Atick–Dixon–Sen。'),
        ('B0189', 'B0194', 'lecture', '结论、致谢与 Strings 2014 邀请',
         '框架既能证超对称也能理解微扰自发破缺；同有质量玻色规范不变性，只是推广到超流形；一般 Ward 恒等式有 Goldstone 贡献说明费米顶点算子并非真正世界面守恒流。致谢 Strings 2013，邀请 Strings 2014 in Princeton（录像画面已切全屏讲者，PDF p95–96 未显示）。'),
        ('B0195', 'B0205', 'qa', '问答一：orbifold twist 场与 spin 场',
         '提问：twist 场也产生分支割线，移动它是否有难？答：twist 场只扭曲物质量场，抽象上就是普通量子场，无同类问题。把 spin field 当普通 twist field 过分简化：它和几何耦合特殊，树图可行、圈图使形式复杂——1980年代的教训。'),
        ('B0206', 'B0214', 'qa', '问答二：时空守恒律与 picture-changing 歧义',
         '提问：费米顶点算子无守恒律是否源于 Ramond 顶点的 picture-changing 歧义？答：时空里有与费米顶点算子相伴的守恒律；误导的是把它当世界面守恒流。忽略超模时可这样用；圈图超模重要，固定世界面流图像过分简化。讲者自问是否答清，请追问。'),
        ('B0215', 'B0225', 'qa', '问答三：超流形 Stokes、图像变换算符与积分形式；散会',
         'picture changing 是超几何核心。超流形上积分的是积分形式而非普通微分形式，可视为微分形式的 picture-changed 版本，另讲。追问者提非幂零图像变换算符与 Stokes 相容性；讲者不够确定问题、无快速答复，提到写过详细论文，建议会后讨论。主持人再谢讲者。'),
    ]
    out = []
    for i, (a, b, kind, title, gist) in enumerate(spec, 1):
        t0 = by_id[a]['t_start']
        # Topic intervals are contiguous: a short ASR silence gap belongs to
        # the preceding topic.  The last interval ends at the final raw end.
        t1 = by_id[spec[i][0]]['t_start'] if i < len(spec) else by_id[b]['t_end']
        out.append({'seq': i, 't0': t0, 't1': t1, 't0_str': hhmmss(t0), 't1_str': hhmmss(t1),
                    'kind': kind, 'title': title, 'gist': gist,
                    'blocks': [a, b], 'cite': 't=' + hhmmss(t0)})
    assert out[0]['t0'] == 0.0 and out[-1]['t1'] == blocks[-1]['t_end']
    for x, y in zip(out, out[1:]):
        assert abs(x['t1'] - y['t0']) < 1e-6, (x['seq'], y['seq'])
    return out


def main():
    blocks, trans = load_inputs()
    src = paths.SOURCE
    os.makedirs(src, exist_ok=True)
    by_id = {b['id']: b for b in blocks}
    rows = []
    prev_end = 0.0
    for b in blocks:
        r = trans[b['id']]
        sec, kind = section_kind(b)
        raw_words = len(b['en_raw'].split())
        # Whisper timestamps can overlap slightly.  Published intervals are
        # clipped at the preceding block's end so that they form a monotone
        # partition; the raw timestamps remain in _local/asr/v3.json.
        t_start = max(b['t_start'], prev_end)
        prev_end = b['t_end']
        rows.append({
            'id': b['id'], 't_start': t_start, 't_end': b['t_end'], 'frame': b['frame'],
            'en_raw': b['en_raw'], 'en': r['en'].strip(), 'zh': r['zh'].strip(),
            'raw_idx': b['raw_idx'], 'asr_segments': b['asr_segments'],
            'section': sec, 'kind': kind,
            'confidence': r['confidence'], 'uncertainty': r['uncertainty'].strip(),
            'source_tier': 'ASR large-v3 draft; contextually checked English and full Chinese translation; B-level unverified copy',
        })
    # ordered machine-readable corpus
    with open(os.path.join(src, 'VLN-019_en_zh.jsonl'), 'w', encoding='utf-8', newline='\n') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
    # readable bilingual edition, grouped by section
    md = ['# VLN-019 · Edward Witten · Why Supersymmetry is Different', '',
          '> Strings 2013, Seoul。Bilibili `BV1TV41167Gf` p10（cid 208822841）。',
          '> **B 级可用待校**：英文为 large-v3 原始转写经上下文轻校，中文为完整全译；不是讲者审定稿，也未逐句人工回听。',
          '> 每块列出起止时间、匹配到的 PDF 讲页（`frame`；问答为 `null`）与置信度。', '']
    cur = None
    for r in rows:
        if r['section'] != cur:
            cur = r['section']
            md += ['## ' + cur, '']
        tag = '' if r['confidence'] == 'high' else ' · **%s**' % r['confidence']
        md += ['### %s · %s--%s · PDF %s%s' % (r['id'], hhmmss(r['t_start']), hhmmss(r['t_end']),
                                                ('p%d' % r['frame']) if r['frame'] else '—', tag), '',
               '**EN** ' + r['en'], '', '**ZH** ' + r['zh'], '']
        if r['uncertainty']:
            md += ['> uncertainty: ' + r['uncertainty'], '']
    open(os.path.join(src, 'VLN-019_en_zh.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(md))
    # Chinese-only
    zh = ['# VLN-019 · Why Supersymmetry is Different · 中文全译', '',
          '> B 级待校；按 225 个时间块逐块全译，不是摘要。逐块英文与原始 ASR 见 `VLN-019_en_zh.jsonl`。', '']
    cur = None
    for r in rows:
        if r['section'] != cur:
            cur = r['section']
            zh += ['## ' + cur, '']
        zh += ['**%s**　[t=%s–%s]　%s' % (r['id'], hhmmss(r['t_start']), hhmmss(r['t_end']), r['zh']), '']
    open(os.path.join(src, 'VLN-019_zh_全译.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(zh))
    # timeline
    timeline = build_timeline(blocks, by_id)
    with open(os.path.join(src, 'timeline.jsonl'), 'w', encoding='utf-8', newline='\n') as f:
        for t in timeline:
            f.write(json.dumps(t, ensure_ascii=False) + '\n')
    # terms
    with open(os.path.join(src, 'terms.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('en\tzh\tterm_id\tnote\n')
        for en, zhv, tid, note in TERMS:
            assert all('\t' not in c and '\n' not in c for c in (en, zhv, tid, note))
            f.write('\t'.join((en, zhv, tid, note)).rstrip() + '\n')
    # corrections audit: every block where light-edited EN differs from raw
    n_changed = 0
    with open(os.path.join(src, 'corrections.tsv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['id', 't_start', 'field', 'en_raw', 'en', 'confidence', 'uncertainty'])
        for r in rows:
            norm = lambda s: re.sub(r'\s+', ' ', s).strip()
            if norm(r['en_raw']) != norm(r['en']):
                n_changed += 1
                w.writerow([r['id'], '%.2f' % r['t_start'], 'en', r['en_raw'], r['en'], r['confidence'], r['uncertainty']])
    # slide display map: 98 actual displayed states incl early revisits
    stl = os.path.join(paths.WORK, 'analysis', 'slide_timeline.json')
    shown = []
    if os.path.exists(stl):
        timeline_raw = json.load(open(stl, encoding='utf-8'))
        states = timeline_raw['states']
        # retain only states where predicted page changes; cursor-only candidates are excluded
        real = []
        prev = None
        for s in states:
            if s['page'] != prev:
                real.append(s)
                prev = s['page']
        for i, s in enumerate(real):
            t0 = s['start']
            t1 = real[i + 1]['start'] if i + 1 < len(real) else 2046.0
            shown.append({'display_seq': i + 1, 'pdf_page': s['page'], 't_start': t0, 't_end': t1})
        with open(os.path.join(src, 'slides_shown.tsv'), 'w', encoding='utf-8', newline='\n') as f:
            f.write('display_seq\tpdf_page\tt_start\tt_end\tnote\n')
            first_seen = {}
            for s in shown:
                p = s['pdf_page']
                rep = '' if p not in first_seen else 'revisit after display %d' % first_seen[p]
                first_seen.setdefault(p, s['display_seq'])
                f.write('%d\t%d\t%.2f\t%.2f\t%s\n' % (s['display_seq'], p, s['t_start'], s['t_end'], rep))
    n_conf = {k: sum(1 for r in rows if r['confidence'] == k) for k in ('high', 'medium', 'low')}
    summary = {'blocks': len(rows), 'changed_blocks': n_changed, 'confidence': n_conf,
               'raw_segments': sum(r['asr_segments'] for r in rows), 'raw_words': sum(len(r['en_raw'].split()) for r in rows),
               'zh_chars': sum(len(r['zh']) for r in rows), 'timeline': len(timeline), 'terms': len(TERMS),
               'slides_shown_states': len(shown), 'unique_pages': len(set(s['pdf_page'] for s in shown)) if shown else 0}
    print(json.dumps(summary, ensure_ascii=False))
    return rows, summary


if __name__ == '__main__':
    main()

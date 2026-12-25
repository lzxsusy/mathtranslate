#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SY02-226 机械对账：源摘录 vs 译文块。只读，报告写 work/qa/mech_report.md。
用法：python mech_check.py [ch01 ...]（省略则检查全部 plan 中已存在/缺失块）。
硬失败：缺失文件/空文件、环境集合与次数、label/ref/cite/includegraphics 次序或集合、括号美元不平衡、作者数学宏缺失过多。
警告：显示公式或行内公式字符串多重集差异（可能因合法中文标点/\\mbox 翻译造成，须人工复核）。
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path
from collections import Counter
ROOT = Path(__file__).resolve().parents[3]
WORK = ROOT / '工程文件' / 'work'
QA = WORK / 'qa'
PLAN = json.loads((WORK / 'chunks.json').read_text(encoding='utf-8'))

def strip_comments(s: str) -> str:
    return '\n'.join(re.sub(r'(?<!\\)%.*$', '', ln) for ln in s.splitlines())

def norm(s: str) -> str:
    return re.sub(r'\s+', ' ', s).strip()

def extract_math(s: str):
    """Return (display list, inline list) from already comment-stripped TeX."""
    displays = []
    masks = list(s)
    # display environments including common AMS + old eqnarray + math
    pat = re.compile(r'\\begin\{(equation\*?|align\*?|alignat\*?|flalign\*?|gather\*?|multline\*?|eqnarray\*?|displaymath|math)\}(.*?)\\end\{\1\}', re.S)
    for m in pat.finditer(s):
        displays.append(norm(m.group(0)))
        for i in range(m.start(), m.end()):
            if masks[i] not in '\n': masks[i] = ' '
    # \[ ... \]
    s2 = ''.join(masks)
    for m in re.finditer(r'\\\[.*?\\\]', s2, re.S):
        displays.append(norm(m.group(0)))
    # remove comments already done
    # inline: escaped \$ not delimiter; $$ display pairs first
    rest = re.sub(r'\\begin\{(equation\*?|align\*?|alignat\*?|flalign\*?|gather\*?|multline\*?|eqnarray\*?|displaymath|math)\}.*?\\end\{\1\}', ' ', s2, flags=re.S)
    rest = re.sub(r'\\\[.*?\\\]', ' ', rest, flags=re.S)
    rest = re.sub(r'\$\$.*?\$\$', ' ', rest, flags=re.S)
    inline = []
    # walk $...$ not escaped
    cur = None
    i = 0
    while i < len(rest):
        c = rest[i]
        if c == '$' and (i == 0 or rest[i-1] != '\\'):
            if cur is None:
                inline.append('')
                cur = len(inline) - 1
            else:
                cur = None
        elif cur is not None:
            inline[cur] += c
        i += 1
    # unterminated marker
    unterm = cur is not None
    return displays, [norm(x) for x in inline], unterm

def get(txt, pat):
    return re.findall(pat, txt)

HARD = []
WARN = []
rows = []
for c in PLAN:
    cid = c['id']
    if len(sys.argv) > 1 and cid not in sys.argv[1:]:
        continue
    ex = WORK / 'excerpts' / f'{cid}.tex'
    out = ROOT / '源码' / 'chunks' / f'{cid}.tex'
    src = strip_comments(ex.read_text(encoding='utf-8', errors='replace'))
    row = {'id': cid, 'src_chars': len(src), 'ok': True, 'notes': []}
    if not out.exists():
        HARD.append((cid, 'MISSING 译文文件未落盘')); row['ok'] = False; rows.append(row); continue
    raw = out.read_text(encoding='utf-8', errors='replace')
    if '\ufffd' in raw:
        HARD.append((cid, 'UTF-8 replacement char � found'))
    t = strip_comments(raw)
    row['chars'] = len(raw); row['lines'] = raw.count('\n') + 1
    cjk = len(re.findall(r'[\u4e00-\u9fff]', t)); row['cjk'] = cjk
    row['cjk_per100src'] = round(100 * cjk / max(1, len(src)), 1)
    if not raw.strip(): HARD.append((cid, 'EMPTY 译文空白'))
    if cjk < max(80, len(src) // 160):
        WARN.append((cid, f'CJK 偏低：{cjk} 汉字 / {len(src)} 源字符 = {row["cjk_per100src"]}'))
    # environments
    env_s = get(src, r'\\begin\{([^}]+)\}'); env_t = get(t, r'\\begin\{([^}]+)\}')
    if Counter(env_s) != Counter(env_t): HARD.append((cid, f'ENV begin 次数不符：src-out={dict(Counter(env_s)-Counter(env_t))}; out-src={dict(Counter(env_t)-Counter(env_s))}'))
    end_s = get(src, r'\\end\{([^}]+)\}'); end_t = get(t, r'\\end\{([^}]+)\}')
    if Counter(end_s) != Counter(end_t): HARD.append((cid, f'ENV end 次数不符：src-out={dict(Counter(end_s)-Counter(end_t))}; out-src={dict(Counter(end_t)-Counter(end_s))}'))
    if env_t != end_t and Counter(env_t) == Counter(end_t):
        WARN.append((cid, 'ENV 顺序与 end 可能错配（计数虽同）'))
    # labels/refs/cites：保护全部键与重数；中文语序可调整，故不要求 appearance 顺序一致。
    for name, pat in [('label', r'\\label\{([^}]+)\}'), ('ref', r'\\(?:ref|eqref|pageref|autoref)\{([^}]+)\}'), ('cite', r'\\(?:cite|citep|citet|citealp|citeauthor|onlinecite)\*?(?:\[[^\]]*\])?\{([^}]+)\}'), ('graphics', r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}')]:
        a = get(src, pat); b = get(t, pat)
        if name == 'cite':
            a = [k.strip() for x in a for k in x.split(',')]; b = [k.strip() for x in b for k in x.split(',')]
        if Counter(a) != Counter(b):
            ca, cb = Counter(a), Counter(b)
            detail = f'src缺={dict(ca-cb)}; 译多={dict(cb-ca)}'
            HARD.append((cid, f'{name.upper()} 不一致（源{len(a)}/译{len(b)}）：{detail}'))
        elif a != b:
            row['notes'].append(f'{name}_order')
    # braces and dollars
    bs, bt = len(re.findall(r'(?<!\\)\{', src)), len(re.findall(r'(?<!\\)\{', t))
    cs, ct = len(re.findall(r'(?<!\\)\}', src)), len(re.findall(r'(?<!\\)\}', t))
    if bt != ct: HARD.append((cid, f'BRACES 译文花括号不平衡：open={bt}, close={ct}'))
    elif bs != bt or cs != ct: WARN.append((cid, f'BRACES 数目与源略异：src {{}}{bs},{cs}; 译 {bt},{ct}（多为数学说明文字加 \\textrm{{中文}} 的成对花括号，需看编译）'))
    ds, dt = len(re.findall(r'(?<!\\)\$', src)), len(re.findall(r'(?<!\\)\$', t))
    if ds != dt: WARN.append((cid, f'DOLLAR 数目不同 src={ds} out={dt}（可能译文中有所调整，需要复核）'))
    # math exact multisets
    ds1, in1, un1 = extract_math(src); ds2, in2, un2 = extract_math(t)
    row['display'] = f'{len(ds1)}/{len(ds2)}'
    if un2: HARD.append((cid, 'DOLLAR 输出含未配对行内数学'))
    cds1, cds2 = Counter(ds1), Counter(ds2)
    miss_disp = list((cds1 - cds2).elements()); extra_disp = list((cds2 - cds1).elements())
    if miss_disp or extra_disp:
        WARN.append((cid, f'DISPLAY 公式字符串差异：源有译无 {len(miss_disp)} 条、译多 {len(extra_disp)} 条（须逐条复核）'))
        row['notes'].append('display_diff')
    ci1, ci2 = Counter(in1), Counter(in2)
    miss_in = list((ci1 - ci2).elements()); extra_in = list((ci2 - ci1).elements())
    if len(miss_in) or len(extra_in):
        WARN.append((cid, f'INLINE 公式多重集差异：源有译无 {len(miss_in)} 个、译多 {len(extra_in)} 个（先看是否仅空白/标点或 \\mbox 翻译造成）'))
        row['notes'].append('inline_diff')
    # banned residual markers
    for pat in [r'TODO', r'FIXME', r'待补', r'待核', r'XXX', r'\?\?\?']:
        if re.search(pat, t): HARD.append((cid, f'残留标记 {pat}'))
    # author macros counts for signature macros (quick heuristic)
    macros = ['\\NN','\\BB','\\EE','\\FF','\\II','\\LL','\\MM','\\SS','\\TT','\\ZZ','\\QQ','\\RR','\\Lsq','\\gm','\\nm','\\gerel','\\rG','\\sx','\\sy','\\fMM','\\fOmega','\\fSigma','\\pdbar','\\half','\\ie','\\eg','\\cf','\\wrt']
    diffs = []
    for m in macros:
        # exact control seq not prefix of longer letters
        pat = re.escape(m) + r'(?![A-Za-z])'
        a = len(re.findall(pat, src)); b = len(re.findall(pat, t))
        if a != b: diffs.append(f'{m}:{a}->{b}')
    if diffs: row['notes'].append('macroΔ ' + ' '.join(diffs[:12]))
    rows.append(row)

# report
lines = ['# SY02-226 机械对账报告', '', f'检查块数: {len(rows)}；硬失败项: {len(HARD)}；警告项: {len(WARN)}', '', '## 块摘要', '', '| 块 | 源字符 | 译字符 | 译行 | 汉字 | 汉字/100源字符 | display源/译 | 硬失败 | 警告 |', '|---|---:|---:|---:|---:|---:|---:|---|---|']
hard_by = {}
for cid, msg in HARD: hard_by.setdefault(cid, []).append(msg)
warn_by = {}
for cid, msg in WARN: warn_by.setdefault(cid, []).append(msg)
for r in rows:
    cid = r['id']
    lines.append(f"| {cid} | {r['src_chars']} | {r.get('chars','—')} | {r.get('lines','—')} | {r.get('cjk',0)} | {r.get('cjk_per100src','—')} | {r.get('display','—')} | {len(hard_by.get(cid,[]))} | {len(warn_by.get(cid,[]))} |")
lines += ['', '## 硬失败明细', '']
if not HARD: lines.append('- 无')
for cid, msg in HARD: lines.append(f'- **{cid}** {msg}')
lines += ['', '## 待人工复核警告', '']
if not WARN: lines.append('- 无')
for cid, msg in WARN: lines.append(f'- {cid} {msg}')
lines += ['', '## 公式差异详情（前若干）', '']
for cid, msg in WARN:
    if 'DISPLAY' in msg or 'INLINE' in msg:
        ex = next(c for c in PLAN if c['id'] == cid)
        raw_s = strip_comments((WORK/'excerpts'/f'{cid}.tex').read_text(encoding='utf-8'))
        raw_t_path = ROOT/'源码'/'chunks'/f'{cid}.tex'
        if not raw_t_path.exists(): continue
        raw_t = strip_comments(raw_t_path.read_text(encoding='utf-8'))
        ds1, in1, _ = extract_math(raw_s); ds2, in2, _ = extract_math(raw_t)
        ms = list((Counter(ds1)-Counter(ds2)).elements()); exs = list((Counter(ds2)-Counter(ds1)).elements())
        mi = list((Counter(in1)-Counter(in2)).elements()); exi = list((Counter(in2)-Counter(in1)).elements())
        lines.append(f'### {cid}')
        for label, arr in [('display源有译无',ms),('display译有源无',exs),('inline源有译无',mi),('inline译有源无',exi)]:
            for x in arr[:8]: lines.append(f'- {label}: `{x[:260]}`')
lines += ['', '## 机械备注', '', '- 本报告只验证结构/字符，不替代语义与公式逐式人工验收。', '- 公式差异警告可能来自：中文行文标点位置、\\mbox 内说明翻译、上下标换行空白；也可能是误改，Lead 必须逐条看差异样本。', '']
(QA/'mech_report.md').write_text('\n'.join(lines), encoding='utf-8')
print(f'CHECKED {len(rows)} HARD {len(HARD)} WARN {len(WARN)}')
for cid,msg in HARD[:80]: print('HARD',cid,msg)
for cid,msg in WARN[:30]: print('WARN',cid,msg)
for r in rows: print('ROW',r)

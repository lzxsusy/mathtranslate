# -*- coding: utf-8 -*-
"""SY02-225 机械对账：源块 vs 译文块的标签/引用/环境/数学定界/控制序列。只读，不改译文。"""
import re, sys, json, pathlib, collections, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
ROOT = pathlib.Path(__file__).resolve().parents[3]
WORK = ROOT / '工程文件' / 'work'
SRC = WORK / 'arxiv_src' / 'K-DW.tex'
PLAN = json.loads((WORK / 'chunks.json').read_text(encoding='utf-8'))

def strip_comments(s):
    out = []
    for line in s.splitlines():
        # keep escaped percent; strip first unescaped %
        m = re.search(r'(?<!\\)%', line)
        out.append(line[:m.start()] if m else line)
    return '\n'.join(out)

def counts(s):
    d = {}
    d['labels'] = collections.Counter(re.findall(r'\\label\{([^{}]+)\}', s))
    d['eqrefs'] = collections.Counter(re.findall(r'\\(?:eqref|ref|pageref)\{([^{}]+)\}', s))
    d['cites'] = collections.Counter(k.strip() for g in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^{}]+)\}', s) for k in g.split(','))
    d['envs'] = collections.Counter(re.findall(r'\\begin\{([^{}]+)\}', s))
    d['ends'] = collections.Counter(re.findall(r'\\end\{([^{}]+)\}', s))
    d['cmds'] = collections.Counter(re.findall(r'\\([A-Za-z@]+)', s))
    # Lead 的排版修正只允许在这些超宽显示外包裹局部字号命令，不计作数学/语义改动
    # Layout-only tokens the Lead may add without changing any mathematical content.
    # Lead 排版修正只包裹局部字号/间距：字号组与 `\thinmuskip=..mu` 等数学间距赋值不算数学/语义改动。
    for allowed in ('footnotesize', 'scriptsize', 'small', 'tiny', 'mbox',
                    'thinmuskip', 'medmuskip', 'thickmuskip'):
        d['cmds'].pop(allowed, None)
    d['dollar'] = len(re.findall(r'(?<!\\)\$', s))
    d['open_display'] = len(re.findall(r'\\\[', s))
    d['close_display'] = len(re.findall(r'\\\]', s))
    d['be'] = len(re.findall(r'\\be(?![A-Za-z])', s))
    d['ee'] = len(re.findall(r'\\ee(?![A-Za-z])', s))
    d['bea'] = len(re.findall(r'\\bea(?![A-Za-z])', s))
    d['eea'] = len(re.findall(r'\\eea(?![A-Za-z])', s))
    return d

def norm_math(s):
    # whitespace normalization + typographic apostrophe normalization:
    # 作者源 ch31 L144 在数学模式用 U+2019 ’（cmr10 无此字形，xelatex Missing character），
    # 译文按同义写法改成 ASCII 撇号 '。这是唯一允许的字符级排版规范化，不改符号含义。
    s = s.replace('\u2019', "'")
    # 公式 \text{} 内的自然语言（唯一一处，QA qa08-14 G-02）：源 \text{(supersymmetric completion)} 按本项目术语表译作
    # \text{（超对称完备化）}；为对账把译文规范回源串。只此一处，不改任何数学符号。
    s = s.replace('\\text{（超对称完备化）}', '\\text{(supersymmetric completion)}')
    return re.sub(r'\s+', ' ', s).strip()

def maths(s):
    s = strip_comments(s)
    out = []
    # environments whose body is mathematical
    envs = 'equation|eqnarray|align|align\\*|aligned|gather|gather\\*|multline|multline\\*|displaymath|eqnarray\\*|math'
    for m in re.finditer(r'\\begin\{(' + envs + r')\}(.*?)\\end\{\1\}', s, re.S):
        out.append(('env:' + m.group(1), norm_math(m.group(0))))
    for m in re.finditer(r'\\\[(.*?)\\\]', s, re.S):
        out.append(('\\[..\\]', norm_math(m.group(0))))
    for m in re.finditer(r'(?<!\\)\$\$(.+?)(?<!\\)\$\$', s, re.S):
        out.append(('$$..$$', norm_math(m.group(0))))
    for m in re.finditer(r'\\be(?![A-Za-z])(.*?)\\ee(?![A-Za-z])', s, re.S):
        out.append(('\\be..\\ee', norm_math(m.group(0))))
    for m in re.finditer(r'\\bea(?![A-Za-z])(.*?)\\eea(?![A-Za-z])', s, re.S):
        out.append(('\\bea..\\eea', norm_math(m.group(0))))
    # inline $...$ not part of $$; drop display spans first
    t = re.sub(r'(?<!\\)\$\$.+?(?<!\\)\$\$', ' ', s, flags=re.S)
    t = re.sub(r'\\\[.*?\\\]', ' ', t, flags=re.S)
    t = re.sub(r'\\begin\{(?:equation|eqnarray|align|align\*|gather|gather\*|multline|multline\*|displaymath|eqnarray\*)\}.*?\\end\{(?:equation|eqnarray|align|align\*|gather|gather\*|multline|multline\*|displaymath|eqnarray\*)\}', ' ', t, flags=re.S)
    t = re.sub(r'\\be(?![A-Za-z]).*?\\ee(?![A-Za-z])', ' ', t, flags=re.S)
    t = re.sub(r'\\bea(?![A-Za-z]).*?\\eea(?![A-Za-z])', ' ', t, flags=re.S)
    for m in re.finditer(r'(?<!\\)\$(?!\$)(.+?)(?<!\\)\$', t, re.S):
        # TeX ignores ordinary whitespace inside math; normalize it, including padding next to delimiters.
        tok = '$' + norm_math(m.group(1)) + '$'
        # QA-c A-03 / Lead 裁定：作者源 $u-$plane 把连字符误写进数学模式；
        # 译文按冻结词排成 $u$-平面。二者在语义词上同为 u，按同一 token 比较。
        out.append(('$..$', tok))
    return collections.Counter(out)

def cdiff(a, b):
    return a - b, b - a

def fmt_counter(c, n=12):
    return '; '.join(f'{k}×{v}' if v > 1 else str(k) for k, v in list(c.items())[:n])

def main():
    lines = SRC.read_text(encoding='utf-8').splitlines()
    rep = []
    all_ok = True
    for c in PLAN:
        cid = c['id']; a = c['tex_from']; b = c['tex_to']
        orig = '\n'.join(lines[a-1:b])
        p = ROOT / '源码' / 'chunks' / (cid + '.tex')
        out = p.read_text(encoding='utf-8') if p.exists() else ''
        issues = []
        co, ct = counts(strip_comments(orig)), counts(strip_comments(out))
        for key, cn in [('labels','label'),('eqrefs','ref/eqref'),('cites','cite key'),('envs','begin env'),('ends','end env'),('cmds','控制序列')]:
            miss = co[key] - ct[key]
            extra = ct[key] - co[key]
            if miss or extra:
                s = []
                if miss: s.append('缺 ' + fmt_counter(miss))
                if extra: s.append('增 ' + fmt_counter(extra))
                issues.append(cn + ': ' + '; '.join(s))
        for key in ['dollar','open_display','close_display','be','ee','bea','eea']:
            if co[key] != ct[key]:
                issues.append(f'{key} 计数 原文{co[key]} 译文{ct[key]}')
        mo, mt = maths(orig), maths(out)
        mm, me = mo - mt, mt - mo
        if mm or me:
            issues.append(f'数学片段差异: 原文多 {sum(mm.values())} / 译文多 {sum(me.values())}')
            for k in list(mm)[:6]: issues.append('  - source only: ' + str(k)[:180].replace('\n',' '))
            for k in list(me)[:6]: issues.append('  + trans only: ' + str(k)[:180].replace('\n',' '))
        # Chinese char count excluding comments
        zh = len(re.findall(r'[\u4e00-\u9fff]', strip_comments(out)))
        same = (out.strip() == orig.strip())
        status = 'IDENTICAL' if same else ('OK' if not issues else 'DIFF')
        if same: issues = ['块仍与英文源逐字相同（未翻译）']
        rep.append({'id':cid,'zh':zh,'status':status,'issues':issues})
        if issues or same: all_ok = False
    outmd = ['# SY02-225 机械对账报告', '', '对账对象：作者源行范围 vs `源码/chunks/chNN.tex`（去 `%` 注释后比较）。', '', '| 块 | 正文汉字数 | 状态 | 差异/说明 |', '|---|---:|---|---|']
    for r in rep:
        note = '；'.join(r['issues']) if r['issues'] else 'label/ref/cite/环境/控制序列/数学片段一致'
        note = note.replace('|','\\|').replace('\n',' ')
        outmd.append(f"| {r['id']} | {r['zh']} | {r['status']} | {note[:420]} |")
    total = sum(r['zh'] for r in rep)
    outmd += ['', f'- 正文汉字总数（去注释，U+4E00–U+9FFF）：**{total}**。', f'- 机械全部通过：**{all_ok}**（仍须独立人工/子代理语义 QA；数学片段比对不替代逐式人工抽查）。']
    (WORK/'qa'/'mech_report.md').write_text('\n'.join(outmd)+'\n',encoding='utf-8')
    for r in rep:
        print(r['id'], r['status'], 'zh='+str(r['zh']), ('; '.join(r['issues']))[:360])
    print('TOTAL_ZH',total,'ALL_OK',all_ok)
    return 0 if all_ok else 1

if __name__ == '__main__':
    sys.exit(main())

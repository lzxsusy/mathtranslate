#!/usr/bin/env python
# -*- coding: utf-8 -*-
r"""
parse_tex.py —— 把 LaTeX 讲义解析成「语义单元（unit）」。

原型已能正确处理 SY08-02；本版扩展到 08_source_code 的 122 个有 .tex 的项目：
  * 作品发现 / 主文件探测 / \input 递归展开（含跨目录、无 documentclass 的碎片工程）
  * 两种定理编号：显式参数（\newenvironment{theorem}[2][]、\DeclareThmEnv、num-first）
    与 amsthm / numberwithin / elegantbook 计数器推演（confidence=simulated）
  * 页映射：% [原文 p.N]、原书 p.N、PDF p.N（原书 p.N）、\SourcePage{N} 等变体
  * 命令清洗（保留 $...$ / \[...\] 数学原样）：\yizhu、\termitem、\concept、
    \chapterreview、\takeaway、\emph/\textbf、\ref/\eqref 等
  * 文本段（块环境之间）→ kind:"text"
  * 多 main 文档按路径顺序拼接；同一 work 内 uid 稳定去重
  * 全流程无时间戳、无随机、无绝对路径 → 幂等

用法：
  python parse_tex.py --work-dir <作品目录> --work SY08-02 --title 凝聚层的导出范畴 --out units.jsonl
"""
import argparse
import json
import os
import re
import sys
from collections import Counter
import bisect

CJK = re.compile(r'[\u3400-\u4dbf\u4e00-\u9fff]')

# ---------------------------------------------------------------------------
# 环境名 → kind
# ---------------------------------------------------------------------------
ENV_KIND = {
    'theorem': 'theorem', 'theoremp': 'theorem', 'thm': 'theorem', 'thmp': 'theorem',
    'proposition': 'proposition', 'propositionp': 'proposition',
    'prop': 'proposition', 'propp': 'proposition',
    'lemma': 'lemma', 'lemmap': 'lemma', 'lem': 'lemma',
    'corollary': 'corollary', 'corollaryp': 'corollary', 'cor': 'corollary',
    'definition': 'definition', 'definitionp': 'definition',
    'defn': 'definition', 'def': 'definition', 'defp': 'definition',
    'example': 'example', 'examplep': 'example', 'ex': 'example', 'exam': 'example',
    'remark': 'remark', 'remarkp': 'remark', 'rem': 'remark', 'rmk': 'remark',
    'wrem': 'remark', 'note': 'remark', 'annote': 'remark', 'annotation': 'remark',
    'observation': 'remark', 'motivation': 'remark', 'idea': 'remark',
    'conjecture': 'conjecture', 'conj': 'conjecture',
    'question': 'question', 'problem': 'problem', 'assumption': 'assumption',
    'fact': 'fact', 'claim': 'claim', 'property': 'proposition',
    'exercise': 'exercise', 'wexam': 'exercise',
    'notation': 'notation', 'hypothesis': 'hypothesis',
    'proof': 'proof', 'proofp': 'proof',
}
# 定理类（参与「前一个定理」归属、statement/ref 计数）
STATEMENT_KINDS = {'theorem', 'proposition', 'lemma', 'corollary', 'definition',
                   'example', 'remark', 'notation', 'conjecture', 'question',
                   'problem', 'assumption', 'fact', 'claim', 'exercise',
                   'hypothesis'}
NUMBERED_KINDS = STATEMENT_KINDS | {'proof'}
EQUATION_ENVS = {'equation', 'align', 'gather', 'multline', 'eqnarray',
                 'alignat', 'flalign'}
# 直接丢弃的排版环境（不产生 unit，避免 TikZ/表格源码污染检索）
DROP_ENVS = {'figure', 'figure*', 'tikzpicture', 'tikzcd', 'table', 'table*',
             'longtable', 'verbatim', 'lstlisting', 'minted', 'comment'}
SEC_LEVEL = {'chapter': 0, 'section': 1, 'subsection': 2, 'subsubsection': 3}
KIND_LABEL_ZH = {
    'theorem': '定理', 'proposition': '命题', 'lemma': '引理', 'corollary': '推论',
    'definition': '定义', 'example': '例', 'remark': '注', 'conjecture': '猜想',
    'notation': '记号', 'question': '问题', 'problem': '问题', 'assumption': '假设',
    'fact': '事实', 'claim': '断言', 'exercise': '练习', 'hypothesis': '假设',
}
LABEL_TO_KIND = {
    '定理': 'theorem', '命题': 'proposition', '引理': 'lemma', '推论': 'corollary',
    '定义': 'definition', '例': 'example', '注': 'remark', '注记': 'remark',
    '猜想': 'conjecture', '练习': 'exercise', '习题': 'exercise',
    '假设': 'assumption', '性质': 'proposition', '事实': 'fact',
    '断言': 'claim', '问题': 'problem', '公式': 'equation', '式': 'equation',
}
KIND_TO_LABEL = {v: k for k, v in LABEL_TO_KIND.items()}

STOP_WORDS = {'in', 'of', 'and', 'the', 'a', 'an', 'for', 'on', 'to', 'with',
              'by', 'from', 'at', 'as', 'is', 'are', 'be', 'or'}

# 页标记：按优先级匹配注释段
PAGE_COMMENT_RES = [
    (re.compile(r'原文\s*PDF\s*第\s*(\d+)\s*页[（(]\s*印刷页\s*(\d+)'), 2),
    (re.compile(r'PDF\s*p\.\s*(\d+)\s*[（(]\s*原书\s*p?\.?\s*(\d+)'), 2),
    (re.compile(r'原书\s*pp?\.\s*(\d+)'), 1),
    (re.compile(r'原文\s*pp?\.\s*(\d+)'), 1),
    (re.compile(r'原文\s*第\s*(\d+)\s*页'), 1),
    (re.compile(r'图[：:]\s*原书\s*p\.\s*(\d+)'), 1),
    (re.compile(r'原文\s*PDF\s*第\s*(\d+)\s*页'), 1),
]


# ---------------------------------------------------------------------------
# 基础工具
# ---------------------------------------------------------------------------
_READ_CACHE = {}
_READ_BYTES = [0]
_READ_MAX = 256 * 1024 * 1024


def read_text(path):
    key = os.path.normpath(path)
    t = _READ_CACHE.get(key)
    if t is not None:
        return t
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        t = f.read()
    if len(t) <= 1024 * 1024 and _READ_BYTES[0] + len(t) <= _READ_MAX:
        _READ_CACHE[key] = t
        _READ_BYTES[0] += len(t)
    return t


def strip_comments(raw):
    r"""把 % 注释换成等长空格（保留偏移），同时抽取页标记 [(pos, page)]。"""
    marks = []
    out = list(raw)
    i = 0
    n = len(raw)
    while i < n:
        c = raw[i]
        if c == '\\':
            i += 2
            continue
        if c == '%':
            j = raw.find('\n', i)
            if j < 0:
                j = n
            seg = raw[i:j]
            for rx, grp in PAGE_COMMENT_RES:
                m = rx.search(seg)
                if m:
                    try:
                        marks.append((i + m.start(), int(m.group(grp))))
                    except (ValueError, IndexError):
                        pass
                    break
            for k in range(i, j):
                out[k] = ' '
            i = j
        else:
            i += 1
    return ''.join(out), marks


INPUT_BRACE_RE = re.compile(r'\\(?:input|include|InputIfFileExists)\s*\{([^}]+)\}')
INPUT_BARE_RE = re.compile(r'^\s*\\input\s+([^\s{}%]+)')


def _resolve_tex(base, name):
    name = name.strip()
    cands = [name]
    if not name.lower().endswith('.tex'):
        cands.append(name + '.tex')
    for c in cands:
        p = os.path.join(base, c)
        if os.path.isfile(p):
            return os.path.normpath(p)
    return None


def detect_input_aliases(tex_files):
    r"""识别 \newcommand{\frag}[1]{\input{sections/#1}} 这类包装命令。"""
    out = {}
    for p in tex_files:
        try:
            txt = read_text(p)
        except OSError:
            continue
        for m in re.finditer(r'\\(?:re)?newcommand\s*\{?\\([A-Za-z@]+)\}?\s*\[1\]\s*\{', txt):
            try:
                body, _ = read_group(txt, m.end() - 1)
            except (AssertionError, IndexError):
                continue
            mm = re.search(r'\\input\s*\{([^{}]*?)#1', body)
            if mm and '#1' in body:
                out.setdefault(m.group(1), mm.group(1))
    return out


def detect_section_macros(tex_files):
    r"""识别 \newcommand{\\SEC}[2]{\\section*{#1\\quad #2}} 这类自定义章节命令。"""
    out = {}
    for p in tex_files:
        try:
            txt = read_text(p)
        except OSError:
            continue
        for m in re.finditer(r'\\(?:re)?newcommand\s*\{?\\([A-Za-z@]+)\}?\s*\[\d\]\s*\{', txt):
            try:
                body, _ = read_group(txt, m.end() - 1)
            except (AssertionError, IndexError):
                continue
            if '#1' not in body:
                continue
            mm = re.search(r'\\(chapter|section|subsection|subsubsection)(?![A-Za-z])', body)
            if mm:
                out.setdefault(m.group(1), SEC_LEVEL[mm.group(1)])
    return out


def _cmd_re(macros=None):
    mac = ''
    if macros:
        mac = r'|\\(?P<mac>%s)(?![A-Za-z])' % '|'.join(
            sorted(macros, key=len, reverse=True))
    return re.compile(
        r'\\(?P<sec>chapter|section|subsection|subsubsection)(?![A-Za-z])(?P<star>\*?)'
        r'|\\(?P<review>chapterreview)(?![A-Za-z])'
        r'|\\(?P<appendix>appendix)(?![A-Za-z])'
        r'|\\(?P<front>frontmatter|mainmatter|backmatter)(?![A-Za-z])'
        r'|\\(?P<takeaway>takeaway)(?![A-Za-z])'
        r'|\\(?P<concept>concept)(?![A-Za-z])'
        r'|\\(?P<bdsec>bdsec)(?![A-Za-z])'
        r'|\\(?P<bdp>bdp)(?![A-Za-z])'
        r'|\\(?P<srcpage>SourcePage|srcpage)(?![A-Za-z])'
        r'|\\(?P<part>part)(?![A-Za-z])' + mac)


def expand_inputs(path, depth=0, seen=None, aliases=None):
    r"""按 \input / \include / \InputIfFileExists 的文档顺序递归展开。"""
    if seen is None:
        seen = set()
    aliases = aliases or {}
    seen.add(os.path.normpath(path))
    if depth > 10:
        return []
    try:
        text = read_text(path)
    except OSError:
        return []
    base = os.path.dirname(path)
    out = []
    for ln, line in enumerate(text.split('\n'), 1):
        stripped = line.lstrip()
        if stripped.startswith('%'):
            out.append((path, ln, line))
            continue
        target = None
        m = INPUT_BRACE_RE.search(line)
        if m:
            target = _resolve_tex(base, m.group(1))
        else:
            m = INPUT_BARE_RE.match(line)
            if m:
                target = _resolve_tex(base, m.group(1))
        if target is None and aliases:
            for nm, prefix in aliases.items():
                am = re.search(r'\\' + re.escape(nm) + r'\s*\{([^}]+)\}', line)
                if am:
                    target = _resolve_tex(base, prefix + am.group(1))
                    break
        if target and os.path.normpath(target) not in seen:
            out.extend(expand_inputs(target, depth + 1, seen, aliases))
            continue
        out.append((path, ln, line))
    return out


def join_lines(chunks):
    """拼成单字符串，同时保留 (offset -> (file, line)) 映射。"""
    parts = []
    pos = 0
    offsets = []
    for f, ln, line in chunks:
        offsets.append((pos, f, ln))
        parts.append(line)
        pos += len(line) + 1
    return '\n'.join(parts), offsets


def file_line_at(offsets, pos):
    if not offsets:
        return '', 0
    lo, hi = 0, len(offsets) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if offsets[mid][0] <= pos:
            lo = mid
        else:
            hi = mid - 1
    return offsets[lo][1], offsets[lo][2]


def read_group(s, i):
    """s[i] == '{'；返回 (内容, 结束后的下标)。"""
    assert s[i] == '{'
    depth = 0
    j = i
    while j < len(s):
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    return s[i + 1:], len(s)


def read_opt(s, i):
    """可选参数 [...]；没有则返回 (None, i)。"""
    if i >= len(s) or s[i] != '[':
        return None, i
    depth = 0
    bdepth = 0
    j = i + 1
    while j < len(s):
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            bdepth += 1
        elif c == '}':
            bdepth -= 1
        elif c == '[' and bdepth == 0:
            depth += 1
        elif c == ']' and bdepth == 0:
            if depth == 0:
                return s[i + 1:j], j + 1
            depth -= 1
        j += 1
    return None, i


def skip_ws(s, i):
    n = len(s)
    while i < n and s[i] in ' \t\n':
        i += 1
    return i


def norm_space(t):
    t = t.replace('\r', '')
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r' *\n *', '\n', t)
    t = re.sub(r'\n{2,}', '\n', t)
    return t.strip()


NUMBER_RE = re.compile(r'^[A-Z]{0,2}\d+(?:[.\-]\d+)*[a-z]?\'?$|^[A-Z]{1,3}(?:\.\d+)+$|^[A-Z]{1,3}$')


def is_number(s):
    s = (s or '').strip().rstrip('.')
    if not s or len(s) > 24:
        return False
    return bool(NUMBER_RE.match(s)) and any(ch.isdigit() for ch in s)


# ---------------------------------------------------------------------------
# 数学保护 + 文本清洗
# ---------------------------------------------------------------------------
MATH_RE = re.compile(
    r'(\$\$.*?\$\$|\$[^$]*\$|\\\[.*?\\\]|\\\(.*?\\\)'
    r'|\\begin\{(?:equation|align|gather|multline|eqnarray|alignat|flalign)\*?\}.*?'
    r'\\end\{(?:equation|align|gather|multline|eqnarray|alignat|flalign)\*?\})',
    re.S)

UNWRAP = ('emph', 'textbf', 'textit', 'textsf', 'texttt', 'textrm', 'textnormal',
          'text', 'mbox', 'underline', 'uline', 'hl', 'ensuremath', 'textsuperscript',
          'textsubscript', 'bm', 'boldsymbol', 'mathrm', 'mathbf', 'mathit',
          'textup', 'textsl', 'textsc', 'fbox', 'framebox', 'makebox', 'parbox')
CITE_RE = re.compile(r'\\cite[tp]?\*?(?:\[[^\]]*\])*\s*\{([^}]*)\}')
REF_CMD_RE = re.compile(r'\\(?:ref|eqref|autoref|pageref)\s*\{([^}]*)\}')
FOOTNOTE_RE = re.compile(r'\\footnote\s*\{')
DROP_ARG = ('vspace', 'hspace', 'setlength', 'addtolength', 'setcounter',
            'addtocounter', 'renewcommand', 'newcommand', 'providecommand', 'def',
            'let', 'usepackage', 'documentclass', 'geometry', 'fontsize',
            'baselineskip', 'parskip', 'linespread', 'raisebox', 'scalebox',
            'resizebox', 'rule', 'cline', 'multicolumn', 'bibliography',
            'bibliographystyle', 'includegraphics', 'caption', 'centering',
            'clearpage', 'newpage', 'cleardoublepage', 'tableofcontents',
            'maketitle', 'pagestyle', 'thispagestyle', 'addcontentsline',
            'setboolean', 'newboolean', 'DeclareMathOperator', 'newtheorem',
            'newenvironment', 'tikzset', 'usetikzlibrary', 'pgfmathsetmacro')


def _unwrap_cmd(s, name):
    """把 \name{...} 去壳，返回新串；没有则原样。"""
    pat = re.compile(r'\\' + re.escape(name) + r'\*?\s*\{')
    for _ in range(4):
        m = pat.search(s)
        if not m:
            break
        # 允许 \name[opt]{...}
        p = m.end() - 1
        inner, end = read_group(s, p)
        s = s[:m.start()] + inner + s[end:]
    return s


def _drop_arg_cmd(s, name):
    pat = re.compile(r'\\' + re.escape(name) + r'\*?\s*(?:\[[^\]]*\])?\s*\{')
    for _ in range(3):
        m = pat.search(s)
        if not m:
            break
        _inner, end = read_group(s, m.end() - 1)
        s = s[:m.start()] + s[end:]
    return s


def _clean_outside(s):
    s = s.replace('\\$', '\x00DOLLAR\x00')
    s = re.sub(r'\\(?:begin|end)\s*\{[^}]*\}(?:\s*\[[^\]]*\])?', ' ', s)
    s = REF_CMD_RE.sub(lambda m: '@@REF:%s@@' % m.group(1), s)
    s = CITE_RE.sub(lambda m: '[' + m.group(1).replace(',', ', ') + ']', s)
    s = re.sub(r'\\label\s*\{[^}]*\}', '', s)
    s = re.sub(r'\\index\s*\{[^}]*\}', '', s)
    s = re.sub(r'\\SourcePage\s*\{[^}]*\}', '', s)
    s = re.sub(r'\\yizhuRef\s*\{([^}]*)\}', r'（译注 \1）', s)
    s = re.sub(r'\\termitem\s*\{([^}]*)\}\s*\{([^}]*)\}', r'\1（\2）', s)
    # \textcolor{color}{content} / \href{url}{text} / \texorpdfstring{tex}{pdf}
    for name in ('textcolor', 'href', 'texorpdfstring', 'hyperref', 'colorbox'):
        pat = re.compile(r'\\' + name + r'\s*\{')
        for _ in range(3):
            m = pat.search(s)
            if not m:
                break
            _a, p1 = read_group(s, m.end() - 1)
            p2 = skip_ws(s, p1)
            if p2 < len(s) and s[p2] == '{':
                b, p3 = read_group(s, p2)
            else:
                b, p3 = '', p2
            s = s[:m.start()] + b + s[p3:]
    # \footnote{...} → （...）
    while True:
        m = FOOTNOTE_RE.search(s)
        if not m:
            break
        inner, end = read_group(s, m.end() - 1)
        s = s[:m.start()] + '（' + inner + '）' + s[end:]
    for name in UNWRAP:
        s = _unwrap_cmd(s, name)
    # \addcontentsline{toc}{chapter}{标题} → 标题
    for _ in range(6):
        m = re.search(r'\\addcontentsline\s*\{[^}]*\}\s*\{[^}]*\}\s*\{', s)
        if not m:
            break
        inner, e = read_group(s, m.end() - 1)
        s = s[:m.start()] + inner + s[e:]
    # 黑名单命令：连参数一起删
    drop_pat = re.compile(r'\\(?:' + '|'.join(map(re.escape, DROP_ARG)) +
                          r')(?![A-Za-z])\*?\s*(?:\[[^\]]*\])?\s*\{')
    for _ in range(200):
        m = drop_pat.search(s)
        if not m:
            break
        _inner, e = read_group(s, m.end() - 1)
        s = s[:m.start()] + s[e:]
    # 其余命令：只删命令名（保留其后的 {...} 内容）
    s = re.sub(r'\\([A-Za-z@]+)\*?', '', s)
    s = re.sub(r'\\\\\s*\[[^\]]*\]', '\n', s)
    s = s.replace('\\item', ' • ')
    s = s.replace('\\\\', '\n')
    s = re.sub(r'\\(par|noindent|indent|medskip|bigskip|smallskip|newline|linebreak|'
               r'centering|raggedright|raggedleft|hfill|vfill|quad|qquad|,|;|:|!| )', ' ', s)
    s = s.replace('~', ' ')
    s = s.replace('{', '').replace('}', '')
    s = s.replace('\x00DOLLAR\x00', '$')
    s = s.replace('\\%', '%').replace('\\&', '&').replace('\\_', '_')
    s = s.replace('\\#', '#')
    return s


def clean_text(s):
    """清洗一段 LaTeX，保留 $...$ / \\[...\\] 数学原样。"""
    if not s:
        return ''
    parts = []
    last = 0
    for m in MATH_RE.finditer(s):
        parts.append(_clean_outside(s[last:m.start()]))
        parts.append(m.group(0))
        last = m.end()
    parts.append(_clean_outside(s[last:]))
    t = ''.join(parts)
    t = t.replace('\r', '')
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r' *\n *', '\n', t)
    t = re.sub(r'\n{3,}', '\n\n', t)
    t = t.strip()
    return t


def first_sentence(text, limit=160):
    t = (text or '').strip()
    if not t:
        return ''
    m = re.search(r'[。！？!?；;]', t)
    if m and m.end() <= limit * 2:
        return t[:m.end()].strip()
    return t[:limit].strip()


# ---------------------------------------------------------------------------
# 环境 / 文档类 / 计数器声明
# ---------------------------------------------------------------------------
def kind_of(env_name):
    base = env_name.rstrip('*')
    return ENV_KIND.get(base) or ENV_KIND.get(base.lower())


def detect_documentclass(tex_files):
    for p in tex_files:
        try:
            txt = read_text(p)
        except OSError:
            continue
        m = re.search(r'\\documentclass\s*(?:\[([^\]]*)\])?\s*\{([^}]+)\}', txt)
        if m:
            opts = [x.strip() for x in (m.group(1) or '').split(',') if x.strip()]
            return m.group(2).strip(), opts
    return '', []


def _kind_from_label(label):
    label = (label or '').strip()
    for zh, k in LABEL_TO_KIND.items():
        if zh in label:
            return k
    low = label.lower()
    for en, k in (('theorem', 'theorem'), ('proposition', 'proposition'),
                  ('lemma', 'lemma'), ('corollary', 'corollary'),
                  ('definition', 'definition'), ('example', 'example'),
                  ('remark', 'remark'), ('conjecture', 'conjecture'),
                  ('proof', 'proof')):
        if en in low:
            return k
    return None


def detect_specs(tex_files):
    """扫描全部 .tex/.sty/.cls，得到环境 → 编号规则。"""
    specs = {}

    def put(name, **kw):
        base = name.rstrip('*')
        cur = specs.setdefault(base, {'kind': kind_of(base), 'nargs': 0,
                                      'mode': None, 'scope': None, 'share': None,
                                      'numbered': True})
        for k, v in kw.items():
            if v is not None:
                cur[k] = v
        if not cur.get('kind'):
            cur['kind'] = kind_of(base)

    for p in tex_files:
        try:
            txt = read_text(p)
        except OSError:
            continue
        if not txt:
            continue
        for m in re.finditer(
                r'\\newenvironment\s*\{([^}]+)\}\s*(?:\[(\d+)\])?\s*(?:\[([^\]]*)\])?', txt):
            name = m.group(1)
            nargs = int(m.group(2) or 0)
            default = m.group(3)
            kind = kind_of(name)
            if kind is None:
                continue
            mode = None
            if nargs >= 1:
                mode = 'opt_first' if (default is not None and nargs >= 2) else 'num_first'
            put(name, kind=kind, nargs=nargs, mode=mode)
        for m in re.finditer(
                r'\\newtheorem\s*(\*?)\s*\{([^}]+)\}\s*(?:\[([^\]]+)\])?\s*\{([^}]*)\}\s*(?:\[([^\]]+)\])?',
                txt):
            star, name, share, label, scope = m.groups()
            kind = _kind_from_label(label) or kind_of(name)
            if kind is None:
                continue
            put(name, kind=kind, numbered=(star != '*'), scope=scope,
                share=share, mode='counter')
        for m in re.finditer(r'\\elegantnewtheorem\s*\{([^}]+)\}\s*\{([^}]*)\}', txt):
            name, label = m.groups()
            put(name, kind=_kind_from_label(label) or kind_of(name), mode='counter')
        for m in re.finditer(r'\\DeclareThmEnv\s*\{([^}]+)\}\s*\{([^}]*)\}', txt):
            name, label = m.groups()
            put(name, kind=_kind_from_label(label) or kind_of(name),
                nargs=2, mode='num_first')
        for m in re.finditer(r'\\NewDocumentEnvironment\s*\{([^}]+)\}\s*\{([^}]*)\}', txt):
            name, sig = m.groups()
            kind = kind_of(name)
            if kind is None:
                continue
            if re.search(r'\bm\b', sig) and re.search(r'\bo\b', sig):
                put(name, kind=kind, nargs=2, mode='num_first')
            elif re.search(r'\bm\b', sig):
                put(name, kind=kind, nargs=1, mode='num_first')
        for m in re.finditer(r'\\numberwithin\s*\{([^}]+)\}\s*\{([^}]+)\}', txt):
            name, scope = m.groups()
            if name in specs or kind_of(name):
                put(name, scope=scope, mode='counter')
        # 一些工程把 theorem 的编号写死在 \the<counter> 里
        for m in re.finditer(r'\\renewcommand\s*\{?\\the([A-Za-z@]+)\}?\s*\{([^}]*)\}', txt):
            name, body = m.groups()
            if name in specs and ('section' in body or 'chapter' in body):
                put(name, scope='section' if 'section' in body else 'chapter',
                    mode='counter')

    # 共享计数器：继承目标环境的 scope
    for name, sp in specs.items():
        sh = sp.get('share')
        if sh and sh in specs:
            if sp.get('scope') is None:
                sp['scope'] = specs[sh].get('scope')
            if not sp.get('kind'):
                sp['kind'] = specs[sh].get('kind')
    return specs


def apply_class_defaults(specs, class_name, options):
    """elegantbook / book 类内置定理环境。"""
    if 'elegantbook' not in class_name.lower():
        return
    scope = None
    if any(o.startswith('thmcnt=') and o.split('=', 1)[1] == 'section' for o in options):
        scope = 'section'
    elif any(o.startswith('thmcnt=') and o.split('=', 1)[1] == 'chapter' for o in options):
        scope = 'chapter'
    shared = '__elegant__' if any(o == 'usesamecnt' for o in options) else None
    for name, kind in (('theorem', 'theorem'), ('definition', 'definition'),
                       ('lemma', 'lemma'), ('proposition', 'proposition'),
                       ('corollary', 'corollary'), ('example', 'example'),
                       ('exercise', 'exercise'), ('problem', 'problem'),
                       ('remark', 'remark'), ('note', 'remark'),
                       ('conjecture', 'conjecture'), ('property', 'proposition'),
                       ('claim', 'claim'), ('assumption', 'assumption')):
        sp = specs.setdefault(name, {'kind': kind, 'nargs': 0, 'mode': 'counter',
                                     'scope': None, 'share': None, 'numbered': True})
        sp['kind'] = sp.get('kind') or kind
        if sp.get('mode') != 'explicit':
            sp['mode'] = 'counter'
        if sp.get('scope') is None:
            sp['scope'] = scope
        if shared and not sp.get('share'):
            sp['share'] = shared


# ---------------------------------------------------------------------------
# 文本清洗后的 ref（正文里的「定理 3.2.1」「式 (30)」）
# ---------------------------------------------------------------------------
TEXT_REF_RE = re.compile(
    r'(定理|命题|引理|推论|定义|例|注记|注|猜想|练习|习题|假设|性质|事实|断言|问题)\s*'
    r'[（(]?([A-Z]{0,2}\d+(?:\.\d+)*)[）)]?')
EQ_REF_RE = re.compile(r'(?:式|公式)\s*[（(](\d+(?:\.\d+)*)[）)]')


# ---------------------------------------------------------------------------
# Builder
# ---------------------------------------------------------------------------
def _section_number(counters, appendix, has_chapter, secdepth, level, starred):
    """推进章节计数器并返回编号；starred 不计数、返回 None。"""
    if starred:
        return None
    if level == 0:
        counters['ch'] = counters.get('ch', 0) + 1
        for i in (1, 2, 3):
            counters['s%d' % i] = 0
        n = counters['ch']
        if appendix:
            return chr(ord('A') + n - 1) if n <= 26 else 'A%d' % n
        return str(n)
    counters['s%d' % level] = counters.get('s%d' % level, 0) + 1
    for i in range(level + 1, 4):
        counters['s%d' % i] = 0
    if level > secdepth:
        return None
    ch = counters.get('ch', 0)
    if appendix:
        chl = chr(ord('A') + ch - 1) if ch <= 26 else 'A%d' % ch
    else:
        chl = str(ch)
    parts = [chl]
    for i in range(1, level + 1):
        parts.append(str(counters.get('s%d' % i, 0)))
    if not has_chapter:
        parts = parts[1:]
    return '.'.join(parts)


FRONT_TEXT_RE = re.compile(r'译者说明|译本说明|本卷译自|出版信息|版权所有|图书在版编目|^目\s*录$')


def _is_front_text(t):
    """封面/译者说明等前置页：有 \\chapter 的书在第一章前丢弃。"""
    if FRONT_TEXT_RE.search(t):
        return True
    cjk = len(CJK.findall(t))
    latin = len(re.findall(r'[A-Za-z]{2,}', t))
    return len(t) < 220 and cjk <= 6 and latin >= 8


class Builder:
    def __init__(self, work, title, specs, class_name, options, secdepth):
        self.work = work
        self.title = title
        self.specs = specs
        self.class_name = class_name
        self.options = options
        self.secdepth = secdepth
        self.units = []
        self.seq = 0
        self.ordinals = Counter()
        self.warnings = []
        self.labels = {}
        self.doc_index = 0
        self.section_macros = {}
        # 每个文档重置
        self.stack = []
        self.counters = {}
        self.appendix = False
        self.page = None
        self.has_chapter = False
        self.in_front = False
        self.page_marks = []
        self.all_pages = []
        self.sec_events = []
        self.doc_base = 0
        self.last_stmt = None
        self.last_section = None
        self.para_marks = []

    # ---------- 编号 ----------
    def sec_num(self, level):
        # 每级 num 已是完整编号（3、3.2），取最深一级，不能再拼接
        for s in reversed(self.stack[:level + 1]):
            if s.get('num'):
                return s['num']
        return ''

    def chap_label(self, n):
        if n <= 26:
            return chr(ord('A') + n - 1)
        return 'A%d' % n

    def section_number(self, level, starred):
        return _section_number(self.counters, self.appendix, self.has_chapter,
                               self.secdepth, level, starred)

    def next_theorem_number(self, env):
        base = env.rstrip('*')
        sp = self.specs.get(base) or {}
        if sp.get('mode') in ('opt_first', 'num_first') or sp.get('numbered') is False:
            return None, 'heuristic'
        key = sp.get('share') or base
        scope = sp.get('scope')
        if scope == 'section':
            anchor = self.sec_num(1)
        elif scope == 'chapter':
            anchor = self.sec_num(0)
        else:
            anchor = ''
        prev = self.counters.get('thm:' + key)
        if prev and prev[0] == anchor:
            n = prev[1] + 1
        else:
            n = 1
        self.counters['thm:' + key] = (anchor, n)
        if anchor:
            return anchor + '.' + str(n), 'simulated'
        return str(n), 'simulated'

    def context(self):
        stack = self.stack
        chapter = None
        if stack and stack[0].get('level') == 0 and stack[0].get('title'):
            chapter = {'num': stack[0].get('num'), 'title': stack[0].get('title')}
        if stack:
            snum = self.sec_num(1)
            stitle = stack[1]['title'] if len(stack) > 1 else stack[0]['title']
            section = {'num': snum, 'title': stitle,
                       'path': [s['title'] for s in stack]}
        else:
            section = None
        return chapter, section

    def page_span(self, start, end):
        ps = pe = None
        for off, pg in self.page_marks:
            if off <= start:
                ps = pg
            else:
                break
        for off, pg in self.page_marks:
            if off <= end:
                pe = pg
            else:
                break
        if ps is None:
            ps = pe
        if pe is None:
            pe = ps
        return {'start': ps, 'end': pe}

    def add(self, kind, start, end, text, *, number=None, name=None, label=None,
            statement=None, summary=None, confidence='heuristic', level=None,
            extra=None, labels=None):
        f0, l0 = file_line_at(self.offsets, start)
        f1, l1 = file_line_at(self.offsets, end)
        u = {
            'work': self.work,
            'work_title': self.title,
            'kind': kind,
            'number': number,
            'label': label,
            'name': name,
            'chapter': None,
            'section': None,
            'page': {'start': None, 'end': None},
            'src': {
                'file': os.path.relpath(f0, self.work_dir).replace('\\', '/'),
                'line': l0,
                'end_file': os.path.relpath(f1, self.work_dir).replace('\\', '/')
                if f1 else None,
                'end_line': l1,
            },
            'text': text,
            'statement': statement if statement is not None else text,
            'summary': summary if summary is not None else first_sentence(text),
            'keywords': [],
            'refs': [],
            'confidence': confidence,
            'structure_source': 'tex',
            '_start': self.doc_base + start,
            '_end': self.doc_base + end,
            '_seq': self.seq,
            '_labels': list(labels or []),
            '_refcand': [],
        }
        self.seq += 1
        if level is not None:
            u['level'] = level
        if extra:
            u.update(extra)
        self.units.append(u)
        return u

    # ---------- 解析 ----------
    def parse_document(self, chunks, offsets, clean, comment_marks, main_path):
        self.doc_index += 1
        self.doc_base = self.doc_index * 10 ** 9
        self.stack = []
        self.counters = {}
        self.appendix = False
        self.in_front = False
        self.last_stmt = None
        self.last_section = None
        self.has_chapter = bool(re.search(r'\\chapter(?![A-Za-z])', clean))
        if not ch_has_doc(clean):
            self.has_chapter = bool(re.search(r'\\chapter(?![A-Za-z])', clean))
        self.offsets = offsets
        self.work_dir = self.work_dir
        doc_start = clean.find('\\begin{document}')
        if doc_start < 0:
            doc_start = 0
        doc_end = clean.rfind('\\end{document}')
        if doc_end < 0:
            doc_end = len(clean)
        mainmatter = '\\mainmatter' in clean[doc_start:doc_end]
        frontmatter = '\\frontmatter' in clean[doc_start:doc_end]
        use_front = mainmatter and frontmatter

        self.page_marks = sorted([(off + self.doc_base, pg) for off, pg in
                                  comment_marks + self._sourcepage_marks(clean, doc_start)])
        # 源页标记里若同一位置重复，保留第一个
        dedup = {}
        for off, pg in self.page_marks:
            dedup.setdefault(off, pg)
        self.page_marks = sorted(dedup.items())

        consumed = []           # (start, end) 已被 unit 占用
        events = []             # 结构事件
        sec_events = []         # (pos, snapshot, last_section, in_front)
        para_marks = []         # (pos, number) \bdp

        def covered(pos):
            for s, e in consumed[-8:]:
                if s <= pos < e:
                    return True
            return False

        def add_consumed(s, e):
            consumed.append((s, e))

        cmd_re = _cmd_re(self.section_macros)

        # ---- 第 0 遍：章节结构（给环境 pass 提供编号上下文）----
        struct_events = []      # (pos_abs, snapshot, in_front)
        st_cnt = {}
        st_stack = []
        st_app = False
        st_front = False
        for m in cmd_re.finditer(clean):
            pos = m.start()
            if pos < doc_start or pos >= doc_end:
                continue
            gd = m.groupdict()
            if gd.get('sec'):
                level = SEC_LEVEL[gd['sec']]
                starred = gd.get('star') == '*'
                if use_front and st_front:
                    continue
                num = _section_number(st_cnt, st_app, self.has_chapter,
                                      self.secdepth, level, starred)
                if not starred:
                    st_stack = [x for x in st_stack if x['level'] < level]
                    st_stack.append({'num': num, 'title': '', 'level': level})
                struct_events.append((self.doc_base + pos,
                                      [dict(x) for x in st_stack], st_front))
            elif gd.get('appendix'):
                st_app = True
                st_cnt['ch'] = 0
            elif gd.get('front'):
                if use_front:
                    st_front = (gd['front'] == 'frontmatter')
                struct_events.append((self.doc_base + pos,
                                      [dict(x) for x in st_stack], st_front))
            elif gd.get('bdsec'):
                p = skip_ws(clean, m.end())
                if p < len(clean) and clean[p] == '{':
                    grp, _p2 = read_group(clean, p)
                    raw = clean_text(grp)
                    mm = re.match(r'^\s*([A-Z]?\d+(?:\.\d+)*)\.?\s+(.*)$', raw, re.S)
                    num = mm.group(1) if mm else None
                    st_stack = [x for x in st_stack if x['level'] < 1]
                    st_stack.append({'num': num, 'title': '', 'level': 1})
                    struct_events.append((self.doc_base + pos,
                                          [dict(x) for x in st_stack], st_front))
            elif gd.get('mac'):
                level = self.section_macros[gd['mac']]
                if use_front and st_front:
                    continue
                p = skip_ws(clean, m.end())
                if p >= len(clean) or clean[p] != '{':
                    continue
                grp, p2 = read_group(clean, p)
                num = norm_space(clean_text(grp)).rstrip('.')
                st_stack = [x for x in st_stack if x['level'] < level]
                st_stack.append({'num': num or None, 'title': '', 'level': level})
                struct_events.append((self.doc_base + pos,
                                      [dict(x) for x in st_stack], st_front))
        struct_pos = [e[0] for e in struct_events]

        # ---- 第一遍：环境（定理/证明/公式/keytakeaways）----
        begin_re = re.compile(r'\\begin\s*\{([A-Za-z@]+)(\*?)\}')
        for m in begin_re.finditer(clean):
            pos = m.start()
            if pos < doc_start or pos >= doc_end:
                continue
            if covered(pos):
                continue
            # 用第 0 遍的章节快照确定编号上下文
            si = bisect.bisect_right(struct_pos, self.doc_base + pos) - 1
            if si >= 0:
                self.stack = [dict(x) for x in struct_events[si][1]]
                self.in_front = struct_events[si][2]
            else:
                self.stack = []
                self.in_front = False
            base = m.group(1)
            star = m.group(2) or ''
            name = base + star
            if use_front and self.in_front:
                em = find_env_end(clean, base, star, m.end())
                if em:
                    add_consumed(pos, em.end())
                continue
            if base in DROP_ENVS:
                endm = find_env_end(clean, base, star, m.end())
                if endm:
                    add_consumed(pos, endm.end())
                continue
            kind = kind_of(name)
            if base == 'yizhu':
                kind = 'remark'
            is_eq = base in EQUATION_ENVS and not star
            is_kt = base == 'keytakeaways'
            if kind is None and not is_eq and not is_kt:
                continue
            if is_eq:
                kind = 'equation'
            endm = find_env_end(clean, base, star, m.end())
            if endm is None:
                self.warnings.append('unclosed env %s at %s:%d' % (
                    name, os.path.relpath(file_line_at(offsets, pos)[0], self.work_dir),
                    file_line_at(offsets, pos)[1]))
                continue
            body_end = endm.start()
            p = skip_ws(clean, m.end())
            num = None
            nm = None
            confidence = 'heuristic'
            if is_kt:
                add_consumed(pos, endm.end())
                body = clean[p:body_end]
                summary = norm_space(clean_text(body))
                if self.last_section is not None:
                    self.last_section['summary'] = summary
                continue
            if base == 'yizhu':
                opt, p2 = read_opt(clean, p)
                if opt is not None:
                    nm = norm_space(clean_text(opt))
                    p = p2
                body = clean[p:body_end]
                confidence = 'exact'
            elif is_eq:
                body = clean[p:body_end]
                tm = re.search(r'\\tag\*?\s*\{([^}]*)\}', body)
                if tm:
                    num = tm.group(1).strip().rstrip('.')
                    confidence = 'exact'
                body = re.sub(r'\\tag\*?\s*\{[^}]*\}', '', body)
                if not body.strip():
                    continue
            elif kind == 'proof':
                opt, p2 = read_opt(clean, p)
                if opt is not None:
                    nm = norm_space(clean_text(opt))
                    p = p2
                body = clean[p:body_end]
                confidence = 'exact'
            else:
                # 可选名 + 显式编号（两种顺序都试）
                if p < len(clean) and clean[p] == '[':
                    opt, p2 = read_opt(clean, p)
                    if opt is not None:
                        nm = norm_space(clean_text(opt))
                        p = p2
                if p < len(clean) and clean[p] == '{':
                    grp, p2 = read_group(clean, p)
                    if is_number(grp):
                        num = grp.strip().rstrip('.')
                        p = p2
                        confidence = 'exact'
                    else:
                        # 第一个花括号是标题；第二个花括号可能是显式编号
                        nm = nm or norm_space(clean_text(grp))
                        p = p2
                        if p < len(clean) and clean[p] == '{':
                            g2, p3 = read_group(clean, p)
                            if is_number(g2):
                                num = g2.strip().rstrip('.')
                                p = p3
                                confidence = 'exact'
                if num is None and p < len(clean) and clean[p] == '[':
                    opt, p2 = read_opt(clean, p)
                    if opt is not None:
                        nm = nm or norm_space(clean_text(opt))
                        p = p2
                body = clean[p:body_end]
                if num is None:
                    if star:
                        # \begin{theorem*} 等星号环境不参与编号，也不推进计数器
                        num, confidence = None, 'heuristic'
                    else:
                        sp = self.specs.get(name) or self.specs.get(base) or {}
                        if sp.get('numbered') is False:
                            num, confidence = None, 'heuristic'
                        else:
                            num, confidence = self.next_theorem_number(base)
                # 正文开头的（小标题）
                if nm is None:
                    mm = re.match(r'^\s*[（(]([^）)]{1,40})[）)]\s*', body)
                    if mm:
                        nm = mm.group(1).strip()
                # 证明归属
                if kind in STATEMENT_KINDS:
                    pass
            text = clean_text(body)
            if not text:
                self.warnings.append('empty text env %s at %s:%d' % (
                    name, os.path.relpath(file_line_at(offsets, pos)[0], self.work_dir),
                    file_line_at(offsets, pos)[1]))
                add_consumed(pos, endm.end())
                continue
            labels = re.findall(r'\\label\s*\{([^}]*)\}', body)
            u = self.add(kind, pos, body_end, text, number=num, name=nm,
                         statement=text, confidence=confidence, labels=labels)
            self._collect_refcand(u, text)
            if kind == 'proof' and self.last_stmt is not None:
                u['proof_of'] = self.last_stmt['uid'] if 'uid' in self.last_stmt else None
                u['_proof_of_idx'] = self.last_stmt['_seq']
                self.last_stmt['_proved_by_idx'] = u['_seq']
            if kind in STATEMENT_KINDS:
                self.last_stmt = u
            add_consumed(pos, endm.end())

        # ---- 第二遍：章节 / review / concept / bdp / 页锚 ----
        # 环境 pass 结束时 stack 可能残留最后一个环境的快照，这里必须清空，
        # 否则 \frontmatter 前的 \chapter* 会继承附录编号（SY08-02 -> 附录 D）。
        self.stack = []
        cmd_re = _cmd_re(self.section_macros)
        for m in cmd_re.finditer(clean):
            pos = m.start()
            if pos < doc_start or pos >= doc_end or covered(pos):
                continue
            gd = m.groupdict()
            if gd.get('sec'):
                cmd = gd['sec']
                level = SEC_LEVEL[cmd]
                starred = gd.get('star') == '*'
                p = skip_ws(clean, m.end())
                short = None
                if p < len(clean) and clean[p] == '[':
                    opt, p2 = read_opt(clean, p)
                    if opt is not None:
                        short = norm_space(clean_text(opt))
                        p = p2
                p = skip_ws(clean, p)
                if p >= len(clean) or clean[p] != '{':
                    continue
                grp, p2 = read_group(clean, p)
                title = clean_text(grp) or short or ''
                if not title:
                    title = '（无标题）'
                # 章节后的 \label
                labels = []
                lm = re.match(r'\s*(?:\\label\s*\{([^}]*)\}\s*)+',
                              clean[p2:p2 + 300])
                if lm:
                    labels = re.findall(r'\\label\s*\{([^}]*)\}', lm.group(0))
                if use_front and self.in_front:
                    # frontmatter 内不产出 unit，也不入栈
                    add_consumed(pos, p2)
                    continue
                num = self.section_number(level, starred)
                if starred:
                    # 不入栈，但产出 section unit
                    chapter, section = self.context()
                    u = self.add('section', pos, p2, title, number=None, level=level,
                                 statement='', summary=short or '', confidence='heuristic',
                                 labels=labels)
                    if not self.in_front:
                        sec_events.append((self.doc_base + pos, self._snapshot(), self.last_section,
                                           self.in_front))
                    add_consumed(pos, p2)
                    continue
                self.stack = [s for s in self.stack if s['level'] < level]
                self.stack.append({'num': num, 'title': title, 'level': level})
                u = self.add('section', pos, p2, title, number=num, level=level,
                             statement='', summary=short or '',
                             confidence='exact' if num else 'heuristic', labels=labels)
                self.last_section = u
                sec_events.append((self.doc_base + pos, self._snapshot(), u, self.in_front))
                add_consumed(pos, p2)
            elif gd.get('mac'):
                level = self.section_macros[gd['mac']]
                p = skip_ws(clean, m.end())
                if p >= len(clean) or clean[p] != '{':
                    continue
                grp, p2 = read_group(clean, p)
                num = norm_space(clean_text(grp)).rstrip('.') or None
                p3 = skip_ws(clean, p2)
                title = ''
                if p3 < len(clean) and clean[p3] == '{':
                    grp2, p2 = read_group(clean, p3)
                    title = norm_space(clean_text(grp2))
                if use_front and self.in_front:
                    add_consumed(pos, p2)
                    continue
                self.stack = [s for s in self.stack if s['level'] < level]
                self.stack.append({'num': num, 'title': title, 'level': level})
                u = self.add('section', pos, p2, title or (num or ''), number=num,
                             level=level, statement='', summary='',
                             confidence='exact' if num else 'heuristic')
                self.last_section = u
                sec_events.append((self.doc_base + pos, self._snapshot(), u, self.in_front))
                add_consumed(pos, p2)
            elif gd.get('review'):
                p = skip_ws(clean, m.end())
                if p >= len(clean) or clean[p] != '{':
                    continue
                grp, p2 = read_group(clean, p)
                text = clean_text(grp)
                if not text:
                    add_consumed(pos, p2)
                    continue
                u = self.add('review', pos, p2, text, statement=text,
                             summary=first_sentence(text), confidence='exact')
                self._collect_refcand(u, text)
                add_consumed(pos, p2)
            elif gd.get('appendix'):
                self.appendix = True
                self.counters['ch'] = 0
                add_consumed(pos, m.end())
            elif gd.get('front'):
                which = gd['front']
                if use_front:
                    self.in_front = (which == 'frontmatter')
                sec_events.append((self.doc_base + pos, self._snapshot(),
                                   self.last_section, self.in_front))
                add_consumed(pos, m.end())
            elif gd.get('takeaway'):
                p = skip_ws(clean, m.end())
                if p >= len(clean) or clean[p] != '{':
                    continue
                grp, p2 = read_group(clean, p)
                text = norm_space(clean_text(grp))
                if text and self.last_section is not None:
                    old = self.last_section.get('summary') or ''
                    self.last_section['summary'] = text if not old else old
                add_consumed(pos, p2)
            elif gd.get('concept'):
                p = skip_ws(clean, m.end())
                args = []
                for _ in range(4):
                    p = skip_ws(clean, p)
                    if p < len(clean) and clean[p] == '{':
                        g, p = read_group(clean, p)
                        args.append(g)
                    else:
                        break
                if len(args) < 3:
                    add_consumed(pos, p)
                    continue
                zh, en, body = args[0], args[1], args[2]
                note = args[3] if len(args) > 3 else ''
                text = clean_text(body)
                if note:
                    text = text + '\n出处：' + clean_text(note)
                u = self.add('concept', pos, p, text, name=norm_space(clean_text(zh)),
                             statement=text, confidence='exact',
                             extra={'term': {'zh': norm_space(clean_text(zh)),
                                             'en': norm_space(en)}})
                u['keywords'].append({'zh': norm_space(clean_text(zh)),
                                      'en': norm_space(en), 'src': 'concept'})
                self._collect_refcand(u, text)
                add_consumed(pos, p)
            elif gd.get('bdsec'):
                p = skip_ws(clean, m.end())
                if p >= len(clean) or clean[p] != '{':
                    continue
                grp, p2 = read_group(clean, p)
                raw = clean_text(grp)
                mm = re.match(r'^\s*([A-Z]?\d+(?:\.\d+)*)\.?\s+(.*)$', raw, re.S)
                num = None
                title = raw
                if mm:
                    num = mm.group(1)
                    title = mm.group(2).strip()
                self.stack = [s for s in self.stack if s['level'] < 1]
                self.stack.append({'num': num, 'title': title, 'level': 1})
                u = self.add('section', pos, p2, title, number=num, level=1,
                             statement='', summary='', confidence='exact' if num else 'heuristic')
                self.last_section = u
                sec_events.append((self.doc_base + pos, self._snapshot(), u, self.in_front))
                add_consumed(pos, p2)
            elif gd.get('bdp'):
                p = skip_ws(clean, m.end())
                if p >= len(clean) or clean[p] != '{':
                    continue
                grp, p2 = read_group(clean, p)
                num = grp.strip().rstrip('.')
                para_marks.append((p2, num))
                add_consumed(pos, p2)
            elif gd.get('srcpage'):
                p = skip_ws(clean, m.end())
                if p < len(clean) and clean[p] == '{':
                    grp, p2 = read_group(clean, p)
                    try:
                        pg = int(re.sub(r'\D', '', grp))
                        self.page_marks.append((self.doc_base + pos, pg))
                        self.page_marks.sort()
                    except ValueError:
                        pass
                    add_consumed(pos, p2)
            elif gd.get('part'):
                p = skip_ws(clean, m.end())
                if p < len(clean) and clean[p] == '{':
                    _grp, p2 = read_group(clean, p)
                    add_consumed(pos, p2)

        # 同一位置页标记去重（\SourcePage 与注释可能重复）
        dm = {}
        for off, pg in self.page_marks:
            dm[off] = pg
        self.page_marks = sorted(dm.items())
        self.all_pages.extend(self.page_marks)

        # ---- 第三遍：文本段 ----
        spans = []
        for s, e in sorted(consumed):
            if spans and s <= spans[-1][1]:
                spans[-1] = (spans[-1][0], max(spans[-1][1], e))
            else:
                spans.append((s, e))
        gaps = []
        prev = doc_start
        for s, e in spans:
            if s > prev:
                gaps.append((prev, s))
            prev = max(prev, e)
        if prev < doc_end:
            gaps.append((prev, doc_end))

        def ctx_at(pos):
            snap = ([], None, False)
            for p_, st, ls, fr in sec_events:
                if p_ <= pos:
                    snap = (st, ls, fr)
                else:
                    break
            return snap

        for gs, ge in gaps:
            if ge - gs < 30:
                continue
            seg = clean[gs:ge]
            pstart = 0
            for bm in list(re.finditer(r'\n[ \t]*\n', seg)) + [None]:
                if bm is None:
                    para = seg[pstart:]
                    ppos = gs + pstart
                    pstart = len(seg)
                else:
                    para = seg[pstart:bm.start()]
                    ppos = gs + pstart
                    pstart = bm.end()
                if not para.strip():
                    continue
                txt = clean_text(para)
                if not txt:
                    continue
                cjk = len(CJK.findall(re.sub(r'\$[^$]*\$', '', txt)))
                latin = len(re.findall(r'[A-Za-z]{2,}', txt))
                if cjk < 12 and not (cjk >= 4 and len(txt) >= 40) and not (latin >= 25 and len(txt) >= 60):
                    continue
                st, ls, fr = ctx_at(self.doc_base + ppos)
                if use_front and fr:
                    continue
                if self.has_chapter and not st and _is_front_text(txt):
                    continue
                self.stack = [dict(x) for x in st]
                num = None
                for bpos, bnum in para_marks:
                    if gs <= bpos <= ppos:
                        num = bnum
                chapter, section = self.context()
                u = self.add('text', ppos, ppos + len(para), txt, number=num,
                             statement=txt, confidence='heuristic')
                self._collect_refcand(u, txt)
        # 恢复栈（可能残留最后一段的上下文，准备进入下一个文档）
        self.sec_events.extend(sec_events)
        self.stack = []

    def _snapshot(self):
        return [dict(x) for x in self.stack]

    def _sourcepage_marks(self, clean, doc_start):
        marks = []
        for m in re.finditer(r'\\SourcePage\s*\{([^}]*)\}', clean):
            if m.start() < doc_start:
                continue
            s = re.sub(r'\D', '', m.group(1))
            if s:
                try:
                    marks.append((m.start(), int(s)))
                except ValueError:
                    pass
        return marks

    def _collect_refcand(self, u, text):
        for m in REF_CMD_RE.finditer(text):
            u['_refcand'].append(('label', m.group(1), 'label:' + m.group(1)))
        for m in TEXT_REF_RE.finditer(text):
            u['_refcand'].append(('text', m.group(1) + ' ' + m.group(2),
                                  'text:' + m.group(1) + ' ' + m.group(2)))
        for m in EQ_REF_RE.finditer(text):
            u['_refcand'].append(('eq', m.group(1), 'text:式 (' + m.group(1) + ')'))

    # ---------- 收尾：uid / refs ----------
    def finish(self):
        self.units.sort(key=lambda u: (u['_start'], u['_seq']))
        # 章节事件回放：为每个 unit 定 chapter/section 与页区间
        events = sorted(self.sec_events, key=lambda e: e[0])
        pages = sorted(self.all_pages)
        poffs = [p[0] for p in pages]
        pdoc = [p[0] // 10 ** 9 * 10 ** 9 for p in pages]
        pfile = []
        for off, _pg in pages:
            try:
                f, _ln = file_line_at(self.offsets, off - (off // 10 ** 9) * 10 ** 9)
                pfile.append(os.path.relpath(f, self.work_dir).replace('\\', '/'))
            except Exception:
                pfile.append(None)
        ei = 0
        cur = []
        for u in self.units:
            while ei < len(events) and events[ei][0] <= u['_start']:
                cur = events[ei][1]
                ei += 1
            if cur:
                ch = cur[0]
                if ch.get('level') == 0 and ch.get('title'):
                    u['chapter'] = {'num': ch.get('num'), 'title': ch.get('title')}
                sec = cur[-1]
                u['section'] = {'num': sec.get('num'), 'title': sec.get('title'),
                                'path': [x.get('title') for x in cur]}
            # 章前/无节内容：section 不能为 null（lead 验收要求），
            # 有章则挂到章一级，否则归「前言」（num=null，不伪造编号）。
            if not u.get('section'):
                ch = u.get('chapter') or {}
                if ch.get('title'):
                    u['section'] = {'num': ch.get('num'), 'title': ch.get('title'),
                                    'path': [ch.get('title')]}
                else:
                    u['section'] = {'num': None, 'title': '前言', 'path': ['前言']}
            udoc = u['_start'] // 10 ** 9 * 10 ** 9
            ufile = ((u.get('src') or {}).get('file') or '').replace('\\', '/')
            i = bisect.bisect_right(poffs, u['_start']) - 1
            ps = None
            if i >= 0 and pdoc[i] == udoc and (not ufile or pfile[i] == ufile):
                ps = pages[i][1]
            if ps is None and u.get('kind') != 'section' and pages:
                # 同一文件内、本 unit 之后的第一条页标记（如 ch16 主定理在
                # \srcpage{76} 之前；跨文件的标记不能借用，否则会错一页）
                k = bisect.bisect_left(poffs, u['_start'])
                while k < len(pages) and (
                        pdoc[k] != udoc or (ufile and pfile[k] != ufile)):
                    k += 1
                if k < len(pages):
                    ps = pages[k][1]
            j = bisect.bisect_right(poffs, u['_end']) - 1
            pe = ps
            while j >= 0 and (pdoc[j] != udoc or (ufile and pfile[j] != ufile)):
                j -= 1
            if j >= 0:
                pe = pages[j][1]
            u['page'] = {'start': ps, 'end': pe}
        used = set()
        by_seq = {}
        # 先给每个 unit 分配 uid（按文档顺序）
        for u in self.units:
            sec = (u.get('section') or {}).get('num') or 'front'
            kind = u['kind']
            num = u.get('number')
            self.ordinals[(sec, kind)] += 1
            ordn = self.ordinals[(sec, kind)]
            numpart = num if num else 'o%d' % ordn
            uid = '%s:%s:%s:%s' % (self.work, sec, kind, numpart)
            if uid in used:
                k = 2
                while '%s~%d' % (uid, k) in used:
                    k += 1
                uid = '%s~%d' % (uid, k)
            used.add(uid)
            u['uid'] = uid
            u['ordinal'] = ordn
            by_seq[u['_seq']] = u
            if not u.get('label') and u['_labels']:
                u['label'] = u['_labels'][0]
            for lb in u['_labels']:
                if lb:
                    self.labels[lb] = uid
            if u.get('_proved_by_idx') is not None:
                tgt = by_seq.get(u['_proved_by_idx'])
                if tgt:
                    u['refs'].append({'rel': 'proved_by', 'target': tgt['uid'],
                                      'by': 'adjacency'})
        # 数字索引：kind+number → uid；equation number → uid
        number_index = {}
        for u in self.units:
            if u.get('number'):
                number_index.setdefault((u['kind'], u['number']), u['uid'])
                if u['kind'] == 'equation':
                    number_index.setdefault(('equation', u['number']), u['uid'])
        # 证明归属：statement 侧
        for u in self.units:
            idx = u.get('_proved_by_idx')
            if idx is not None:
                tgt = by_seq.get(idx)
                if tgt:
                    u['refs'].append({'rel': 'proved_by', 'target': tgt['uid'],
                                      'by': 'adjacency'})
        # refs 解析
        unresolved = 0
        for u in self.units:
            seen = set()
            for kind, val, by in u['_refcand']:
                target = None
                if kind == 'label':
                    target = self.labels.get(val)
                elif kind == 'eq':
                    target = number_index.get(('equation', val))
                else:
                    k = LABEL_TO_KIND.get(val.split()[0])
                    if k:
                        target = number_index.get((k, val.split()[-1]))
                if not target or target == u['uid']:
                    unresolved += 1
                    continue
                key = (target, by)
                if key in seen:
                    continue
                seen.add(key)
                u['refs'].append({'rel': 'refers_to', 'target': target, 'by': by})
        if unresolved:
            self.warnings.append('unresolved refs: %d' % unresolved)
        # 文本里的 \ref{...} → 人类可读编号（解析不了就留原文）
        for u in self.units:
            if '@@REF:' in (u.get('text') or ''):
                def repl(m):
                    lb = m.group(1)
                    tgt = self.labels.get(lb)
                    if not tgt:
                        return '\\ref{%s}' % lb
                    for v in self.units:
                        if v['uid'] == tgt:
                            return display_of(v)
                    return '\\ref{%s}' % lb
                u['text'] = re.sub(r'@@REF:([^@]*)@@', repl, u['text'])
                if u['kind'] in STATEMENT_KINDS or u['kind'] == 'proof':
                    u['statement'] = u['text']
                if u['kind'] == 'text':
                    u['statement'] = u['text']
        # 清理内部字段
        for u in self.units:
            for k in list(u.keys()):
                if k.startswith('_'):
                    del u[k]
        return self


def ch_has_doc(clean):
    return '\\begin{document}' in clean


def display_of(u):
    k = u['kind']
    n = u.get('number')
    if k == 'section':
        return '§' + (n or '')
    if k == 'equation':
        return '式 (' + (n or '') + ')'
    if k == 'proof':
        return '证明'
    if k == 'text':
        return u.get('section', {}).get('num') or ''
    return (KIND_LABEL_ZH.get(k, k) + ' ' + (n or '')).strip()


def find_env_end(s, base, star, start):
    pat = re.compile(r'\\(begin|end)\s*\{' + re.escape(base) + re.escape(star) + r'\}')
    depth = 1
    for m in pat.finditer(s, start):
        depth += 1 if m.group(1) == 'begin' else -1
        if depth == 0:
            return m
    return None


# ---------------------------------------------------------------------------
# 作品发现
# ---------------------------------------------------------------------------
BAD_DIRS = ('/工程文件/', '/成品/', '/原文/', '/original/', '/images/',
            '/figures/', '/output/', '/build/', '/.git/', '/node_modules/')
BAD_MAIN_RE = re.compile(r'^(_|test|check|smoke|draft|tmp|numbering|style|harness|'
                         r'sample|bench|example)', re.I)
FRAGMENT_SKIP = ('preamble', 'refs', 'bib', 'macro', 'command', 'defs', 'config',
                 'packages', 'settings')


def list_tex(root):
    out = []
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in ('.git', 'node_modules', '__pycache__')]
        for fn in fns:
            if fn.lower().endswith(('.tex', '.sty', '.cls')):
                out.append(os.path.normpath(os.path.join(dp, fn)))
    return sorted(out)


def find_src_root(work_dir):
    for name in ('源码', 'src', 'source', 'tex'):
        p = os.path.join(work_dir, name)
        if os.path.isdir(p):
            return p
    return work_dir


def find_mains(src_root):
    tex = list_tex(src_root)
    aliases = detect_input_aliases(tex)
    named = []
    for p in tex:
        norm = p.replace('\\', '/')
        if any(b in norm for b in BAD_DIRS):
            continue
        if os.path.basename(p) in ('main.tex', 'book.tex', 'paper.tex'):
            named.append(p)
    for nm in ('main.tex', 'book.tex', 'paper.tex'):
        for p in named:
            if os.path.basename(p) != nm:
                continue
            try:
                joined = ''.join(c[2] for c in expand_inputs(p, aliases=aliases))
            except OSError:
                continue
            if '\\begin{document}' in joined:
                return [p]
    cands = []
    for p in tex:
        norm = p.replace('\\', '/')
        if any(b in norm for b in BAD_DIRS):
            continue
        if BAD_MAIN_RE.match(os.path.basename(p)):
            continue
        if not p.lower().endswith('.tex'):
            continue
        try:
            txt = read_text(p)
        except OSError:
            continue
        if '\\begin{document}' in txt:
            cands.append(p)
    if cands:
        for nm in ('main.tex', 'book.tex', 'paper.tex'):
            named = [p for p in cands if os.path.basename(p) == nm]
            if named:
                return [named[0]]
        return cands
    # 没有 \begin{document}：碎片工程，按文件名拼
    frags = []
    for p in tex:
        if not p.lower().endswith('.tex'):
            continue
        norm = p.replace('\\', '/')
        if any(b in norm for b in BAD_DIRS):
            continue
        stem = os.path.basename(p).lower()
        if any(k in stem for k in FRAGMENT_SKIP):
            continue
        frags.append(p)
    return frags


def parse_work(work, title, work_dir):
    src_root = find_src_root(work_dir)
    tex_files = list_tex(src_root)
    aliases = detect_input_aliases(tex_files)
    specs = detect_specs(tex_files)
    class_name, options = detect_documentclass(tex_files)
    apply_class_defaults(specs, class_name, options)
    # secnumdepth
    secdepth = 2 if ('book' in class_name.lower() or 'elegantbook' in class_name.lower()) else 3
    for p in tex_files:
        try:
            txt = read_text(p)
        except OSError:
            continue
        m = re.search(r'\\setcounter\s*\{secnumdepth\}\s*\{(-?\d+)\}', txt)
        if m:
            secdepth = int(m.group(1))
            break
    B = Builder(work, title, specs, class_name, options, secdepth)
    B.section_macros = detect_section_macros(tex_files)
    B.work_dir = work_dir
    B.offsets = []
    mains = find_mains(src_root)
    if not mains:
        B.warnings.append('no main tex found')
        return B
    included = set()
    for main in mains:
        chunks = expand_inputs(main, aliases=aliases)
        if not chunks:
            continue
        included.update(c[0] for c in chunks)
        raw, offsets = join_lines(chunks)
        clean, marks = strip_comments(raw)
        B.parse_document(chunks, offsets, clean, marks, main)
    # 某些工程把正文放在独立的完整 .tex 里，main.tex 只是封面/摘要壳子
    if len(B.units) < 40:
        orphans = []
        for p in tex_files:
            if p in included or not p.lower().endswith('.tex'):
                continue
            norm = p.replace('\\', '/')
            if any(b in norm for b in BAD_DIRS):
                continue
            try:
                if os.path.getsize(p) < 80000:
                    continue
                txt = read_text(p)
            except OSError:
                continue
            if '\\documentclass' in txt and '\\begin{document}' in txt:
                orphans.append(p)
        for o in sorted(orphans):
            chunks = expand_inputs(o, aliases=aliases)
            if not chunks:
                continue
            raw, offsets = join_lines(chunks)
            clean, marks = strip_comments(raw)
            B.parse_document(chunks, offsets, clean, marks, o)
            B.warnings.append('parsed orphan document: %s' % os.path.basename(o))
    B.finish()
    return B


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--work-dir', required=True)
    ap.add_argument('--work', required=True)
    ap.add_argument('--title', default='')
    ap.add_argument('--out', required=True)
    args = ap.parse_args()
    B = parse_work(args.work, args.title, args.work_dir)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    tmp = args.out + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        for u in B.units:
            f.write(json.dumps(u, ensure_ascii=False, separators=(',', ':')) + '\n')
    os.replace(tmp, args.out)
    kinds = Counter(u['kind'] for u in B.units)
    numbered = sum(1 for u in B.units if u.get('number'))
    paged = sum(1 for u in B.units if (u.get('page') or {}).get('start'))
    report = {'work': args.work, 'units': len(B.units), 'kinds': dict(sorted(kinds.items())),
              'numbered': numbered, 'paged': paged,
              'warnings': B.warnings[:50], 'warn_count': len(B.warnings)}
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    main()

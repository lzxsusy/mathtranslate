"""Assemble notes/main.tex from per-lecture LaTeX fragments and data tables.

Inputs (tracked):
  source/metadata.json
  source/<part>/BLK-008_<part>_timeline.jsonl
  notes/lectures/<part>.tex  (fragment with %%META_TABLE%% and %%TIMELINE_TABLE%% placeholders)
Working copy of the unexpanded template is kept in _local/work/<part>_notes_template.tex
(gitignored).  On later runs the script edits the template, not an already expanded
fragment, so metadata/timeline updates are idempotent.

usage: python tools/build_notes.py
Output: notes/main.tex, notes/lectures/<part>.tex (expanded), notes/_build_manifest.json
Then compile notes/main.tex with XeLaTeX (see tools/README.md).
"""
import json
import os
import re
import shutil
import sys

import paths

MATH_MAP = {
    'Ω': r'\Omega', 'α': r'\alpha', 'β': r'\beta', 'γ': r'\gamma', 'δ': r'\delta', 'ε': r'\epsilon',
    'ζ': r'\zeta', 'η': r'\eta', 'θ': r'\theta', 'ϑ': r'\vartheta', 'ι': r'\iota', 'κ': r'\kappa',
    'λ': r'\lambda', 'μ': r'\mu', 'ν': r'\nu', 'ξ': r'\xi', 'π': r'\pi', 'ρ': r'\rho', 'σ': r'\sigma',
    'ς': r'\varsigma', 'τ': r'\tau', 'υ': r'\upsilon', 'φ': r'\phi', 'ϕ': r'\phi', 'χ': r'\chi', 'ψ': r'\psi',
    'ω': r'\omega', 'Γ': r'\Gamma', 'Δ': r'\Delta', 'Θ': r'\Theta', 'Λ': r'\Lambda', 'Ξ': r'\Xi',
    'Π': r'\Pi', 'Σ': r'\Sigma', 'Φ': r'\Phi', 'Ψ': r'\Psi', '℃': r'\mathrm{^\circ C}',
    'ℂ': r'\mathbb{C}', 'ℤ': r'\mathbb{Z}', 'ℝ': r'\mathbb{R}', 'ℍ': r'\mathbb{H}', 'ℙ': r'\mathbb{P}',
    '→': r'\to', '←': r'\leftarrow', '↔': r'\leftrightarrow', '⇒': r'\Rightarrow', '≤': r'\le', '≥': r'\ge',
    '≠': r'\ne', '≈': r'\approx', '×': r'\times', '⊗': r'\otimes', '⊕': r'\oplus', '∞': r'\infty',
    '∂': r'\partial', '∇': r'\nabla', '∈': r'\in', '⊂': r'\subset', '≅': r'\cong', '∼': r'\sim',
    '±': r'\pm', '∓': r'\mp', '⟨': r'\langle', '⟩': r'\rangle', '∗': r'\ast', '′': r'\prime',
    '∮': r'\oint', '∫': r'\int', '∑': r'\sum', '∏': r'\prod', '√': r'\surd', '−': '-',
    '≡': r'\equiv', '≃': r'\simeq', '≈': r'\approx', '⊥': r'\perp', '∥': r'\parallel',
    '∣': r'\mid', '·': r'\cdot', '…': r'\ldots', '⋯': r'\cdots', 'ℏ': r'\hbar',
}

SUP = '⁻⁺⁰¹²³⁴⁵⁶⁷⁸⁹'
SUB = '₀₁₂₃₄₅₆₇₈₉₊₋'
_SUP_TR = str.maketrans(SUP, '-+0123456789')
_SUB_TR = str.maketrans(SUB, '0123456789+-')
_SUP_RE = re.compile('[' + SUP + ']+')
_SUB_RE = re.compile('[' + SUB + ']+')


def tex_escape(s):
    s = str(s)
    # contiguous superscript / subscript runs become one proper math script;
    # split them out first so the inserted $...$ is never escaped by the loop.
    out = []
    for part in re.split('((?:[' + SUP + ']+)|(?:[' + SUB + ']+))', s):
        if not part:
            continue
        if all(ch in SUP for ch in part):
            out.append('$^{%s}$' % part.translate(_SUP_TR))
            continue
        if all(ch in SUB for ch in part):
            out.append('$_{%s}$' % part.translate(_SUB_TR))
            continue
        for ch in part:
            if ch in MATH_MAP:
                out.append('$' + MATH_MAP[ch] + '$')
            elif ch == '\\':
                out.append(r'\textbackslash{}')
            elif ch == '~':
                out.append(r'\textasciitilde{}')
            elif ch == '^':
                out.append(r'\textasciicircum{}')
            elif ch in '&%$#_{}':
                out.append('\\' + ch)
            elif ch == '\n':
                out.append(' ')
            else:
                out.append(ch)
    return ''.join(out)


def tex_hms(t):
    t = int(t)
    return '%02d:%02d:%02d' % (t // 3600, (t % 3600) // 60, t % 60)


def meta_table(part):
    p = part
    rows = [
        ('编号 / 单元', '%s · %s（四讲系列第 %d 讲）' % (p.get('series_id', 'BLK-008'), p['part'], p['index'])),
        ('题名', r'\emph{BPS geometry} — %s（%s）' % (tex_escape(p['title_en']), tex_escape(p['title_zh']))),
        ('讲者 / 机构', 'Andrew Neitzke / Yale University'),
        ('场合 / 日期', 'Les Houches 2024 暑期学校，Week 3: Gauge Theories；%s' % p['recording_date']),
        ('来源', r'Bilibili \texttt{%s} %s；cid %s；UP 主 Magellanic\_Cloud，2026-02-07 转载' % (p['bvid'], p['part'], p['cid'])),
        ('时长', '%s（%d s；B 站 view API 与容器实测）' % (p['duration'], p['seconds'])),
        ('形态', tex_escape(p.get('format_short', '黑板）') + '')),
        ('语料规模', '%d 块（%d 段 large-v3 ASR；英中对照见 \\texttt{source/%s/}）' % (p['blocks'], p['asr_segments'], p['part'])),
        ('质量等级', 'B（可用待校）：未逐句人工听校、未做 30 处系统公式核对'),
        ('权利', 'B 站公开可转写；原始录像、音轨、抽帧、未校 ASR 草稿只在本地 \\texttt{\\_local/}，不入库'),
    ]
    lines = [r'\begin{center}\small', r'\begin{tabular}{@{}lp{0.76\linewidth}@{}}', r'\toprule']
    for k, v in rows:
        lines.append('%s & %s \\\\' % (k, v))
    lines += [r'\bottomrule', r'\end{tabular}', r'\end{center}']
    return '\n'.join(lines)


def timeline_table(part):
    p = paths.PAGES[part]
    tl_path = os.path.join(paths.SOURCE, part, 'BLK-008_%s_timeline.jsonl' % part)
    rows = [json.loads(l) for l in open(tl_path, encoding='utf-8') if l.strip()]
    lines = [r'{\footnotesize\setlength{\tabcolsep}{4pt}', r'\begin{longtable}{@{}p{3.0cm}p{2.85cm}p{10.2cm}@{}}',
             r'\toprule 时间（本讲） & 主题 & 要点（cite 为真实视频起点） \\ \midrule', r'\endhead']
    for r in rows:
        a = r.get('t0_str') or tex_hms(r['t0'])
        b = r.get('t1_str') or tex_hms(r['t1'])
        title = tex_escape(r['title'])
        gist = tex_escape(r['gist'])
        cite = r.get('cite', 't=' + a)
        lines.append(r'\texttt{%s--%s} & \textbf{%s} & %s\hfill{\color{black!55}\texttt{%s}} \\[1pt]' % (a, b, title, gist, tex_escape(cite)))
    lines += [r'\bottomrule', r'\end{longtable}}']
    return '\n'.join(lines)


PREAMBLE = r'''% !TEX program = xelatex
% BLK-008 · Andrew Neitzke, BPS geometry, Les Houches 2024 (four blackboard lectures)
% Generated by tools/build_notes.py from source/metadata.json, per-lecture timelines,
% and notes/lectures/pXX.tex.  Edit the fragments / data, then rebuild.
\documentclass[11pt,a4paper]{ctexart}
\usepackage[margin=2.15cm]{geometry}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{booktabs}
\usepackage{enumitem}
\usepackage{xcolor}
\usepackage{array}
\usepackage{longtable}
\usepackage[hidelinks]{hyperref}
\usepackage{url}

\setlist{itemsep=0.2em,topsep=0.28em,leftmargin=1.65em}
\linespread{1.15}
\setlength{\parskip}{0.18em}
\setlength{\emergencystretch}{3em}
\sloppy
\setlength{\LTpre}{0.4em}
\setlength{\LTpost}{0.4em}

% 所有 [t=hh:mm:ss] 都指本讲 Bilibili 录像内部时间（从 00:00:00 起算）。
\newcommand{\tv}[1]{{\small\textcolor{black!58}{[t=#1]}}}
\newcommand{\zm}[1]{\par\smallskip\noindent{\color{black!58}\small\textbf{整理者按：}#1}\par\smallskip}

\title{\bfseries BPS 几何\\[3pt]
\large Les Houches 2024 四讲 · 视频讲记中文译述本\\[8pt]
\normalsize BLK-008 · 质量等级 B（可用待校）}
\author{Andrew Neitzke（Yale University）\\[2pt]
\small 根据 2024 年 8 月 13--16 日 Les Houches 暑期学校录像译述整理}
\date{2026-12-18 \quad 版本 v1.0}
'''

COVER_TAIL = r'''
\makeatletter
\renewcommand{\maketitle}{\begin{center}
{\LARGE\bfseries BPS 几何\par}\vspace{4pt}
{\large Les Houches 2024 四讲 · 视频讲记中文译述本\par}\vspace{10pt}
{\normalsize BLK-008 \quad 质量等级 B（可用待校）\par}\vspace{16pt}
{\large Andrew Neitzke（Yale University）\par}\vspace{3pt}
{\small 根据 2024 年 8 月 13--16 日 Les Houches 暑期学校录像译述整理\par}\vspace{12pt}
{\small 2026-12-18 \quad 版本 v1.0\par}
\end{center}\vspace{1.2em}}
\makeatother
'''


def cover_note(meta):
    return r'''
\zm{本文件是\textbf{从录像加工出来的中文讲记}，不是官方讲义 PDF 的再译，也不是经讲者审定的逐字稿。四讲对应 Bilibili 公开转载 \texttt{BV1L1FxzmEhX} 的 p1--p4（每个分 P 内时间从 00:00:00 重新起算）；\texttt{[t=hh:mm:ss]} 只指向该真实录像时间轴，\texttt{[p=N]} 只指向 Andrew Neitzke 的官方 preliminary notes（18 页，2024-08-16，\texttt{houches24.github.io/notes/Neitzke.pdf}）的 PDF 页。官方 notes 是综述性预印稿，和录像不是逐页对应关系；讲者的口语展开、临场修正与问答以录像为准。}

\zm{伴行底本：仓内 \texttt{08\_source\_code/SY01-50\_BPS几何（Les Houches 2024）} 是同一份官方 notes 的中译注本（成品 19 页＝封面 1＋印刷页 1--18；\textbf{印刷页＝PDF 页−1}）。本条目只读使用它的术语、公式与结构作校听参照，不改 SY01-50，也不把它冒充录像逐字稿。该译本 README 的已知问题 Q-32 指出其底本 p9 顶部三行未译；此外还有 33 条疑点，凡引其页码均已换算为官方 PDF 页。}

\zm{语料分层：原始 large-v3 ASR 草稿留在本地 \texttt{\_local/asr/}，不入库；入库的 \texttt{source/pXX/*\_en\_zh.jsonl} 同时保留 \texttt{en\_raw}（未校 ASR）、\texttt{en}（轻校可读英文）与 \texttt{zh}（中文译文）三列，讲记正文是第四层「整理者讲记」。全书是 \textbf{B 级（可用待校）}：全程 large-v3 转写、逐块中译、抽帧定形与关键帧核读，但没有逐句回听，也没有达到 A 级要求的 30 处系统逐符号公式核对。}

\tableofcontents
\clearpage
'''


def main():
    meta_path = os.path.join(paths.SOURCE, 'metadata.json')
    meta = json.load(open(meta_path, encoding='utf-8'))
    parts = [p for p in meta['parts'] if p.get('status') == '完成']
    work = os.path.join(paths.WORK, 'work')
    os.makedirs(work, exist_ok=True)
    lec_dir = os.path.join(paths.NOTES, 'lectures')
    os.makedirs(lec_dir, exist_ok=True)
    include_lines = []
    for p in parts:
        part = p['part']
        frag = os.path.join(lec_dir, part + '.tex')
        tpl_backup = os.path.join(work, part + '_notes_template.tex')
        if os.path.exists(tpl_backup):
            tpl = open(tpl_backup, encoding='utf-8').read()
        elif os.path.exists(frag):
            tpl = open(frag, encoding='utf-8').read()
            if '%%META_TABLE%%' in tpl:
                shutil.copyfile(frag, tpl_backup)
        else:
            print('no fragment for completed part', part, '-> skipped')
            continue
        text = tpl.replace('%%META_TABLE%%', meta_table(p)).replace('%%TIMELINE_TABLE%%', timeline_table(part))
        if '%%' in text:
            raise SystemExit('unexpanded placeholder remains in ' + part + ': ' + re.findall(r'%%[A-Z_]+%%', text)[0])
        with open(frag, 'w', encoding='utf-8') as f:
            f.write(text)
        include_lines.append(r'\input{lectures/%s.tex}' % part)
    # front matter table from metadata
    info_rows = [
        ('编号', 'BLK-008（\\texttt{13\\_lecture\\_notes}，黑板系列）'),
        ('原题', '\\emph{BPS geometry}（Les Houches 2024，preliminary notes 2024-08-16）'),
        ('讲者', 'Andrew Neitzke，Yale University'),
        ('场合', 'Les Houches 2024 暑期学校，Week 3: Gauge Theories，2024-08-13 至 2024-08-16'),
        ('来源', 'Bilibili 公开转载 \\texttt{BV1L1FxzmEhX}（p1--p4；UP 主 Magellanic\\_Cloud，2026-02-07）；短链 \\texttt{b23.tv/2gUm88y}'),
        ('时长', '06:23:24（四讲 5807 + 5674 + 5634 + 5889 = 23004 s）'),
        ('形态', '四讲均为实体黑板讲授（1280×720 AVC）；p02 末段导播切换为画中画，右侧叠加谱网络动画窗口，并非讲义整页投屏'),
        ('已入库讲次', '、'.join(p['part'] + '（%s）' % p['title_zh'] for p in parts)),
        ('状态', meta.get('status', '')),
    ]
    cover = [r'\begin{center}\small', r'\begin{tabular}{@{}lp{0.8\linewidth}@{}}', r'\toprule']
    for k, v in info_rows:
        cover.append('%s & %s \\\\' % (k, v))
    cover += [r'\bottomrule', r'\end{tabular}', r'\end{center}']
    doc = PREAMBLE + COVER_TAIL + r'\begin{document}' + '\n\\maketitle\n' + '\n'.join(cover) + '\n' + cover_note(meta) + '\n' + '\n\\clearpage\n'.join(include_lines) + '\n\\end{document}\n'
    with open(os.path.join(paths.NOTES, 'main.tex'), 'w', encoding='utf-8') as f:
        f.write(doc)
    print('built notes/main.tex with parts:', [p['part'] for p in parts], 'chars', len(doc))


if __name__ == '__main__':
    main()

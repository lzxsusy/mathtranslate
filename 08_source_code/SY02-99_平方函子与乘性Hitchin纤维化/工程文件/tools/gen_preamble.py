# -*- coding: utf-8 -*-
"""生成 源码/preamble.tex：合并两篇论文的宏，解决同名冲突。"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'source')
OUT = os.path.join(ROOT, '源码', 'preamble.tex')

A = open(os.path.join(SRC, 'paper1_arxiv.tex'), encoding='utf-8').read().split('\n')
Cmds = open(os.path.join(SRC, 'paper2_commands.tex'), encoding='utf-8').read().split('\n')

a_macros = A[137:217]   # 第 138--217 行

skip_a = re.compile(r'\\newcommand\{\\(C|D|E|P|Q|S|X|Y|Z)\}|'
                    r'\\renewcommand\{\\(D|P|S|Vert)\}|'
                    r'\\let\\old')
kept_a = []
for ln in a_macros:
    if skip_a.search(ln):
        continue
    if 'PShi' in ln:
        ln = r'\newcommand{\PShi}{\mathrm{PSh}_{\sS}}'
    kept_a.append(ln.rstrip())

skip_b_names = {'C', 'D', 'N', 'Q', 'Z', 'Gr', 'Hom', 'id', 'Env', 'Map'}
kept_b = []
pat_def = re.compile(r'\\(?:new|renew|provide)command\*?\{?\\([A-Za-z]+)|'
                     r'\\DeclareMathOperator\*?\{\\([A-Za-z]+)')
for ln in Cmds:
    s = ln.strip()
    if not s or s.startswith('%'):
        continue
    m = pat_def.search(s)
    if m:
        name = m.group(1) or m.group(2)
        if name in skip_b_names:
            continue
    kept_b.append(ln.rstrip())

head = r'''% ================= 数译 SY02-99 合卷统一导言区 =================
% 两篇论文的宏在此合并；上篇把 \C,\D,\E,\P,\Q,\S,\X,\Y,\Z 改名为 \sC...\sZ（mathscr），
% 下篇保留 \C,\D,\Q,\Z（mathbb/mathrm），互不干扰。
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{amsfonts}
\usepackage{amsthm}
\usepackage{mathtools}
\usepackage{multicol}
\usepackage{float}
\usepackage{enumitem}
\usepackage{bbm}
\usepackage{bm}
\usepackage{array}
\usepackage{booktabs}
\usepackage{adjustbox}
\usepackage{graphicx}
\usepackage{tikz}
\usetikzlibrary{backgrounds}
\usetikzlibrary{patterns}
\usepackage{tikz-cd}
\usepackage{xcolor}
\usepackage{aliascnt}
\usepackage[mathscr]{eucal}
\usepackage{xstring}
\usepackage{dynkin-diagrams}
\usepackage{url}
\usepackage[english]{babel}
\usepackage[linktocpage]{hyperref}

\let\acite\cite
\usepackage[backend=biber]{biblatex}
\addbibresource{biblio.bib}
\defbibheading{bibliography}[\refname]{%
  \section*{\refname}%
  \@mkboth{\MakeUppercase\refname}{\MakeUppercase\refname}}

\usepackage[UTF8,fontset=fandol,scheme=chinese]{ctex}
\setlength{\emergencystretch}{8em}
\tolerance=5000
\renewcommand{\proofname}{证明}
\newcommand{\zhnote}[1]{\footnote{\textcolor{blue!50!black}{【译注】#1}}}

% ---- 定理环境（中文名；两篇各用一条编号链，均按节编号）----
\theoremstyle{plain}
\newtheorem{thmintro}{定理}
\renewcommand{\thethmintro}{\Alph{thmintro}}
\newtheorem{theorem}{定理}[section]
\newtheorem{lemma}[theorem]{引理}
\newtheorem{proposition}[theorem]{命题}
\newtheorem{corollary}[theorem]{推论}
\newtheorem{conjecture}[theorem]{猜想}
\newtheorem{thm}{定理}[section]
\newtheorem{prop}[thm]{命题}
\newtheorem{conj}[thm]{猜想}
\newtheorem{blem}[thm]{引理}
\newtheorem{corol}[thm]{推论}

\theoremstyle{definition}
\newtheorem{definition}[theorem]{定义}
\newtheorem{example}[theorem]{例}
\newtheorem{construction}[theorem]{构造}
\newtheorem{notation}[theorem]{记号}
\newtheorem{convention}[theorem]{约定}
\newtheorem{defn}[thm]{定义}
\newtheorem{ejs}[thm]{例}
\newtheorem{ej}[thm]{例}

\theoremstyle{remark}
\newtheorem{remark}[theorem]{注}
\newtheorem{rmk}{注}

% ---- 上篇宏（原 paper1 导言区，冲突宏已改名）----
'''

mid = r'''
% ---- 下篇宏（原 commands.tex）----
'''

tail = r'''
% ---- 合卷补充宏 ----
\newcommand{\sE}{\mathscr{E}}
\newcommand{\sP}{\mathscr{P}}
\newcommand{\sQ}{\mathscr{Q}}
\newcommand{\sY}{\mathscr{Y}}
\newcommand{\Vrt}{\mathrm{Vert}}

\makeatletter
\AtBeginDocument{%
  \renewcommand{\uppercasenonmath}[1]{}%
  \renewcommand{\contentsname}{目录}%
  \renewcommand{\abstractname}{摘要}%
  \renewcommand{\refname}{参考文献}%
  \def\@setdate{日期：\@date。}%
}
\makeatother
'''

body = head + '\n'.join(kept_a) + mid + '\n'.join(kept_b) + tail
with open(OUT, 'w', encoding='utf-8') as f:
    f.write(body)
print('wrote', OUT, len(body.split('\n')), 'lines')

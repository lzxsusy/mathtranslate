"""Verify that every anchor in alignment.jsonl really exists in the lecture notes.

usage: python check_anchors.py [--align alignment.jsonl]

`\\label{X}` anchors are grepped in 源码/**/*.tex.  Section-level anchors
(sec:5.1 / sec:5.2) have no \\label in the source, so they are mapped to the
`\\subsection{...}` heading line the section opens with; that mapping is the
only special case and it is printed in the report so nobody has to guess.
Exit code 1 when the hit rate is below 90%.
"""
import argparse
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

SRC = paths.SRC

SEC_ANCHOR = {
    'sec:1.1': r'\subsection{层论}',
    'sec:1.2': r'\subsection{几何类域论，亦称「交换几何 Langlands」}',
    'sec:1.3': r'\subsection{非交换理论}',
    'sec:4.1': r'\subsection{Hecke 函子}',
    'sec:4.2': r'\subsection{Hecke 性质}',
    'sec:4.3': r'\subsection{几何 Langlands 对应}',
    'sec:5.1': r'\subsection{Whittaker 系数}',
    'sec:5.2': r'\subsection{范畴化的几何 Langlands 等价}',
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--align', default=paths.ALIGN)
    args = ap.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap_ = args.align if os.path.isabs(args.align) else os.path.join(root, args.align)

    tex = ''
    for p in sorted(glob.glob(os.path.join(SRC, '**', '*.tex'), recursive=True)):
        tex += open(p, encoding='utf-8').read() + '\n'

    rows = [json.loads(l) for l in open(ap_, encoding='utf-8') if l.strip()]
    anchors = [r['anchor'] for r in rows if r['anchor']]
    uniq = sorted(set(anchors))
    bad = []
    for a in uniq:
        needle = SEC_ANCHOR.get(a) or '\\label{%s}' % a
        if needle not in tex:
            bad.append(a)
    hit = len(uniq) - len(bad)
    print('distinct anchors: %d, found in tex: %d, hit rate %.1f%%'
          % (len(uniq), hit, 100.0 * hit / max(len(uniq), 1)))
    print('anchored blocks: %d, aside blocks: %d'
          % (len(anchors), sum(1 for r in rows if not r['anchor'])))
    for a in sorted(SEC_ANCHOR):
        if SEC_ANCHOR[a] not in tex:
            print('!! section anchor mapping missing:', a)
    if bad:
        print('MISSING:', bad)
        raise SystemExit(1)


if __name__ == '__main__':
    main()

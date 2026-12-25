#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""survey.py —— 全库语料勘察：目录布局、主文件、环境声明、页标记、命令使用。"""
import json
import os
import re
import sys
from collections import Counter

ROOT = r'C:\Users\admin\Desktop\数译发布\gitee_shuyi\08_source_code'
ZH = r'C:\Users\admin\.dsh\profiles\desktop\node_modules\dsh-kb\data\zh\zh_paragraphs.jsonl'


def read(path):
    with open(path, 'r', encoding='utf-8', errors='replace') as f:
        return f.read()


def work_dirs():
    for name in sorted(os.listdir(ROOT)):
        p = os.path.join(ROOT, name)
        if os.path.isdir(p):
            yield name, p


def find_src(root):
    """返回 (source_root, [tex])。源码可能在 源码/ src/ 或目录本身。"""
    for sub in ('源码', 'src', 'source'):
        p = os.path.join(root, sub)
        if os.path.isdir(p):
            texs = []
            for dp, _, fs in os.walk(p):
                texs += [os.path.join(dp, f) for f in fs if f.endswith('.tex')]
            return p, texs
    texs = []
    for dp, _, fs in os.walk(root):
        if os.path.relpath(dp, root).split(os.sep)[0] in ('成品', '工程文件'):
            continue
        texs += [os.path.join(dp, f) for f in fs if f.endswith('.tex')]
    return root, texs


def main():
    rep = Counter()
    works = []
    for name, p in work_dirs():
        m = re.match(r'^([A-Z]+\d+-\d+)_(.*)$', name)
        wid = m.group(1) if m else name
        title = m.group(2) if m else name
        src_root, texs = find_src(p)
        has_tex = bool(texs)
        # main candidates
        mains = [t for t in texs if '\\documentclass' in read(t)]
        pre = ''
        for t in mains[:3]:
            pre += read(t)
        stats = {
            'newenv_explicit': len(re.findall(r'\\newenvironment\{(?:theorem|definition|proposition|lemma|corollary|theoremp|definitionp|propositionp)\}\s*\[\s*[2-9]', pre)),
            'newtheorem': re.findall(r'\\newtheorem\*?\{([^}]+)\}(?:\[[^\]]*\])?\{([^}]*)\}(?:\[([^\]]*)\])?', pre),
            'numberwithin': re.findall(r'\\numberwithin\{([^}]+)\}\{([^}]+)\}', pre),
            'pagmarks': 0, 'chapterreview': 0, 'concept': 0, 'termitem': 0, 'takeaway': 0,
            'yizhu': 0, 'ref': 0,
        }
        if has_tex:
            for t in texs:
                try:
                    txt = read(t)
                except Exception:
                    continue
                stats['pagmarks'] += len(re.findall(r'%[ \t]*\[原文\s*p\.(\d+)\]', txt))
                stats['chapterreview'] += len(re.findall(r'\\chapterreview\{', txt))
                stats['concept'] += len(re.findall(r'\\concept\{', txt))
                stats['termitem'] += len(re.findall(r'\\termitem\{', txt))
                stats['takeaway'] += len(re.findall(r'\\takeaway\{', txt))
                stats['yizhu'] += len(re.findall(r'\\yizhu\{', txt))
        works.append({
            'dir': name, 'work': wid, 'title': title, 'src_root': src_root,
            'n_tex': len(texs), 'n_main': len(mains),
            'main': os.path.relpath(mains[0], src_root) if mains else None,
            **{k: v for k, v in stats.items() if k != 'newtheorem'},
            'newtheorem': stats['newtheorem'][:12],
        })
        rep['has_tex' if has_tex else 'no_tex'] += 1
        if stats['newenv_explicit']:
            rep['newenv_explicit_works'] += 1
        if stats['newtheorem']:
            rep['newtheorem_works'] += 1
        if stats['numberwithin']:
            rep['numberwithin_works'] += 1
        if stats['pagmarks']:
            rep['pagmark_works'] += 1
    # zh pkgs
    zh_pkgs = Counter()
    n = 0
    if os.path.isfile(ZH):
        with open(ZH, 'r', encoding='utf-8', errors='replace') as f:
            for line in f:
                n += 1
                try:
                    d = json.loads(line)
                except Exception:
                    continue
                zh_pkgs[d.get('pkg') or d.get('work') or '?'] += 1
    out = {'works': works, 'summary': rep, 'zh_lines': n, 'zh_pkgs': zh_pkgs}
    with open(os.path.join(os.path.dirname(__file__), 'survey.json'), 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print('works', len(works), 'has_tex', rep['has_tex'], 'no_tex', rep['no_tex'])
    print('newenv_explicit_works', rep['newenv_explicit_works'],
          'newtheorem_works', rep['newtheorem_works'],
          'numberwithin_works', rep['numberwithin_works'],
          'pagmark_works', rep['pagmark_works'])
    print('zh lines', n, 'pkgs', len(zh_pkgs))
    print('no-tex dirs:', [w['work'] for w in works if w['n_tex'] == 0])
    print('multi-main:', [(w['work'], w['n_main']) for w in works if w['n_main'] > 1][:20])


if __name__ == '__main__':
    main()

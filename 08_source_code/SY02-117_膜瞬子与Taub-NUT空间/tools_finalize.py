# -*- coding: utf-8 -*-
"""收尾：把 build/main.pdf 落成 成品/SY02-117_膜瞬子与Taub-NUT空间.pdf，并产出统计。

用法（任意目录）：  python tools_finalize.py
输出：成品 PDF、build/成品统计.txt（页数/字节/sha256/计数）
"""
import hashlib
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
BUILD = os.path.join(ROOT, 'build')
OUTDIR = os.path.join(ROOT, '成品')
NAME = 'SY02-117_膜瞬子与Taub-NUT空间.pdf'

sys.stdout.reconfigure(encoding='utf-8')


def main():
    src = os.path.join(BUILD, 'main.pdf')
    if not os.path.exists(src):
        print('!! build/main.pdf 不存在，先跑 tools_build_main.py')
        return 1
    os.makedirs(OUTDIR, exist_ok=True)
    dst = os.path.join(OUTDIR, NAME)
    shutil.copyfile(src, dst)
    data = open(dst, 'rb').read()
    sha = hashlib.sha256(data).hexdigest()
    log = open(os.path.join(BUILD, 'main.log'), 'rb').read().decode('utf-8', 'replace')
    i = log.rfind('Output written on')
    npages = '?'
    if i >= 0:
        tail = log[i:]; j = tail.find('('); k = tail.find(' pages', j)
        if j > 0 and k > j: npages = tail[j+1:k]


    # 汉字数（正文 chunk 汇总）
    cjk = 0
    cd = os.path.join(ROOT, '源码', 'chunks')
    for f in sorted(os.listdir(cd)):
        if f.endswith('.tex'):
            s = open(os.path.join(cd, f), encoding='utf-8').read()
            cjk += len(re.findall(r'[\u4e00-\u9fff]', s))

    lines = [
        '成品：%s' % dst,
        '页数：%s' % npages,
        '字节：%d' % len(data),
        'sha256 前 16 位：%s' % sha[:16],
        'sha256 全值：%s' % sha,
        '正文汉字数：%d' % cjk,
    ]
    rep = os.path.join(BUILD, '成品统计.txt')
    open(rep, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    return 0


if __name__ == '__main__':
    sys.exit(main())

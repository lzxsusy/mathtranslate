# -*- coding: utf-8 -*-
"""编译 SY02-117 译注本：xelatex 三遍 + 日志体检。

用法（任意目录）：  python tools_build_main.py [--allow-warnings]

判据（不合格时退出码 1）：
  error 0 / Overfull \\hbox 0 / Overfull \\vbox 0 / Missing character 0 / 未定义引用 0
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, '源码')
BUILD = os.path.join(ROOT, 'build')
MIKTEX = r'C:\Users\admin\AppData\Local\Programs\MiKTeX\miktex\bin\x64'
ENGINE = os.path.join(MIKTEX, 'xelatex.exe')

sys.stdout.reconfigure(encoding='utf-8')


def run():
    os.makedirs(BUILD, exist_ok=True)
    env = dict(os.environ)
    env['PATH'] = MIKTEX + os.pathsep + env.get('PATH', '')
    for i in (1, 2, 3):
        cmd = [ENGINE, '-interaction=nonstopmode', '-file-line-error',
               '-output-directory=' + BUILD, 'main.tex']
        print('[pass %d] %s' % (i, ' '.join(cmd)))
        r = subprocess.run(cmd, cwd=SRC, env=env, capture_output=True)
        if r.returncode != 0 and i == 1:
            print(r.stdout.decode('utf-8', 'replace')[-4000:])
    return parse()


def parse():
    log = os.path.join(BUILD, 'main.log')
    if not os.path.exists(log):
        print('!! 没有生成 main.log，编译失败')
        return 1
    txt = open(log, 'rb').read().decode('utf-8', 'replace')
    err = len(re.findall(r'^!|^.*:\d+: ', txt, re.M))
    hbox = len(re.findall(r'Overfull \\hbox', txt))
    vbox = len(re.findall(r'Overfull \\vbox', txt))
    miss = len(re.findall(r'Missing character', txt))
    undef = len(set(re.findall(r"Reference `([^']+)' on page", txt))) + \
        len(set(re.findall(r"Citation `([^']+)' on page", txt)))
    pages = re.findall(r'Output written on main\.pdf \((\d+) pages?', txt)
    print('=' * 66)
    print('error %d | Overfull hbox %d | Overfull vbox %d | Missing character %d | 未定义引用 %d'
          % (err, hbox, vbox, miss, undef))
    if pages:
        print('页数 %s' % pages[-1])
    for pat, name in ((r'^!.*$', 'ERROR'), (r'Overfull \\[hv]box[^\n]*', 'OVERFULL'),
                      (r'Missing character[^\n]*', 'MISSCH'), (r"Reference `[^']+' on page", 'UNDEFREF')):
        hits = re.findall(pat, txt, re.M)
        for h in hits[:8]:
            print('  [%s] %s' % (name, h[:150]))
        if len(hits) > 8:
            print('  [%s] ... 共 %d 条' % (name, len(hits)))
    print('=' * 66)
    bad = err or hbox or vbox or miss or undef
    print('结论：%s' % ('不合格' if bad else '合格（0 error / 0 Overfull / 0 Missing character / 0 未定义引用）'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(parse() if '--parse-only' in sys.argv else run())

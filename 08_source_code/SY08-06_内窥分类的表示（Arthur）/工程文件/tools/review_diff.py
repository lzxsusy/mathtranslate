#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""审阅校对改动：统计每文件增删、新增注数、可疑删除、英文残留。"""
import subprocess, re, sys, os, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')
os.chdir(SRC)

def sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding='utf-8', errors='replace').stdout

num = sh('git diff --numstat')
rows = []
for line in num.strip().split('\n'):
    if not line.strip():
        continue
    add, dele, path = line.split('\t')
    rows.append((path, int(add) if add != '-' else 0, int(dele) if dele != '-' else 0))

print(f'{"file":26}{"add":>5}{"del":>5}{"校注":>5}{"译注":>5}{"待考":>5}  flags')
tot = collections.Counter()
for path, add, dele, in sorted(rows):
    f = os.path.join(SRC, path)
    txt = open(f, encoding='utf-8').read()
    jz = len(re.findall(r'\\textbf\{校注：\}', txt))
    yz = len(re.findall(r'\\textbf\{译注：\}', txt))
    dk = len(re.findall(r'\\textbf\{待考：\}', txt))
    flags = []
    if dele > add + 3:
        flags.append('DELETE>ADD')
    # 英文残留：新增行中含 >=6 个连续英文单词
    diff = sh(f'git diff -U0 -- {path}')
    added = [l[1:] for l in diff.split('\n') if l.startswith('+') and not l.startswith('+++')]
    for l in added:
        plain = re.sub(r'\$[^$]*\$|\\[a-zA-Z]+|\\[^a-zA-Z]|[{}]', ' ', l)
        if re.search(r'(?:[A-Za-z][A-Za-z\-]+[ ,]+){5,}[A-Za-z]', plain):
            flags.append('EN?')
            break
    print(f'{path:26}{add:5}{dele:5}{jz:5}{yz:5}{dk:5}  {" ".join(flags)}')
    tot['add'] += add; tot['del'] += dele; tot['校注'] += jz; tot['译注'] += yz; tot['待考'] += dk
print(f'{"TOTAL":26}{tot["add"]:5}{tot["del"]:5}{tot["校注"]:5}{tot["译注"]:5}{tot["待考"]:5}')

# -*- coding: utf-8 -*-
import sys, os, re, json
sys.stdout.reconfigure(encoding='utf-8')
WORK = r"D:\数译发布\gitee_shuyi\08_source_code\SY02-141_约化群的chtoucas与整体Langlands参数化\工程文件\work"
src = open(os.path.join(WORK, "source_fr.tex"), encoding="utf-8").read()
lines = src.split("\n")
bounds = {int(k): v for k, v in json.load(open(r"D:\数译发布\_tmp_sy02141\page_to_line.json")).items()}

# state at start of each line
envstack = []
depth = 0
in_display = False
in_inline = False
state = []
for i, l in enumerate(lines, 1):
    # record state at line start
    state.append((len(envstack), depth, in_display, in_inline))
    # scan chars for math and braces; env handled via regex on raw line approximated
    # remove comments
    s = re.sub(r'(?<!\\)%.*', '', l)
    # process inline math $...$ (ignore escaped)
    j = 0
    while j < len(s):
        c = s[j]
        if c == '\\':
            if j + 1 < len(s) and s[j+1] == '$':
                j += 2; continue
            if not in_inline and not in_display and s.startswith('\\[', j):
                in_display = True; j += 2; continue
            if in_display and s.startswith('\\]', j):
                in_display = False; j += 2; continue
            m = re.match(r'\\([a-zA-Z]+)', s[j:])
            if m and m.group(1) in ('begin','end'):
                # env handled below
                pass
            j += 1
            continue
        if c == '{': depth += 1
        elif c == '}': depth -= 1
        elif c == '$':
            if j+1 < len(s) and s[j+1] == '$':
                in_display = not in_display; j += 2; continue
            elif not in_display:
                in_inline = not in_inline
        j += 1
    for m in re.finditer(r'\\(begin|end)\{([^}]+)\}', s):
        kind, env = m.group(1), m.group(2)
        if kind == 'begin':
            if env != 'document': envstack.append(env)
        else:
            if envstack and envstack[-1] == env:
                envstack.pop()
            else:
                # mismatched: ignore for now
                if env in envstack:
                    while envstack and envstack[-1] != env: envstack.pop()
                    if envstack: envstack.pop()

def safe(i):  # 0-based index into lines -> state at line start
    e, d, disp, inl = state[i]
    l = lines[i]
    if not l.strip(): return False
    return e == 0 and d == 0 and not disp and not inl

safe_lines = [i+1 for i in range(len(lines)) if safe(i)]
print("total safe lines:", len(safe_lines))
for p in range(1, 42):
    b = bounds.get(p)
    if not b: continue
    cands = [s for s in safe_lines if b-5 <= s <= b+45]
    print(f"p{p:03d} startline {b}: safe {cands[:12]}")

# -*- coding: utf-8 -*-
"""Download a faster-whisper model dir from an HF mirror with parallel ranges.

usage: python get_model.py [repo] [dest]

HuggingFace is unreachable from this host, and hf-mirror's single stream stalled
at 768 MB on 2026-12-08; 16 ranged curl processes move ~3 GB in a few minutes.
Writes model.bin / config.json / tokenizer.json / vocabulary.json /
preprocessor_config.json, which is all CTranslate2 needs.
"""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

PARTS = 16
FILES = ['config.json', 'preprocessor_config.json', 'tokenizer.json',
         'vocabulary.json', 'model.bin']


def total_size(url):
    import re
    out = subprocess.run(['curl', '-skSL', '-r', '0-0', '-D', '-', '-o', os.devnull, url],
                         capture_output=True)
    text = out.stdout.decode('latin-1', 'replace')
    m = re.search(r'(?im)^content-range:\s*bytes\s+0-0/(\d+)', text)
    if m:
        return int(m.group(1))
    m = re.search(r'(?im)^content-length:\s*(\d+)', text)
    return int(m.group(1)) if m else 0


def get(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        print('have %s' % os.path.basename(dest))
        return
    total = total_size(url)
    if total < 1 << 20:
        subprocess.run(['curl', '-skSL', '--fail', '-o', dest, url], check=True)
        print('%s %d KB' % (os.path.basename(dest), os.path.getsize(dest) // 1024))
        return
    n = PARTS
    step = total // n + 1
    parts = []
    for i in range(n):
        s = i * step
        e = min(total - 1, s + step - 1)
        if s > e:
            continue
        p = '%s.part%02d' % (dest, i)
        parts.append((s, e, p))

    def one(t):
        s, e, p = t
        subprocess.run(['curl', '-skSL', '--fail', '-r', '%d-%d' % (s, e), '-o', p, url],
                       check=True)

    print('%s: %d ranges, %.2f GB' % (os.path.basename(dest), len(parts), total / 1e9), flush=True)
    with ThreadPoolExecutor(max_workers=len(parts)) as ex:
        for f in [ex.submit(one, t) for t in parts]:
            f.result()
    with open(dest + '.tmp', 'wb') as out:
        for _, _, p in parts:
            with open(p, 'rb') as f:
                for chunk in iter(lambda: f.read(1 << 20), b''):
                    out.write(chunk)
            os.remove(p)
    got = os.path.getsize(dest + '.tmp')
    if got != total:
        raise SystemExit('%s size %d != %d' % (dest, got, total))
    os.replace(dest + '.tmp', dest)
    print('%s %.2f GB ok' % (os.path.basename(dest), got / 1e9))


def main():
    repo = sys.argv[1] if len(sys.argv) > 1 else 'Systran/faster-whisper-large-v3'
    dest = sys.argv[2] if len(sys.argv) > 2 else 'large-v3'
    os.makedirs(dest, exist_ok=True)
    base = 'https://hf-mirror.com/%s/resolve/main/' % repo
    for name in FILES:
        get(base + name, os.path.join(dest, name))
    print('model dir ready:', os.path.abspath(dest))


if __name__ == '__main__':
    main()

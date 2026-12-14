# -*- coding: utf-8 -*-
"""Fetch one KITP talk: notes PDF, audio (.m4b) and optionally the movie (.mov).

usage: python fetch.py [slug] [--video] [--parts N]

KITP throttles a single connection to ~20 KB/s; parallel HTTP ranges from the
same host give ~5x (4 conns measured at ~96 KB/s on 2026-12-08).  So every
download is split into N ranged curl processes and concatenated, then checked
against the advertised Content-Range total.  Links come from
13_lecture_notes/queue/KITP讲座索引.tsv, so a unit never re-guesses URLs.
"""
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import paths

PARTS = 16
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'


def row_for(slug):
    import csv
    prog = None
    if '@' in slug:
        slug, prog = slug.split('@', 1)
    with open(paths.INDEX, encoding='utf-8') as f:
        for rec in csv.DictReader(f, delimiter='\t'):
            if rec['slug'] == slug and (prog is None or rec['program'] == prog):
                return rec
    raise SystemExit('slug %r not in %s' % (slug, paths.INDEX))


def total_size(url):
    """Parse 'Content-Range: bytes 0-0/12345' from a one-byte ranged GET."""
    out = subprocess.run(
        ['curl', '-skS', '-L', '-A', UA, '-r', '0-0', '-D', '-', '-o', os.devnull, url],
        capture_output=True)
    text = out.stdout.decode('latin-1', 'replace')
    m = re.search(r'(?im)^content-range:\s*bytes\s+0-0/(\d+)', text)
    if m:
        return int(m.group(1))
    m = re.search(r'(?im)^content-length:\s*(\d+)', text)
    return int(m.group(1)) if m else 0


def fetch_part(url, start, end, dest):
    subprocess.run(['curl', '-skS', '-L', '--fail', '-A', UA,
                    '-r', '%d-%d' % (start, end), '-o', dest, url], check=True)


def parallel_get(url, dest):
    total = total_size(url)
    if total <= 0:
        print('  no Content-Range, single stream', flush=True)
        subprocess.run(['curl', '-skS', '-L', '--fail', '-A', UA, '-o', dest + '.part', url],
                       check=True)
        os.replace(dest + '.part', dest)
        return
    n = max(1, min(PARTS, total // (1 << 20) or 1))
    step = total // n + 1
    parts = []
    for i in range(n):
        s = i * step
        e = min(total - 1, s + step - 1)
        if s > e:
            continue
        p = '%s.part%02d' % (dest, i)
        parts.append((s, e, p))
    print('  %d ranges, %.1f MB total' % (len(parts), total / 1e6), flush=True)
    with ThreadPoolExecutor(max_workers=len(parts)) as ex:
        futs = [ex.submit(fetch_part, url, s, e, p) for s, e, p in parts]
        for f in futs:
            f.result()
    with open(dest + '.part', 'wb') as out:
        for _, _, p in parts:
            with open(p, 'rb') as f:
                while True:
                    chunk = f.read(1 << 20)
                    if not chunk:
                        break
                    out.write(chunk)
            os.remove(p)
    got = os.path.getsize(dest + '.part')
    if got != total:
        raise SystemExit('size mismatch: got %d, want %d' % (got, total))
    os.replace(dest + '.part', dest)


def media_ok(path):
    """A truncated download is not usable: check the container, not just the size.

    An interrupted curl leaves a media file with a valid header but no moov
    atom; PyAV then raises 'Invalid data found' — exactly what a half-written
    audio.m4b looked like on 2026-12-08.
    """
    try:
        if path.lower().endswith('.pdf'):
            with open(path, 'rb') as f:
                return f.read(5) == b'%PDF-'
        import av
        with av.open(path) as c:
            return c.duration is not None and c.duration > 0
    except Exception:
        print('  %s unreadable, refetching' % os.path.basename(path))
        return False


def get(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0 and media_ok(dest):
        print('have  %-32s %8.1f MB' % (os.path.basename(dest), os.path.getsize(dest) / 1e6))
        return dest
    for f in (dest, dest + '.part'):
        if os.path.exists(f):
            os.remove(f)
    print('fetch %s' % url, flush=True)
    parallel_get(url, dest)
    print('  -> %s %.1f MB' % (os.path.basename(dest), os.path.getsize(dest) / 1e6))
    if not media_ok(dest):
        raise SystemExit('%s still unreadable after download' % dest)
    return dest


def main():
    global PARTS
    if '--parts' in sys.argv:
        PARTS = int(sys.argv[sys.argv.index('--parts') + 1])
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    slug = args[0] if args else paths.SLUG
    if not slug:
        raise SystemExit('usage: python fetch.py <slug> [--video] [--parts N]')
    rec = row_for(slug)
    get(rec['notes_pdf'], os.path.join(paths.LOCAL, 'notes.pdf'))
    get(rec['audio'], os.path.join(paths.LOCAL, 'audio.m4b'))
    if '--video' in sys.argv:
        get(rec['movie_mov'], os.path.join(paths.LOCAL, 'video.mov'))
    print('program=%s  date=%s  speaker=%s' % (rec['program'], rec['date'], rec['speaker']))
    print('title=%s' % rec['title'])


if __name__ == '__main__':
    main()

"""Download the official Perimeter archive and its board-snapshot PDF.

  python tools/fetch.py [--pdf-only] [--force]

All outputs stay under the gitignored _local/ directory.  The HTTP Range
resume loop is deliberate: the public archive may close long transfers.
The Bilibili re-upload (BV1iG41137Sq, cid 834670842) was only a locator.
"""
import os
import sys
import time

import requests

import paths

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36'


def download(url, dest, expected=None):
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        if expected and os.path.getsize(dest) != expected:
            raise SystemExit('existing file has wrong size: %s' % dest)
        print('have %s (%.1f MB)' % (os.path.basename(dest), os.path.getsize(dest) / 1e6))
        return
    part = dest + '.part'
    for attempt in range(12):
        offset = os.path.getsize(part) if os.path.exists(part) else 0
        headers = {'User-Agent': UA}
        if offset:
            headers['Range'] = 'bytes=%d-' % offset
        try:
            with requests.get(url, headers=headers, stream=True, timeout=(30, 90)) as r:
                r.raise_for_status()
                if offset and r.status_code != 206:
                    offset = 0
                    part = dest + '.part'
                    open(part, 'wb').close()
                with open(part, 'ab' if offset else 'wb') as f:
                    for chunk in r.iter_content(1 << 20):
                        if chunk:
                            f.write(chunk)
            got = os.path.getsize(part)
            if expected and got < expected:
                raise IOError('short read %d/%d' % (got, expected))
            os.replace(part, dest)
            print('got %s: %d bytes' % (os.path.basename(dest), got))
            return
        except Exception as e:
            print('attempt %d at %d bytes: %s: %s' % (attempt + 1,
                  os.path.getsize(part) if os.path.exists(part) else 0, type(e).__name__, e), flush=True)
            time.sleep(1.5)
    raise SystemExit('download failed: ' + url)


def main():
    if '--pdf-only' not in sys.argv:
        dest = paths.VIDEO
        if '--force' in sys.argv and os.path.exists(dest):
            os.remove(dest)
        if not os.path.exists(dest):
            r = requests.head(paths.OFFICIAL_MP4, headers={'User-Agent': UA}, timeout=30)
            r.raise_for_status()
            download(paths.OFFICIAL_MP4, dest, int(r.headers['content-length']))
    dest = paths.SLIDES_PDF
    if '--force' in sys.argv and os.path.exists(dest):
        os.remove(dest)
    if not os.path.exists(dest):
        r = requests.head(paths.OFFICIAL_PDF, headers={'User-Agent': UA}, timeout=30)
        r.raise_for_status()
        download(paths.OFFICIAL_PDF, dest, int(r.headers['content-length']))


if __name__ == '__main__':
    main()

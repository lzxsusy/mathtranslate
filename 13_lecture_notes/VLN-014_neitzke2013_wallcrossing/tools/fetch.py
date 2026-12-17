"""Fetch the two DASH tracks of the public Bilibili re-upload (BV18Ka1eEEcN, p1).

No account is required for the audio track.  A Netscape cookies file can be
passed with --cookies to request the highest available video rendition; the
file is local input and is never copied into the repository.

usage: python fetch.py [--cookies cookies.txt] [--force]
Outputs: _local/media/video.m4s, _local/media/audio.m4s (gitignored).
"""
import http.cookiejar
import json
import os
import sys
import time

import requests

import paths

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0 Safari/537.36')


def request_playurl(session):
    h = {'User-Agent': UA, 'Referer': 'https://www.bilibili.com/video/' + paths.BVID}
    r = session.get('https://api.bilibili.com/x/player/playurl', headers=h,
                    params={'bvid': paths.BVID, 'cid': paths.CID, 'qn': 116,
                            'fnval': 4048, 'fourk': 1, 'platform': 'pc', 'try_look': 1},
                    timeout=30)
    r.raise_for_status()
    j = r.json()
    if j.get('code') != 0:
        raise RuntimeError('playurl failed: %s' % j)
    return j, h


def download(urls, headers, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        print('have %s (%.1f MB)' % (os.path.basename(dest), os.path.getsize(dest) / 1e6))
        return
    tmp = dest + '.part'
    for attempt, u in enumerate(urls):
        try:
            t0 = time.time()
            with requests.get(u, headers=headers, stream=True, timeout=(30, 120)) as r:
                r.raise_for_status()
                total = int(r.headers.get('content-length') or 0)
                got = 0
                with open(tmp, 'wb') as f:
                    for chunk in r.iter_content(1 << 20):
                        if chunk:
                            f.write(chunk)
                            got += len(chunk)
            if total and got != total:
                raise IOError('size mismatch %d != %d' % (got, total))
            os.replace(tmp, dest)
            print('got %s: %.1f MB in %.1f s'
                  % (os.path.basename(dest), got / 1e6, time.time() - t0))
            return
        except Exception as e:
            print('attempt %d failed: %s: %s' % (attempt + 1, type(e).__name__, e),
                  flush=True)
    raise SystemExit('all CDN URLs failed for ' + dest)


def main():
    os.makedirs(paths.MEDIA, exist_ok=True)
    session = requests.Session()
    if '--cookies' in sys.argv:
        jar = http.cookiejar.MozillaCookieJar(sys.argv[sys.argv.index('--cookies') + 1])
        jar.load(ignore_discard=True, ignore_expires=True)
        session.cookies.update(jar)
    if '--force' not in sys.argv:
        if all(os.path.exists(p) and os.path.getsize(p) > 0
               for p in (paths.VIDEO, paths.AUDIO)):
            print('both tracks already present')
            return
    j, h = request_playurl(session)
    dash = j['data']['dash']
    video = max(dash['video'], key=lambda v: v.get('width', 0) * v.get('height', 0))
    audio = max(dash['audio'], key=lambda a: a.get('bandwidth', 0))
    print('video %sx%s id=%s; audio id=%s'
          % (video.get('width'), video.get('height'), video.get('id'), audio.get('id')))
    for kind, v, dest in [('video', video, paths.VIDEO), ('audio', audio, paths.AUDIO)]:
        urls = [v.get('baseUrl') or v.get('base_url')]
        urls += list(v.get('backupUrl') or v.get('backup_url') or [])
        download(urls, h, dest)


if __name__ == '__main__':
    main()

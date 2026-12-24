"""Fetch public Bilibili DASH streams for BLK-017 (Yale p=2, cid 37394317621, 7290 s). Local media keep the p01/ raw-work name convention.

Uses only public, anonymous endpoints; no login or cookies. Each stream keeps
all candidate base/backup URLs and writes atomically into _local/media/p01/.
The download is resumable with HTTP Range if a mirror drops the connection.

usage:
  python tools/fetch.py                  # video + audio
  python tools/fetch.py --audio-only     # audio only
  python tools/fetch.py --max-height 480
"""
import argparse
import json
import os
import sys
import time
import urllib.parse
import urllib.request
try:
    import requests
except ImportError:  # runtime without top-level requests ships it under pip._vendor
    from pip._vendor import requests

import paths

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0 Safari/537.36')

def public_json(url):
    req = urllib.request.Request(url, headers={'User-Agent': UA,
        'Referer': 'https://www.bilibili.com/video/' + paths.BVID})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode('utf-8'))

def get_playurl():
    q = urllib.parse.urlencode({'bvid': paths.BVID, 'cid': paths.CID, 'qn': 127,
        'fnval': 4048, 'fourk': 1, 'platform': 'pc', 'try_look': 1})
    j = public_json('https://api.bilibili.com/x/player/playurl?' + q)
    if j.get('code') != 0:
        raise SystemExit('playurl failed: %s' % j)
    return j['data']

def urls_of(rep):
    out = []
    for k in ('baseUrl', 'base_url'):
        if rep.get(k):
            out.append(rep[k])
    for k in ('backupUrl', 'backup_url'):
        out.extend(rep.get(k) or [])
    return out

def grab(urls, dest, referer):
    if os.path.exists(dest) and os.path.getsize(dest) > 100000:
        print('have %s (%d bytes)' % (os.path.basename(dest), os.path.getsize(dest)), flush=True)
        return
    tmp = dest + '.part'
    last = None
    for attempt in range(3):
        for u in urls:
            try:
                have = os.path.getsize(tmp) if os.path.exists(tmp) else 0
                h = {'User-Agent': UA, 'Referer': referer, 'Range': 'bytes=%d-' % have}
                t0 = time.time(); got = have
                with requests.get(u, headers=h, stream=True, timeout=(15, 30)) as r:
                    r.raise_for_status()
                    if have and r.status_code != 206:
                        have = 0; got = 0; mode = 'wb'
                    elif have:
                        mode = 'ab'
                    else:
                        mode = 'wb'
                    expected = int(r.headers.get('Content-Length') or 0) + have
                    total = int(r.headers.get('Content-Range', '').split('/')[-1]) if r.status_code == 206 and '/' in r.headers.get('Content-Range', '') else expected
                    last_report = time.time()
                    with open(tmp, mode) as f:
                        for chunk in r.iter_content(1 << 20):
                            if not chunk:
                                continue
                            f.write(chunk); got += len(chunk)
                            if time.time() - last_report > 15:
                                print('  %s %.1f/%.1f MB' % (os.path.basename(dest), got/1e6, total/1e6), flush=True)
                                last_report = time.time()
                if expected and got < expected:
                    raise IOError('short read %d < %d' % (got, expected))
                if total and got < total:
                    raise IOError('short read %d < %d total' % (got, total))
                if got <= 100000:
                    raise IOError('too small: %d' % got)
                os.replace(tmp, dest)
                print('got %s: %.1f MB in %.1f s (try %d)' %
                      (os.path.basename(dest), got / 1e6, time.time() - t0, attempt + 1), flush=True)
                return
            except Exception as e:
                last = '%s: %s' % (type(e).__name__, e)
                print('mirror interrupted (%s); next' % last, flush=True)
        time.sleep(1)
    raise SystemExit('all CDN URLs failed for %s (%s)' % (dest, last))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--audio-only', action='store_true')
    ap.add_argument('--max-height', type=int, default=720)
    args = ap.parse_args()
    os.makedirs(paths.MEDIA, exist_ok=True)
    data = get_playurl()
    dash = data.get('dash')
    if not dash:
        raise SystemExit('no DASH: %s' % {k: data.get(k) for k in ('quality', 'format', 'durl')})
    vs, auds = dash.get('video', []), dash.get('audio', [])
    if not auds:
        raise SystemExit('no audio stream')
    audio = max(auds, key=lambda a: a.get('bandwidth', 0))
    elig = [v for v in vs if int(v.get('height', 0)) <= args.max_height]
    video = max(elig or vs, key=lambda v: (v.get('height', 0), v.get('bandwidth', 0)))
    summary = {'bvid': paths.BVID, 'cid': paths.CID, 'part': paths.PART,
        'title': paths.TITLE_ZH, 'timelength_ms': data.get('timelength'),
        'quality': data.get('quality'), 'format': data.get('format'),
        'audio': {k: audio.get(k) for k in ('id', 'bandwidth', 'codecs')},
        'video': {k: video.get(k) for k in ('id', 'width', 'height', 'codecs', 'bandwidth')},
        'available_video': [(v.get('id'), v.get('width'), v.get('height'), v.get('codecs'), v.get('bandwidth')) for v in vs]}
    with open(os.path.join(paths.MEDIA, 'playurl_summary.json'), 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    print(json.dumps(summary, ensure_ascii=False), flush=True)
    referer = 'https://www.bilibili.com/video/' + paths.BVID
    grab(urls_of(audio), os.path.join(paths.MEDIA, 'audio.m4s'), referer)
    if not args.audio_only:
        grab(urls_of(video), os.path.join(paths.MEDIA, 'video.m4s'), referer)
    print('DONE p01', flush=True)

if __name__ == '__main__':
    main()

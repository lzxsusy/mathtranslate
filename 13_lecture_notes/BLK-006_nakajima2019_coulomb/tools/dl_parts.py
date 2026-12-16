"""Download one lecture of the Nakajima ICTP 2019 lecture series.

usage: BLK_PART=p01 python tools/dl_parts.py [--audio-only] [--video-only]

Bilibili dash: unauthenticated playurl tops out at 720p request / 480p actual,
so we ask for qn=80 and take the largest-bandwidth video / audio representation
the server returns.  Writes  $BLK_WORK/ictp/video/pNN.m4s  and
$BLK_WORK/ictp/audio/pNN.m4s.  Nothing is written inside the repository.
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
API = 'https://api.bilibili.com/x/player/playurl'


def playurl(bvid, cid):
    q = urllib.parse.urlencode({'bvid': bvid, 'cid': cid, 'qn': 80, 'fnval': 4048,
                                'fourk': 1, 'platform': 'pc'})
    req = urllib.request.Request(API + '?' + q, headers={
        'User-Agent': UA, 'Referer': 'https://www.bilibili.com/video/' + bvid})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode('utf-8'))


def best(dash, kind):
    cands = [d for d in dash.get(kind, []) if d.get('baseUrl') or d.get('base_url')]
    cands.sort(key=lambda d: d.get('bandwidth', 0))
    return cands[-1]


def ok_media(path):
    try:
        import av
        with av.open(path) as c:
            return c.duration is not None and c.duration > 0
    except Exception:
        return False


def _urls(rep):
    return [u for u in ([rep.get('baseUrl') or rep.get('base_url')]
                        + (rep.get('backupUrl') or rep.get('backup_url') or [])) if u]


def grab(urls, out, bvid):
    if os.path.exists(out) and os.path.getsize(out) > 100000 and ok_media(out):
        print('have', out, os.path.getsize(out), flush=True)
        return os.path.getsize(out)
    tmp = out + '.part'
    last = None
    for url in urls:
        try:
            t0 = time.time()
            with requests.get(url, headers={
                    'User-Agent': UA,
                    'Referer': 'https://www.bilibili.com/video/' + bvid,
                    'Range': 'bytes=0-'}, stream=True, timeout=(15, 60)) as r:
                r.raise_for_status()
                with open(tmp, 'wb') as f:
                    for chunk in r.iter_content(1 << 20):
                        if chunk:
                            f.write(chunk)
            if os.path.getsize(tmp) > 100000 and ok_media(tmp):
                os.replace(tmp, out)
                print('  downloaded %.0f MB in %.0f s' % (
                    os.path.getsize(out) / 1e6, time.time() - t0), flush=True)
                return os.path.getsize(out)
            last = 'file too small or unreadable'
        except Exception as e:
            last = '%s: %s' % (type(e).__name__, e)
        print('  retry next host:', last, flush=True)
        if os.path.exists(tmp):
            os.remove(tmp)
    raise SystemExit('download failed for %s: %s' % (out, last))


def main():
    audio_only = '--audio-only' in sys.argv
    video_only = '--video-only' in sys.argv
    info = paths.INFO
    bvid, cid = info['bvid'], info['cid']
    data = playurl(bvid, cid)['data']
    dash = data['dash']
    v, a = best(dash, 'video'), best(dash, 'audio')
    os.makedirs(os.path.dirname(paths.VIDEO), exist_ok=True)
    os.makedirs(os.path.dirname(paths.AUDIO), exist_ok=True)
    print('%s %s video %dx%d bw=%s / audio id=%s bw=%s'
          % (paths.PART, info['lecture'], v['width'], v['height'],
             v['bandwidth'], a['id'], a['bandwidth']), flush=True)
    if not audio_only:
        print('%s video %s B' % (paths.PART, grab(
            _urls(v), paths.VIDEO, bvid)), flush=True)
    if not video_only:
        print('%s audio %s B' % (paths.PART, grab(
            _urls(a), paths.AUDIO, bvid)), flush=True)
    print('DONE %s' % paths.PART, flush=True)


if __name__ == '__main__':
    main()

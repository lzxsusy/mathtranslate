"""Download one part of the Bilibili eleven-part Sheridan course into the workspace.

usage: python tools/dl_parts.py <page> <cid> [--audio-only]

Bilibili dash: unauthenticated playurl tops out at 480p, so we ask for qn=80 and
then take the largest-bandwidth video / audio representation the server returns.
Writes  $BLK_WORK/hms/video/pNN.m4s  and  $BLK_WORK/hms/audio/pNN.m4s.
Nothing is written inside the repository (video never enters git).
"""
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

BV = 'BV1ss411P7Tx'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
API = 'https://api.bilibili.com/x/player/playurl'


def playurl(cid):
    q = urllib.parse.urlencode({'bvid': BV, 'cid': cid, 'qn': 80, 'fnval': 4048,
                                'fourk': 1, 'platform': 'pc'})
    req = urllib.request.Request(API + '?' + q, headers={
        'User-Agent': UA, 'Referer': 'https://www.bilibili.com/video/' + BV})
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


def grab(url, out):
    if os.path.exists(out) and os.path.getsize(out) > 100000 and ok_media(out):
        print('have', out, os.path.getsize(out), flush=True)
        return os.path.getsize(out)
    tmp = out + '.part'
    subprocess.check_call(['curl', '-sSL', '-A', UA,
                           '-e', 'https://www.bilibili.com/video/' + BV,
                           '-o', tmp, url])
    os.replace(tmp, out)
    return os.path.getsize(out)


def main():
    page = sys.argv[1].zfill(2)
    cid = int(sys.argv[2])
    audio_only = '--audio-only' in sys.argv
    data = playurl(cid)['data']
    dash = data['dash']
    v, a = best(dash, 'video'), best(dash, 'audio')
    os.makedirs(os.path.dirname(paths.VIDEO), exist_ok=True)
    os.makedirs(os.path.dirname(paths.AUDIO), exist_ok=True)
    vout = os.path.join(os.path.dirname(paths.VIDEO), 'p%s.m4s' % page)
    aout = os.path.join(os.path.dirname(paths.AUDIO), 'p%s.m4s' % page)
    print('p%s video %dx%d bw=%s / audio id=%s bw=%s'
          % (page, v['width'], v['height'], v['bandwidth'], a['id'], a['bandwidth']), flush=True)
    if not audio_only:
        print('p%s video %s B' % (page, grab(v['baseUrl'] if 'baseUrl' in v else v['base_url'], vout)), flush=True)
    print('p%s audio %s B' % (page, grab(a['baseUrl'] if 'baseUrl' in a else a['base_url'], aout)), flush=True)
    print('DONE p%s' % page, flush=True)


if __name__ == '__main__':
    main()

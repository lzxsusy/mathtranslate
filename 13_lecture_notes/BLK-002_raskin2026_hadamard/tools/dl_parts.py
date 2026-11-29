"""Download one part of the Bilibili six-part series into the workspace.

usage: python tools/dl_parts.py <page> <cid>

Bilibili dash: unauthenticated playurl tops out at 480p, so we ask for qn=64 and
then take the largest-bandwidth video / audio representation the server returns.
Writes  $BLK_WORK/had/video/p<N>.m4s  and  $BLK_WORK/had/audio/p<N>.m4s.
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

BV = 'BV1pKwNzrEKK'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
API = 'https://api.bilibili.com/x/player/playurl'


def playurl(cid):
    # platform=pc is what still returns `dash` unauthenticated (html5 now hands
    # back a single mp4 `durl`); the best representation stays 480p either way.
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


def grab(url, out):
    subprocess.check_call(['curl', '-sSL', '-A', UA,
                           '-e', 'https://www.bilibili.com/video/' + BV,
                           '-o', out, url])
    return os.path.getsize(out)


def main():
    page, cid = sys.argv[1], sys.argv[2]
    data = playurl(cid)['data']
    dash = data['dash']
    v, a = best(dash, 'video'), best(dash, 'audio')
    os.makedirs(os.path.dirname(paths.VIDEO), exist_ok=True)
    os.makedirs(os.path.dirname(paths.AUDIO), exist_ok=True)
    vout = os.path.join(os.path.dirname(paths.VIDEO), 'p%s.m4s' % page)
    aout = os.path.join(os.path.dirname(paths.AUDIO), 'p%s.m4s' % page)
    print('p%s video %dx%d bw=%s / audio id=%s bw=%s'
          % (page, v['width'], v['height'], v['bandwidth'], a['id'], a['bandwidth']), flush=True)
    print('p%s video %s B' % (page, grab(v['baseUrl'], vout)), flush=True)
    print('p%s audio %s B' % (page, grab(a['baseUrl'], aout)), flush=True)
    print('DONE p%s -> %s' % (page, os.path.dirname(vout)), flush=True)


if __name__ == '__main__':
    main()

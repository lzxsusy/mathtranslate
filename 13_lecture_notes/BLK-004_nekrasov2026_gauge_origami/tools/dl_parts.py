"""Download one lecture of the Nekrasov Pre-Strings 2026 mini-course.

usage: BLK_PART=p01 python tools/dl_parts.py [--audio-only] [--video-only]

Bilibili dash: unauthenticated playurl tops out at 720p request / 480p actual,
so we ask for qn=80 and take the largest-bandwidth video / audio representation
the server returns.  Writes  $BLK_WORK/gauge/video/pNN.m4s  and
$BLK_WORK/gauge/audio/pNN.m4s.  Nothing is written inside the repository.
"""
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request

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


def grab(url, out, bvid):
    if os.path.exists(out) and os.path.getsize(out) > 100000 and ok_media(out):
        print('have', out, os.path.getsize(out), flush=True)
        return os.path.getsize(out)
    tmp = out + '.part'
    subprocess.check_call(['curl', '-sSL', '-A', UA,
                           '-e', 'https://www.bilibili.com/video/' + bvid,
                           '-o', tmp, url])
    os.replace(tmp, out)
    return os.path.getsize(out)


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
            v.get('baseUrl') or v.get('base_url'), paths.VIDEO, bvid)), flush=True)
    if not video_only:
        print('%s audio %s B' % (paths.PART, grab(
            a.get('baseUrl') or a.get('base_url'), paths.AUDIO, bvid)), flush=True)
    print('DONE %s' % paths.PART, flush=True)


if __name__ == '__main__':
    main()

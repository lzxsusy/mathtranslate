"""Fetch the public Bilibili DASH streams for BV1z9kozDE2T.

No account or cookies are needed: the public playurl endpoint offers 1080p
AVC plus AAC audio.  Only the best available public renditions are used; no
pay/login wall is bypassed.  Outputs stay in _local/media/{video.m4s,audio.m4s}
(gitignored) together with playurl_summary.json.

usage:
  python tools/fetch.py               # audio + best public video (<=1080p)
  python tools/fetch.py --audio-only  # audio only, for ASR
  python tools/fetch.py --max-height 720 --force
"""
import argparse
import json
import os
import sys
import time

import requests

import paths

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0 Safari/537.36')
REFERER = 'https://www.bilibili.com/video/' + paths.BVID


def playurl(session):
    h = {'User-Agent': UA, 'Referer': REFERER}
    r = session.get('https://api.bilibili.com/x/player/playurl', headers=h,
                    params={'bvid': paths.BVID, 'cid': paths.CID, 'qn': 127,
                            'fnval': 4048, 'fourk': 1, 'platform': 'pc', 'try_look': 1},
                    timeout=30)
    r.raise_for_status()
    j = r.json()
    if j.get('code') != 0:
        raise RuntimeError('playurl failed: %s' % j)
    return j['data'], h


def download(urls, headers, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        print('have %s (%.1f MB)' % (dest, os.path.getsize(dest) / 1e6), flush=True)
        return
    tmp = dest + '.part'
    last = None
    for u in urls:
        if not u:
            continue
        try:
            t0 = time.time()
            with requests.get(u, headers=headers, stream=True, timeout=(30, 180)) as r:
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
            print('got %s: %.1f MB in %.1f s' % (os.path.basename(dest), got / 1e6, time.time() - t0), flush=True)
            return
        except Exception as e:  # try next CDN mirror
            last = e
            print('mirror failed: %s: %s' % (type(e).__name__, e), flush=True)
    raise SystemExit('all CDN URLs failed for %s (%s)' % (dest, last))


def view_summary(session):
    """Metadata actually observed from the public view API (no credentials)."""
    r = session.get('https://api.bilibili.com/x/web-interface/view', params={'bvid': paths.BVID},
                    headers={'User-Agent': UA}, timeout=30)
    j = r.json()
    d = j.get('data') or {}
    return {k: d.get(k) for k in ('bvid', 'aid', 'title', 'pubdate', 'cid', 'duration', 'owner',
                                  'rights', 'pages', 'desc')}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--max-height', type=int, default=1080)
    ap.add_argument('--audio-only', action='store_true')
    ap.add_argument('--force', action='store_true')
    args = ap.parse_args()
    os.makedirs(paths.MEDIA, exist_ok=True)
    audio_dest = os.path.join(paths.MEDIA, 'audio.m4s')
    video_dest = os.path.join(paths.MEDIA, 'video.m4s')
    if not args.force and os.path.exists(audio_dest) and os.path.getsize(audio_dest) > 0:
        if args.audio_only or (os.path.exists(video_dest) and os.path.getsize(video_dest) > 0):
            print('media already present')
            return
    session = requests.Session()
    data, h = playurl(session)
    dash = data.get('dash')
    if not dash:
        raise SystemExit('no DASH: %s' % {k: data.get(k) for k in ('quality', 'format', 'url')})
    videos = dash.get('video', [])
    audios = dash.get('audio', [])
    if not audios:
        raise SystemExit('no audio stream')
    audio = max(audios, key=lambda a: a.get('bandwidth', 0))
    eligible = [v for v in videos if int(v.get('height', 0)) <= args.max_height]
    video = max(eligible or videos, key=lambda v: (v.get('height', 0), v.get('bandwidth', 0)))
    summary = {
        'bvid': paths.BVID, 'cid': paths.CID, 'title': paths.TITLE_EN,
        'timelength_ms': data.get('timelength'), 'quality': data.get('quality'), 'format': data.get('format'),
        'audio': {'id': audio.get('id'), 'bandwidth': audio.get('bandwidth'), 'codecs': audio.get('codecs')},
        'video': {'id': video.get('id'), 'width': video.get('width'), 'height': video.get('height'),
                  'codecs': video.get('codecs'), 'bandwidth': video.get('bandwidth')},
        'available_video': [(v.get('id'), v.get('width'), v.get('height'), v.get('codecs'), v.get('bandwidth')) for v in videos],
        'view': view_summary(session),
    }
    with open(os.path.join(paths.MEDIA, 'playurl_summary.json'), 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    print(json.dumps({k: summary[k] for k in ('bvid', 'cid', 'timelength_ms', 'quality', 'format', 'video', 'audio')},
                     ensure_ascii=False), flush=True)
    url_keys = ('baseUrl', 'base_url')
    back_keys = ('backupUrl', 'backup_url')
    download([audio.get(k) for k in url_keys] + list(audio.get(back_keys[0]) or audio.get(back_keys[1]) or []), h, audio_dest)
    if not args.audio_only:
        download([video.get(k) for k in url_keys] + list(video.get(back_keys[0]) or video.get(back_keys[1]) or []), h, video_dest)


if __name__ == '__main__':
    main()

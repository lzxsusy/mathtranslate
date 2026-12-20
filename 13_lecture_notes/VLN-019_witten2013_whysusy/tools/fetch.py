"""Fetch public Bilibili metadata and the two DASH tracks into _local/.

  python tools/fetch.py [--metadata-only] [--force]

No login, cookie or paid access is used.  Public API responses are saved as
provenance under _local/ref/.  Raw media stays in the gitignored _local/media.
If the CDN URLs have expired, rerun this script to obtain fresh ones.
"""
import json
import os
import sys
import time

import requests

import paths

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0 Safari/537.36')
H = {'User-Agent': UA, 'Referer': 'https://www.bilibili.com/video/' + paths.BVID}


def dump(obj, name):
    os.makedirs(paths.REF, exist_ok=True)
    p = os.path.join(paths.REF, name)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False)
    print('metadata ->', p)


def download(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        print('have', dest, os.path.getsize(dest))
        return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    part = dest + '.part'
    for attempt in range(8):
        try:
            with requests.get(url, headers={**H, 'Range': 'bytes=0-'}, stream=True, timeout=(20, 90)) as r:
                r.raise_for_status()
                with open(part, 'wb') as f:
                    for chunk in r.iter_content(1 << 20):
                        if chunk:
                            f.write(chunk)
            os.replace(part, dest)
            print('got', dest, os.path.getsize(dest), flush=True)
            return
        except Exception as e:
            print('retry', attempt + 1, type(e).__name__, str(e)[:120], flush=True)
            time.sleep(1.5)
    raise SystemExit('download failed: ' + dest)


def main():
    v = requests.get('https://api.bilibili.com/x/web-interface/view',
                     params={'bvid': paths.BVID}, headers=H, timeout=30).json()
    assert v.get('code') == 0, v.get('message')
    dump(v, 'bilibili_view.json')
    part = next(p for p in v['data']['pages'] if p['page'] == paths.PAGE)
    assert part['cid'] == paths.CID, part['cid']
    print('PART', part['page'], part['cid'], part['duration'], part['part'])
    if '--metadata-only' in sys.argv:
        return
    j = requests.get('https://api.bilibili.com/x/player/playurl',
                     params={'bvid': paths.BVID, 'cid': paths.CID, 'qn': 127, 'fnval': 4048,
                             'fourk': 1, 'platform': 'pc', 'try_look': 1}, headers=H, timeout=30).json()
    assert j.get('code') == 0 and j['data'].get('dash'), j.get('message')
    dump(j, 'playurl_p10.json')
    dash = j['data']['dash']
    # highest-bandwidth H.264 video and AAC audio representation offered
    vids = sorted(dash['video'], key=lambda x: x['bandwidth'], reverse=True)
    auds = sorted(dash['audio'], key=lambda x: x['bandwidth'], reverse=True)
    print('video', [(x['id'], x['width'], x['height'], x['codecs'], x['bandwidth']) for x in vids])
    print('audio', [(x['id'], x['bandwidth'], x['codecs']) for x in auds])
    if '--force' in sys.argv:
        for p in (paths.VIDEO, paths.AUDIO):
            if os.path.exists(p):
                os.remove(p)
    pick = next(x for x in vids if x['id'] == 64)  # observed 720p stream; refuse silent downgrade
    download(pick.get('baseUrl') or pick.get('base_url'), paths.VIDEO)
    download(auds[0].get('baseUrl') or auds[0].get('base_url'), paths.AUDIO)


if __name__ == '__main__':
    main()

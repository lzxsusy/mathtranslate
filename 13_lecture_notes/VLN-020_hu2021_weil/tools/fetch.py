"""Fetch public metadata, official PPT, and DASH streams into _local/.

    python tools/fetch.py [--metadata-only] [--force]

No login, cookie, or paid access is used.  Raw media, the original PPT, and
API responses stay in gitignored _local/ and are never published by this repo.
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
PAGE = 'https://math.nju.edu.cn/xsbg/bkslt/20240322/i262317.html'
PDF = 'https://math.nju.edu.cn/DFS//file/2021/10/25/2021102509303698519v3ps.pdf'


def dump(obj, name):
    os.makedirs(paths.REF, exist_ok=True)
    p = os.path.join(paths.REF, name)
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False)
    print('metadata ->', p)


def download(url, dest, headers=None, force=False):
    if os.path.exists(dest) and os.path.getsize(dest) > 0 and not force:
        print('have', dest, os.path.getsize(dest), flush=True)
        return
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    part = dest + '.part'
    for attempt in range(8):
        try:
            with requests.get(url, headers=headers or H, stream=True, timeout=(20, 90)) as r:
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
    for pn, meta in paths.PARTS.items():
        part = next(p for p in v['data']['pages'] if p['page'] == meta['page'])
        assert part['cid'] == meta['cid'], part['cid']
        print('PART', part['page'], part['cid'], part['duration'], part['part'], flush=True)
    if '--metadata-only' in sys.argv:
        return
    # Official university page supplies the presenter's own 90-page Beamer PDF.
    os.makedirs(paths.REF, exist_ok=True)
    page = requests.get(PAGE, headers={'User-Agent': UA}, timeout=30)
    page.raise_for_status()
    open(os.path.join(paths.REF, 'nju_page.html'), 'wb').write(page.content)
    download(PDF, paths.SLIDES_PDF, headers={'User-Agent': UA, 'Referer': PAGE}, force='--force' in sys.argv)
    force = '--force' in sys.argv
    for pn, meta in paths.PARTS.items():
        j = requests.get('https://api.bilibili.com/x/player/playurl',
                         params={'bvid': paths.BVID, 'cid': meta['cid'], 'qn': 127, 'fnval': 4048,
                                 'fourk': 1, 'platform': 'pc', 'try_look': 1}, headers=H, timeout=30).json()
        assert j.get('code') == 0 and j['data'].get('dash'), j.get('message')
        dump(j, 'playurl_' + pn + '.json')
        dash = j['data']['dash']
        vids = dash['video']
        auds = sorted(dash['audio'], key=lambda x: x['bandwidth'], reverse=True)
        print(pn, 'video', [(x['id'], x['width'], x['height'], x['codecs'], x['bandwidth']) for x in vids])
        print(pn, 'audio', [(x['id'], x['bandwidth'], x['codecs']) for x in auds])
        pick = next(x for x in vids if x['id'] == 80 and x['codecs'].startswith('avc1'))
        for name, item in [('video', pick), ('audio', auds[0])]:
            dest = os.path.join(paths.MEDIA, pn + '_' + name + '.m4s')
            if force and os.path.exists(dest):
                os.remove(dest)
            download(item.get('baseUrl') or item.get('base_url'), dest, headers={**H, 'Range': 'bytes=0-'})


if __name__ == '__main__':
    main()

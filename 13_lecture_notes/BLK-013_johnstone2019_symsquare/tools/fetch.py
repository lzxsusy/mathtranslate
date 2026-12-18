"""Fetch the public Bilibili progressive MP4 for this part (no login, no cookies).

The public HTML5 playurl endpoint returns one H.264/AAC MP4 (quality 80;
this series' files are 1920x1080).  The output is local-only:
_local/media/pNN.mp4, together with a small non-secret summary JSON.

usage: python tools/fetch.py [--force]
"""
import argparse, json, os, time
import requests
import paths

UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/124.0 Safari/537.36')
REFERER = 'https://www.bilibili.com/video/' + paths.BVID


def playurl():
    h = {'User-Agent': UA, 'Referer': REFERER}
    r = requests.get('https://api.bilibili.com/x/player/playurl', headers=h, timeout=30,
                     params={'bvid': paths.BVID, 'cid': paths.CID, 'qn': 80, 'fnval': 1,
                             'platform': 'html5', 'high_quality': 1})
    r.raise_for_status()
    j = r.json()
    if j.get('code') != 0:
        raise SystemExit('playurl failed: %s' % j.get('message'))
    return j['data'], h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--force', action='store_true')
    args = ap.parse_args()
    os.makedirs(paths.MEDIA, exist_ok=True)
    dest = os.path.join(paths.MEDIA, paths.RAW_NAME + '.mp4')
    data, headers = playurl()
    durl = (data.get('durl') or [])
    if not durl:
        raise SystemExit('no progressive durl: quality=%s format=%s' % (data.get('quality'), data.get('format')))
    item = durl[0]
    summary = {'bvid': paths.BVID, 'cid': paths.CID, 'part': paths.PART,
               'quality': data.get('quality'), 'format': data.get('format'),
               'size': item.get('size'), 'length_ms': item.get('length')}
    with open(os.path.join(paths.MEDIA, 'playurl_' + paths.RAW_NAME + '.json'), 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
    want = int(item.get('size') or 0)
    have = os.path.getsize(dest) if os.path.exists(dest) else 0
    if have == want and want > 0 and not args.force:
        print('already have %s (%d bytes)' % (dest, have)); return
    tmp = dest + '.part'
    if args.force and os.path.exists(dest):
        os.remove(dest)
    t0 = time.time()
    with requests.get(item['url'], headers=headers, stream=True, timeout=(30, 120)) as r:
        r.raise_for_status()
        mode = 'ab' if os.path.exists(tmp) and os.path.getsize(tmp) < want else 'wb'
        with open(tmp, mode) as f:
            for chunk in r.iter_content(1 << 20):
                if chunk:
                    f.write(chunk)
    if want and os.path.getsize(tmp) != want:
        raise SystemExit('size mismatch %d != %d; rerun to resume' % (os.path.getsize(tmp), want))
    os.replace(tmp, dest)
    print('got %s: %.1f MB in %.1f s' % (os.path.basename(dest), os.path.getsize(dest) / 1e6, time.time() - t0))


if __name__ == '__main__':
    main()

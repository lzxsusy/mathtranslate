"""Download the Raskin lecture's dash streams (highest bitrate the guest API offers).

usage: cd <workdir with video/ audio/>; python dl.py

B 站未登录最高 480p（qn=64），本讲 video id=32 852x480、audio id=30280；
取 dash 里 bandwidth 最大的 video/audio 各下一条。已存在的 >1MB 文件跳过，
所以中断后重跑是安全的。视频/音频不进 git，工作目录用 raskin_work。
"""
import json, io, subprocess, os, time

BVID = 'BV1FrugzBEj2'
CIDS = [(1, 30978080835)]
UA = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
      '(KHTML, like Gecko) Chrome/120 Safari/537.36')
REF = 'https://www.bilibili.com'


def api(url):
    out = subprocess.run(['curl', '-s', '-A', UA, '-e', REF, url],
                         capture_output=True).stdout
    return json.loads(out.decode('utf-8'))


for n, cid in CIDS:
    ap = ('https://api.bilibili.com/x/player/playurl?bvid=%s&cid=%d'
          '&qn=64&fnval=16&fourk=1' % (BVID, cid))
    d = api(ap)['data']['dash']
    v = max(d['video'], key=lambda x: x['bandwidth'])
    a = max(d['audio'], key=lambda x: x['bandwidth'])
    for kind, u, f in (('video', v['baseUrl'], 'video/lec%d.m4s' % n),
                       ('audio', a['baseUrl'], 'audio/lec%d.m4s' % n)):
        if os.path.exists(f) and os.path.getsize(f) > 1_000_000:
            print('skip', f, os.path.getsize(f), flush=True)
            continue
        t0 = time.time()
        r = subprocess.run(
            ['curl', '-s', '-A', UA, '-e', REF, u, '-o', f,
             '-w', '%{http_code} %{size_download}'],
            capture_output=True)
        print(n, kind, r.stdout.decode(), '%.1fs' % (time.time() - t0), flush=True)
print('DONE')

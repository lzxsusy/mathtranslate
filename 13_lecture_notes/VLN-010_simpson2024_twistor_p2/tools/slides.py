"""幻灯片类：按固定步长抽帧、裁出投影区、算相邻帧差找翻页，落代表帧。

usage: python slides.py [视频] [步长秒] [阈值]
产物：_local/frames/slides/sNNN_tHHMMSS.jpg（每张换页后的首帧）+ 打印 shot 表
仅供本机判形态/定位章节；不抽逐页 deck、不入仓。
"""
import os
import sys

import av

import paths

# 本讲画面 2400x1600：屏幕录制白板区约占左侧 1760x1170，去掉右侧讲者小窗与底部任务栏
BOX = tuple(int(x) for x in os.environ.get('VLN_BOX', '16,224,1760,1396').split(','))


def thumb(img, box=BOX, w=320):
    c = img.crop(box).convert('L').resize((w, round((box[3] - box[1]) * w / (box[2] - box[0]))))
    return c


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else paths.VIDEO
    step = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
    th = float(sys.argv[3]) if len(sys.argv) > 3 else 6.0  # 0-255 灰度平均绝对差

    out = os.path.join(paths.FRAMES, 'slides')
    os.makedirs(out, exist_ok=True)
    container = av.open(src)
    vs = container.streams.video[0]
    tb = float(vs.time_base)
    total = float(container.duration) / 1e6
    next_t = 0.0
    prev = None
    shots = []
    n = 0
    for frame in container.decode(vs):
        t = float(frame.pts * tb)
        if t + 1e-6 < next_t:
            continue
        next_t += step
        img = frame.to_image()
        th_img = thumb(img)
        px = th_img.load()
        w, h = th_img.size
        if prev is not None:
            pp = prev.load()
            s = 0
            cnt = 0
            for y in range(0, h, 2):
                for x in range(0, w, 2):
                    s += abs(px[x, y] - pp[x, y])
                    cnt += 1
            d = s / float(cnt)
            if d > th:
                shots.append((t, d))
                name = 's%03d_t%s.jpg' % (len(shots), fmt(t))
                img.save(os.path.join(out, name), quality=88)
        prev = th_img
        n += 1
    container.close()
    print('sampled %d frames every %.0f s, %d shots (th=%.0f), total %.1f s'
          % (n, step, len(shots), th, total))
    prev_t = 0.0
    for i, (t, d) in enumerate(shots + [(total, 0.0)]):
        print('%02d:%02d:%02d  dur=%5.0fs  d=%5.1f' % (t // 3600, (t % 3600) // 60, t % 60,
                                                       t - prev_t, d))
        prev_t = t


def fmt(t):
    return '%02d%02d%02d' % (t // 3600, (t % 3600) // 60, t % 60)


if __name__ == '__main__':
    main()

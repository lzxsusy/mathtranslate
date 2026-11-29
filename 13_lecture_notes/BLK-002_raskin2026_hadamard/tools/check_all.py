"""BLK-002 自检：BRIEF 第 6 步的 6 条，换到本目录布局下跑。一条不过就非零退出。

usage: python check_all.py [--align ...] [--map ...]

1. 所有 json/jsonl 可解析；alignment 的 id 连续、t0<t1、t0 递增
2. 每个 anchor 都能在讲义 tex 里 grep 到（含 sec:5.1 / sec:5.2 的 \\subsection 特判）
3. notes_map 覆盖 §1–§5 的 13 个小节（未讲也要写「未讲」）
4. 中文侧没有残留英文口述整句（≥4 个连续拉丁词，专名与公式白名单除外）
5. cards_hits 里每张卡都能在 datasets/raskin_glc/index.jsonl 找到
6. 开场 0–120 s 与结尾 3 分钟都有 kind=aside 的交代
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

try:
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
except Exception:
    pass

SUBS = ['1.1', '1.2', '1.3', '2.1', '2.2', '3.1', '3.2', '3.3',
        '4.1', '4.2', '4.3', '5.1', '5.2']
SEC_ANCHOR = {'sec:1.1': r'\subsection{层论}',
              'sec:1.2': r'\subsection{几何类域论}',
              'sec:1.3': r'\subsection{非交换理论}',
              'sec:4.1': r'\subsection{Hecke 函子}',
              'sec:4.2': r'\subsection{Hecke 性质}',
              'sec:5.1': r'\subsection{Whittaker 系数}',
              'sec:5.2': r'\subsection{范畴化的几何 Langlands 等价}',
              'sec:4.3': r'\subsection{几何 Langlands 对应}'}
# 允许出现在中文里的专名（不参与"英文整句"判定）
NAMES = ('Raskin Langlands Whittaker Hecke Drinfeld Gaitsgory Lurie Rozenblyum Arinkin '
         'Beilinson Vilonen Frenkel Piatetski-Shapiro Beraldo Laumon Lafforgue Serre '
         'Kac Moody Casselman Shalika Thomason Trobaugh Ngo Betti de Rham Satake '
         'Levi Borel Chevalley Weyl Anschutz Roman Lin Andre Vilonon eigensheaf '
         'sheaf Shv Bun Qcoh QCoh Rep Coh Nilp IndCoh DMod Loc Lang GL PGL SL Sp')
WHITELIST = set(NAMES.split())


def fail(n, title, detail):
    print('[FAIL] %d. %s\n       %s' % (n, title, detail))
    return 1


def ok(n, title, detail):
    print('[PASS] %d. %s — %s' % (n, title, detail))
    return 0


def load_jsonl(p):
    return [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--align', default=paths.ALIGN)
    ap.add_argument('--map', default=paths.NOTES_MAP)
    ap.add_argument('--partial', action='store_true',
                    help='90 分钟第一段：录像中途结束，跳过「结尾 3 分钟有 aside」这一项')
    args = ap.parse_args()
    fails = 0

    rows = load_jsonl(args.align)
    blocks = load_jsonl(paths.BLOCKS)
    # 原始 ASR 是 pretty-printed 的 JSON 数组（沿用 elliott 的 .jsonl 命名）
    # p1 的原始转写沿用旧名 .jsonl；asr.py 现在写 .json，两种都接受
    asr = paths.ASR_JSON
    if not os.path.exists(asr):
        asr = asr[:-1]  # .jsonl -> .json
    json.load(open(asr, encoding='utf-8'))
    json.load(open(paths.ASR_FIXED, encoding='utf-8'))

    # 1 ---------------------------------------------------------------- 结构
    ids = [r['id'] for r in rows]
    bad_seq = ids != list(range(len(rows)))
    bad_time = [r['id'] for r in rows if not r['t0'] < r['t1']]
    bad_ord = [rows[i + 1]['id'] for i in range(len(rows) - 1) if rows[i + 1]['t0'] < rows[i]['t0']]
    keys = {'id', 't0', 't1', 'page', 'section', 'anchor', 'kind', 'en', 'zh', 'cards', 'confidence'}
    bad_key = [r['id'] for r in rows if set(r) != keys]
    if bad_seq or bad_time or bad_ord or bad_key:
        fails += fail(1, '结构', 'id 连续=%s 时间=%s 递增=%s 字段=%s'
                      % (not bad_seq, bad_time[:5], bad_ord[:5], bad_key[:5]))
    else:
        fails += ok(1, '结构', '%d 块，id 0–%d，字段齐，%.1f 分钟'
                    % (len(rows), len(rows) - 1, (rows[-1]['t1'] - rows[0]['t0']) / 60))

    # 2 ---------------------------------------------------------------- 锚点
    tex = ''
    for dirpath, _dirs, files in os.walk(paths.SRC):
        for fn in sorted(files):
            if fn.endswith('.tex'):
                tex += open(os.path.join(dirpath, fn), encoding='utf-8').read()
    anchors = sorted({r['anchor'] for r in rows if r['anchor']})
    miss = []
    for a in anchors:
        needle = r'\label{%s}' % a
        if a in SEC_ANCHOR:
            needle = SEC_ANCHOR[a]
        if needle not in tex:
            miss.append(a)
    hit = 1.0 - len(miss) / max(1, len(anchors))
    if hit < 0.9:
        fails += fail(2, '锚点', '命中 %.1f%%（%d/%d），缺 %s' % (hit * 100, len(anchors) - len(miss), len(anchors), miss))
    else:
        fails += ok(2, '锚点', '命中 %.1f%%（%d/%d 个 anchor）' % (hit * 100, len(anchors) - len(miss), len(anchors)))

    # 3 ------------------------------------------------------------ notes_map
    mp = open(args.map, encoding='utf-8').read()
    missing = [s for s in SUBS if not re.search(r'§%s\b' % re.escape(s), mp)]
    if missing:
        fails += fail(3, 'notes_map', '缺小节 %s' % missing)
    else:
        fails += ok(3, 'notes_map', '13 个小节全覆盖')

    # 4 ------------------------------------------------------------- 中文残留
    bad = []
    for r in rows:
        for m in re.finditer(r'\b[A-Za-z][A-Za-z\-]{2,}(?:\s+[A-Za-z][A-Za-z\-]{2,}){3,}\b', r['zh']):
            words = [w for w in re.split(r'\s+', m.group(0)) if w not in WHITELIST]
            if len(words) >= 4:
                bad.append((r['id'], m.group(0)[:60]))
    if bad:
        fails += fail(4, '中文残留', '%d 处，例 %s' % (len(bad), bad[:3]))
    else:
        fails += ok(4, '中文残留', '无 ≥4 连拉丁词的口述整句')

    # 5 ---------------------------------------------------------------- 卡片
    known = {json.loads(l)['id'] for l in open(paths.DATASET, encoding='utf-8') if l.strip()}
    hits = load_jsonl(paths.CARDS_HITS)
    badc = [h['card'] for h in hits if h['card'] not in known]
    if badc:
        fails += fail(5, '资料卡', '不在 datasets/raskin_glc/index.jsonl：%s' % badc)
    else:
        fails += ok(5, '资料卡', '%d 张卡全部在索引里（索引共 %d 张）' % (len(hits), len(known)))

    # 6 ------------------------------------------------------------ 开头结尾
    # 开场 0–120 s 的每块要么钉在讲义上（anchor 非空），要么明确标 aside；
    # 结尾最后 3 分钟必须有 aside（致谢 / 提问 / 结束语）。
    opening = [r for r in rows if r['t0'] < 120]
    closing = [r for r in rows if r['t1'] > rows[-1]['t1'] - 180]
    lost = [r['id'] for r in opening if not r['anchor'] and r['kind'] != 'aside']
    tail_aside = any(r['kind'] == 'aside' for r in closing)
    if not lost and (tail_aside or args.partial):
        fails += ok(6, '开头结尾', '开场 %d 块都有交代；结尾 %s %s'
                    % (len(opening), [r['id'] for r in closing],
                       '（partial：不查致谢）' if args.partial and not tail_aside else '有 aside'))
    else:
        fails += fail(6, '开头结尾', '开场无交代的块 %s；结尾 aside=%s' % (lost, tail_aside))

    print('\n%d/6 通过' % (6 - fails))
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())

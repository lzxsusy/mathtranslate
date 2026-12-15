"""路径约定（playbook 24 §7：脚本里不许出现本机绝对路径）。

全部可用环境变量覆盖：
  BLK_REPO   仓库根（默认由本目录位置推导）
  BLK_WORK   工作区（默认 <BLK>/_local）：视频、音频、抽帧、ASR 模型、翻译批次
  BLK_MODEL  ASR 模型目录（默认 <BLK_WORK>/models/large-v3）
  BLK_PART   本条目下的分讲号（默认 p01）；五讲共用一个条目，按 part 分目录
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BLK = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('BLK_REPO') or os.path.abspath(os.path.join(BLK, '..', '..'))
WORK = os.environ.get('BLK_WORK') or os.path.join(BLK, '_local')
MODEL_DIR = os.environ.get('BLK_MODEL') or os.path.join(
    os.path.dirname(BLK), 'KIT-001_kavli2008_frenkel_intro', '_local', 'models', 'large-v3')

PART = os.environ.get('BLK_PART', 'p01')
TAG = 'BLK-004_%s' % PART

# Pre-Strings 2026 mini-course, 5 lectures (Bilibili collection 8443525).
# Titles are copied from the Bilibili API; duration is the page duration.
META = {
    'p01': {'lecture': '第 1 讲', 'ratio': '1/5', 'date': '2026-06-27',
            'duration': '01:41:27', 'seconds': 6087, 'cid': 39456080846,
            'bvid': 'BV1i47s6CELn'},
    'p02': {'lecture': '第 2 讲', 'ratio': '2/5', 'date': '2026-06-28',
            'duration': '01:49:12', 'seconds': 6552, 'cid': 39474758097,
            'bvid': 'BV14XTM6sEgp'},
    'p03': {'lecture': '第 3 讲', 'ratio': '3/5', 'date': '2026-06-29',
            'duration': '01:45:02', 'seconds': 6302, 'cid': 39507330705,
            'bvid': 'BV15AKQ69Ei8'},
    'p04': {'lecture': '第 4 讲', 'ratio': '4/5', 'date': '2026-06-30',
            'duration': '01:40:38', 'seconds': 6038, 'cid': 39531119807,
            'bvid': 'BV1x6TF6hEMb'},
    'p05': {'lecture': '第 5 讲', 'ratio': '5/5', 'date': '2026-07-01',
            'duration': '01:36:21', 'seconds': 5781, 'cid': 39559890939,
            'bvid': 'BV1hDTv66Eem'},
}
INFO = META[PART]

SOURCE = os.path.join(BLK, 'source', PART)
ALIGN = os.path.join(SOURCE, '%s_alignment.jsonl' % TAG)
BLOCKS = os.path.join(SOURCE, '%s_blocks.jsonl' % TAG)
CORPUS_EN = os.path.join(SOURCE, '%s_corpus_en.md' % TAG)
CORPUS_ZH = os.path.join(SOURCE, '%s_corpus_en_zh.md' % TAG)
CARDS_HITS = os.path.join(SOURCE, '%s_cards_hits.jsonl' % TAG)
NOTES_MAP = os.path.join(SOURCE, '%s_notes_map.md' % TAG)
ASR_JSON = os.path.join(SOURCE, '%s_asr.jsonl' % TAG)
ASR_SRT = os.path.join(SOURCE, '%s_asr.srt' % TAG)
FIXES = os.path.join(SOURCE, '%s_fixes.tsv' % TAG)
ASR_FIXED = os.path.join(SOURCE, '%s_asr_fixed.json' % TAG)

# 工作区（不进 git）
VIDEO = os.path.join(WORK, 'gauge', 'video', '%s.m4s' % PART)
AUDIO = os.path.join(WORK, 'gauge', 'audio', '%s.m4s' % PART)
FRAMES = os.path.join(WORK, 'gauge', 'frames', PART)
TRANS = os.path.join(WORK, 'gauge', 'trans', PART)
ASR_WORK = os.path.join(WORK, 'gauge', 'asr', PART)

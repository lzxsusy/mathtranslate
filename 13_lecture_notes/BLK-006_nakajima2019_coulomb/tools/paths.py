"""路径约定（playbook 24 §7：脚本里不许出现本机绝对路径）。

全部可用环境变量覆盖：
  BLK_REPO   仓库根（默认由本目录位置推导）
  BLK_WORK   工作区（默认 <BLK>/_local）
  BLK_MODEL  ASR 模型目录（默认 KIT-001 的 large-v3）
  BLK_PART   分讲号（默认 p01）；三讲共用一个条目，按 part 分目录
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BLK = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('BLK_REPO') or os.path.abspath(os.path.join(BLK, '..', '..'))
WORK = os.environ.get('BLK_WORK') or os.path.join(BLK, '_local')
MODEL_DIR = os.environ.get('BLK_MODEL') or os.path.join(
    os.path.dirname(BLK), 'KIT-001_kavli2008_frenkel_intro', '_local', 'models', 'large-v3')

PART = os.environ.get('BLK_PART', 'p01')
TAG = 'BLK-006_%s' % PART

# ICTP School and Workshop on Gauge Theories and Differential Invariants (smr 3326),
# 2019-09-30 to 2019-10-02.  3 lectures; durations/cids from the Bilibili API.
META = {
    'p01': {'lecture': '第 1 讲', 'ratio': '1/3', 'date': '2019-09-30',
            'duration': '01:07:14', 'seconds': 4034, 'cid': 355593111,
            'bvid': 'BV1u64y1d7QH'},
    'p02': {'lecture': '第 2 讲', 'ratio': '2/3', 'date': '2019-10-01',
            'duration': '01:04:42', 'seconds': 3882, 'cid': 355595036,
            'bvid': 'BV1u64y1d7QH'},
    'p03': {'lecture': '第 3 讲', 'ratio': '3/3', 'date': '2019-10-02',
            'duration': '00:59:58', 'seconds': 3598, 'cid': 355595559,
            'bvid': 'BV1u64y1d7QH'},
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

VIDEO = os.path.join(WORK, 'ictp', 'video', '%s.m4s' % PART)
AUDIO = os.path.join(WORK, 'ictp', 'audio', '%s.m4s' % PART)
FRAMES = os.path.join(WORK, 'ictp', 'frames', PART)
TRANS = os.path.join(WORK, 'ictp', 'trans', PART)
ASR_WORK = os.path.join(WORK, 'ictp', 'asr', PART)

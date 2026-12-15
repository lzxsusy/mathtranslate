"""路径约定（playbook 24 §7：脚本里不许出现本机绝对路径）。

全部可用环境变量覆盖：
  BLK_REPO   仓库根（默认由本目录位置推导）
  BLK_WORK   工作区（默认 <BLK>/_local）
  BLK_MODEL  ASR 模型目录（默认 BLK-004 的 large-v3）
  BLK_PART   分讲号（默认 p01）；五讲共用一个条目，按 part 分目录
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BLK = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('BLK_REPO') or os.path.abspath(os.path.join(BLK, '..', '..'))
WORK = os.environ.get('BLK_WORK') or os.path.join(BLK, '_local')
MODEL_DIR = os.environ.get('BLK_MODEL') or os.path.join(
    os.path.dirname(BLK), 'KIT-001_kavli2008_frenkel_intro', '_local', 'models', 'large-v3')

PART = os.environ.get('BLK_PART', 'p01')
TAG = 'BLK-005_%s' % PART

# BIMSA Beijing Summer Workshop in Mathematics and Mathematical Physics 2024.
# 5 lectures, official dates 2024-06-30, 07-01, 07-03, 07-04, 07-05; durations/cids from Bilibili API.
META = {
    'p01': {'lecture': '第 1 讲', 'ratio': '1/5', 'date': '2024-06-30',
            'duration': '01:40:02', 'seconds': 6002, 'cid': 1603497633,
            'bvid': 'BV1WS421R7ET'},
    'p02': {'lecture': '第 2 讲', 'ratio': '2/5', 'date': '2024-07-01',
            'duration': '01:40:37', 'seconds': 6037, 'cid': 1603705365,
            'bvid': 'BV1CT421k7kd'},
    'p03': {'lecture': '第 3 讲', 'ratio': '3/5', 'date': '2024-07-03',
            'duration': '01:30:55', 'seconds': 5455, 'cid': 1605423587,
            'bvid': 'BV16f421z7G7'},
    'p04': {'lecture': '第 4 讲', 'ratio': '4/5', 'date': '2024-07-04',
            'duration': '01:38:29', 'seconds': 5909, 'cid': 1605673167,
            'bvid': 'BV1iS421R75L'},
    'p05': {'lecture': '第 5 讲', 'ratio': '5/5', 'date': '2024-07-05',
            'duration': '01:39:19', 'seconds': 5959, 'cid': 1605939835,
            'bvid': 'BV1NS411P7rm'},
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

VIDEO = os.path.join(WORK, 'bimsa', 'video', '%s.m4s' % PART)
AUDIO = os.path.join(WORK, 'bimsa', 'audio', '%s.m4s' % PART)
FRAMES = os.path.join(WORK, 'bimsa', 'frames', PART)
TRANS = os.path.join(WORK, 'bimsa', 'trans', PART)
ASR_WORK = os.path.join(WORK, 'bimsa', 'asr', PART)

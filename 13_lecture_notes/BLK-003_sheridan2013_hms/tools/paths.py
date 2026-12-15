"""路径约定（playbook 24 §7：脚本里不许出现本机绝对路径）。

全部可用环境变量覆盖：
  BLK_REPO   仓库根（默认由本目录位置推导：tools/ → BLK-* → 13_lecture_notes/ → 仓根）
  BLK_WORK   工作区（默认 <BLK>/_local）：视频、音频、抽帧、ASR 模型、翻译批次都放这里
  BLK_MODEL  ASR 模型目录（默认 <BLK_WORK>/models/large-v3）
  BLK_PART   本条目下的分讲号（默认 p01）；十一讲共用一个条目，按 part 分目录
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BLK = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('BLK_REPO') or os.path.abspath(os.path.join(BLK, '..', '..'))
WORK = os.environ.get('BLK_WORK') or os.path.join(BLK, '_local')
MODEL_DIR = os.environ.get('BLK_MODEL') or os.path.join(WORK, 'models', 'large-v3')

# 本条目没有配套讲义 PDF；资料卡只读 datasets/hms_lnp757
DATASET = os.path.join(REPO, 'datasets', 'hms_lnp757', 'index.jsonl')

# 分讲（B 站分 P 与 cid 已在页面/API 上核对）
PART = os.environ.get('BLK_PART', 'p01')
TAG = 'BLK-003_%s' % PART

META = {
    'p01': {'lecture': '第 1 讲', 'ratio': '1/11', 'duration': '00:57:42', 'seconds': 3462, 'cid': 47512384},
    'p02': {'lecture': '第 2 讲', 'ratio': '2/11', 'duration': '01:31:25', 'seconds': 5485, 'cid': 47448484},
    'p03': {'lecture': '第 3 讲', 'ratio': '3/11', 'duration': '01:25:26', 'seconds': 5126, 'cid': 47448485},
    'p04': {'lecture': '第 4 讲', 'ratio': '4/11', 'duration': '01:26:22', 'seconds': 5182, 'cid': 47448566},
    'p05': {'lecture': '第 5 讲', 'ratio': '5/11', 'duration': '01:28:59', 'seconds': 5339, 'cid': 47448627},
    'p06': {'lecture': '第 6 讲', 'ratio': '6/11', 'duration': '01:27:23', 'seconds': 5243, 'cid': 47512904},
    'p07': {'lecture': '第 7 讲', 'ratio': '7/11', 'duration': '01:32:58', 'seconds': 5578, 'cid': 47510522},
    'p08': {'lecture': '第 8 讲', 'ratio': '8/11', 'duration': '01:29:53', 'seconds': 5393, 'cid': 47510523},
    'p09': {'lecture': '第 9 讲', 'ratio': '9/11', 'duration': '01:27:07', 'seconds': 5227, 'cid': 47510909},
    'p10': {'lecture': '第 10 讲', 'ratio': '10/11', 'duration': '01:24:43', 'seconds': 5083, 'cid': 47511318},
    'p11': {'lecture': '第 11 讲', 'ratio': '11/11', 'duration': '01:32:27', 'seconds': 5547, 'cid': 47511867},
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
VIDEO = os.path.join(WORK, 'hms', 'video', '%s.m4s' % PART)
AUDIO = os.path.join(WORK, 'hms', 'audio', '%s.m4s' % PART)
FRAMES = os.path.join(WORK, 'hms', 'frames', PART)
TRANS = os.path.join(WORK, 'hms', 'trans', PART)
ASR_WORK = os.path.join(WORK, 'hms', 'asr', PART)

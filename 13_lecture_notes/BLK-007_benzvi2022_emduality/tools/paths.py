"""路径约定（playbook 24 §7：脚本里不许出现本机绝对路径）。

全部可用环境变量覆盖：
  BLK_REPO   仓库根（默认由本目录位置推导）
  BLK_WORK   工作区（默认 <BLK>/_local）
  BLK_MODEL  ASR 模型目录（默认 KIT-001 的 large-v3）
  BLK_PART   分讲号（默认 p01）；四讲共用一个条目，按 part 分目录
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BLK = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('BLK_REPO') or os.path.abspath(os.path.join(BLK, '..', '..'))
WORK = os.environ.get('BLK_WORK') or os.path.join(BLK, '_local')
MODEL_DIR = os.environ.get('BLK_MODEL') or os.path.join(
    os.path.dirname(BLK), 'KIT-001_kavli2008_frenkel_intro', '_local', 'models', 'large-v3')

PART = os.environ.get('BLK_PART', 'p01')
TAG = 'BLK-007_%s' % PART

# Isaac Newton Institute (Cambridge) workshop NC2W01, "Making the bridge:
# Exploring new connections between number theory and physics", 2022-08-01..05.
# Four lectures by David Ben-Zvi, "The Langlands Program as Electric-Magnetic Duality" I-IV.
# Durations/cids from the Bilibili API; dates/times from the INI event timetable.
META = {
    'p01': {'lecture': '第 1 讲', 'ratio': '1/4', 'date': '2022-08-01',
            'time': '16:00-17:00', 'duration': '01:03:29', 'seconds': 3809,
            'cid': 798818681, 'bvid': 'BV1Ng411k7Ux',
            'youtube': 'hWjIGAiSmjU', 'title_en': 'The Langlands Program as Electric-Magnetic Duality I'},
    'p02': {'lecture': '第 2 讲', 'ratio': '2/4', 'date': '2022-08-02',
            'time': '14:30-15:30', 'duration': '01:03:17', 'seconds': 3797,
            'cid': 798820309, 'bvid': 'BV1Yg411y7mx',
            'youtube': '1-BPvyDx8lA', 'title_en': 'The Langlands Program as Electric-Magnetic Duality II'},
    'p03': {'lecture': '第 3 讲', 'ratio': '3/4', 'date': '2022-08-04',
            'time': '11:15-12:15', 'duration': '01:10:08', 'seconds': 4208,
            'cid': 798820950, 'bvid': 'BV1DY4y1F7Zu',
            'youtube': 'e1tOtjtcPZM', 'title_en': 'The Langlands Program as Electric-Magnetic Duality III'},
    'p04': {'lecture': '第 4 讲', 'ratio': '4/4', 'date': '2022-08-05',
            'time': '11:15-12:15', 'duration': '01:15:40', 'seconds': 4540,
            'cid': 798821474, 'bvid': 'BV18U4y1e78w',
            'youtube': 'z2wY5fl9QFE', 'title_en': 'The Langlands Program as Electric-Magnetic Duality IV'},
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

VIDEO = os.path.join(WORK, 'ini', 'video', '%s.m4s' % PART)
AUDIO = os.path.join(WORK, 'ini', 'audio', '%s.m4s' % PART)
FRAMES = os.path.join(WORK, 'ini', 'frames', PART)
TRANS = os.path.join(WORK, 'ini', 'trans', PART)
ASR_WORK = os.path.join(WORK, 'ini', 'asr', PART)

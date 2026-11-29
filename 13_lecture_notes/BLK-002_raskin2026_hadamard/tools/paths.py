"""路径约定（playbook 24 §7：脚本里不许出现本机绝对路径）。

全部可用环境变量覆盖：
  BLK_REPO   仓库根（默认由本目录位置推导：tools/ → BLK-* → 13_lecture_notes/ → 仓根）
  BLK_WORK   工作区（默认 <BLK>/_local）：视频、音频、抽帧、ASR 模型、翻译批次都放这里
  BLK_MODEL  ASR 模型目录（默认 <BLK_WORK>/models/large-v3）
  BLK_PART   本条目下的分讲号（默认 p1）；六讲共用一个条目，按 part 分目录
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BLK = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('BLK_REPO') or os.path.abspath(os.path.join(BLK, '..', '..'))
WORK = os.environ.get('BLK_WORK') or os.path.join(BLK, '_local')
MODEL_DIR = os.environ.get('BLK_MODEL') or os.path.join(WORK, 'models', 'large-v3')

# 本条目覆盖的讲义工程（讲义、术语表都从这里取，只读）
PROJECT = 'SY02-47_Raskin射影曲线上的几何Langlands讲义'
SRC = os.path.join(REPO, '08_source_code', PROJECT, '源码')
GLOSSARY = os.path.join(REPO, '08_source_code', PROJECT, '工程文件', 'work', 'glossary.tsv')
DATASET = os.path.join(REPO, 'datasets', 'raskin_glc', 'index.jsonl')

# 分讲
PART = os.environ.get('BLK_PART', 'p1')
TAG = 'BLK-002_%s' % PART

# 每讲的元数据（标题卡与 B 站分 P 核对过；日期只精确到月，逐讲讲次见 README）
META = {
    'p1': {'lecture': '第 1 讲', 'ratio': '1/6', 'duration': '02:01:41', 'seconds': 7301},
    'p2': {'lecture': '第 2 讲', 'ratio': '2/6', 'duration': '01:47:46', 'seconds': 6466},
    'p3': {'lecture': '第 3 讲', 'ratio': '3/6', 'duration': '02:06:59', 'seconds': 7619},
    'p4': {'lecture': '第 4 讲', 'ratio': '4/6', 'duration': '02:00:33', 'seconds': 7233},
    'p5': {'lecture': '第 5 讲', 'ratio': '5/6', 'duration': '02:14:04', 'seconds': 8044},
    'p6': {'lecture': '第 6 讲', 'ratio': '6/6', 'duration': '02:11:41', 'seconds': 7901},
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
VIDEO = os.path.join(WORK, 'had', 'video', '%s.m4s' % PART)
AUDIO = os.path.join(WORK, 'had', 'audio', '%s.m4s' % PART)
FRAMES = os.path.join(WORK, 'had', 'frames', PART)
TRANS = os.path.join(WORK, 'had', 'trans', PART)

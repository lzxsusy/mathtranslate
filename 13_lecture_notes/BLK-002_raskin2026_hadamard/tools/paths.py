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

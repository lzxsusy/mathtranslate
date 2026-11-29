"""路径约定（playbook 24 §7：脚本里不许出现本机绝对路径）。

全部可用环境变量覆盖：
  BLK_REPO   仓库根（默认由本目录位置推导：tools/ → BLK-* → 13_lecture_notes/ → 仓根）
  BLK_WORK   工作区（默认 <BLK>/_local）：视频、音频、抽帧、ASR 模型、翻译批次都放这里
  BLK_MODEL  ASR 模型目录（默认 <BLK_WORK>/models/large-v3）
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
BLK = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('BLK_REPO') or os.path.abspath(os.path.join(BLK, '..', '..'))
WORK = os.environ.get('BLK_WORK') or os.path.join(BLK, '_local')
MODEL_DIR = os.environ.get('BLK_MODEL') or os.path.join(WORK, 'models', 'large-v3')

PROJECT = 'SY02-47_Raskin射影曲线上的几何Langlands讲义'
SRC = os.path.join(REPO, '08_source_code', PROJECT, '源码')
GLOSSARY = os.path.join(REPO, '08_source_code', PROJECT, '工程文件', 'work', 'glossary.tsv')
DATASET = os.path.join(REPO, 'datasets', 'raskin_glc', 'index.jsonl')

SOURCE = os.path.join(BLK, 'source')
ALIGN = os.path.join(SOURCE, 'BLK-001_alignment.jsonl')
BLOCKS = os.path.join(SOURCE, 'BLK-001_blocks.jsonl')
CORPUS_EN = os.path.join(SOURCE, 'BLK-001_corpus_en.md')
CORPUS_ZH = os.path.join(SOURCE, 'BLK-001_corpus_en_zh.md')
CARDS_HITS = os.path.join(SOURCE, 'BLK-001_cards_hits.jsonl')

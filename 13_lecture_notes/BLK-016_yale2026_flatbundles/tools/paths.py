"""Path conventions and verified identifiers for BLK-016.

No personal absolute paths. Overrides:
  BLK_REPO   repository root (inferred from tools/ -> entry -> 13_lecture_notes)
  BLK_WORK   local gitignored work directory (default: <entry>/_local)
  BLK_MODEL  faster-whisper large-v3 directory (default: KIT-001 local model)
  BLK_PART   unit part (default p01; this entry is one lecture)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('BLK_REPO') or os.path.abspath(os.path.join(ENTRY, '..', '..'))
WORK = os.environ.get('BLK_WORK') or os.path.join(ENTRY, '_local')
MODEL_DIR = os.environ.get('BLK_MODEL') or os.path.join(
    os.path.dirname(ENTRY), 'KIT-001_kavli2008_frenkel_intro', '_local', 'models', 'large-v3')
SOURCE = os.path.join(ENTRY, 'source')
NOTES = os.path.join(ENTRY, 'notes')
MEDIA = os.path.join(WORK, 'media')
ASR_DIR = os.path.join(WORK, 'asr')
FRAMES = os.path.join(WORK, 'frames')
GLOSSARY = os.path.join(REPO, '01_corpus_zh', '数语规范', 'TERMS.tsv')

ID = 'BLK-016'
SLUG = 'BLK-016_yale2026_flatbundles'
KIND = 'BLK'
BVID = 'BV1CpQPByE9d'
CID = 37395957316
PART = 1
RAW_NAME = 'p01'
TITLE_ZH = '代数曲线上的平坦丛与伽罗瓦表示'
TITLE_EN = 'Flat bundles on algebraic curves and Galois representations'
SERIES = 'Yale — Geometric Langlands'
SPEAKER = '待核'
SECONDS = 6454
DURATION = '01:47:34'

def part_dir(part):
    key = part if part in ('p01', '1') else 'p%02d' % int(part)
    if key == '1':
        key = 'p01'
    if key != 'p01':
        raise SystemExit('unknown part: %s' % part)
    return key

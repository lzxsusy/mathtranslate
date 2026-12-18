"""Path conventions for BLK-008 (no personal absolute paths in committed code).

Environment overrides:
  NEITZKE_REPO     repository root (inferred from tools/ -> entry -> 13_lecture_notes)
  NEITZKE_WORK     local gitignored work directory (default: <entry>/_local)
  NEITZKE_MODEL    faster-whisper large-v3 directory (default: <work>/models/large-v3)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('NEITZKE_REPO') or os.path.abspath(os.path.join(ENTRY, '..', '..'))
WORK = os.environ.get('NEITZKE_WORK') or os.path.join(ENTRY, '_local')

GLOSSARY = os.path.join(REPO, '01_corpus_zh', '数语规范', 'TERMS.tsv')
MEDIA = os.path.join(WORK, 'media')
ASR_DIR = os.path.join(WORK, 'asr')
REF = os.path.join(WORK, 'ref')
FRAMES = os.path.join(WORK, 'frames')
MODEL_DIR = os.environ.get('NEITZKE_MODEL') or os.path.join(WORK, 'models', 'large-v3')

SOURCE = os.path.join(ENTRY, 'source')
NOTES = os.path.join(ENTRY, 'notes')

# Verified 2026-12-18 through the public view API.
BVID = 'BV1L1FxzmEhX'
TITLE_EN = 'BPS geometry'
SERIES = 'Neitzke2024-BPSGeometry'

PAGES = {
    'p01': {'part': 1, 'cid': 35894004711, 'seconds': 5807, 'duration': '01:36:47', 'title': 'Lecture 1'},
    'p02': {'part': 2, 'cid': 35894067762, 'seconds': 5674, 'duration': '01:34:34', 'title': 'Lecture 2'},
    'p03': {'part': 3, 'cid': 35894069801, 'seconds': 5634, 'duration': '01:33:54', 'title': 'Lecture 3'},
    'p04': {'part': 4, 'cid': 35894133136, 'seconds': 5889, 'duration': '01:38:09', 'title': 'Lecture 4'},
}


def part_dir(part):
    """Accept p01 or 1 and return (key, info)."""
    key = part if part in PAGES else 'p%02d' % int(part)
    if key not in PAGES:
        raise SystemExit('unknown part: %s' % part)
    return key, PAGES[key]

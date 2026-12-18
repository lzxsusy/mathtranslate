"""Path conventions and verified identifiers for BLK-011 (no personal absolute paths).

Environment overrides:
  ENDO_REPO   repository root (inferred from tools/ -> entry -> 13_lecture_notes)
  ENDO_WORK   local gitignored work directory (default: <entry>/_local)
  ENDO_MODEL  faster-whisper large-v3 directory (default: <work>/models/large-v3)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('ENDO_REPO') or os.path.abspath(os.path.join(ENTRY, '..', '..'))
WORK = os.environ.get('ENDO_WORK') or os.path.join(ENTRY, '_local')
SOURCE = os.path.join(ENTRY, 'source')
NOTES = os.path.join(ENTRY, 'notes')
MEDIA = os.path.join(WORK, 'media')
ASR_DIR = os.path.join(WORK, 'asr')
FRAMES = os.path.join(WORK, 'frames')
MODEL_DIR = os.environ.get('ENDO_MODEL') or os.path.join(WORK, 'models', 'large-v3')
GLOSSARY = os.path.join(REPO, '01_corpus_zh', '数语规范', 'TERMS.tsv')

# Verified 2026-12-18 against the public Bilibili view API and the IMS-NUS archived programme.
ID = 'BLK-011'
SLUG = 'BLK-011_feng2018_basechange'
KIND = 'BLK'
BVID = 'BV1Dv411y76y'
AID = 244378214
CID = 232518225
PART = 1
TITLE_EN = 'A base change fundamental lemma via the geometry of shtukas'
TITLE_ZH = '通过 shtukas 的几何看基变换基本引理'
SPEAKER = 'Tony Feng'
SERIES = 'Endoscopy2018-IMS'
UPLOAD_DATE = '2020-09-05'
DURATION_SECONDS = 3945
DURATION = '01:05:45'
RAW_NAME = 'p01'

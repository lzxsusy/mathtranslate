"""Path conventions for VLN-014 (no personal absolute paths in committed code).

Environment overrides:
  VLN_REPO    repository root (inferred from tools/ -> VLN-014 -> 13_lecture_notes)
  VLN_WORK    local, gitignored work directory (default: <entry>/_local)
  VLN_MODEL   faster-whisper model directory (default: <work>/models/large-v3)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
VLN = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('VLN_REPO') or os.path.abspath(os.path.join(VLN, '..', '..'))
WORK = os.environ.get('VLN_WORK') or os.path.join(VLN, '_local')

GLOSSARY = os.path.join(REPO, '01_corpus_zh', '数语规范', 'TERMS.tsv')
MEDIA = os.path.join(WORK, 'media')
VIDEO = os.path.join(MEDIA, 'video.m4s')
AUDIO = os.path.join(MEDIA, 'audio.m4s')
REF = os.path.join(WORK, 'ref')
FRAMES = os.path.join(WORK, 'frames')
ASR_DIR = os.path.join(WORK, 'asr')
ASR_PREFIX = os.path.join(ASR_DIR, 'v3')
MODEL_DIR = os.environ.get('VLN_MODEL') or os.path.join(WORK, 'models', 'large-v3')

SOURCE = os.path.join(VLN, 'source')
NOTES = os.path.join(VLN, 'notes')

# Source: Bilibili BV18Ka1eEEcN, p1, 1920x1080, 7657 s.
BVID = 'BV18Ka1eEEcN'
CID = 500001640831386

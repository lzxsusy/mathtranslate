"""Path conventions for VLN-015 (no personal absolute paths in committed code).

Environment overrides:
  VLN_REPO    repository root (inferred from tools/ -> entry -> 13_lecture_notes)
  VLN_WORK    local gitignored work directory (default: <entry>/_local)
  VLN_MODEL   faster-whisper large-v3 directory (default: <work>/models/large-v3)
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('VLN_REPO') or os.path.abspath(os.path.join(ENTRY, '..', '..'))
WORK = os.environ.get('VLN_WORK') or os.path.join(ENTRY, '_local')

GLOSSARY = os.path.join(REPO, '01_corpus_zh', '数语规范', 'TERMS.tsv')
MEDIA = os.path.join(WORK, 'media')
ASR_DIR = os.path.join(WORK, 'asr')
REF = os.path.join(WORK, 'ref')
FRAMES = os.path.join(WORK, 'frames')
MODEL_DIR = os.environ.get('VLN_MODEL') or os.path.join(WORK, 'models', 'large-v3')

SOURCE = os.path.join(ENTRY, 'source')
NOTES = os.path.join(ENTRY, 'notes')

# Verified 2026-12-18 through the public view/playurl API.
BVID = 'BV1z9kozDE2T'
CID = 44266816959
TITLE_EN = 'Topological Sector of the Gauged WZW Model'
SPEAKER = 'Gregory Moore'
SERIES = 'Moore2026-GaugedWZW'
SECONDS = 3563
DURATION = '00:59:23'

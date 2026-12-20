"""Path conventions for VLN-019 (no personal absolute paths in committed code).

Override VLN_REPO, VLN_WORK and VLN_MODEL as needed. Raw media, frames,
ASR drafts and model weights stay under the gitignored _local directory.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('VLN_REPO') or os.path.abspath(os.path.join(ENTRY, '..', '..'))
WORK = os.environ.get('VLN_WORK') or os.path.join(ENTRY, '_local')

MEDIA = os.path.join(WORK, 'media')
VIDEO = os.path.join(MEDIA, 'p10_video.m4s')
AUDIO = os.path.join(MEDIA, 'p10_audio.m4s')
REF = os.path.join(WORK, 'ref')
SLIDES_PDF = os.path.join(REF, 'witten_slides.pdf')
FRAMES = os.path.join(WORK, 'frames')
ASR_DIR = os.path.join(WORK, 'asr')
ASR_PREFIX = os.path.join(ASR_DIR, 'v3')
MODEL_DIR = os.environ.get('VLN_MODEL') or os.path.join(WORK, 'models', 'large-v3')

SOURCE = os.path.join(ENTRY, 'source')
NOTES = os.path.join(ENTRY, 'notes')

# Edward Witten, "Why Supersymmetry is Different", Strings 2013, Seoul.
# Bilibili re-upload of Witten's lecture collection, part 10 (cid 208822841).
BVID = 'BV1TV41167Gf'
CID = 208822841
PAGE = 10
WIDTH = 1280
HEIGHT = 720

"""Path conventions for VLN-020 (no personal absolute paths in committed code).

Override VLN_REPO, VLN_WORK, and VLN_MODEL as needed. Raw media, official
slides, frame caches, raw ASR and model weights stay under gitignored _local/.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('VLN_REPO') or os.path.abspath(os.path.join(ENTRY, '..', '..'))
WORK = os.environ.get('VLN_WORK') or os.path.join(ENTRY, '_local')

MEDIA = os.path.join(WORK, 'media')
REF = os.path.join(WORK, 'ref')
SLIDES_PDF = os.path.join(REF, 'hu_weil_slides.pdf')
FRAMES = os.path.join(WORK, 'frames')
ANALYSIS = os.path.join(WORK, 'analysis')
ASR_DIR = os.path.join(WORK, 'asr')
MODEL_DIR = os.environ.get('VLN_MODEL') or os.path.join(WORK, 'models', 'large-v3')

SOURCE = os.path.join(ENTRY, 'source')
NOTES = os.path.join(ENTRY, 'notes')

# Haoyu Hu, "Weil conjectures and étale cohomology", NJU Undergraduate
# Forum Teacher Series No. 13, 2021-06-02.  Bilibili upload by NJU本科生论坛.
BVID = 'BV17M4y1N7tc'
AID = 932010224
PARTS = {'p01': {'page': 1, 'cid': 380136797, 'duration': 3278},
         'p02': {'page': 2, 'cid': 380155098, 'duration': 2674}}

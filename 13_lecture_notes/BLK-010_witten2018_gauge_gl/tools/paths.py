"""Path conventions for BLK-010 (no personal absolute paths in committed code).

Override VLN_REPO, VLN_WORK and VLN_MODEL as needed.  Raw media, frames,
ASR drafts and model weights stay under the gitignored _local directory.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ENTRY = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('VLN_REPO') or os.path.abspath(os.path.join(ENTRY, '..', '..'))
WORK = os.environ.get('VLN_WORK') or os.path.join(ENTRY, '_local')

MEDIA = os.path.join(WORK, 'media')
VIDEO = os.path.join(MEDIA, 'official.mp4')
REF = os.path.join(WORK, 'ref')
SLIDES_PDF = os.path.join(REF, 'pirsa_18030085.pdf')
FRAMES = os.path.join(WORK, 'frames')
ASR_DIR = os.path.join(WORK, 'asr')
ASR_PREFIX = os.path.join(ASR_DIR, 'v3')
MODEL_DIR = os.environ.get('VLN_MODEL') or os.path.join(WORK, 'models', 'large-v3')

SOURCE = os.path.join(ENTRY, 'source')
NOTES = os.path.join(ENTRY, 'notes')

# Edward Witten, PIRSA:18030085.  Archive copy: 640x360, 3916.368 s.
BVID = 'BV1iG41137Sq'
CID = 834670842
PIRSA_ID = '18030085'
OFFICIAL_MP4 = 'https://interimhd.pirsa.org/18030085.mp4'
OFFICIAL_PDF = 'https://pdf.pirsa.org/files/18030085.pdf'

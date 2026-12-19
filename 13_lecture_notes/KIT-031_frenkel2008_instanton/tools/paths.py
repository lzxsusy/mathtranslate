# -*- coding: utf-8 -*-
"""Paths for a KITP (online.itp.ucsb.edu) lecture unit.

Environment variables (all optional):
  KIT_ROOT   unit root, default = this tools/ dir's parent
  KIT_SLUG   talk slug on the KITP site, e.g. frenkel1
  KIT_PROG   program dir on the download server, e.g. langlands_m08
  KIT_MODEL  faster-whisper model dir, default = BLK-002's large-v3
  KIT_BATCH  whisper batch size, default 4 (6 GB card, see BLK-002 pitfall)
"""
import os

TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.environ.get('KIT_ROOT') or os.path.dirname(TOOLS)
LOCAL = os.path.join(ROOT, '_local')
PAGES = os.path.join(LOCAL, 'pages')
FRAMES = os.path.join(LOCAL, 'frames')
SOURCE = os.path.join(ROOT, 'source')
NOTES = os.path.join(ROOT, 'notes')

SLUG = os.environ.get('KIT_SLUG', '')
PROG = os.environ.get('KIT_PROG', '')

INDEX = os.path.join(os.path.dirname(os.path.dirname(TOOLS)), 'queue', 'KITP讲座索引.tsv')

DEFAULT_MODEL = os.path.join(
    os.path.dirname(os.path.dirname(TOOLS)),
    'KIT-001_kavli2008_frenkel_intro', '_local', 'models', 'large-v3')
MODEL = os.environ.get('KIT_MODEL') or DEFAULT_MODEL
BATCH = int(os.environ.get('KIT_BATCH', '4'))

for d in (LOCAL, PAGES, FRAMES, SOURCE, NOTES):
    os.makedirs(d, exist_ok=True)

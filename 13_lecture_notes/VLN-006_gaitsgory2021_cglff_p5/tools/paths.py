"""路径约定（playbook 24 §7：脚本里不许出现本机绝对路径）。

环境变量覆盖：
  VLN_REPO   仓库根（默认由本目录位置推导：tools/ → VLN-004 → 13_lecture_notes/ → 仓根）
  VLN_WORK   工作区（默认 <条目>/_local）：录像、音频、抽帧、ASR、模型都放这里
  VLN_MODEL  ASR 模型目录（默认 <工作区>/models/large-v3；
              不存在时交给 faster-whisper 的 'large-v3' 走 HF 缓存，或设变量指到现成目录）
  VLN_VIDEO  本讲视频文件名（默认 2021.12.12-1.mp4，即第 5 讲）
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
VLN = os.path.abspath(os.path.join(HERE, '..'))
REPO = os.environ.get('VLN_REPO') or os.path.abspath(os.path.join(VLN, '..', '..'))
WORK = os.environ.get('VLN_WORK') or os.path.join(VLN, '_local')

# 本条目对齐的讲义工程（只读）
SY35 = os.path.join(REPO, '08_source_code', 'SY02-35_几何Langlands猜想I_函子的构造')
SY45 = os.path.join(REPO, '08_source_code', 'SY02-45_Scholze布尔巴基1252几何Langlands的证明')
GLOSSARY = os.path.join(REPO, '01_corpus_zh', '数语规范', 'TERMS.tsv')
TERMBASE = os.path.join(REPO, '01_corpus_zh', '数语规范', 'termbase.jsonl')

# 分讲：本条目只做第 3 讲，文件名固定；后续讲次另开条目（编号只增不改）
VIDEO_NAME = os.environ.get('VLN_VIDEO', '2021.12.12-1.mp4')
VIDEO = os.path.join(WORK, 'media', VIDEO_NAME)
FRAMES = os.path.join(WORK, 'frames')
ASR_DIR = os.path.join(WORK, 'asr')
ASR_PREFIX = os.path.join(ASR_DIR, 'l5')
MODEL_DIR = (os.environ.get('VLN_MODEL')
             or os.path.join(WORK, 'models', 'large-v3'))
# 本条目未下载模型时退回 faster-whisper 的模型名（走 HF 缓存），不写死别条目的路径
MODEL = MODEL_DIR if os.path.isdir(MODEL_DIR) else 'large-v3'

SOURCE = os.path.join(VLN, 'source')
TIMELINE = os.path.join(SOURCE, 'timeline.jsonl')
TERMS = os.path.join(SOURCE, 'terms.tsv')

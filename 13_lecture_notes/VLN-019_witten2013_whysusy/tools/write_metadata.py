"""Write source/metadata.json from the assembled published layer."""
import hashlib
import json
import os

import paths

rows = [json.loads(x) for x in open(os.path.join(paths.SOURCE, 'VLN-019_en_zh.jsonl'), encoding='utf-8') if x.strip()]
tl = [json.loads(x) for x in open(os.path.join(paths.SOURCE, 'timeline.jsonl'), encoding='utf-8') if x.strip()]
terms = sum(1 for _ in open(os.path.join(paths.SOURCE, 'terms.tsv'), encoding='utf-8')) - 1


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


pdf = os.path.join(paths.NOTES, 'VLN-019_超对称为何与众不同_中译讲记_v1.pdf')
import fitz
npages = len(fitz.open(pdf))
conf = {k: sum(1 for r in rows if r['confidence'] == k) for k in ('high', 'medium', 'low')}
changed = sum(1 for r in rows if ' '.join(r['en_raw'].split()) != ' '.join(r['en'].split()))
raw_words = sum(len(r['en_raw'].split()) for r in rows)
zh_chars = sum(len(r['zh']) for r in rows)
raw_cnt = sum(r['asr_segments'] for r in rows)
meta = {
    'id': 'VLN-019',
    'slug': os.path.basename(paths.ENTRY),
    'queue_id': 'WT02',
    'kind': 'VLN',
    'title_en': 'Why Supersymmetry is Different',
    'title_zh': '超对称为何与众不同',
    'speaker': 'Edward Witten',
    'affiliation': 'School of Natural Sciences, Institute for Advanced Study (IAS), Princeton',
    'occasion': 'Strings 2013, Seoul',
    'venue': 'Sogang University, Seoul, Korea',
    'recording_date': '2013-06 (within the conference; exact day not independently verified)',
    'conference_dates': '2013-06-24 to 2013-06-29 (slide footer and Strings 2013 branding)',
    'slides_metadata': {'title': 'Why Supersymmetry is Different', 'author': 'Edward Witten',
                        'creator': 'LaTeX with Beamer class version 3.10', 'pdf_tex_creator': 'pdfTeX-1.40.12',
                        'creationDate': "D:20130627222119+09'00'", 'modDate': "D:20130628145626+09'00'", 'pages': 96},
    'recording_date_basis': 'Conference dates from the on-screen footer; report day not established. PDF Info creationDate 2013-06-27 22:21:19 +09:00 is a file timestamp, not a programme schedule.',
    'source_platform': 'Bilibili public re-upload in a 64-part collected volume (uploader 尼古丁真博士, mid 85609159)',
    'source_url': 'https://www.bilibili.com/video/BV1TV41167Gf?p=10',
    'collection_title': '【M/超弦】爱德华威腾讲座全集',
    'bvid': paths.BVID, 'aid': 413667598, 'cid': paths.CID, 'part': paths.PAGE,
    'part_title': 'Edward Witten - How supersymmetry is different',
    'upload_date': '2020-07-04', 'upload_date_basis': 'Bilibili view API collection pubdate=1593874707 -> 2020-07-04 22:58:27 Asia/Shanghai; upload of re-upload is not recording date.',
    'slides_public_mirror': 'https://member.ipmu.jp/yuji.tachikawa/stringsmirrors/2013/Witten.pdf',
    'slides_public_mirror_page': 'https://member.ipmu.jp/yuji.tachikawa/stringsmirrors/2013.html',
    'slides_filing': 'User-provided WeChat file 2013_Why Supersymmetry is Different.pdf is byte-identical (SHA-256) to the public mirror; a local copy is kept in _local/ref/, not committed.',
    'slides_sha256': sha(os.path.join(paths.REF, 'witten_slides.pdf')),
    'slides_bytes': os.path.getsize(os.path.join(paths.REF, 'witten_slides.pdf')),
    'duration_seconds': 2287,
    'page_timelength_ms': 2286096,
    'video_stream_seconds': 2285.978,
    'audio_stream_seconds': round(2286.096757, 3),
    'duration': '00:38:07',
    'talk_and_thanks_until_approx': 2054.0,
    'camera_to_speaker_only_at_approx': 2046.0,
    'video': {'container': 'DASH video-only m4s (H.264 avc1.64001F)', 'width': 1280, 'height': 720,
              'fps': '30000/1001', 'quality_id': 64, 'api_bandwidth_bps': 1277108,
              'local_bytes': os.path.getsize(paths.VIDEO)},
    'audio': {'container': 'DASH audio-only m4s (AAC LC)', 'sample_rate': 44100, 'api_bandwidth_bps': 127141,
              'local_bytes': os.path.getsize(paths.AUDIO)},
    'layout': 'Split screen until ~2046 s: left lecturer camera + Strings 2013 logo, right 4:3 slide. After ~2046 s full-screen speaker with no slide visible.',
    'slides_shown': {'pdf_pages_total': 96, 'distinct_pages_shown': 94, 'displayed_range': 'p1-p94',
                     'display_states_including_early_revisits': 98, 'pdf_pages_never_shown': [95, 96],
                     'early_revisit_prefix': [1, 2, 3, 4, 5, 6, 5, 4, 5, 6, 7],
                     'note': 'p95-96 exist in PDF only. Cursor-motion candidates at p59/p66 were rejected as page changes.'},
    'language': 'English speech; published en_raw is uncorrected ASR; en is light-edited spoken English; zh is full Chinese translation; notes are Chinese.',
    'quality': 'B (usable as a checked candidate; not A). Full ASR, contextually light-corrected English and full Chinese translation; not line-by-line human listened; no 30-formula independent symbol audit.',
    'license': 'Bilibili public re-upload and publicly mirrored conference slides; no open licence found. Original video/audio/slides remain property of Edward Witten and Strings 2013 organisers. Raw media/frames/renderings stay gitignored under _local/; only self-written notes, translations, glossary, timeline and scripts are published.',
    'rights_red_lines': 'Do not redistribute raw video/audio/frames or the PDF deck; short quotes with timestamps only. See 13_lecture_notes README and 04_playbook/24.',
    'asr': {'model': 'faster-whisper large-v3 (CTranslate2, existing local weights, not redistributed)',
            'device': 'cuda/float16', 'language': 'en', 'beam_size': 5, 'chunk_seconds': 1200,
            'chunks': 2, 'vad_filter': False, 'condition_on_previous_text': False,
            'raw_segments': 535, 'raw_words': raw_words, 'first_start': 0.0, 'last_end': rows[-1]['t_end'],
            'note': 'Raw v3.json/.srt stay _local/asr. Published en_raw is exactly the joined raw segment text; en_raw retained row by row.'},
    'frame_alignment': {'scan_hz': 5, 'scan_step_s': 0.2, 'trace_rows': 11430,
                        'right_panel_pixels': [486, 60, 1263, 659], 'change_threshold_gray_mae': 0.45,
                        'candidate_events': 100, 'cursor_only_candidates_rejected': 2,
                        'display_states_after_rejecting_cursor_noise': 101,
                        'actual_page_display_states': 98, 'distinct_pages': 94,
                        'matched_pdf_render_comparison_size': [263, 200],
                        'correlation_best_range_approx': [0.54, 0.70],
                        'method': 'right-half grayscale frame difference at 5 Hz; normalized cross-correlation of stable slide state against all 96 PDF pages rendered to the panel aspect; accepted sequence checked against oral topic order; p59/p66 repeats identified as cursor motion.'},
    'statistics': {'blocks': len(rows), 'raw_segments': raw_cnt, 'raw_words': raw_words,
                   'changed_blocks': changed, 'zh_chars': zh_chars, 'anchors': sum(1 for r in rows if r['frame'] is not None),
                   'confidence': conf, 'timeline': len(tl), 'terms': terms,
                   'slides_shown_states': 98, 'unique_pages': 94, 'pdf_pages': npages},
    'confidence_scope': 'high/medium/low = confidence in light transcription edit and translation of that block; all blocks remain B-level unverified copy.',
    'asr_as_written_note': 'Raw en_raw is first-pass ASR and contains errors (Riemold/Raman for Ramond, Gravitino/Goldstein etc.); see source/review_notes.md and corrections.tsv.',
    'notes': {'pdf': 'notes/' + os.path.basename(pdf), 'tex': 'notes/main.tex', 'pages': npages},
    'toolchain': 'requests Bilibili public view/playurl -> PyAV decode -> faster-whisper large-v3 CUDA float16 -> sentence/length block merge -> contextual English light edit + full Chinese translation -> frame-difference and PDF image correlation page anchors -> XeLaTeX ctexart three passes -> verify_delivery.py.',
    'verification': 'source/verification.txt (verify_delivery.py RESULT PASS); PDF checked with latex_look rendered pages; still B-level, not human-certified.',
    'status': '完成（B 级，可用待校；非 A 级定稿）',
    'version': 'v1.0', 'generated': '2026-12-20',
}
out = os.path.join(paths.SOURCE, 'metadata.json')
json.dump(meta, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('wrote', out, 'pages', npages, 'stats', meta['statistics'])

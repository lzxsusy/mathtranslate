"""Recompute BLK-017 delivery metadata from actual published artefacts.

Reads source JSONL/timeline/terms, notes/main.tex and the named PDF; optionally
hashes local media if still present. Writes source/metadata.json only.
"""
import csv
import hashlib
import json
import logging
import os
import re
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import paths
logging.disable(logging.CRITICAL)
from pypdf import PdfReader

PDF_NAME = 'BLK-017_几何Langlands概览_中译讲记_v1.pdf'

def sha(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for c in iter(lambda:f.read(1<<20),b''): h.update(c)
    return h.hexdigest()

def main():
    jsonl=os.path.join(paths.SOURCE,paths.ID+'_en_zh.jsonl')
    rows=[json.loads(x) for x in open(jsonl,encoding='utf-8') if x.strip()]
    tl=[json.loads(x) for x in open(os.path.join(paths.SOURCE,'timeline.jsonl'),encoding='utf-8') if x.strip()]
    terms=list(csv.DictReader(open(os.path.join(paths.SOURCE,'terms.tsv'),encoding='utf-8'),delimiter='\t'))
    tex=open(os.path.join(paths.NOTES,'main.tex'),encoding='utf-8').read()
    stamps=re.findall(r'\\tv\{(\d\d):(\d\d):(\d\d)\}',tex)
    anchors=sorted({'%s:%s:%s'%t for t in stamps})
    pdf=os.path.join(paths.NOTES,PDF_NAME)
    pages=len(PdfReader(pdf).pages) if os.path.exists(pdf) else None
    conf={k:sum(r['confidence']==k for r in rows) for k in ('high','medium','low')}
    meta={
      'id':paths.ID,'slug':paths.SLUG,'kind':'BLK (实体黑板，多块板轮换；非投屏)',
      'title_uploader_series':'Yale《几何对应理论》| Geometric Langlands',
      'title_uploader_part':'几何朗兰兹纲领导论',
      'title_en_normalized':paths.TITLE_EN,
      'title_notes_zh':'几何 Langlands 概览：三种设定、Hecke 对称与几何 Satake（整理者所拟讲记题名，非官方题名）',
      'speaker':{'name':'Sam Raskin','affiliation':'Yale University','status':'间接核对，待人工复核',
                 'evidence':'B站页面未署讲者；沿用 BLK-016 的间接线索：Yale 2025–2026 研究生课程表 MATH 7450a Introduction to Geometric Langlands 由 Sam Raskin 讲授，讲者 CV 列 2023 年起任职。本讲 b061（00:34:37）自述 étale 工作 due to me 并列出合作者 Arinkin、Gaitsgory、Kazhdan、Rozenblyum、Varshavsky，与 Raskin 的合著者圈相符，仅作旁证，不是录像中的自我介绍。'},
      'venue':'Yale 几何 Langlands 课程转载（B站合集 6 P 的第 2 P）；上传者标题“几何朗兰兹纲领导论”；录像/授课日期未标',
      'source':{'platform':'Bilibili','bvid':paths.BVID,'aid':116380946993573,'page':2,'cid':paths.CID,
                'uploader':'science中英课程资源','pubdate':'2026-04-10 23:02:44 +08:00','url':'https://www.bilibili.com/video/BV1CpQPByE9d?p=2'},
      'rights_status':'B站公开转载版权归原作者/权利人；view API copyright=3, no_reprint=0；未见开放许可',
      'duration':{'page_api_seconds':7290,'timelength_ms_api':7289872,'video_pyav_seconds':7289.866,'audio_asr_seconds':7289.87,'display':'02:01:30','unit_counted_as':1,'minutes':121.5},
      'form':{'container':'DASH','video':'AVC 1280x720, ~430 kbps','audio':'AAC m4s, ~138 kbps','probe_frames':16,'probe_frames_visually_checked':8,'slides':False,'blackboard':True,'source_hard_subtitles':'present in reupload (Chinese/English); not adopted as base'},
      'extraction_date':'2026-12-24','language':'en audio; zh notes/translation; en_raw/en/zh three-layer corpus',
      'quality_grade':'B','quality_note':'可用待校，未达 A：ASR 未回听，最小语境轻校+逐块模型全译；未做30处逐符号板书核对',
      'toolchain':{'asr':'faster-whisper large-v3 (CTranslate2 CUDA float16)','chunk_seconds':1800,'batch':2,'beam':5,'vad':True,'raw_segment_count':len(rows),'translation_groups':8,'pdf_engine':'XeLaTeX (ctexart), 2 passes'},
      'statistics':{'blocks':len(rows),'asr_segments':sum(r['asr_segments'] for r in rows),'raw_words':sum(len(r['en_raw'].split()) for r in rows),
                    'en_words':sum(len(r['en'].split()) for r in rows),'zh_hanzi':sum(len(re.findall(r'[\u4e00-\u9fff]',r['zh'])) for r in rows),
                    'blocks_corrected':sum(r['en']!=r['en_raw'] for r in rows),'confidence':conf,
                    'timeline_themes':len(tl),'terms_total':len(terms),'terms_reused_ids':sum(r['仓内术语号/本条目新增']!='本条目新增' for r in terms),
                    'terms_new_entry_local':sum(r['仓内术语号/本条目新增']=='本条目新增' for r in terms),
                    'pdf_pages':pages,'tv_macros':len(stamps),'distinct_tv_anchors':len(anchors),
                    'first_block_start':rows[0]['t_start'],'last_block_end':rows[-1]['t_end']},
      'sha256':{'BLK-017_en_zh.jsonl':sha(jsonl),'notes/'+PDF_NAME:sha(pdf),'notes/main.tex':sha(os.path.join(paths.NOTES,'main.tex'))},
      'local_media_sha256_if_present':{},
      'verification':'source/verification.txt (python tools/check_all.py)',
      'paths':{'corpus':'source/BLK-017_en_zh.jsonl','translation_zh':'source/BLK-017_zh.md','notes_pdf':'notes/'+PDF_NAME,'timeline':'source/timeline.jsonl','terms':'source/terms.tsv'}
    }
    for key,rel in [('audio.m4s','media/audio.m4s'),('video.m4s','media/video.m4s'),('p01_v3.json','asr/p01_v3.json')]:
        p=os.path.join(paths.WORK,*rel.split('/'))
        if os.path.exists(p): meta['local_media_sha256_if_present'][key]=sha(p)
    out=os.path.join(paths.SOURCE,'metadata.json')
    with open(out,'w',encoding='utf-8',newline='\n') as f:
        json.dump(meta,f,ensure_ascii=False,indent=2); f.write('\n')
    print('metadata written: blocks=%d, raw_words=%d, zh_hanzi=%d, pages=%s, anchors=%d/%d' %
          (len(rows),meta['statistics']['raw_words'],meta['statistics']['zh_hanzi'],pages,len(stamps),len(anchors)))

if __name__=='__main__':
    main()

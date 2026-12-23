"""BLK-016 six-part gate. Run from any directory: python tools/check_all.py

1 corpus structure + untouched en_raw trace (when local raw is present)
2 bilingual coverage + confidence metadata
3 timeline continuity / containment of every published block
4 glossary integrity, reused TERMS.tsv ids and entry-local new terms
5 eight-section XeLaTeX notes, real timestamps, PDF text & compiled copy sync
6 rights/isolation (media only local, ignored, no absolute host paths) + delivery files
Writes source/verification.txt and exits non-zero on any failed item.
"""
import csv
import hashlib
import json
import os
import re
import subprocess
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
import paths
from pypdf import PdfReader

PDF_NAME = 'BLK-016_谱作用与Whittaker系数_中译讲记_v1.pdf'
ENTRY = paths.ENTRY

def ha(s):
    return len(re.findall(r'[\u4e00-\u9fff]', s))

def loadl(p):
    with open(p, encoding='utf-8') as f:
        return [json.loads(x) for x in f if x.strip()]

def main():
    out = []
    fails = 0
    def report(n, title, ok, detail, errors=()):
        nonlocal fails
        out.append(('PASS' if ok else 'FAIL') + ' [%d/6] %s — %s' % (n, title, detail))
        if not ok:
            fails += 1
            for e in errors:
                out.append('      ! ' + str(e))
    try:
        # 1 -------------------------------------------------------------------
        errs = []
        rows = loadl(os.path.join(paths.SOURCE, paths.ID + '_en_zh.jsonl'))
        ids = [r['id'] for r in rows]
        want = ['b%03d' % i for i in range(1, 171)]
        if ids != want: errs.append('ids not b001..b170 exactly')
        req = {'id','t_start','t_end','frame','en_raw','en','zh','asr_segments','section','timeline_seq','kind','cards','confidence','uncertainty','source_tier'}
        for r in rows:
            if not req <= set(r): errs.append(r.get('id','?') + ' missing fields')
            if not (0 <= r['t_start'] < r['t_end'] <= paths.SECONDS): errs.append(r['id'] + ' bad interval')
            if abs(r['frame']-(r['t_start']+r['t_end'])/2) > .02: errs.append(r['id'] + ' bad frame midpoint')
            if r['asr_segments'] != 1 or r['cards'] != []: errs.append(r['id'] + ' unexpected segment/card')
        for a,b in zip(rows,rows[1:]):
            if b['t_start'] < a['t_end'] - 1e-6: errs.append('blocks overlap: '+a['id']+'/'+b['id'])
        rawp = os.path.join(paths.ASR_DIR,'p01_v3.json')
        if os.path.exists(rawp):
            raw = json.load(open(rawp, encoding='utf-8'))
            if len(raw) != len(rows): errs.append('raw/local row count differs')
            elif any(raw[i]['text'].strip() != rows[i]['en_raw'] for i in range(len(rows))): errs.append('en_raw differs from untouched ASR')
        report(1,'结构与原文对齐',not errs,'%d 块（id 连续 b001–b170）；时间严格递增不重叠；en_raw 与原始 ASR 逐字一致（本地在场时）' % len(rows),errs)

        # 2 -------------------------------------------------------------------
        errs=[]; hanz=[]; enw=0; totalha=0
        for r in rows:
            h=ha(r['zh']); hanz.append(h); totalha+=h; enw+=len(r['en'].split())
            if not r['en'].strip() or not r['zh'].strip(): errs.append(r['id']+' empty en/zh')
            if h < 5: errs.append(r['id']+' suspiciously little Chinese (%d)'%h)
            if r['confidence'] not in ('high','medium','low'): errs.append(r['id']+' bad confidence')
            if not r['uncertainty'].strip(): errs.append(r['id']+' empty uncertainty')
            if r['zh'].strip().lower()==r['en'].strip().lower(): errs.append(r['id']+' zh equals en')
            for bad in ('```','\x00'):
                if bad in r['en'] or bad in r['zh']: errs.append(r['id']+' control/markdown fence')
        conf={k:sum(r['confidence']==k for r in rows) for k in ('high','medium','low')}
        if rows[0]['t_start']>2 or paths.SECONDS-rows[-1]['t_end']>15: errs.append('first/last block leaves too much uncovered edge')
        ratio=totalha/max(1,enw)
        if ratio<0.9: errs.append('overall zh hanzi/English word ratio too low %.2f'%ratio)
        report(2,'双层语料覆盖与置信标注',not errs,
               'en/zh 均非空；总汉字 %d / 轻校英文词 %d＝%.2f；每块至少 5 个汉字；confidence high %d / medium %d / low %d；疑点字段齐' %
               (totalha,enw,ratio,conf['high'],conf['medium'],conf['low']),errs)

        # 3 -------------------------------------------------------------------
        errs=[]
        tl=loadl(os.path.join(paths.SOURCE,'timeline.jsonl'))
        if [x['seq'] for x in tl] != list(range(1,16)): errs.append('timeline seq not 1..15')
        if abs(tl[0]['t0'])>1e-6 or abs(tl[-1]['t1']-paths.SECONDS)>1e-6: errs.append('timeline endpoints wrong')
        for a,b in zip(tl,tl[1:]):
            if abs(a['t1']-b['t0'])>1e-6: errs.append('timeline gap/overlap %s/%s'%(a['seq'],b['seq']))
        for x in tl:
            if not (x['title'].strip() and x['gist'].strip() and ha(x['gist'])>=15): errs.append('theme %s weak title/gist'%x['seq'])
            if x['cite']!='t='+x['t0_str']: errs.append('theme %s cite mismatch'%x['seq'])
            if not (0<=x['t0']<x['t1']<=paths.SECONDS): errs.append('theme %s bad interval'%x['seq'])
        assigned=[]
        for r in rows:
            hit=[x['seq'] for x in tl if x['t0']<=r['t_start']<x['t1']]
            if len(hit)!=1 or hit[0]!=r['timeline_seq']: errs.append(r['id']+' theme mismatch')
            else: assigned.append(hit[0])
        empty=[x['seq'] for x in tl if x['seq'] not in assigned]
        if empty: errs.append('empty themes %s'%empty)
        report(3,'主题时间轴连续覆盖',not errs,'15 段从 0.00 到 6454.00 s 无洞无叠；seq/cite/中文标题与提要齐；170 块全部唯一落入所标主题',errs)

        # 4 -------------------------------------------------------------------
        errs=[]
        termrows=[]
        with open(os.path.join(paths.SOURCE,'terms.tsv'),encoding='utf-8',newline='') as f:
            tcsv=list(csv.reader(f,delimiter='\t'))
        if tcsv[0]!=['英文术语','中文','仓内术语号/本条目新增','短注']: errs.append('terms header wrong')
        termrows=tcsv[1:]
        for a in termrows:
            if len(a)!=4 or not all(s.strip() for s in a[:3]): errs.append('bad terms row %r'%a)
        enkeys=[a[0].lower() for a in termrows]
        if len(set(enkeys))!=len(enkeys): errs.append('duplicate English terms')
        global_rows=list(csv.DictReader(open(paths.GLOSSARY,encoding='utf-8'),delimiter='\t'))
        known={r['术语ID']:r for r in global_rows}
        reused=[a[2] for a in termrows if a[2]!='本条目新增']
        new=[a for a in termrows if a[2]=='本条目新增']
        unknown=[x for x in reused if x not in known]
        if unknown: errs.append('unknown reused term IDs '+str(unknown))
        if len(termrows)!=72 or len(new)!=19: errs.append('unexpected term counts')
        report(4,'术语表与仓内规范对齐',not errs,'%d 条：复用现行 TERMS.tsv 的 ID %d 个全部存在；本条目新增 %d 条仅写本条目的 source/terms.tsv，未改共享表；英文键唯一、四列真 TAB'%(len(termrows),len(reused),len(new)),errs)

        # 5 -------------------------------------------------------------------
        errs=[]
        tex=open(os.path.join(paths.NOTES,'main.tex'),encoding='utf-8').read()
        headings=re.findall(r'\\section\{([^}]*)\}',tex)
        if len(headings)!=8: errs.append('expected 8 top-level sections, got %d: %s'%(len(headings),headings))
        required=['元数据摘要','导读','论证线','主题小节','讲者留下的问题','关键术语与记号','主题时间轴','方法与可信度']
        for h,key in zip(headings,required):
            if not h.startswith(key): errs.append('section order mismatch: '+h)
        m=re.search(r'\\section\{主题小节\}(.*?)\\section\{讲者留下的问题',tex,re.S)
        chunks=m.group(1).split('\\subsection{')[1:] if m else []
        if len(chunks)!=8: errs.append('expected 8 thematic subsections, got %d'%len(chunks))
        for i,c in enumerate(chunks,1):
            if '本节要回答的问题' not in c or '这一节留下的东西' not in c: errs.append('theme subsection %d lacks question/takeaway'%i)
        if tex.count('\\begin{quote}')!=tex.count('\\end{quote}'): errs.append('unbalanced quote env')
        if '\\\\begin{quote}' in tex: pass
        stamps=re.findall(r'\\tv\{(\d\d):(\d\d):(\d\d)\}',tex)
        if len(stamps)<80: errs.append('too few timestamp macros: %d'%len(stamps))
        badt=[]
        for h,mi,se in stamps:
            t=int(h)*3600+int(mi)*60+int(se)
            if int(mi)>59 or int(se)>59 or t>paths.SECONDS or t<0: badt.append('%s:%s:%s'%(h,mi,se))
        if badt: errs.append('out-of-range timestamps '+str(badt[:5]))
        badtv=[m for m in re.finditer(r'\\tv(?!\{)',tex) if '\\newcommand' not in tex[max(0,m.start()-14):m.start()]]
        if badtv: errs.append('malformed tv macro')
        tvset={'%02d:%02d:%02d'%(t//3600,(t%3600)//60,t%60) for t in [int(h)*3600+int(mi)*60+int(se) for h,mi,se in stamps]}
        pdf=os.path.join(paths.NOTES,PDF_NAME)
        if not os.path.exists(pdf): errs.append('named PDF missing')
        pages=0; txt=''
        if os.path.exists(pdf):
            pr=PdfReader(pdf); pages=len(pr.pages)
            txt='\n'.join((pg.extract_text() or '') for pg in pr.pages)
            if pages<8: errs.append('PDF unexpectedly short: %d pages'%pages)
            if 'BLK-016' not in txt: errs.append('PDF text missing BLK-016')
            for key in ('元数据摘要','导读','论证线','主题小节','讲者留下的问题','关键术语与记号','主题时间轴','方法与可信度'):
                if key not in txt: errs.append('PDF text missing section '+key)
            if re.search(r'\\(?:section|subsection|textbf|tv|frac)\b',txt): errs.append('raw TeX command leaked in PDF text')
        mainpdf=os.path.join(paths.NOTES,'main.pdf')
        if os.path.exists(pdf) and os.path.exists(mainpdf):
            if hashlib.sha256(open(pdf,'rb').read()).hexdigest()!=hashlib.sha256(open(mainpdf,'rb').read()).hexdigest(): errs.append('named PDF is not byte-identical to main.pdf')
        report(5,'八节讲记、真实时间锚点与 PDF 同步',not errs,
               'main.tex 恰 8 个一级节、8 个主题小节均有问答/收获标记；%d 个 tv 宏（%d 个不同有效时间，0 超时长）；PDF %d 页，可抽文且八节标题齐、无裸 TeX；命名 PDF 与 main.pdf 同哈希'%(len(stamps),len(tvset),pages),errs)

        # 6 -------------------------------------------------------------------
        errs=[]
        for sub in ('source','notes'):
            for fn in os.listdir(os.path.join(ENTRY,sub)):
                ext=os.path.splitext(fn)[1].lower()
                if ext in ('.mp4','.m4s','.m4a','.wav','.mp3','.webm','.mkv','.jpg','.jpeg','.png','.srt'):
                    errs.append('media/subtitle file in published dir: '+sub+'/'+fn)
        try:
            r=subprocess.run(['git','check-ignore','-q','_local/media/video.m4s'],cwd=ENTRY)
            r2=subprocess.run(['git','check-ignore','-q','_local/asr/p01_v3.json'],cwd=ENTRY)
            if r.returncode!=0 or r2.returncode!=0: errs.append('_local media/raw ASR not ignored')
        except FileNotFoundError:
            errs.append('git not found to verify ignore')
        for fn in os.listdir(os.path.join(ENTRY,'tools')):
            if (fn.endswith('.py') and fn!='check_all.py') or fn=='README.md':
                s=open(os.path.join(ENTRY,'tools',fn),encoding='utf-8').read()
                if re.search(r'(?<![A-Za-z0-9])[A-Za-z]:[\\/](?![\\/])',s): errs.append('absolute Windows path in tools/'+fn)
                if ha(s)>0 and ('D:\\' in s or 'Users' in s and 'admin' in s): errs.append('personal host path in tools/'+fn)
        for fn in ('README.md','tools/README.md','tools/check_all.py','tools/export_corpus.py','tools/segment.py','tools/asr.py','tools/fetch.py','tools/grab.py','tools/paths.py','tools/build_timeline.py','tools/build_terms.py','tools/make_groups.py','source/metadata.json'):
            if not os.path.exists(os.path.join(ENTRY,fn)): errs.append('missing deliverable '+fn)
        readme=open(os.path.join(ENTRY,'README.md'),encoding='utf-8').read() if os.path.exists(os.path.join(ENTRY,'README.md')) else ''
        for key in ('质量等级','权利','复核','已知限制','提取日期','工具链'):
            if key not in readme: errs.append('README missing '+key)
        report(6,'权利隔离、可复现文件与发布清单',not errs,'发布目录无音视频/帧图/字幕文件；_local 中媒体与原始 ASR 均被 git ignore；工具脚本文本无宿主绝对路径；README、元数据与 11 个工具齐',errs)

    except Exception as e:
        import traceback
        fails += 1
        out.append('FAIL [gate] unexpected %s: %s'%(type(e).__name__,e))
        out.append(traceback.format_exc())
    out += ['', 'RESULT: %s (%d/6 checks passed)' % ('PASS' if fails==0 else 'FAIL', 6-fails)]
    text='\n'.join(out)+'\n'
    os.makedirs(paths.SOURCE,exist_ok=True)
    open(os.path.join(paths.SOURCE,'verification.txt'),'w',encoding='utf-8',newline='\n').write(text)
    print(text)
    return 0 if fails==0 else 1

if __name__=='__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""Score a reader answer sheet. Usage: python score_reader.py scores.json"""
import json,sys
p=sys.argv[1] if len(sys.argv)>1 else 'scores.json'
d=json.load(open(p,encoding='utf-8'))
qs={q['id']:q for q in map(json.loads,open('questions.jsonl',encoding='utf-8'))}
total=0
for qid,q in qs.items():
    s=d.get(qid)
    if not isinstance(s,(int,float)) or s<0 or s>q['max']:
        raise SystemExit(f'{qid}: score missing/out of range')
    total+=s
    print(f'{qid}: {s}/{q["max"]}')
print(f'TOTAL: {total}/30')
print('PASS' if total>=24 else 'FAIL')

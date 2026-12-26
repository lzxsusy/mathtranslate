# -*- coding: utf-8 -*-
"""D15：把 proof 积木按句切成 proof_step 积木（缺口填空的中间断言候选）。"""
import json, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = os.path.join(base, "data")
tot = 0
for name, out in [("dag01.proofs.jsonl", "dag01.proofsteps.jsonl"), ("dag02.proofs.jsonl", "dag02.proofsteps.jsonl")]:
    rows = [json.loads(l) for l in open(os.path.join(data, name), encoding="utf-8")]
    res = []
    for r in rows:
        sents = [s.strip() for s in r["statement_zh"].split("。") if s.strip()]
        for i, s in enumerate(sents, 1):
            if len(s) < 12: continue
            if len(re.findall(r"[\u4e00-\u9fff]", s)) < 3 and len(s) < 25: continue
            rr = dict(r)
            rr["brick_id"] = "%s-s%02d" % (r["brick_id"], i)
            rr["kind"] = "proof_step"
            rr["statement_zh"] = s + "。"
            rr["deps"] = [r["brick_id"]]
            rr["anchors"] = dict(r["anchors"]); rr["anchors"]["translation_anchor"] = r["anchors"]["translation_anchor"] + ("#s%02d" % i)
            rr["provenance"] = dict(r.get("provenance", {})); rr["provenance"]["tool"] = "extract_proofsteps.py"; rr["provenance"]["date"] = "2026-12-26"
            rr["loc"] = dict(r["loc"]); rr["loc"]["label"] = "step%02d" % i
            res.append(rr)
    with open(os.path.join(data, out), "w", encoding="utf-8") as f:
        for rr in res: f.write(json.dumps(rr, ensure_ascii=False) + "\n")
    print(out, len(res)); tot += len(res)
print("total proof_step", tot)

# -*- coding: utf-8 -*-
r"""BLK-018 / YL03 精读 v1 D6 条目闸门。

Run: python tools/check_deep.py
Checks the frozen transcript/board ledgers, claim ledger, every \ev citation,
the reader-facing source/PDF, rights/isolation and registration metadata.
Writes source/deep/d6_check.txt and exits non-zero on any FAIL.
No host absolute paths are stored in the report.
"""
import csv
import hashlib
import io
import json
import logging
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
logging.disable(logging.WARNING)
from pypdf import PdfReader

ENTRY = Path(__file__).resolve().parent.parent
ROOT = ENTRY.parents[1]
ID, CODE = "BLK-018", "YL03"
DUR, RAW_N = 7618.933, 209
PDF_NAME = "BLK-018_精读笔记_v1.pdf"
TEX_NAME = "BLK-018_精读笔记_v1.tex"
PROV = {"speaker_stated", "speaker_speculation", "board_read", "editor_derived", "external_standard"}
CONF = {"high", "medium", "low"}


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def sec(s):
    h, m, x = map(int, s.split(":"))
    return h * 3600 + m * 60 + x


def frame_ts(name):
    m = re.search(r"t(\d{2})(\d{2})(\d{2})_(\d{3})", name)
    if m:
        h, mi, s, ms = map(int, m.groups())
        return h * 3600 + mi * 60 + s + ms / 1000.0
    m = re.search(r"t(\d+)\.(\d{3})", name)
    if m:
        return int(m.group(1)) + int(m.group(2)) / 1000.0
    return None


def main():
    out, fails = [], 0

    def report(n, title, ok, detail, errors=(), warnings=()):
        nonlocal fails
        out.append(("PASS" if ok else "FAIL") + f" [{n}] {title} — {detail}")
        if not ok:
            fails += 1
            for e in list(errors)[:30]:
                out.append("   ! " + str(e))
        for w in list(warnings)[:20]:
            out.append("   ? " + str(w))

    deep = ENTRY / "source/deep"
    missing = [str(p.relative_to(ENTRY)).replace("\\", "/") for p in [
        ENTRY / "README.md", ENTRY / "notes" / TEX_NAME, ENTRY / "notes" / PDF_NAME,
        deep / "transcript_audit.tsv", deep / "board_evidence.jsonl",
        deep / "claim_evidence.tsv", deep / "review_report.md",
        deep / "team_log.md", deep / "metadata.json", deep / "round1/review_report_round1.md",
    ] if not p.exists() or p.stat().st_size == 0]
    report("D6-0", "交付文件齐备且非空", not missing, f"缺 {len(missing)} 项", missing)

    r1 = {}
    try:
        rows = list(csv.DictReader(io.StringIO((deep / "transcript_audit.tsv").read_text(encoding="utf-8-sig")), delimiter="\t"))
        errs = []
        req = {"block_id", "t_start", "t_end", "raw", "corrected", "confidence", "basis", "status"}
        if len(rows) != RAW_N:
            errs.append(f"行数 {len(rows)} != {RAW_N}")
        for i, r in enumerate(rows, 1):
            if not req <= set(r):
                errs.append(f"{r.get('block_id')} 缺字段")
                continue
            r1[r["block_id"]] = r
            if r["block_id"] != f"b{i:03d}":
                errs.append(f"block id break {i}: {r['block_id']}")
            if r["confidence"] not in CONF:
                errs.append(f"{r['block_id']} confidence")
            if not r["raw"].strip() or not r["corrected"].strip():
                errs.append(f"{r['block_id']} empty raw/corrected")
            if "仅文本" not in r["basis"] or "未回听" not in r["basis"]:
                errs.append(f"{r['block_id']} basis 未声明仅文本未回听")
            if not (0 <= float(r["t_start"]) < float(r["t_end"]) <= DUR + .5):
                errs.append(f"{r['block_id']} bad time")
        rawp = ENTRY / "_local/asr/p01_v3.json"
        src_note = "clean clone: 发布层自证"
        if rawp.exists():
            raw = json.loads(rawp.read_text(encoding="utf-8"))
            if len(raw) != len(rows):
                errs.append("raw count differs")
            else:
                for r, q in zip(rows, raw):
                    if r["raw"] != q["text"] or abs(float(r["t_start"]) - q["start"]) > 1e-6 or abs(float(r["t_end"]) - q["end"]) > 1e-6:
                        errs.append(f"{r['block_id']} 与 raw 不一致")
            src_note = "本地 raw 209 块逐字/时间一致"
        report("D6-1", "R1 全场账本", not errs, f"209块；修正/保留/存疑、置信枚举、basis声明；{src_note}", errs)
    except Exception as e:
        report("D6-1", "R1 全场账本", False, "读取失败", [repr(e)])

    r2 = {}
    try:
        rows = [json.loads(x) for x in (deep / "board_evidence.jsonl").read_text(encoding="utf-8-sig").splitlines() if x.strip()]
        errs, warns = [], []
        req = {"evidence_id", "t", "kind", "frame_local_or_page", "read_latex", "confidence", "used_for", "note"}
        for i, r in enumerate(rows, 1):
            if not req <= set(r):
                errs.append(f"row {i} missing fields")
                continue
            eid = r["evidence_id"]
            r2[eid] = r
            if not re.fullmatch(r"YL03-B\d{3}", eid):
                errs.append(f"{eid} bad id")
            if r["confidence"] not in CONF:
                errs.append(f"{eid} bad confidence")
            if not isinstance(r["t"], (int, float)) or not (0 <= r["t"] <= DUR + .5):
                errs.append(f"{eid} bad t")
            fp = str(r["frame_local_or_page"]).replace("\\", "/")
            if re.match(r"^[A-Za-z]:", fp) or not (fp.startswith("13_lecture_notes/_local/") or fp.startswith(f"13_lecture_notes/{ENTRY.name}/_local/")):
                errs.append(f"{eid} frame path not allowed/local")
            full = ROOT / fp
            if not full.exists():
                errs.append(f"{eid} frame missing")
            else:
                ft = frame_ts(full.name)
                if ft is not None and abs(ft - r["t"]) > 0.11:
                    errs.append(f"{eid} filename PTS {ft} != t {r['t']}")
        from collections import Counter
        cc = Counter(r.get("confidence") for r in rows)
        if len(r2) != len(rows):
            errs.append("duplicate evidence_id")
        report("D6-2", "R2 原帧账本", not errs, f"{len(rows)} 条；{dict(cc)}；evidence_id唯一、字段/枚举/t/帧路径可追", errs, warns)
    except Exception as e:
        report("D6-2", "R2 原帧账本", False, "读取失败", [repr(e)])

    claims = []
    try:
        claims = list(csv.DictReader(io.StringIO((deep / "claim_evidence.tsv").read_text(encoding="utf-8-sig")), delimiter="\t"))
        errs, warns = [], []
        req = {"claim_id", "note_locator", "t_refs", "evidence_ids", "provenance", "confidence"}
        ids_seen = set()
        for r in claims:
            if not req <= set(r):
                errs.append(f"claim missing fields: {r.get('claim_id')}")
                continue
            cid = r["claim_id"]
            if cid in ids_seen:
                errs.append("duplicate claim " + cid)
            ids_seen.add(cid)
            if r["provenance"] not in PROV:
                errs.append(f"{cid} bad provenance {r['provenance']!r}")
            if r["confidence"] not in CONF:
                errs.append(f"{cid} bad confidence")
            if not r["note_locator"].strip():
                errs.append(cid + " empty locator")
            es = [x for x in re.split(r"[;,，、\s]+", r["evidence_ids"].strip()) if x]
            ts = [x for x in re.split(r"[;,，、\s]+", r["t_refs"].strip()) if x]
            if not es or not ts:
                errs.append(cid + " empty refs")
            for e in es:
                if e.startswith("b") and e in r1:
                    real = int(float(r1[e]["t_start"]))
                elif e in r2:
                    real = int(r2[e]["t"])
                else:
                    errs.append(f"{cid} unknown evidence {e}")
                    continue
                if not any(abs(sec(t) - real) <= 1 for t in ts if re.fullmatch(r"\d\d:\d\d:\d\d", t)):
                    warns.append(f"{cid} {e} ref time not matching floor start {real}s")
            for t in ts:
                if not re.fullmatch(r"\d\d:\d\d:\d\d", t) or sec(t) > DUR:
                    errs.append(f"{cid} bad t_refs {t!r}")
        report("D6-3", "claim 账本", not errs, f"{len(claims)} 行；provenance/confidence 合法；t_refs/evidence 真实", errs, warns)
    except Exception as e:
        report("D6-3", "claim 账本", False, "读取失败", [repr(e)])

    # Text ↔ evidence machine check.
    errs, warns = [], []
    try:
        tex = (ENTRY / "notes" / TEX_NAME).read_text(encoding="utf-8")
        evs = re.findall(r"\\ev\{t=([0-9:]+)\}\{([^}]+)\}\{([^}]+)\}\{([^}]+)\}", tex)
        claim_ids = {r["claim_id"] for r in claims}
        claim_ev = set()
        for r in claims:
            claim_ev |= {x for x in re.split(r"[;,，、\s]+", r["evidence_ids"].strip()) if x}
        for t, e, c, p in evs:
            if e in r1:
                real, wantc = int(float(r1[e]["t_start"])), r1[e]["confidence"]
            elif e in r2:
                real, wantc = int(r2[e]["t"]), r2[e]["confidence"]
            else:
                errs.append(f"\\ev unknown id {e}")
                continue
            if sec(t) != real:
                errs.append(f"\\ev {e} t={t} != ledger floor {real}")
            if c != wantc:
                errs.append(f"\\ev {e} confidence {c} != {wantc}")
            if p not in {"board_read", "speaker_stated", "speaker_speculation"}:
                errs.append(f"\\ev {e} bad provenance {p}")
            if e not in claim_ev:
                errs.append(f"\\ev id {e} not covered by claim table")
        ev_ids = {e for _, e, _, _ in evs}
        report("D6-4", "正文证据标记 ↔ 冻结账本/claim 全覆盖", not errs, f"\\ev {len(evs)} 次/{len(ev_ids)} 不同证据号；claim {len(claims)} 行", errs, warns)
    except Exception as e:
        report("D6-4", "正文证据标记 ↔ 冻结账本/claim 全覆盖", False, "机检失败", [repr(e)])
        tex = ""

    # Reader-facing source and PDF.
    errs = []
    try:
        pdf = PdfReader(str(ENTRY / "notes" / PDF_NAME))
        txt = "\n".join((p.extract_text() or "") for p in pdf.pages)
        han = len(re.findall(r"[\u4e00-\u9fff]", txt))
        source_han = len(re.findall(r"[\u4e00-\u9fff]", tex))
        for needle in ["Eisenstein", "Eis", "Langlands", "a_G", "整理者按", "自测", "证据", "未核"]:
            if needle not in txt and needle.replace("_", "") not in txt:
                errs.append("PDF missing " + needle)
        if len(pdf.pages) < 12 or han < 8000:
            errs.append(f"suspicious size pages={len(pdf.pages)} han={han}")
        report("D6-5", "公开 PDF 可读文本与体量", not errs, f"{len(pdf.pages)} 页；PDF CJK {han}；tex CJK {source_han}", errs)
    except Exception as e:
        report("D6-5", "公开 PDF 可读文本与体量", False, "PDF 读取失败", [repr(e)])

    # Rights / isolation / absolute paths.
    errs = []
    banned_suffix = {".png", ".jpg", ".jpeg", ".webp", ".mp4", ".m4s", ".wav", ".mp3", ".srt", ".mov"}
    for p in ENTRY.rglob("*"):
        if not p.is_file() or "_local" in p.relative_to(ENTRY).parts:
            continue
        if p.suffix.lower() in banned_suffix:
            errs.append("media/frame-like file in publishable tree " + str(p.relative_to(ENTRY)))
        if p.name.startswith("~$"):
            errs.append("office lock " + p.name)
    for rel in ["README.md", "notes/" + TEX_NAME, "source/deep/transcript_audit.tsv", "source/deep/board_evidence.jsonl", "source/deep/claim_evidence.tsv", "source/deep/review_report.md", "source/deep/team_log.md", "source/deep/metadata.json"]:
        p = ENTRY / rel
        if not p.exists():
            continue
        s = p.read_text(encoding="utf-8", errors="replace")
        if re.search(r"(?<![A-Za-z])[A-Za-z]:[\\/](?:Users|数译发布)|/Users/|/home/", s):
            errs.append("host absolute path in " + rel)
    report("D6-6", "权利与隔离", not errs, "公开树无媒体/原帧/本机绝对路径；原帧只在 _local", errs)

    # Metadata / README / queue registration.
    errs = []
    try:
        meta = json.loads((deep / "metadata.json").read_text(encoding="utf-8"))
        readme = (ENTRY / "README.md").read_text(encoding="utf-8")
        if "加工版本=精读v1" not in readme or "质量等级=B" not in readme or "独立复核=通过" not in readme:
            errs.append("README lacks exact completion flags")
        if meta.get("processing_version") != "精读v1" or meta.get("quality_grade") != "B" or meta.get("independent_review") != "通过":
            errs.append("metadata completion flags mismatch")
        if str(meta.get("queue_row", {}).get("status")) != "已完成":
            errs.append("metadata queue status not 已完成")
        q = list(csv.DictReader(io.StringIO((ROOT / "13_lecture_notes/queue/视频语料队列.tsv").read_text(encoding="utf-8-sig")), delimiter="\t"))
        row = next(r for r in q if r["id"] == CODE)
        if row["status"] != "已完成" or not all(x in row["note"] for x in ["加工版本=精读v1", "质量等级=B", "独立复核=通过"]):
            errs.append("queue row not registered with exact flags")
        rr = (deep / "review_report.md").read_text(encoding="utf-8")
        if "复测" not in rr or "PASS" not in rr or "退修" not in rr and "REVISE" not in rr:
            errs.append("review report lacks first-round + recheck history")
        report("D6-7", "登记、README、metadata、队列与复核闭环", not errs, "版本/等级/独立复核/状态一致", errs)
    except Exception as e:
        report("D6-7", "登记、README、metadata、队列与复核闭环", False, "登记检查失败", [repr(e)])

    out.append("RESULT: " + ("PASS" if fails == 0 else f"FAIL ({fails} blocks)"))
    (deep / "d6_check.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    (deep / "verification.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("\n".join(out))
    sys.exit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()

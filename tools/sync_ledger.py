#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""sync_ledger.py —— 台账自动对账（数译）

把「仓库里真实存在的工程」回灌到两张人工台账上：
  1) _meta/文献补遗.tsv      —— 待译行一旦有了对应工程，自动改为「已译（SY02-xx）」
  2) _meta/每日翻译计划.tsv   —— 排队行一旦工程目录已建，自动改为「进行中」；成品 PDF 已出则「已完成」

匹配依据（强→弱）：
  A. arXiv 号：BRIEF 的「原题 / 底本」里的 2405.03648 与台账 url / local_file 中的号一致
  B. 标题：投稿信息「原文题名」或 BRIEF「原题」与台账 title 规范化后相同/互相包含

用法：
  python tools/sync_ledger.py            # 只报告，不改文件
  python tools/sync_ledger.py --write    # 应用改动
  python tools/sync_ledger.py --check    # 有漂移则退出码 1（可挂 pre-commit）
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "08_source_code"
META = ROOT / "03_translations_meta"
LEDGER = ROOT / "_meta" / "文献补遗.tsv"
PLAN = ROOT / "_meta" / "每日翻译计划.tsv"

ARXIV_RE = re.compile(r"(\d{4}\.\d{4,5})")
TAG = "ledger-sync"


def norm(text: str) -> str:
    text = unicodedata.normalize("NFKD", text or "")
    text = text.replace("\\'", "").replace("{", "").replace("}", "")
    text = re.sub(r"\$[^$]*\$", " ", text)
    text = text.lower()
    text = re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", text)
    return text


def read_text(path: Path) -> str:
    for enc in ("utf-8", "utf-8-sig", "gb18030"):
        try:
            return path.read_text(encoding=enc)
        except UnicodeDecodeError:
            continue
    return path.read_bytes().decode("utf-8", "replace")


def parse_brief(proj: Path):
    """返回 dict(code, arxiv, title, pages, has_pdf)。"""
    brief = proj / "工程文件" / "BRIEF.md"
    if not brief.exists():
        brief = proj / "BRIEF.md"
    info = {"code": proj.name.split("_")[0], "arxiv": "", "title": "", "pages": "",
            "has_pdf": False}
    if brief.exists():
        text = read_text(brief)
        m = re.search(r"\|\s*原题\s*\|\s*([^|\n]+)", text)
        if m:
            raw = m.group(1).strip()
            am = ARXIV_RE.search(raw)
            if am:
                info["arxiv"] = am.group(1)
            info["title"] = raw if not am else ""
        m = re.search(r"\|\s*规模\s*\|\s*([0-9]+)\s*页", text)
        if m:
            info["pages"] = m.group(1)
    meta = META / info["code"] / "投稿信息.md"
    if meta.exists():
        text = read_text(meta)
        m = re.search(r"原文题名[:：]\s*(.+)", text)
        if m:
            info["title"] = m.group(1).strip()
        am = ARXIV_RE.search(text)
        if am and not info["arxiv"]:
            info["arxiv"] = am.group(1)
    finished = list((proj / "工程文件" / "成品").glob("*.pdf"))
    if finished or (proj / "源码" / "main.pdf").exists():
        info["has_pdf"] = True
    info["translated"] = has_translation(proj)
    return info


def has_translation(proj: Path) -> bool:
    """chunks 里出现足量汉字才算有译文，避免把只建了空工程的目录当成已译。"""
    chunks = proj / "源码" / "chunks"
    if not chunks.is_dir():
        return False
    cjk = 0
    for tex in chunks.glob("*.tex"):
        try:
            cjk += len(re.findall(r"[\u4e00-\u9fff]", read_text(tex)))
        except OSError:
            continue
        if cjk > 200:
            return True
    return False


def index_projects():
    by_arxiv, by_title = {}, {}
    projects = {}
    if not SRC.exists():
        return projects, by_arxiv, by_title
    for proj in sorted(SRC.iterdir()):
        if not proj.is_dir() or not proj.name.startswith("SY02-"):
            continue
        info = parse_brief(proj)
        projects[info["code"]] = info
        if info["arxiv"]:
            by_arxiv.setdefault(info["arxiv"], info)
        if info["title"]:
            by_title[norm(info["title"])] = info
    return projects, by_arxiv, by_title


def match_row(row, by_arxiv, by_title):
    arxiv = ARXIV_RE.search((row.get("url") or "") + " " + (row.get("local_file") or ""))
    if arxiv and arxiv.group(1) in by_arxiv:
        return by_arxiv[arxiv.group(1)], "arxiv"
    key_title = norm(row.get("title") or "")
    try:
        key_pages = int((row.get("pages") or "").strip())
    except ValueError:
        key_pages = 0
    if not key_title:
        return None, ""
    cands = []
    if key_title in by_title:
        cands.append((by_title[key_title], "title"))
    for tkey, info in by_title.items():
        if tkey and (key_title in tkey or tkey in key_title) and abs(len(tkey) - len(key_title)) < 40:
            cands.append((info, "title~"))
    for info, how in cands:
        # 同名不同文的长篇/笔记用页数挡掉（如 LAWRGE 73 页笔记 vs 474 页论文）
        if key_pages and info.get("pages") and int(info["pages"]) != key_pages:
            continue
        return info, how
    return None, ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="应用改动")
    ap.add_argument("--check", action="store_true", help="有漂移时退出码 1")
    args = ap.parse_args()

    projects, by_arxiv, by_title = index_projects()
    changes = []

    # ---- 1) 文献补遗 ----
    rows = list(csv.DictReader(LEDGER.open(encoding="utf-8"), delimiter="\t"))
    fields = list(rows[0].keys()) if rows else []
    for row in rows:
        status = (row.get("status") or "").strip()
        if status.startswith("已译"):
            continue
        info, how = match_row(row, by_arxiv, by_title)
        if not info or not info.get("translated"):
            continue
        new = f"已译（{info['code']}）"
        if info["has_pdf"]:
            new += "；成品 PDF 已出"
        else:
            new += "；首轮译文入仓，成品待补"
        if new != status:
            changes.append(("补遗", row.get("id", ""), (row.get("title") or "")[:46], status or "空", new))
            row["status"] = new

    # ---- 2) 每日翻译计划 ----
    plan_rows = list(csv.DictReader(PLAN.open(encoding="utf-8"), delimiter="\t"))
    plan_fields = list(plan_rows[0].keys()) if plan_rows else []
    for row in plan_rows:
        code = (row.get("project") or "").strip()
        status = (row.get("status") or "").strip()
        if not code or status in ("已完成", "已取消"):
            continue
        info = projects.get(code)
        if not info:
            continue
        new = "已完成" if info["has_pdf"] else "进行中"
        if new != status:
            note = (row.get("note") or "").strip()
            note = (note + f"；{TAG}：工程目录已存在").strip("；")
            changes.append(("计划", row.get("seq", ""), code, status or "空", new))
            row["status"] = new
            row["note"] = note

    if not changes:
        print("[sync_ledger] 台账与仓库一致，无改动")
        return 0

    print(f"[sync_ledger] 发现 {len(changes)} 处漂移：")
    for kind, key, name, old, new in changes:
        print(f"  [{kind}] {key} {name}\n      {old} -> {new}")

    if args.write:
        with LEDGER.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        with PLAN.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=plan_fields, delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerows(plan_rows)
        print(f"[sync_ledger] 已写入 {LEDGER.relative_to(ROOT)} 与 {PLAN.relative_to(ROOT)}")
        return 0

    if args.check:
        return 1
    print("[sync_ledger] 仅报告；加 --write 应用")
    return 0


if __name__ == "__main__":
    sys.exit(main())

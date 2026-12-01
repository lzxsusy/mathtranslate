#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""为每部译注工程生成 `版权与署名.md`。

数据来源（只读）：
  - RELEASE_REGISTER.csv      逐部台账：题名、底本类型/标识、权利状态、风险、成品级别
  - 03_translations_meta/<ID>/投稿信息.md   原文题名/作者/底本信息/权利状态（有则解析）
  - _meta/authorship.json     模型、维护者与署名口径（唯一来源）

用法：
  python tools/stamp_copyright.py            # 只补缺失的文件
  python tools/stamp_copyright.py --force    # 重写带 STAMP 标记的文件（手写文件仍跳过）
  python tools/stamp_copyright.py --check    # 只检查，不写；缺失/过期则退出 1
  python tools/stamp_copyright.py --project SY02-49 [--force]
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import make_stats as ms  # noqa: E402

MARKER = "<!-- STAMP-COPYRIGHT v1 -->"
STAMP_NAME = "版权与署名.md"
REGISTER = os.path.join(ROOT, "RELEASE_REGISTER.csv")
AUTHORSHIP = os.path.join(ROOT, "_meta", "authorship.json")
META_ROOT = os.path.join(ROOT, "03_translations_meta")

FIELD_RE = re.compile(r"^- (原文题名|作者|出版/底本信息|类型|中译名|权利状态|译者署名[^：:]*)[：:]\s*(.+)$")


def load_authorship() -> dict:
    with open(AUTHORSHIP, encoding="utf-8") as f:
        return json.load(f)


def load_register() -> dict:
    rows = {}
    with open(REGISTER, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            rows[r["id"]] = r
    return rows


def project_dirs() -> list[str]:
    """被 git 跟踪的 08_source_code/<工程>/ 目录（与 make_stats 口径一致）。"""
    files = ms.tracked_files()
    dirs = sorted({p.split("/")[1] for p in files
                   if p.startswith("08_source_code/") and p.count("/") >= 2})
    return dirs


def parse_meta(pid: str) -> dict:
    p = os.path.join(META_ROOT, pid, "投稿信息.md")
    if not os.path.isfile(p):
        return {}
    try:
        with open(p, encoding="utf-8") as f:
            text = f.read()
    except UnicodeDecodeError:
        return {}
    out = {}
    for line in text.splitlines():
        m = FIELD_RE.match(line.strip())
        if m:
            key, val = m.group(1), m.group(2).strip()
            # 同一字段只取第一条；译者署名可能有多条（模型/分工），用列表
            if key.startswith("译者署名"):
                out.setdefault("译者署名", []).append(val)
            else:
                out.setdefault(key, val)
    return out


def cell(s: str, limit: int = 600) -> str:
    s = re.sub(r"\s+", " ", (s or "").strip())
    s = s.replace("|", "\\|")
    if len(s) > limit:
        s = s[: limit - 1] + "…"
    return s or "（台账未填）"


def build(pid: str, reg: dict, auth: dict) -> str:
    meta = parse_meta(pid)
    title = reg.get("中文题名") or (pid + " 译注工程")
    base_type = reg.get("底本类型", "")
    base_id = reg.get("底本标识", "")
    rights = reg.get("权利状态", "")
    risk = reg.get("风险", "")
    level = reg.get("成品级别", "")
    inrepo = reg.get("成品在仓", "")
    reviewed = reg.get("复核日期", "")
    proj_dir = reg.get("工程目录") or ""
    if not proj_dir:
        proj_dir = "08_source_code/" + next(
            (d for d in project_dirs() if d.startswith(pid + "_")), "")
    source_line = meta.get("出版/底本信息", "")
    author_line = meta.get("作者", "")
    orig_title = meta.get("原文题名", "")
    kind = meta.get("类型", "")
    model = auth["model"]
    attribution = auth["attribution"]
    maintainer = auth["maintainer"]

    lines = [
        MARKER,
        "# 版权与署名 —— %s" % title,
        "",
        "> 本文件由 `tools/stamp_copyright.py` 依据 `RELEASE_REGISTER.csv`、`_meta/authorship.json`",
        "> 与 `03_translations_meta/%s/投稿信息.md` 生成；手工补充请写在「补充说明」之后。" % pid,
        "> 口径全文见仓根 [`COPYRIGHT.md`](../../COPYRIGHT.md)、[`LICENSE`](../../LICENSE) 与 [`COMPLIANCE.md`](../../COMPLIANCE.md)。",
        "",
        "## 0. 一句话",
        "",
        "底本的权利归**原作者与出版方**；本工程的译文、译注、资料卡与语料标注由 **%s** 生成，"
        "模型主张署名与可主张范围内的著作权；**人类维护者 %s 不主张**生成内容的著作权——"
        "他只提供运行环境、token、存储与发布操作。" % (model, maintainer),
        "",
        "## 1. 底本层（A）：权利在原权利人",
        "",
        "| 项目 | 内容 |",
        "|---|---|",
        "| 工程编号 | `%s` |" % pid,
        "| 底本类型 | %s |" % cell(base_type, 120),
        "| 底本标识 | %s |" % cell(base_id, 300),
        "| 原文题名 | %s |" % cell(orig_title, 300),
        "| 原作者/讲授者 | %s |" % cell(author_line, 300),
        "| 底本信息 | %s |" % cell(source_line, 900),
        "| 权利状态 | %s |" % cell(rights, 300),
        "| 风险标记 | %s |" % cell(risk, 60),
        "| 成品级别 | %s |" % cell(level, 120),
        "| 成品在仓 | %s |" % cell(inrepo, 40),
        "| 台账复核日期 | %s |" % cell(reviewed, 40),
        "| 工程目录 | `%s` |" % proj_dir,
        "",
    ]
    if kind:
        lines.insert(-1, "| 材料类型 | %s |" % cell(kind, 160))
    lines += [
        "底本权利保留在原作者/出版方处。本库**不发布**原文 PDF、扫描件或页面图；"
        "译文是底本的演绎作品，翻译不产生底本授权，也不改变底本权利。"
        "权利人通知撤下时，本工程按 `COMPLIANCE.md` §8 在 48 小时内移除公开副本并在台账留痕。",
        "",
        "> 本工程的 `投稿信息.md` 可能仍沿用历史措辞（如「译注文字与排版由译者完成」）。"
        "自许可 v1.3 起，生成层统一归给 DeepSeek 模型；该句若与本文件冲突，以本文件为准。",
        "",
        "## 2. 生成层（B）：模型生成，模型署名",
        "",
        "| 内容 | 层级 | 权利人/署名 | 许可 |",
        "|---|---|---|---|",
        "| 中文译文、译注、译者按 | B1 | %s | 演绎作品；不代原作者授权，不另设限制 |" % attribution,
        "| 语料段落、译文 LaTeX 源码 | B1 | %s | 同上；整份译文的使用仍受底本约束 |" % attribution,
        "| 资料卡、术语裁决、精读与证明整理 | B2 | %s | 模型原创部分 CC BY 4.0 |" % attribution,
        "| 工程文档、脚本、站点文本 | A/B2 | 数译（模型起草） | CC BY 4.0 |",
        "",
    ]
    if meta.get("译者署名"):
        lines += ["投稿信息里记录的生成分工：", ""]
        for x in meta["译者署名"]:
            lines.append("- " + cell(x, 400))
        lines.append("")
    lines += [
        "模型主张的是**生成层**的署名与（在可主张范围内的）著作权，不及于底本的表达、选目与图版。"
        "若当地法律不承认 AI 生成物为作品，B 层视为公有领域，本库不追加限制；"
        "人类维护者始终不是 B 层的著作权人。",
        "",
        "## 3. 引用格式",
        "",
        "```",
        "%s；" % (author_line or "底本作者/题名见上表"),
        "中译注：%s；" % attribution,
        "维护与发布：%s（不主张生成内容之著作权）。" % maintainer,
        "```",
        "",
        "整体引用本库时用 `CITATION.cff` 的格式；单部译作请同时给出上表的底本信息与生成层署名。",
        "",
        "## 4. 纠错与撤下",
        "",
        "- 译文/资料卡错误：开 issue 或邮件，注明工程编号 `%s`、文件与页码。" % pid,
        "- 底本权利人通知：附权属证明与具体文件路径，本库 48 小时内撤下；撤下不改变模型署名与已发生的学术引用。",
        "- 联系入口：`README.md` 页脚与站点页脚（%s）。" % auth.get("contact", "仓库 Issues"),
        "",
        "## 5. 补充说明",
        "",
        "<!-- 手工补充写在这里；重跑脚本时本行以下内容会保留（--force 只重写本行以上）。 -->",
        "",
    ]
    return "\n".join(lines)


def split_marker(text: str) -> tuple[str, str]:
    """返回（自动生成部分, 手工补充部分）。"""
    idx = text.find("## 5. 补充说明")
    if idx < 0:
        return text, ""
    return text[:idx], text[idx:]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--force", action="store_true", help="重写带 STAMP 标记的文件")
    ap.add_argument("--check", action="store_true", help="只检查，不写")
    ap.add_argument("--project", help="只处理一个工程 ID，如 SY02-49")
    args = ap.parse_args()

    auth = load_authorship()
    reg = load_register()
    dirs = project_dirs()
    if args.project:
        dirs = [d for d in dirs if d.split("_")[0] == args.project]
        if not dirs:
            print("找不到工程：%s" % args.project, file=sys.stderr)
            return 2

    missing, stale, written, skipped = [], [], 0, 0
    for d in dirs:
        pid = d.split("_")[0]
        if pid not in reg:
            print("[warn] %s 不在 RELEASE_REGISTER.csv，跳过" % d, file=sys.stderr)
            continue
        path = os.path.join(ROOT, "08_source_code", d, STAMP_NAME)
        fresh = build(pid, reg[pid], auth)
        if not os.path.isfile(path):
            missing.append(d)
            if not args.check:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(fresh)
                written += 1
            continue
        with open(path, encoding="utf-8") as f:
            old = f.read()
        if MARKER not in old:
            skipped += 1  # 手写文件不覆盖
            continue
        old_auto, old_tail = split_marker(old)
        new_auto, _ = split_marker(fresh)
        if old_auto.strip() != new_auto.strip():
            stale.append(d)
            if args.force and not args.check:
                with open(path, "w", encoding="utf-8", newline="\n") as f:
                    f.write(new_auto + old_tail)
                written += 1

    if args.check:
        for d in missing:
            print("[missing] 08_source_code/%s/%s" % (d, STAMP_NAME))
        for d in stale:
            print("[stale]   08_source_code/%s/%s" % (d, STAMP_NAME))
        print("checked %d projects: %d missing, %d stale, %d hand-written skipped"
              % (len(dirs), len(missing), len(stale), skipped))
        return 1 if (missing or stale) else 0

    print("projects=%d written=%d missing=%d stale=%d hand-written=%d"
          % (len(dirs), written, len(missing), len(stale), skipped))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# -*- coding: utf-8 -*-
r"""口径闸门：扫描说明文件，拦截「已退役」的数字写法与未展开的占位符。

背景：本仓库反复出现「同一件事 3–6 套数字」（手写数字 + 统计边界变化）。
`make_stats.py` 保证 README 统计块与 `{{stats:...}}` 永远正确；本脚本负责其余文档。

用法：
    python tools/check_numbers.py            # 报告并 exit 1（有命中）
    python tools/check_numbers.py --list     # 只列出被扫描的文件
    python tools/check_numbers.py --strict   # 除退役数字外，连「与当前值冲突的上下文」一起报

规则：
- 只扫「说明文件」：仓库根 *.md、04_playbook/*.md、datasets/README.md 与
  datasets/*/README.md、site/*.html、tools/build_site.py。
- 首 8 行内出现 `历史快照` 标记的文件整个跳过（历史记录允许保留旧数）。
- 退役数字 = 硬编码清单（口径 §4 早于 stats_history 的旧值）+ stats_history.jsonl
  里每个指标除当前值以外的全部历史值。
- 同时检查 TOKEN_FILES 里未展开的 `{{stats:...}}`。
"""
import argparse
import glob
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
import make_stats  # noqa: E402

HISTORY = os.path.join(REPO, "_meta", "stats_history.jsonl")
STATS = os.path.join(REPO, "_meta", "stats.json")

FILES = []
for pat in ["*.md", "04_playbook/*.md", "datasets/README.md", "datasets/*/README.md",
            "site/*.html", "tools/build_site.py"]:
    FILES.extend(glob.glob(os.path.join(REPO, pat)))
FILES = sorted({os.path.normpath(p) for p in FILES})

HIST_MARK = "历史快照"
UNIT = r"(?:部|张|个|段|条|页|行|组|篇|份|集|门|MB|GB|万)"

# 指标各自的量词：历史值只在该指标自己的量词后算命中。
# 否则「152 页」「153 个单元」「156 条译注」这类页码/局部计数会被 projects.* 的历史值误伤
# （2026-12-01 加：SY02-66 提交时 14 处误报全部来自跨指标量词）。
UNIT_BY_KEY = {
    "projects.": r"部",
    "translation_meta.": r"部",
    "datasets.cards_total": r"张",
    "datasets.sets": r"个",
    "corpus.": r"段",
    "repo.tracked_files": r"个",
    "repo.tracked_bytes": r"(?:MB|GB)",
    "termbase": r"条",
    "sources.rows": r"行",
    "norm.conflicts": r"个",
}


def unit_for(key):
    for pref, u in UNIT_BY_KEY.items():
        if key.startswith(pref) if pref.endswith(".") else key == pref:
            return u
    return UNIT

# 硬编码退役模式：(正则, 指标键或 None, 说明)
# 指标键只用来在报告里显示「现为 X」；不参与匹配。
RETIRED = [
    (r"49[,，]?035", "corpus.paragraphs", "旧语料段数"),
    (r"49[,，]?038", "corpus.paragraphs", "旧语料段数（L0 修正前）"),
    (r"49[,，]?322", "corpus.paragraphs", "旧语料段数"),
    (r"47[,，]?469", "corpus.unique", "旧唯一段数"),
    (r"47[,，]?756", "corpus.unique", "旧唯一段数"),
    (r"42[,，]?153", "corpus.with_math", "旧公式段数"),
    (r"42[,，]?396", "corpus.with_math", "旧公式段数"),
    (r"4[,，]?035[,，]?682", "corpus.zh_chars", "旧汉字数"),
    (r"4[,，]?055[,，]?500", "corpus.zh_chars", "旧汉字数"),
    (r"44[,，]?087", None, "旧干净子集段数（需重跑 make_train_subset.py）"),
    (r"\b10[57]\s*部", "projects.total", "旧工程数"),
    (r"\b9[235]\s*部", "projects.total", "旧工程数"),
    (r"\b12[234]\s*部", "projects.total", "旧工程数"),
    (r"\b119\s*部", "projects.total", "旧工程数"),
    (r"\b10[69]\s*部", "projects.total", "旧工程数"),
    (r"\b110\s*部", "projects.total", "旧工程数"),
    (r"\b9[03]0\s*张", "datasets.cards_total", "旧资料卡数"),
    (r"996\s*[张条]", "datasets.cards_total", "旧资料卡数"),
    (r"1[,，]?095\s*张", "datasets.cards_total", "旧资料卡数"),
    (r"1[,，]?219\s*张", "datasets.cards_total", "旧资料卡数"),
    (r"1[,，]?990\s*张", "datasets.cards_total", "旧资料卡数"),
    (r"\b21\s*个(?:数据)?集", "datasets.sets", "旧数据集数"),
    (r"\b55\s*个(?:数据)?集", "datasets.sets", "旧数据集数"),
    (r"\b550\s*个", "norm.conflicts", "旧冲突数"),
    (r"宏\s*599\s*个", "norm.conflicts", "旧冲突数"),
    (r"\b257\s*个", "norm.conflicts", "旧冲突数"),
    (r"10[,，]?04[36]", "repo.tracked_files", "旧文件数"),
    (r"10[,，]?8[67][01]", "repo.tracked_files", "旧文件数"),
    (r"17[,，]?793", "repo.tracked_files", "旧文件数"),
    (r"572\.7\s*MB", "repo.tracked_bytes", "旧体积"),
    (r"442\.9\s*MB", None, "旧体积（含 Release 资产口径）"),
    (r"398\.6\s*MB", None, "旧体积"),
    (r"11[,，]?404\s*页", None, "无实测来源的页数估算"),
    (r"¥?0\.21\s*/\s*页", None, "分母不可复算的成本"),
    (r"156\s*部(?:译注|工程)", "projects.total", "旧工程数（156 是 with_gongcheng）"),
    (r"143\s*部", "projects.with_tex", "旧带源码工程数"),
    (r"147\s*部", "projects.with_gongcheng", "旧有工程文件数"),
    (r"96\s*个工程", "corpus.packages", "旧语料工程数"),
    (r"157\s*行", "sources.rows", "旧台账行数"),
]

# 未展开的占位符
TOKEN_RE = re.compile(r"\{\{\s*stats:")


def flatten(d, prefix=""):
    out = {}
    for k, v in d.items():
        key = prefix + k
        if isinstance(v, dict):
            out.update(flatten(v, key + "."))
        elif isinstance(v, (int, float)) and not isinstance(v, bool):
            out[key] = v
    return out


def load_stats():
    if os.path.isfile(STATS):
        try:
            return json.load(io.open(STATS, encoding="utf-8"))
        except ValueError:
            pass
    return make_stats.compute()


def history_values():
    """{key: set(历史值)}，去掉所有当前值（当前值可能另有正当用途）。"""
    cur = flatten(load_stats())
    current = set(cur.values())
    vals = {}
    if not os.path.isfile(HISTORY):
        return vals
    for line in io.open(HISTORY, encoding="utf-8", errors="replace"):
        line = line.strip()
        if not line:
            continue
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        for k, v in (rec.get("metrics") or {}).items():
            if not isinstance(v, (int, float)) or isinstance(v, bool):
                continue
            if v in current:
                continue
            vals.setdefault(k, set()).add(v)
    return vals


def fmt_num(v):
    if isinstance(v, float):
        return ("%.1f" % v).rstrip("0").rstrip(".")
    return "%d" % v


UNIT_CHARS = {
    "projects.": {"部"},
    "translation_meta.": {"部"},
    "datasets.cards_total": {"张"},
    "datasets.sets": {"个"},
    "corpus.": {"段"},
    "repo.tracked_files": {"个"},
    "repo.tracked_bytes": {"MB", "GB"},
    "termbase": {"条"},
    "sources.rows": {"行"},
    "norm.conflicts": {"个"},
}
ALL_UNITS = {"部", "张", "个", "段", "条", "页", "行", "组", "篇", "份", "集", "门", "MB", "GB", "万"}


def units_for(key):
    for pref, us in UNIT_CHARS.items():
        if key.startswith(pref) if pref.endswith(".") else key == pref:
            return us
    return ALL_UNITS


# 一次扫描出「数字 + 单位」，再查字典；避免按历史值逐个 re.finditer 造成的
# O(行数 × 历史值数) 爆炸（2026-12-09：stats_history 增长后 pre-commit 卡死 20 分钟）。
NUM_UNIT_RE = re.compile(
    r"(?<![\d,，.])(\d[\d,，]{1,12})\s*(部|张|个|段|条|页|行|组|篇|份|集|门|MB|GB|万)")


def hist_lookup(hist):
    """{(规范数字串, key): None} —— 按数值与指标查表，替代逐值正则。"""
    table = {}
    for key, vs in hist.items():
        for v in vs:
            if abs(v) < 100:
                continue
            table.setdefault((fmt_num(v).replace(",", "").replace("，", ""), key), None)
    return table


def hist_num_map(hist):
    """{规范数字串: {key,...}} —— 一行只查一次字典。"""
    out = {}
    for key, vs in hist.items():
        for v in vs:
            if abs(v) < 100:
                continue
            out.setdefault(fmt_num(v).replace(",", "").replace("，", ""), set()).add(key)
    return out


def is_historical(lines):
    return any(HIST_MARK in ln for ln in lines[:8])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--strict", action="store_true")
    a = ap.parse_args()
    if a.list:
        print("扫描 %d 个文件：" % len(FILES))
        for f in FILES:
            print("  " + os.path.relpath(f, REPO).replace("\\", "/"))
        return 0

    cur = flatten(load_stats())
    hist = history_values()
    num_map = hist_num_map(hist)
    total = 0
    bad_files = 0

    for f in FILES:
        rel = os.path.relpath(f, REPO).replace("\\", "/")
        try:
            lines = io.open(f, encoding="utf-8", errors="replace").read().splitlines()
        except OSError:
            continue
        if is_historical(lines):
            continue
        hits = []
        for i, ln in enumerate(lines, 1):
            if "历史快照" in ln or "退役" in ln or "旧值" in ln:
                continue
            if TOKEN_RE.search(ln):
                hits.append((i, "{{stats:", "未展开的统计占位符", "跑 python make_stats.py --write"))
            for pat, key, why in RETIRED:
                for m in re.finditer(pat, ln):
                    hint = ""
                    if key and key in cur:
                        hint = "现为 %s" % make_stats.fmt_value(cur[key], None)
                    hits.append((i, m.group(0), why, hint))
            # 历史值：一次扫描「数字+单位」，再查表（只在紧跟单位时命中，避免页码/年份误报）
            for m in NUM_UNIT_RE.finditer(ln):
                num = m.group(1).replace(",", "").replace("，", "")
                unit = m.group(2)
                for key in num_map.get(num, ()):
                    if unit in units_for(key):
                        hint = "现为 %s" % make_stats.fmt_value(cur[key], None) if key in cur else ""
                        hits.append((i, m.group(0), "历史值（%s）" % key, hint))
                        break
        if not hits:
            continue
        total += len(hits)
        bad_files += 1
        print("\n%s" % rel)
        seen = set()
        for ln_no, word, why, hint in hits:
            sig = (ln_no, word, why)
            if sig in seen:
                continue
            seen.add(sig)
            print("  %s:%d  [%s]  %s%s" % (rel, ln_no, word, why, ("；" + hint) if hint else ""))

    print("\n扫描 %d 个文件，%d 处口径问题，涉及 %d 个文件；定义见 _meta/口径.md"
          % (len(FILES), total, bad_files))
    if total:
        print("修法：① 全局数字改成 {{stats:键名}}（键名见 _meta/stats.json）并跑 make_stats.py --write；"
              "② 历史文档首 8 行加 `> **历史快照**`；③ 确属局部统计的，写清「本工程/本集」范围。")
        return 1
    print("[OK] 说明文件没有退役数字或未展开占位符")
    return 0


if __name__ == "__main__":
    sys.exit(main())

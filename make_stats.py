# -*- coding: utf-8 -*-
r"""生成全仓统计：README 的统计块 + `_meta/stats.json`（唯一事实源）。

用法：
    python make_stats.py            # 打印统计块（不改文件）
    python make_stats.py --write    # 写回 README.md 的 STATS 块，并写 _meta/stats.json
    python make_stats.py --check    # 校验 README 的统计块是否与实测一致（CI 用，不一致 exit 1）
    python make_stats.py --json     # 只打印 stats.json（管道给别的脚本用）

口径约定：所有数字都从**工作区的 git 索引与语料文件**实测，禁止手写。
其它 Markdown 里的数字若与 stats.json 冲突，由 `tools/check_numbers.py` 拦截。
"""
import argparse
import csv
import datetime
import io
import json
import os
import re
import subprocess
import sys
from collections import Counter, OrderedDict

sys.stdout.reconfigure(encoding="utf-8")
REPO = os.path.dirname(os.path.abspath(__file__))
BEGIN = "<!-- STATS:BEGIN -->"
END = "<!-- STATS:END -->"
STATS_JSON = os.path.join(REPO, "_meta", "stats.json")
HISTORY = os.path.join(REPO, "_meta", "stats_history.jsonl")

# 含 {{stats:KEY}} 占位符的文档：--write 时按 stats.json 就地替换，--check 时校验。
# 说明文档只写占位符，不手抄数字；新增文档时把路径加到这个列表。
TOKEN_FILES = [
    "README.md",
    "00_README.md",
    "DATASHEET.md",
    "COMPLIANCE.md",
    "GL-INDEX.md",
    "llms.txt",
    "datasets/README.md",
    "_meta/口径.md",
    "_meta/REPO_META.md",
    "DATA.md",
    "04_playbook/19_译中检索与冲突上报.md",
    "04_playbook/32_概念数据集与魔搭发布_2026-12.md",
]
TOKEN_RE = re.compile(r"\{\{stats:([A-Za-z0-9_.]+)(?:\|([a-z]+))?\}\}")

# 写入历史台账的标量：只记会让文档过期的数字（口径本身变化时也记）。
HISTORY_KEYS = [
    "projects.total", "projects.with_tex", "projects.tex_files", "projects.figures",
    "projects.with_gongcheng", "projects.with_meta",
    "repo.tracked_files", "repo.tracked_bytes",
    "sources.rows", "pdf.rows", "pdf.pages",
    "corpus.paragraphs", "corpus.unique", "corpus.with_math", "corpus.zh_chars",
    "corpus.packages", "corpus.page_orig",
    "termbase.total", "termbase.by_status.confirmed", "termbase.by_status.candidate",
    "norm.terms", "norm.symbols", "norm.conflicts", "norm.macros",
    "datasets.cards_total", "datasets.sets", "datasets.by_status.dev",
    "datasets.by_status.draft", "datasets.by_status.reviewed", "datasets.by_status.published",
    "datasets.leanstmt.cards", "datasets.leanstmt.certified", "datasets.leanstmt.gap",
    "translation_meta.projects", "playbook.files",
    "trajectories", "session_shards", "session_bytes",
]

THEMES = OrderedDict([
    ("SY01", "镜像对称与同调镜像对称"),
    ("SY02", "几何朗兰兹与电磁对偶"),
    ("SY03", "量子场论与规范理论"),
    ("SY04", "弦论与紧致化"),
    ("SY05", "辛几何·拓扑·纽结·指标定理"),
    ("SY07", "其他几何（热带/范畴/量子力学与几何）"),
    ("SY08", "双有理几何"),
    ("SY22", "全景物理数学 2022（P2022 文献批）"),
    ("SY99", "拓扑学与专题"),
])


def mb(n):
    return "%.1f MB" % (n / 1048576.0)


def git(*args):
    try:
        return subprocess.run(["git", "-C", REPO] + list(args),
                              capture_output=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return b""


# 与 build_manifest.py 的 SKIP 保持一致：这两个文件由清单脚本自身生成，
# 计入「仓库文件」会让体积随上次重建结果浮动（自指）。
STATS_SKIP = {"MANIFEST.json", "_build_summary.json"}


def tracked_files():
    out = git("ls-files", "-z")
    return [
        p
        for p in out.decode("utf-8", "replace").split("\0")
        if p and p not in STATS_SKIP
    ]


def tracked_bytes():
    """按索引里的 blob 计字节，与 `build_manifest.py` 的 total_bytes 同源。

    工作区字节会随 CRLF 转换、未暂存改动而偏离仓库实际内容，故不用 getsize。
    """
    out = git("ls-files", "-s", "-z")
    pairs = []
    for rec in out.split(b"\0"):
        if not rec:
            continue
        meta, _, path = rec.partition(b"\t")
        parts = meta.split()
        if len(parts) < 2:
            continue
        rel = path.decode("utf-8", "replace")
        if rel in STATS_SKIP:
            continue
        pairs.append((parts[1].decode(), rel))
    if not pairs:
        return 0
    query = ("\n".join(h for h, _ in pairs) + "\n").encode()
    try:
        res = subprocess.run(["git", "-C", REPO, "cat-file", "--batch-check"],
                             input=query, capture_output=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return 0
    sizes = {}
    for line in res.stdout.decode("utf-8", "replace").splitlines():
        parts = line.split()
        if len(parts) == 3 and parts[1] == "blob":
            sizes[parts[0]] = int(parts[2])
    return sum(sizes.get(h, 0) for h, _ in pairs)


def count_tree(path):
    n = b = 0
    for dp, dn, fn in os.walk(path):
        if ".git" in dp.split(os.sep):
            continue
        for f in fn:
            try:
                b += os.path.getsize(os.path.join(dp, f))
            except OSError:
                continue
            n += 1
    return n, b


def project_stats(files):
    """按 08_source_code 的工程目录统计：部数、带源码、缺工程文件、空源码。"""
    tset = [p for p in files if p.startswith("08_source_code/") and p.count("/") >= 2]
    projs = sorted({p.split("/")[1] for p in tset})
    per = {d: {"tex": 0, "figures": 0, "gongcheng": 0, "src_files": 0} for d in projs}
    for p in tset:
        parts = p.split("/")
        d = parts[1]
        low = p.lower()
        if low.endswith(".tex"):
            per[d]["tex"] += 1
        elif low.endswith((".png", ".jpg", ".jpeg", ".pdf")) and "figures" in low:
            per[d]["figures"] += 1
        if len(parts) > 2 and parts[2] == "工程文件":
            per[d]["gongcheng"] += 1
        if len(parts) > 2 and parts[2] == "源码":
            per[d]["src_files"] += 1
    tex = sum(v["tex"] for v in per.values())
    figs = sum(v["figures"] for v in per.values())
    with_tex = [d for d, v in per.items() if v["tex"] > 0]
    no_tex = [d for d, v in per.items() if v["tex"] == 0]
    no_gc = [d for d, v in per.items() if v["gongcheng"] == 0]
    empty_src = [d for d, v in per.items() if v["src_files"] == 0
                 and os.path.isdir(os.path.join(REPO, "08_source_code", d, "源码"))]
    themes = OrderedDict()
    for code, name in THEMES.items():
        ds = [d for d in projs if d.startswith(code + "-")]
        themes[code] = {
            "name": name,
            "projects": len(ds),
            "with_tex": len([d for d in ds if per[d]["tex"] > 0]),
        }
    # 投稿信息目录：只看 03_translations_meta/<工程 ID>/ 是否存在。
    # 目录里可能有未入库的工程（如本地草稿），因此分成「有元数据的在库工程」与「无对应工程的目录」。
    meta_root = os.path.join(REPO, "03_translations_meta")
    meta_dirs = []
    if os.path.isdir(meta_root):
        meta_dirs = sorted(d for d in os.listdir(meta_root)
                           if os.path.isdir(os.path.join(meta_root, d)))
    ids = {d.split("_")[0] for d in projs}
    with_meta = sorted(d for d in projs if d.split("_")[0] in set(meta_dirs))
    return {
        "total": len(projs),
        "with_tex": len(with_tex),
        "without_tex": sorted(no_tex),
        "tex_files": tex,
        "figures": figs,
        "with_gongcheng": len(projs) - len(no_gc),
        "without_gongcheng": sorted(no_gc),
        "empty_src": sorted(empty_src),
        "with_meta": len(with_meta),
        "without_meta": sorted(d for d in projs if d.split("_")[0] not in set(meta_dirs)),
        "meta_dirs": len(meta_dirs),
        "meta_extra": sorted(d for d in meta_dirs if d not in ids),
        "by_theme": themes,
    }


def source_stats():
    """底本类型分布，只认 RELEASE_REGISTER.csv（逐部台账）。"""
    p = os.path.join(REPO, "RELEASE_REGISTER.csv")
    if not os.path.isfile(p):
        return {"rows": 0, "by_type": {}}
    with io.open(p, encoding="utf-8-sig") as f:
        head = f.readline().rstrip("\n").split(",")
        i_type = head.index("底本类型")
        c = Counter()
        rows = 0
        for line in f:
            cells = line.rstrip("\n").split(",")
            if len(cells) <= i_type:
                continue
            rows += 1
            c[cells[i_type].strip()] += 1
    return {"rows": rows, "by_type": OrderedDict(c.most_common())}


def pdf_stats():
    """成品 PDF：只数有公网直链（http）的行；页数同样只数这些行。"""
    p = os.path.join(REPO, "03_translations_meta", "_PDF清单.tsv")
    rows = nbytes = pages = 0
    if os.path.isfile(p):
        with io.open(p, encoding="utf-8-sig") as f:
            head = f.readline().rstrip("\n").split("\t")
            i_file = head.index("成品文件")
            i_bytes = head.index("成品字节")
            i_pages = head.index("成品页数")
            i_link = next((i for i, h in enumerate(head) if h.startswith("成品直链")), None)
            for line in f:
                cells = line.rstrip("\n").split("\t")
                if len(cells) <= max(i_file, i_bytes):
                    continue
                ok = i_link is not None and len(cells) > i_link and cells[i_link].strip().startswith("http")
                if cells[i_file].strip() and ok:
                    rows += 1
                    nbytes += int(cells[i_bytes] or 0)
                    pages += int((cells[i_pages] if len(cells) > i_pages else "") or 0)
    return {"rows": rows, "bytes": nbytes, "pages": pages}


def corpus_stats():
    p = os.path.join(REPO, "01_corpus_zh", "zh_paragraphs.jsonl")
    paras = uniq = with_math = near = zhsum = page = 0
    pkgs = set()
    page_pkgs = Counter()
    if os.path.isfile(p):
        seen = set()
        for line in io.open(p, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            paras += 1
            pkgs.add(d.get("pkg"))
            t = d.get("text", "")
            if "$" in t or "\\begin{" in t:
                with_math += 1
            if d.get("near_dup_of"):
                near += 1
            zhsum += int(d.get("zh_chars") or 0)
            if d.get("page_orig"):
                page += 1
                page_pkgs[d.get("pkg")] += 1
            h = d.get("para_id")
            if h not in seen:
                seen.add(h)
                uniq += 1
    return {
        "paragraphs": paras,
        "unique": uniq,
        "with_math": with_math,
        "math_pct": round(100.0 * with_math / max(1, paras)),
        "zh_chars": zhsum,
        "packages": len(pkgs),
        "near_dup": near,
        "page_orig": page,
        "page_orig_pct": round(100.0 * page / max(1, paras), 1),
        "page_orig_top": page_pkgs.most_common(3),
    }


def termbase_stats():
    p = os.path.join(REPO, "01_corpus_zh", "termbase.jsonl")
    st, lang = Counter(), Counter()
    total = 0
    if os.path.isfile(p):
        for line in io.open(p, encoding="utf-8"):
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            total += 1
            st[d.get("status") or "?"] += 1
            lang[d.get("lang") or "?"] += 1
    return {"total": total,
            "by_status": OrderedDict(st.most_common()),
            "by_lang": OrderedDict(lang.most_common())}


def dataset_stats(files=None):
    """资料卡：datasets/<集>/cards 下每个**已入库** JSON 一张卡；对齐语料单独记。

    以 git 索引为准（与站点、repo.tracked_files 同一口径）；工作区里尚未跟踪的卡
    另记 cards_untracked，避免“文档 2,636 / 站点 2,362”的两套数。
    """
    root = os.path.join(REPO, "datasets")
    tracked = set(files) if files is not None else None
    per = Counter()
    status = Counter()
    if tracked is not None:
        paths = [p for p in tracked
                 if p.startswith("datasets/") and "/cards/" in p and p.endswith(".json")]
    else:
        paths = []
        for ds in sorted(os.listdir(root)):
            cdir = os.path.join(root, ds, "cards")
            if not os.path.isdir(cdir):
                continue
            for dp, dn, fn in os.walk(cdir):
                for f in fn:
                    if f.endswith(".json"):
                        paths.append(os.path.relpath(os.path.join(dp, f), REPO).replace("\\", "/"))
    for rel in paths:
        parts = rel.split("/")
        ds = parts[1]
        per[ds] += 1
        try:
            with io.open(os.path.join(REPO, rel), encoding="utf-8") as fh:
                status[json.load(fh).get("status") or "?"] += 1
        except (ValueError, OSError):
            status["unreadable"] += 1
    untracked = 0
    untracked_sets = set()
    if tracked is not None and os.path.isdir(root):
        for ds in sorted(os.listdir(root)):
            cdir = os.path.join(root, ds, "cards")
            if not os.path.isdir(cdir):
                continue
            for dp, dn, fn in os.walk(cdir):
                for f in fn:
                    if not f.endswith(".json"):
                        continue
                    rel = os.path.relpath(os.path.join(dp, f), REPO).replace("\\", "/")
                    if rel not in tracked:
                        untracked += 1
                        untracked_sets.add(ds)
    lean = {"cards": 0, "certified": 0, "gap": 0, "lean_files": 0,
            "sorry": 0, "sorry_decls": 0}
    if tracked is not None:
        lcards = [p for p in tracked if p.startswith("datasets/leanstmt/cards/") and p.endswith(".json")]
        lfiles = [p for p in tracked if p.startswith("datasets/leanstmt/lean/") and p.endswith(".lean")
                  and "ShuyiFormal" in p]
    else:
        lcards, lfiles = [], []
        for dp, dn, fn in os.walk(os.path.join(root, "leanstmt", "cards")):
            lcards += [os.path.relpath(os.path.join(dp, f), REPO).replace("\\", "/")
                       for f in fn if f.endswith(".json")]
        for dp, dn, fn in os.walk(os.path.join(root, "leanstmt", "lean")):
            if "ShuyiFormal" in dp.replace("\\", "/"):
                lfiles += [os.path.relpath(os.path.join(dp, f), REPO).replace("\\", "/")
                           for f in fn if f.endswith(".lean")]
    for rel in lcards:
        lean["cards"] += 1
        with io.open(os.path.join(REPO, rel), encoding="utf-8") as fh:
            vd = json.load(fh).get("verification") or {}
        lean["sorry_decls"] += int(vd.get("sorry_count") or 0)
        v = vd.get("status")
        if v == "certified":
            lean["certified"] += 1
        elif v in ("gap", "sketch"):
            lean["gap"] += 1
    for rel in lfiles:
        lean["lean_files"] += 1
        txt = io.open(os.path.join(REPO, rel), encoding="utf-8").read()
        lean["sorry"] += len(re.findall(r"(?<![\w'])sorry(?![\w'])", txt))
    return {
        "cards_total": sum(per.values()),
        "sets": len(per),
        "cards_untracked": untracked,
        "sets_untracked": len(untracked_sets),
        "by_dataset": OrderedDict(sorted(per.items(), key=lambda kv: (-kv[1], kv[0]))),
        "by_status": OrderedDict(status.most_common()),
        "leanstmt": lean,
    }


def misc_stats():
    tj = os.path.join(REPO, "02_trajectories", "traj_selected.jsonl")
    traj = sum(1 for _ in io.open(tj, encoding="utf-8")) if os.path.isfile(tj) else 0
    att = os.path.join(REPO, "06_sessions_raw", "_attachments.json")
    shards = 0
    sbytes = 0
    if os.path.isfile(att):
        am = json.load(io.open(att, encoding="utf-8"))
        shards = sum(len(p.get("parts", [])) for p in am.get("packages", []))
        sbytes = int(am.get("total_bytes") or 0)
    return {"trajectories": traj,
            "session_shards": shards,
            "session_bytes": sbytes}


def norm_stats():
    """数语规范表：按数据行计（不含表头），与 01_corpus_zh/数语规范/ 的 TSV 一致。"""
    root = os.path.join(REPO, "01_corpus_zh", "数语规范")
    out = OrderedDict((k, 0) for k in ("terms", "symbols", "conflicts", "macros"))
    names = {"terms": "TERMS.tsv", "symbols": "SYMBOLS.tsv",
             "conflicts": "CONFLICTS.tsv", "macros": "MACROS.tsv"}
    for key, name in names.items():
        p = os.path.join(root, name)
        if os.path.isfile(p):
            with io.open(p, encoding="utf-8-sig") as f:
                out[key] = max(0, sum(1 for _ in f) - 1)

    def tsv_counts(name, col):
        p = os.path.join(root, name)
        c = Counter()
        if os.path.isfile(p):
            with io.open(p, encoding="utf-8-sig", newline="") as f:
                for row in csv.DictReader(f, delimiter="\t"):
                    c[(row.get(col) or "").strip()] += 1
        return OrderedDict(c.most_common())

    out["by_level"] = tsv_counts("TERMS.tsv", "等级")
    # 冲突类型是中文，转成 ASCII 键便于文档占位符引用。
    cmap = {"等级不一致": "level_mismatch", "一中多外": "one_zh_many_foreign",
            "一外多中": "one_foreign_many_zh", "空格/连字符不一致": "space_hyphen",
            "命名不合规": "naming"}
    out["conflict_types"] = OrderedDict(
        (cmap.get(k, k), v) for k, v in tsv_counts("CONFLICTS.tsv", "类型").items())
    return out


def playbook_stats():
    root = os.path.join(REPO, "04_playbook")
    if not os.path.isdir(root):
        return {"files": 0}
    return {"files": len([f for f in os.listdir(root) if f.endswith(".md")])}


def compute():
    files = tracked_files()
    if files:
        n = len(files)
        b = tracked_bytes()
        if not b:  # 极老 git / cat-file 不可用时退回工作区
            for rel in files:
                try:
                    b += os.path.getsize(os.path.join(REPO, rel))
                except OSError:
                    continue
    else:  # 没有 git 时退回工作区
        n, b = count_tree(REPO)
    stats = OrderedDict()
    stats["generated_at"] = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    stats["repo"] = {"tracked_files": n, "tracked_bytes": b}
    stats["projects"] = project_stats(files)
    stats["sources"] = source_stats()
    stats["pdf"] = pdf_stats()
    stats["corpus"] = corpus_stats()
    stats["termbase"] = termbase_stats()
    stats["norm"] = norm_stats()
    stats["datasets"] = dataset_stats(files)
    stats["translation_meta"] = {
        "projects": stats["projects"]["with_meta"],
        "dirs": stats["projects"]["meta_dirs"],
        "extra": stats["projects"]["meta_extra"],
    }
    stats["playbook"] = playbook_stats()
    stats.update(misc_stats())
    return stats


def render_block(s):
    p = s["projects"]
    c = s["corpus"]
    return "\n".join([
        BEGIN,
        "",
        "| 指标 | 数值 |",
        "|---|---|",
        "| 译注工程 | **%d** 部（其中 **%d** 部带完整 LaTeX 源码） |" % (p["total"], p["with_tex"]),
        "| 仓库文件（git 跟踪） | %s 个 / **%s** |" % ("{:,}".format(s["repo"]["tracked_files"]), mb(s["repo"]["tracked_bytes"])),
        "| LaTeX 源文件 / 插图 | %s 个 `.tex` / %s 张图 |" % ("{:,}".format(p["tex_files"]), "{:,}".format(p["figures"])),
        "| 成品 PDF（预印本类） | %s 部 / **%s**（Release 附件） |" % ("{:,}".format(s["pdf"]["rows"]), mb(s["pdf"]["bytes"])),
        "| 中文段落语料 | **%s** 段（唯一 %s），其中 **%s** 段含公式（%d%%）；汉字 %s 字 |"
        % ("{:,}".format(c["paragraphs"]), "{:,}".format(c["unique"]), "{:,}".format(c["with_math"]),
           c["math_pct"], format(c["zh_chars"], ",")),
        "| 语料覆盖 | **%d** 个工程有段落入库 |" % c["packages"],
        "| 近重复标注 | %s 段（保留，标 `near_dup_of`） |" % "{:,}".format(c["near_dup"]),
        "| 原书页码锚点 | %s 段（`page_orig`） |" % "{:,}".format(c["page_orig"]),
        "| 术语基 | %s 条 |" % "{:,}".format(s["termbase"]["total"]),
        "| 资料卡 | %s 张（%d 个数据集） |" % ("{:,}".format(s["datasets"]["cards_total"]), len(s["datasets"]["by_dataset"])),
        "| 形式化陈述对齐 | %d 条（%d certified + %d gap；%d 个 `.lean`，%d 处 `sorry` / %d 条声明） |"
        % (s["datasets"]["leanstmt"]["cards"], s["datasets"]["leanstmt"]["certified"],
           s["datasets"]["leanstmt"]["gap"], s["datasets"]["leanstmt"]["lean_files"],
           s["datasets"]["leanstmt"]["sorry"], s["datasets"]["leanstmt"]["sorry_decls"]),
        "| 精选轨迹 | %s 条 |" % "{:,}".format(s["trajectories"]),
        "| 原始会话分片 | %d 片 / **%s**（Release 附件） |" % (s["session_shards"], mb(s["session_bytes"])),
        "",
        "> 口径：本表由 `python make_stats.py` 从仓库文件与语料实测生成，同一份数据写入 "
        "[`_meta/stats.json`](_meta/stats.json)（机器可读，供其它文档与站点取数），是唯一事实源；"
        "请勿手写或从他处抄数。定义见 [`_meta/口径.md`](_meta/口径.md)。",
        END,
    ])


def stat_value(s, key):
    cur = s
    for part in key.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        elif isinstance(cur, list):
            cur = cur[int(part)]
        else:
            raise KeyError(key)
    return cur


def fmt_value(v, filt):
    if filt == "len":
        v, filt = len(v), None
    if filt == "mb":
        return "%.1f MB" % (float(v) / 1048576.0)
    if filt == "pct":
        x = float(v)
        return ("%d" % x if x == int(x) else "%.1f" % x) + "%"
    if isinstance(v, bool):
        return "是" if v else "否"
    if isinstance(v, float):
        return "%d" % v if v == int(v) else "%.1f" % v
    if isinstance(v, int):
        return "{:,}".format(v)
    return str(v)


# 可维护的数字区间：<!--stats:KEY-->当前值<!--/stats-->。
# 占位符只在渲染时展开；区间标记留在源文件里，下一次 --write 还能找到它。
SPAN_RE = re.compile(
    r"(<!--\s*stats:([A-Za-z0-9_.]+)(?:\|([a-z]+))?\s*-->)(.*?)(<!--\s*/stats\s*-->)",
    re.S)


def apply_tokens(text, s):
    """展开 {{stats:KEY}}，并刷新 <!--stats:KEY-->值<!--/stats--> 区间。"""
    missing = []

    def value(key, filt):
        try:
            return fmt_value(stat_value(s, key), filt)
        except (KeyError, IndexError, TypeError, ValueError):
            missing.append(key)
            return None

    def repl_span(m):
        v = value(m.group(2), m.group(3))
        return m.group(0) if v is None else m.group(1) + v + m.group(5)

    def repl(m):
        v = value(m.group(1), m.group(2))
        return m.group(0) if v is None else v

    out = SPAN_RE.sub(repl_span, text)
    out = TOKEN_RE.sub(repl, out)
    if missing:
        raise SystemExit("未知统计键或过滤器：%s（可用键见 _meta/stats.json）"
                         % ", ".join(sorted(set(missing))))
    return out


def history_metrics(s):
    return OrderedDict((k, stat_value(s, k)) for k in HISTORY_KEYS)


def append_history(s):
    """把本次标量追加到 _meta/stats_history.jsonl；与上一条相同则跳过。"""
    m = history_metrics(s)
    last = None
    if os.path.isfile(HISTORY):
        with io.open(HISTORY, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    last = line
        if last:
            try:
                if json.loads(last).get("metrics") == m:
                    return False
            except ValueError:
                pass
    os.makedirs(os.path.dirname(HISTORY), exist_ok=True)
    rec = OrderedDict([("at", s["generated_at"]), ("metrics", m)])
    with io.open(HISTORY, "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="写回 README 并写 _meta/stats.json")
    ap.add_argument("--check", action="store_true", help="校验 README 统计块是否与实测一致")
    ap.add_argument("--json", action="store_true", help="只打印 stats.json")
    a = ap.parse_args()

    s = compute()
    block = render_block(s)
    if a.json:
        print(json.dumps(s, ensure_ascii=False, indent=2))
        return
    print(block)

    if a.write:
        os.makedirs(os.path.dirname(STATS_JSON), exist_ok=True)
        with io.open(STATS_JSON, "w", encoding="utf-8", newline="\n") as f:
            f.write(json.dumps(s, ensure_ascii=False, indent=2) + "\n")
        p = os.path.join(REPO, "README.md")
        src = io.open(p, encoding="utf-8").read()
        src2 = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda m: block, src, flags=re.S)
        with io.open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(src2)
        changed = []
        for rel in TOKEN_FILES:
            fp = os.path.join(REPO, rel)
            if not os.path.isfile(fp):
                continue
            old = io.open(fp, encoding="utf-8").read()
            new = apply_tokens(old, s)
            if new != old:
                with io.open(fp, "w", encoding="utf-8", newline="\n") as f:
                    f.write(new)
                changed.append(rel)
        added = append_history(s)
        print("\n[written] README.md STATS 块 + _meta/stats.json")
        if changed:
            print("[tokens] 更新 %d 个文件：%s" % (len(changed), "、".join(changed)))
        else:
            print("[tokens] 占位符已是最新")
        print("[history] %s" % ("已追加一条" if added else "无变化，未追加"))
        inv = subprocess.run(
            [sys.executable, os.path.join(REPO, "tools", "inventory.py"), "--write"],
            cwd=REPO, capture_output=True, text=True, encoding="utf-8")
        sys.stdout.write(inv.stdout)
        sys.stdout.write(inv.stderr)

    if a.check:
        p = os.path.join(REPO, "README.md")
        src = io.open(p, encoding="utf-8").read()
        m = re.search(re.escape(BEGIN) + r"(.*?)" + re.escape(END), src, flags=re.S)
        cur = (BEGIN + m.group(1) + END) if m else None
        if cur is None:
            print("[FAIL] README.md 缺少 STATS 块")
            sys.exit(1)
        norm = lambda t: [ln.rstrip() for ln in t.strip().splitlines()]
        if norm(cur) != norm(block):
            print("[FAIL] README.md 的统计块与实测不一致，请跑 python make_stats.py --write")
            sys.exit(1)
        stale = []
        for rel in TOKEN_FILES:
            fp = os.path.join(REPO, rel)
            if not os.path.isfile(fp):
                continue
            old = io.open(fp, encoding="utf-8").read()
            new = apply_tokens(old, s)
            if new != old:
                stale.append(rel)
        if stale:
            print("[FAIL] 以下文件的 {{stats:...}} 占位符与实测不一致，请跑 python make_stats.py --write：")
            for rel in stale:
                print("  " + rel)
            sys.exit(1)
        inv = subprocess.run(
            [sys.executable, os.path.join(REPO, "tools", "inventory.py"), "--check"],
            cwd=REPO, capture_output=True, text=True, encoding="utf-8")
        sys.stdout.write(inv.stdout)
        sys.stdout.write(inv.stderr)
        if inv.returncode != 0:
            sys.exit(1)
        print("[OK] README.md 统计块、%d 个占位符文件、资产清点均与实测一致" % len(TOKEN_FILES))


if __name__ == "__main__":
    main()

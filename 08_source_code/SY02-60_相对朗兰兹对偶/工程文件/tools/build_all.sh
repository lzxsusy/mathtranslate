#!/usr/bin/env bash
# 全量构建：xelatex → bibtex → xelatex → makeindex → xelatex
# 用法：bash 工程文件/tools/build_all.sh [--quick]
set -u
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
SRC="$ROOT/源码"
OUT="$ROOT/成品"
NAME="相对朗兰兹对偶_中译注本"
mkdir -p "$OUT"
cd "$SRC" || exit 1

QUICK=0
[ "${1:-}" = "--quick" ] && QUICK=1

run() { echo ">>> $*"; timeout 900 "$@" >/dev/null 2>&1; echo "    exit=$?"; }

echo "== pass 1"
timeout 900 xelatex -interaction=nonstopmode main.tex >pass1.log 2>&1; echo "   exit=$?"
if grep -q "^!" pass1.log; then echo "!! pass1 errors:"; grep -n -A3 "^!" pass1.log | head -40; fi

if [ "$QUICK" -eq 0 ]; then
  echo "== bibtex"
  timeout 300 bibtex main >bibtex.log 2>&1; echo "   exit=$?"
  grep -i "error\|warning" bibtex.log | head -10

  echo "== makeindex"
  timeout 120 makeindex main.idx >/dev/null 2>&1; echo "   exit=$?"

  echo "== pass 2"
  timeout 900 xelatex -interaction=nonstopmode main.tex >pass2.log 2>&1; echo "   exit=$?"

  echo "== pass 3"
  timeout 900 xelatex -interaction=nonstopmode main.tex >pass3.log 2>&1; echo "   exit=$?"
fi

echo "== stats"
python - <<'PY'
import re, pathlib
log = pathlib.Path("main.log").read_text(encoding="utf-8", errors="replace")
print("pages:", re.findall(r"Output written on main\.pdf \((\d+) pages", log)[-1:] or "?")
print("errors:", len(re.findall(r"^!", log, re.M)))
print("missing chars:", len(re.findall(r"Missing character", log)))
print("overfull:", len(re.findall(r"Overfull \\hbox", log)))
print("undefined refs:", len(re.findall(r"Reference .* undefined", log)))
print("undefined cites:", len(re.findall(r"Citation .* undefined", log)))
PY

if grep -q "Output written" main.log; then
  cp -f main.pdf "$OUT/$NAME.pdf"
  echo "== copied -> $OUT/$NAME.pdf"
  ls -la "$OUT/$NAME.pdf"
fi

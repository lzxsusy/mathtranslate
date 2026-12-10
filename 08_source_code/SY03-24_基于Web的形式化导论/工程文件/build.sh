#!/usr/bin/env bash
# 装配并编译 GMW1 译文。用法（在工程目录或任意处）：
#   bash 工程文件/build.sh          # 编译现有 main.tex，报告页数/error/overfull
#   bash 工程文件/build.sh -v       # 同时打印 error 行
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$ROOT/源码"
cd "$SRC" || exit 1

for i in 1 2 3; do
  xelatex -interaction=nonstopmode -halt-on-error main.tex > /tmp/gmw1_build.log 2>&1
  rc=$?
done

if [ ! -f main.pdf ]; then
  echo "BUILD FAILED (rc=$rc) — 最后 30 行日志："
  tail -30 /tmp/gmw1_build.log
  exit 1
fi

echo "== error =="
grep -n "^!" main.log | head -20 || echo "  (无)"
echo "== overfull > 3pt =="
grep -o "Overfull \\\\hbox ([0-9.]*pt" main.log | sed 's/Overfull \\hbox (//' | sort -t. -k1 -n | awk -F'pt' '$1+0 > 3' | head -10 || echo "  (无)"
echo "== undefined ref/cite =="
grep -c "undefined" main.log || true
echo "== pages =="
grep -o "Output written on main.pdf ([0-9]* pages" main.log | tail -1
[ "${1:-}" = "-v" ] && grep -n -A2 "^!" main.log | head -40
exit 0

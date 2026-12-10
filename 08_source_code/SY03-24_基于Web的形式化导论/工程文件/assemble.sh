#!/usr/bin/env bash
# 全书装配：复制 源码/ → work/build_full，xelatex×3，产出 PDF/GMW1_中文译稿.pdf + reports/build_log.txt
set -u
cd "$(dirname "$0")/.." || exit 1
ROOT=$(pwd)
OUT="$ROOT/工程文件/work/build_full"
rm -rf "$OUT"; mkdir -p "$OUT"
cp -r 源码/. "$OUT"/
cd "$OUT" || exit 1
ok=0
for i in 1 2 3; do
  xelatex -interaction=nonstopmode -halt-on-error main.tex >/dev/null 2>&1
  [ -f main.pdf ] && ok=$(python -c "import fitz;print(len(fitz.open('main.pdf')))" 2>/dev/null || echo 0)
done
mkdir -p "$ROOT/PDF" "$ROOT/工程文件/reports"
[ -f main.pdf ] && cp main.pdf "$ROOT/PDF/GMW1_中文译稿.pdf"
LOG="$ROOT/工程文件/reports/build_log.txt"
{
  echo "== assemble: pages=$ok =="
  grep -n "^!" main.log | head -40
  grep -n "Overfull \\\\hbox" main.log | head -50
  grep -nE "Undefined control sequence|LaTeX Warning: Reference|Citation .* undefined|multiply defined" main.log | head -40
} > "$LOG"
echo "== assemble done: pages=$ok log=$LOG =="

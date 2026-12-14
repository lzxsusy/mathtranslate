#!/usr/bin/env bash
# 三遍 xelatex + 自检 + 归档成品
set -eu
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT/源码"
for i in 1 2 3; do
  echo "== xelatex pass $i"
  xelatex -interaction=nonstopmode main.tex > /dev/null 2>&1 || true
done
cd "$ROOT"
python tools/verify_all.py
cp 源码/main.pdf "成品/SY02-211_Feng为Fargues猜想做准备_中译注本.pdf"
echo "成品: 成品/SY02-211_Feng为Fargues猜想做准备_中译注本.pdf"

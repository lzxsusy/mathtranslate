#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
dsh-kb v1.1 安装脚本（本地安装到 DSH 桌面 profile）

做的事只有三件：
  1. 备份 ~/.dsh/profiles/desktop/node_modules/dsh-kb → dsh-kb.bak-<YYYYMMDD-HHMMSS>
  2. 把本目录的 lib/ package.json cordis.patch.yml README.md LICENSE assets/
     data/{kb,cards,zh,src} 复制进去（先复制到 stage，再整体换名，失败可回滚）
  3. 打印“重启 DSH 生效”

不会改 profile 里的任何其他文件，不会安装依赖，不会联网。
默认不自动执行——由 lead 在验收通过后手动运行：

    python install.py
    python install.py --dry-run          # 只看会复制什么
    python install.py --target D:/tmp/x  # 装到别处（测试用）

注意：DSH 正在运行时，Windows 可能锁住 node_modules/dsh-kb，换名会失败。
先退出 DSH 桌面端，或在确认可写时再跑。
"""
from __future__ import annotations

import argparse
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_TARGET = Path.home() / ".dsh" / "profiles" / "desktop" / "node_modules" / "dsh-kb"

FILES = ["package.json", "cordis.patch.yml", "README.md", "LICENSE"]
DIRS = ["lib", "assets", "data/kb", "data/cards", "data/zh", "data/src"]
REQUIRED = ["package.json", "lib", "data/cards"]


def human(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.1f} {unit}" if unit != "B" else f"{n} B"
        n /= 1024
    return f"{n:.1f} GB"


def dir_size(path: Path) -> int:
    total = 0
    for p in path.rglob("*"):
        try:
            if p.is_file():
                total += p.stat().st_size
        except OSError:
            pass
    return total


def check_source(allow_missing_kb: bool) -> None:
    for rel in REQUIRED:
        if not (HERE / rel).exists():
            sys.exit(f"[错误] 源目录缺 {rel}，这不是一个完整的 dsh-kb 包：{HERE}")
    for rel in DIRS:
        src = HERE / rel
        if src.exists():
            continue
        if rel == "data/kb" and not allow_missing_kb:
            sys.exit(
                "[错误] 缺 data/kb（知识单元层）。\n"
                "       先把 A 的 out/kb 复制到 data/kb：\n"
                "         robocopy out\\kb data\\kb /E   （或 node fs.cpSync）\n"
                "       只装旧工具可以加 --allow-missing-kb，但 v1.0+ 的定位工具将不可用。"
            )
        print(f"[警告] 源目录缺 {rel}，跳过")


def copy_tree(src: Path, dst: Path) -> None:
    dst.mkdir(parents=True, exist_ok=True)
    shutil.copytree(src, dst, dirs_exist_ok=True, symlinks=True)


def build_stage(stage: Path) -> None:
    stage.mkdir(parents=True)
    for rel in FILES:
        src = HERE / rel
        if src.exists():
            shutil.copy2(src, stage / rel)
    for rel in DIRS:
        src = HERE / rel
        if src.exists():
            copy_tree(src, stage / rel)


def main() -> int:
    ap = argparse.ArgumentParser(description="把 dsh-kb v1.1 装进 DSH 桌面 profile")
    ap.add_argument("--target", default=str(DEFAULT_TARGET), help=f"安装目标（默认 {DEFAULT_TARGET}）")
    ap.add_argument("--dry-run", action="store_true", help="只检查并打印，不写任何文件")
    ap.add_argument("--allow-missing-kb", action="store_true", help="允许缺 data/kb（新工具将不可用）")
    args = ap.parse_args()

    target = Path(args.target).expanduser().resolve()
    parent = target.parent
    ts = time.strftime("%Y%m%d-%H%M%S")
    backup = parent / f"dsh-kb.bak-{ts}"
    stage = parent / f".dsh-kb.stage-{ts}"

    print(f"源：{HERE}")
    print(f"目标：{target}")
    check_source(args.allow_missing_kb)

    total = 0
    plan = []
    for rel in FILES + DIRS:
        src = HERE / rel
        if not src.exists():
            continue
        size = dir_size(src) if src.is_dir() else src.stat().st_size
        total += size
        plan.append((rel, size))
    print(f"将复制 {len(plan)} 项，约 {human(total)}：")
    for rel, size in plan:
        print(f"  - {rel:<16} {human(size)}")

    if args.dry_run:
        print("\n[dry-run] 没有写入任何文件。")
        return 0

    if target.exists():
        if not (target / "package.json").exists() or '"dsh-kb"' not in (target / "package.json").read_text(
            encoding="utf-8", errors="replace"
        ):
            sys.exit(f"[错误] 目标已存在但不是 dsh-kb，拒绝覆盖：{target}")
        if backup.exists():
            sys.exit(f"[错误] 备份路径已存在，换个时间再跑：{backup}")
        print(f"\n备份：{backup}")
        shutil.copytree(target, backup, symlinks=True)

    print(f"暂存：{stage}")
    if stage.exists():
        shutil.rmtree(stage)
    build_stage(stage)

    if target.exists():
        target.rename(parent / f".dsh-kb.old-{ts}")
        old = parent / f".dsh-kb.old-{ts}"
        try:
            stage.rename(target)
        except Exception:
            old.rename(target)
            shutil.rmtree(stage, ignore_errors=True)
            raise
        shutil.rmtree(old, ignore_errors=True)
    else:
        stage.rename(target)

    print(f"\n[完成] 已安装到 {target}")
    if backup.exists():
        print(f"        旧版备份在 {backup}（确认没问题后可手动删除）")
    print("\n重启 DSH 生效：完全退出桌面端再打开（或在命令面板执行 Reload）。")
    return 0


if __name__ == "__main__":
    sys.exit(main())

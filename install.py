#!/usr/bin/env python3
"""One-step installer: copy the pixel-office skill into the AI tools found on this machine.

Usage: install.py [--dry-run] [--no-demo] [--dir SKILLS_DIR]
Only writes inside <skills dir>/pixel-office/ and ~/pixel-office/demo.html.
"""
import argparse
import os
import shutil
import subprocess
import sys
import webbrowser
from pathlib import Path

NAME = "pixel-office"
SRC = Path(__file__).resolve().parent / NAME


def targets(home):
    """Map each skills directory to the installed tools that read it."""
    found = {}

    def add(folder, tool):
        found.setdefault(folder, []).append(tool)

    if (home / ".claude").is_dir():
        add(home / ".claude" / "skills", "Claude Code")
    # Codex, Cursor and Grok Build all read the shared ~/.agents/skills.
    for marker, tool in ((".codex", "Codex"), (".cursor", "Cursor"), (".grok", "Grok Build"), (".agents", "其他 / other")):
        if (home / marker).is_dir() and not (marker == ".agents" and home / ".agents" / "skills" in found):
            add(home / ".agents" / "skills", tool)
    if (home / ".workbuddy").is_dir():
        add(home / ".workbuddy" / "skills", "WorkBuddy")
    appdata = os.environ.get("APPDATA")
    if appdata and (Path(appdata) / "WorkBuddy").is_dir():
        add(Path(appdata) / "WorkBuddy" / "skills", "WorkBuddy")
    if not found:
        add(home / ".agents" / "skills", "通用目录 / generic")
    return found


def is_ours(folder):
    try:
        return f"\nname: {NAME}\n" in (folder / "SKILL.md").read_text(encoding="utf-8")
    except (OSError, UnicodeError):
        return False


def install(skills_dir, dry_run):
    """Copy the skill; never overwrite a folder or link that is not this skill."""
    dest = skills_dir / NAME
    if dest.is_symlink() or (dest.exists() and not is_ours(dest)):
        print(f"  跳过 / skipped: {dest} 已存在且不是本 skill / exists and is not this skill")
        return False
    verb = "更新 / update" if dest.exists() else "安装 / install"
    if not dry_run:
        shutil.copytree(SRC, dest, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
    print(f"  {verb}: {dest}")
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dry-run", action="store_true", help="only show what would happen")
    ap.add_argument("--no-demo", action="store_true", help="do not build and open the demo page")
    ap.add_argument("--dir", help="install into this skills directory instead of auto-detecting")
    args = ap.parse_args()
    if not (SRC / "SKILL.md").is_file():
        sys.exit(f"找不到 {SRC}，请在仓库根目录运行 / run this from the downloaded repository")

    home = Path.home()
    found = {Path(args.dir).expanduser(): ["指定目录 / custom"]} if args.dir else targets(home)
    done = 0
    for folder, tools in found.items():
        print(f"{'、'.join(tools)}:")
        done += install(folder, args.dry_run)
    if args.dry_run:
        return
    if not done:
        sys.exit("没有安装任何内容 / nothing was installed")

    if not args.no_demo:
        demo = home / NAME / "demo.html"
        subprocess.run([sys.executable, str(SRC / "scripts" / "build.py"),
                        str(SRC / "assets" / "data.example.json"), "-o", str(demo)], check=True)
        webbrowser.open(demo.as_uri())
    print("\n装好了。重启你的 AI 工具（或新开会话），说：帮我做个小办公室看板")
    print('Done. Restart your AI tool and say: "make me a pixel office dashboard"')


if __name__ == "__main__":
    main()

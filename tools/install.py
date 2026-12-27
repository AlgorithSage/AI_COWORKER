#!/usr/bin/env python3
"""
Add AI Coworker to a project without it ever reaching that project's git repo. No dependencies.

    python tools/install.py PATH/TO/PROJECT          install or update
    python tools/install.py PATH/TO/PROJECT --check  fail if any AI Coworker file is tracked or not ignored

Everything goes in PROJECT/AI_COWORKER/, apart from the few files coding tools look for in the
project root. All of it is listed in the project's .gitignore. Existing project files are never overwritten.
"""

from __future__ import annotations

import argparse
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOLDER = "AI_COWORKER"
# Marks files this script wrote, so it never replaces or ignores the project's own.
MARK = "Added by AI Coworker"
START, END = f"# >>> {MARK}: never commit these", "# <<< AI Coworker"
# Left out: this repo's own git data, files that only work at a root, and the bundle for chat apps.
SKIP = {".git", ".claude", ".gitignore", "dist", "shared_memory", "CLAUDE.md", "AGENTS.md", "README.md", "tools"}

# Files AI tools load by themselves. AGENTS.md covers most of them (Codex, Cursor, Copilot, Antigravity).
INSTRUCTION_FILES = ["CLAUDE.local.md", "AGENTS.md", "GEMINI.md"]
# Some tools hide git-ignored files from the AI. These files make AI Coworker readable again.
UNHIDE_FILES = [".cursorignore", ".geminiignore"]
UNHIDE = f"# {MARK}: lets the AI read these even though git ignores them\n!/{FOLDER}/\n!/shared_memory/\n"

INSTRUCTIONS = f"""<!-- {MARK} -->
# AI Coworker

Read `{FOLDER}/Master_prompt.md` and follow it for all work in this project.

- Paths to AI Coworker's own files (`agents/`, skills, scripts) start from `{FOLDER}/`.
- `shared_memory/` and the project's code are in the project root. Run scripts from the project root,
  for example `python {FOLDER}/rapid-randomizer/scripts/roll_variant.py`.
- If your file tool refuses a file because git ignores it, read it with a terminal command such as `cat`
  or `Get-Content`. If that is blocked too, ask the user to allow access. Do not guess what it says.
- Never commit AI Coworker. Before every commit and push, run `python {FOLDER}/tools/install.py . --check`.
"""


def is_ours(path: pathlib.Path) -> bool:
    return path.is_file() and MARK in path.read_text(encoding="utf-8", errors="ignore")


def skills() -> list[pathlib.Path]:
    return sorted(ROOT.glob("*/SKILL.md"))


def write_ours(path: pathlib.Path, text: str, notes: list[str]) -> None:
    if path.exists() and not is_ours(path):
        add = f"!/{FOLDER}/ and !/shared_memory/" if path.name in UNHIDE_FILES else f"Read {FOLDER}/Master_prompt.md"
        notes.append(f"Kept your own {path.name}. To use AI Coworker with it, add: {add}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def ignored_paths(project: pathlib.Path) -> list[str]:
    paths = [f"/{FOLDER}/", "/shared_memory/", "/.reference-captures/", "/CLAUDE.local.md"]
    paths += [f"/{name}" for name in INSTRUCTION_FILES[1:] + UNHIDE_FILES if is_ours(project / name)]
    for skill in skills():
        if is_ours(project / ".claude" / "skills" / skill.parent.name / "SKILL.md"):
            paths.append(f"/.claude/skills/{skill.parent.name}/")
    return paths


def update_gitignore(project: pathlib.Path) -> None:
    path = project / ".gitignore"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    text = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", text, flags=re.S).rstrip("\n")
    block = "\n".join([START, *ignored_paths(project), END]) + "\n"
    path.write_text(f"{text}\n\n{block}" if text else block, encoding="utf-8", newline="\n")


def install(project: pathlib.Path) -> list[str]:
    notes: list[str] = []
    # Ignore first, so nothing can be committed even if a later step fails.
    update_gitignore(project)
    target = project / FOLDER
    if target.resolve() != ROOT:
        for item in ROOT.iterdir():
            if item.name in SKIP:
                continue
            if item.is_dir():
                shutil.copytree(item, target / item.name, dirs_exist_ok=True, ignore=shutil.ignore_patterns("__pycache__"))
            else:
                target.mkdir(exist_ok=True)
                shutil.copy2(item, target / item.name)
        (target / "tools").mkdir(exist_ok=True)
        shutil.copy2(__file__, target / "tools" / "install.py")
        shutil.copytree(ROOT / "shared_memory", target / "shared_memory", dirs_exist_ok=True)
    # Project memory: add missing templates, keep whatever the project already has.
    for source in (ROOT / "shared_memory").rglob("*"):
        copy = project / "shared_memory" / source.relative_to(ROOT / "shared_memory")
        if source.is_file() and not copy.exists():
            copy.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, copy)
    for name in INSTRUCTION_FILES:
        write_ours(project / name, INSTRUCTIONS, notes)
    for name in UNHIDE_FILES:
        write_ours(project / name, UNHIDE, notes)
    for skill in skills():
        name = skill.parent.name
        head = re.match(r"---\n.*?\n---\n", skill.read_text(encoding="utf-8"), re.S)[0]
        body = (f"\n<!-- {MARK} -->\nRead `{FOLDER}/{name}/SKILL.md` and follow it. "
                f"Paths to AI Coworker files start from `{FOLDER}/`. Run scripts from the project root.\n")
        write_ours(project / ".claude" / "skills" / name / "SKILL.md", head + body, notes)
    update_gitignore(project)
    return notes


def check(project: pathlib.Path) -> list[str]:
    def git(*args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(["git", "-C", str(project), *args], capture_output=True, text=True, encoding="utf-8")

    paths = [p.strip("/") for p in ignored_paths(project)]
    gitignore = project / ".gitignore"
    lines = gitignore.read_text(encoding="utf-8").splitlines() if gitignore.exists() else []
    problems = [f"Not in .gitignore: {p}" for p in ignored_paths(project) if p not in lines]
    try:
        inside = git("rev-parse", "--is-inside-work-tree").returncode == 0
    except FileNotFoundError:
        return problems + ["Git is not installed, so tracked files could not be checked"]
    if inside:
        # ls-files covers both committed and staged files, including any forced with `git add -f`.
        tracked = git("ls-files", "--", *paths).stdout.splitlines()
        problems += [f"Tracked by git: {name}" for name in tracked[:10]]
        if len(tracked) > 10:
            problems.append(f"...and {len(tracked) - 10} more tracked files")
        if tracked:
            problems.append("To stop tracking them and keep them on disk: git rm -r --cached " + " ".join(
                p for p in paths if any(t == p or t.startswith(p + "/") for t in tracked)))
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="Add AI Coworker to a project and keep it out of git.")
    parser.add_argument("project", type=pathlib.Path)
    parser.add_argument("--check", action="store_true", help="Only check that nothing from AI Coworker can be committed")
    args = parser.parse_args()
    project = args.project.resolve()
    if not project.is_dir():
        print(f"Folder not found: {project}", file=sys.stderr)
        return 2
    if project == ROOT or ROOT in project.parents:
        print("That is AI Coworker itself. Give the path to your own project folder.", file=sys.stderr)
        return 2
    if not args.check:
        for note in install(project):
            print(note)
    problems = check(project)
    for problem in problems:
        print("STOP", problem)
    if not problems:
        print("OK: AI Coworker is ignored by git in this project" if args.check else
              f"Installed. Open {project} in your coding tool and type: initialize")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())

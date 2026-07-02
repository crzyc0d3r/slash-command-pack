"""Install, list, and validate slash-command files.

Slash commands are Markdown prompts. Dropped into a project's
``.claude/commands/`` directory (or ``~/.claude/commands`` for
user-scope), each file becomes a ``/name`` command whose body is sent
verbatim every time — the point is eliminating prompt drift.

Usage:
    python install.py --list
    python install.py --validate
    python install.py --target /path/to/your/repo         # project scope
    python install.py --user                              # user scope
    python install.py --target /path/to/repo --only review,precommit

Standard library only.
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path

PACK_DIR = Path(__file__).resolve().parent / "commands"
ALLOWED_FRONTMATTER_KEYS = {"description", "allowed-tools", "argument-hint",
                            "model", "disable-model-invocation"}


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Parse an optional simple `key: value` YAML frontmatter block."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("unterminated frontmatter block")
    meta: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        if ":" not in line:
            raise ValueError(f"malformed frontmatter line: {line!r}")
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    return meta, text[end + 4:]


def validate_file(path: Path) -> list[str]:
    """Return a list of problems (empty list = valid)."""
    problems: list[str] = []
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        return ["file is empty"]
    try:
        meta, body = parse_frontmatter(text)
    except ValueError as exc:
        return [str(exc)]
    for key in meta:
        if key not in ALLOWED_FRONTMATTER_KEYS:
            problems.append(f"unknown frontmatter key: {key!r}")
    if not body.strip():
        problems.append("no prompt body after frontmatter")
    if "argument-hint" in meta and "$ARGUMENTS" not in body:
        problems.append("declares argument-hint but never uses $ARGUMENTS")
    # Shell-injection blocks (!`cmd`) need matching tool pre-approval,
    # otherwise every invocation stops for permission prompts.
    if re.search(r"!`[^`]+`", body) and "allowed-tools" not in meta:
        problems.append("uses !`...` context injection without allowed-tools")
    return problems


def pack_commands() -> list[Path]:
    return sorted(PACK_DIR.glob("*.md"))


def cmd_list() -> None:
    for path in pack_commands():
        meta, _ = parse_frontmatter(path.read_text(encoding="utf-8"))
        hint = f" {meta['argument-hint']}" if "argument-hint" in meta else ""
        print(f"/{path.stem}{hint:<28}  {meta.get('description', '')}")


def cmd_validate() -> int:
    failures = 0
    for path in pack_commands():
        problems = validate_file(path)
        status = "ok" if not problems else "FAIL"
        print(f"{status:>4}  {path.name}")
        for p in problems:
            print(f"      - {p}")
        failures += bool(problems)
    return failures


def cmd_install(dest_root: Path, only: set[str] | None) -> None:
    dest = dest_root / ".claude" / "commands"
    dest.mkdir(parents=True, exist_ok=True)
    installed = 0
    for path in pack_commands():
        if only and path.stem not in only:
            continue
        shutil.copy2(path, dest / path.name)
        print(f"installed /{path.stem} -> {dest / path.name}")
        installed += 1
    if not installed:
        print("nothing installed (check --only names)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="list pack commands")
    parser.add_argument("--validate", action="store_true",
                        help="lint every command file in the pack")
    parser.add_argument("--target", type=Path,
                        help="repo root to install project-scope commands into")
    parser.add_argument("--user", action="store_true",
                        help="install into ~/.claude/commands (user scope)")
    parser.add_argument("--only", type=str, default="",
                        help="comma-separated command names to install")
    args = parser.parse_args()

    if args.list:
        cmd_list()
        return 0
    if args.validate:
        return 1 if cmd_validate() else 0

    only = {s.strip() for s in args.only.split(",") if s.strip()} or None
    if args.user:
        cmd_install(Path.home(), only)
        return 0
    if args.target:
        if not args.target.is_dir():
            print(f"error: {args.target} is not a directory", file=sys.stderr)
            return 2
        cmd_install(args.target, only)
        return 0
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

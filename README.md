# slash-command-pack

A starter pack of custom slash commands for
[Claude Code](https://docs.claude.com/en/docs/claude-code/slash-commands),
plus a small installer/linter. The premise: developers alias shell
commands reflexively, but keep retyping the same 10-15 line prompts to
their coding agent from memory. Retyping causes **prompt drift** — the
wording shifts, a constraint gets dropped, the output format changes —
and unlike shell commands, LLMs are sensitive to phrasing. Saving each
repeated workflow as a version-controlled command file fixes both the
repetition and the drift, and Git distributes prompt improvements to
the whole team.

## How custom commands work

- A command is a Markdown file in `.claude/commands/` (project scope)
  or `~/.claude/commands/` (user scope). The filename becomes the
  command name: `review.md` → `/review`.
- `$ARGUMENTS` in the body is replaced by whatever you type after the
  command name: `/dissect src/auth/session.py`.
- Lines with `` !`command` `` run that shell command first and inject
  its output as fresh context (e.g. `` !`git diff --cached` ``).
- Optional YAML frontmatter can pre-approve tools (`allowed-tools`),
  set a `model` override, add a `description` and `argument-hint`.

That is the entire mechanism: a Markdown file, an optional YAML header,
and `$ARGUMENTS`.

## The commands

| Command | Purpose |
| --- | --- |
| `/dissect <file>` | Read-only briefing on an unfamiliar file before editing it |
| `/review` | Team code-review checklist over the *staged* diff, with severity levels and a verdict |
| `/testgen <module>` | Test generation under fixed constraints (pytest, naming scheme, no network) |
| `/precommit` | Commit-blocker scan: debug leftovers, secrets, accidental files |
| `/changelog` | Draft a Keep-a-Changelog entry from commits since the last tag |
| `/refactor-plan <target> <goal>` | Stepwise refactor plan (plan first, code only after approval) |

## Code map

| Path | What it is |
| --- | --- |
| `commands/*.md` | The command files (frontmatter + prompt body) |
| `install.py` | `--list` the pack, `--validate` (lint frontmatter, `$ARGUMENTS` usage, `` !` ` `` vs `allowed-tools` consistency), install to `--target <repo>` or `--user` |

## Flow

```mermaid
flowchart LR
    P[commands/*.md in Git] -->|install.py --target repo| C[.claude/commands/]
    C -->|/review| CC[Claude Code]
    CC -->|"!`git diff --cached`"| SH[shell context injection]
    SH --> CC
    CC --> OUT[identical checklist,<br/>every run, every teammate]
```

## Run it

```bash
python install.py --list                 # see what is in the pack
python install.py --validate             # lint the command files
python install.py --target /path/to/repo # install into a project
python install.py --user                 # or install user-wide
```

Standard library only. Then, inside Claude Code in that project, type
`/review`, `/precommit`, etc. Treat the `.md` files as living
documents: when a prompt gets better, commit it.

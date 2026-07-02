---
description: Pre-commit scan of the working tree before writing a commit
allowed-tools: Bash(git diff:*), Bash(git status:*)
---

## Context

- Working tree: !`git status --short`
- Full diff (staged + unstaged): !`git diff HEAD`

## Task

Scan the diff for commit-blockers only. Flag:

1. Debug leftovers: print/console.log/debugger/breakpoint, commented-out
   code blocks.
2. Secrets: anything that looks like an API key, token, password, or
   private URL.
3. Accidental files: lockfile churn unrelated to dependency changes,
   editor configs, large binaries.
4. TODO/FIXME added by this diff without an issue reference.
5. Obvious typos in user-facing strings.

If clean, reply exactly: "CLEAN - safe to commit." Otherwise list the
blockers with file:line. Do not comment on style or architecture.

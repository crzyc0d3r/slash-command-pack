---
description: Draft a changelog entry from commits since the last tag
allowed-tools: Bash(git log:*), Bash(git describe:*), Bash(git diff:*)
---

## Context

- Last tag: !`git describe --tags --abbrev=0`
- Commits since then: !`git log $(git describe --tags --abbrev=0)..HEAD --oneline`

## Task

Draft a changelog entry in Keep-a-Changelog format (Added / Changed /
Fixed / Removed). Rules:

- Write for users of the software, not for developers: describe the
  visible effect, not the implementation.
- Merge related commits into a single bullet.
- Skip pure refactors, CI tweaks, and dependency bumps unless they
  change behavior.
- Mark anything backwards-incompatible with **BREAKING:** at the start
  of the bullet.

$ARGUMENTS

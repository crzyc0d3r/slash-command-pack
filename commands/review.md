---
description: Run the team code-review checklist on staged changes
allowed-tools: Bash(git diff:*), Bash(git log:*), Bash(git status:*)
---

## Context

- Current status: !`git status --short`
- Staged diff: !`git diff --cached`
- Recent commits for style reference: !`git log --oneline -5`

## Task

Review ONLY the staged diff above against this checklist. For each
finding, cite file and line, classify severity (blocker / should-fix /
nit), and propose a concrete fix.

1. Correctness: off-by-one, None/undefined handling, error paths that
   swallow exceptions.
2. Security: injection (SQL/shell/path), secrets in code, unvalidated
   input crossing a trust boundary.
3. Performance: N+1 queries, work inside hot loops, unbounded growth.
4. API contract: breaking changes to public signatures or serialized
   formats.
5. Tests: does the diff change behavior without touching a test?

End with a verdict: APPROVE, APPROVE-WITH-NITS, or REQUEST-CHANGES,
plus a one-line justification. Do not review unstaged files.

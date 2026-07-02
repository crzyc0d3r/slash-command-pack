---
description: Produce a stepwise, reviewable refactor plan (no code yet)
argument-hint: <path or symbol> <goal>
model: opus
---

Plan a refactor for: $ARGUMENTS

Produce a plan, not code:

1. Restate the goal in one sentence and list what must NOT change
   (public API, wire formats, performance envelope).
2. Map the blast radius: every file/symbol that references the target.
3. Break the work into steps of reviewable size (each step keeps the
   test suite green). For each step: what changes, why it is safe, and
   how to verify it.
4. Identify the single riskiest step and a rollback for it.
5. Estimate which steps are mechanical enough to automate.

Wait for approval before writing any code.

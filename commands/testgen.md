---
description: Generate tests for a module under fixed constraints
argument-hint: <path/to/module>
---

Write tests for $ARGUMENTS under these constraints, exactly:

- Framework: pytest, plain functions, no classes.
- One behavior per test; name them test_<unit>_<behavior>_<condition>.
- Cover: the happy path, each documented error path, and at least one
  boundary value per numeric or collection parameter.
- No network, no real filesystem: use tmp_path and monkeypatch.
- Do not import private helpers (leading underscore); test through the
  public surface only.
- If a function is untestable as written, stop and list the minimal
  refactor needed instead of writing a bad test.

Output a single test file, then a coverage note listing any public
symbol you intentionally left untested and why.

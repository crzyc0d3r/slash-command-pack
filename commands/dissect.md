---
description: Explain a file top-to-bottom before you touch it
argument-hint: <path/to/file>
---

Read $ARGUMENTS and explain it for a developer who has never seen this
codebase:

1. One-paragraph purpose: what problem does this file solve?
2. Walk the public surface (exported functions/classes) in order,
   one sentence each.
3. List every external dependency it touches (imports, env vars,
   network, filesystem) and why.
4. Point out the two riskiest places to modify and what breaks if you
   get them wrong.
5. Finish with any dead code, TODOs, or suspicious patterns you notice.

Do not suggest changes yet. This is a read-only briefing.

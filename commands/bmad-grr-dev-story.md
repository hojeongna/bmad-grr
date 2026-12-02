---
name: 'dev-story'
description: 'Execute story implementation with TDD skill enforcement and parallel agent dispatching. Use when the user says "dev this story [story file]" or "implement the next story with TDD"'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, run it again with `--apply` without asking, then tell the user in one line its last line and the listed commits. On any other result, continue without comment.

Read `~/.claude/workflows/dev-story/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS

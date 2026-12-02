---
name: 'dev-story'
description: 'Execute story implementation with TDD skill enforcement and parallel agent dispatching. Use when the user says "dev this story [story file]" or "implement the next story with TDD"'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, show the listed commits and ask the user whether to update now; on yes, run it again with `--apply` and report its last line. On any other result, continue without comment.

Read `~/.claude/workflows/dev-story/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS

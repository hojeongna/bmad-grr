---
name: 'bug-hunt'
description: 'Systematic debugging workflow with escalation levels, Chrome DevTools evidence collection, and story documentation. Use when the user says "bug hunt" or "debug this" or "find the bug"'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, run it again with `--apply` without asking, then tell the user in one line its last line and the listed commits. On any other result, continue without comment.

Read `~/.claude/workflows/bug-hunt/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS

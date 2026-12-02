---
name: 'bug-hunt'
description: 'Systematic debugging workflow with escalation levels, Chrome DevTools evidence collection, and story documentation. Use when the user says "bug hunt" or "debug this" or "find the bug"'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, show the listed commits and ask the user whether to update now; on yes, run it again with `--apply` and report its last line. On any other result, continue without comment.

Read `~/.claude/workflows/bug-hunt/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS

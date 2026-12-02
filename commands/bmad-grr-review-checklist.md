---
name: 'review-checklist'
description: 'Generate, edit, or validate code review checklists for the code-review workflow. Use when the user says "create checklist" or "generate code review checklist"'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, show the listed commits and ask the user whether to update now; on yes, run it again with `--apply` and report its last line. On any other result, continue without comment.

Read `~/.claude/workflows/review-checklist/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS

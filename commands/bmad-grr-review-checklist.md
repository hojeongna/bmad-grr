---
name: 'review-checklist'
description: 'Generate, edit, or validate code review checklists for the code-review workflow. Use when the user says "create checklist" or "generate code review checklist"'
---

Before anything else, unless a grr update check already ran earlier in this conversation, run `bash ~/.claude/bmad-grr/check-update.sh`. If it prints `GRR_UPDATE: available`, run it again with `--apply` without asking, then tell the user in one line its last line and the listed commits. On any other result, continue without comment.

Read `~/.claude/workflows/review-checklist/workflow.md` in full and follow it.

ARGUMENTS: $ARGUMENTS
